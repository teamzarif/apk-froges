# -*- coding: utf-8 -*-
"""Android integration layer for ARIYAN GLORY PRO Python backend.

Bridges Chaquopy embedded CPython runtime with Kotlin/Compose UI and provides:
  - 7-layer encrypted vault (nexus_vault.agp) in-memory RAM loader (zero plaintext on disk)
  - Split-custody key derivation combining Kotlin runtime shard + obfuscated Python shard
  - Scoped stdout/stderr stream forwarding with full ANSI/truecolor CSI -> log level parsing
  - Both synchronous (builtins.input) and asynchronous input bridging for main.py
  - Real dependency verification & missing pure-Python wheel installer
  - Offline encrypted vault & module self-test runner
  - Cooperative single-instance lifecycle & clean shutdown (zero orphan workers & RAM wipe)
"""

import asyncio
import base64
import builtins
import contextlib
import ctypes
import ctypes.util
import errno
import gc
import hashlib
import hmac
import importlib
import importlib.abc
import importlib.machinery
import importlib.metadata
import importlib.util
import io
import json
import os
import platform
import queue
import re
import shutil
import struct
import subprocess
import sys
import threading
import time
import traceback
import urllib.error
import urllib.request
import zipfile
import zlib

try:
    import _posixsubprocess
except Exception:
    _posixsubprocess = None

try:
    import certifi
except Exception:
    certifi = None


_UNSET = object()


def _is_android_runtime():
    return (
        "ANDROID_ROOT" in os.environ
        or "ANDROID_DATA" in os.environ
        or hasattr(sys, "getandroidapilevel")
        or "chaquopy" in sys.modules
        or "com.chaquo" in str(getattr(sys, "executable", ""))
    )


def _android_safe_architecture(executable=_UNSET, bits="", linkage=""):
    """Pure-Python replacement for platform.architecture() without spawning `file`."""
    if executable is _UNSET:
        executable = getattr(sys, "executable", "")
    resolved_bits = bits or f"{struct.calcsize('P') * 8}bit"
    resolved_linkage = linkage
    if not resolved_linkage:
        try:
            if executable and os.path.isfile(executable):
                with open(executable, "rb") as fh:
                    hdr = fh.read(5)
                if len(hdr) >= 5 and hdr[:4] == b"\x7fELF":
                    resolved_linkage = "ELF"
                    if not bits:
                        if hdr[4] == 1:
                            resolved_bits = "32bit"
                        elif hdr[4] == 2:
                            resolved_bits = "64bit"
        except Exception:
            pass
        if not resolved_linkage:
            if sys.platform == "win32":
                resolved_linkage = "WindowsPE"
            elif sys.platform == "darwin":
                resolved_linkage = "Mach-O"
            else:
                resolved_linkage = "ELF"
    return resolved_bits, resolved_linkage


def _android_safe_find_library(name):
    """Pure-Python replacement for ctypes.util.find_library() without ldconfig/gcc subprocesses."""
    if not name:
        return None
    if os.path.isfile(name):
        return name
    is_64bit = struct.calcsize("P") * 8 == 64
    lib_dirs = [d for d in os.environ.get("LD_LIBRARY_PATH", "").split(":") if d]
    if is_64bit:
        lib_dirs.extend(["/system/lib64", "/vendor/lib64", "/system/lib", "/vendor/lib"])
    else:
        lib_dirs.extend(["/system/lib", "/vendor/lib", "/system/lib64", "/vendor/lib64"])
    candidates = [name]
    if not name.startswith("lib"):
        candidates.append(f"lib{name}.so")
    if not name.endswith(".so"):
        candidates.append(f"{name}.so")
    for directory in lib_dirs:
        for candidate in candidates:
            path = os.path.join(directory, candidate)
            if os.path.isfile(path):
                return path
    return None


def install_android_subprocess_guards(force=False):
    """Prevent _posixsubprocess/fork_exec calls inside Android ART (avoids libsigchain SIGSEGV reset)."""
    if not force and not _is_android_runtime():
        return False

    if not getattr(platform.architecture, "_android_safe", False):
        _android_safe_architecture._android_safe = True
        platform.architecture = _android_safe_architecture
    platform._syscmd_file = lambda target="", default="": default

    if not getattr(ctypes.util.find_library, "_android_safe", False):
        _android_safe_find_library._android_safe = True
        ctypes.util.find_library = _android_safe_find_library

    raw_api = sys.modules.get("Crypto.Util._raw_api")
    if raw_api is not None and hasattr(raw_api, "cached_architecture") and not raw_api.cached_architecture:
        raw_api.cached_architecture[:] = list(_android_safe_architecture())

    if _posixsubprocess is not None and not getattr(_posixsubprocess.fork_exec, "_android_blocked", False):
        def _blocked_fork_exec(*_args, **_kwargs):
            raise PermissionError(errno.EPERM, "fork_exec is disabled inside Android ART runtime")

        _blocked_fork_exec._android_blocked = True
        _posixsubprocess.fork_exec = _blocked_fork_exec

    if not getattr(subprocess.Popen, "_android_blocked", False):
        class _BlockedAndroidPopen:
            _android_blocked = True

            def __init__(self, *args, **kwargs):
                raise PermissionError(errno.EPERM, "subprocess.Popen is disabled inside Android ART runtime")

        subprocess.Popen = _BlockedAndroidPopen

    return True


install_android_subprocess_guards()


# -------------------- 7-Layer Encrypted Vault Engine --------------------
VAULT_FILENAME = "nexus_vault.agp"
VAULT_MAGIC = b"AGP7VLT\x00"
VAULT_PKG_BIND = b"AGP7|com.aistudio.ariyanglorypro.x9k4m|NEXUS_VAULT_ROOT"

_PY_MASK1 = (187, 181, 159, 118, 219, 39, 222, 221, 212, 173, 195, 252, 59, 12, 122, 231, 81, 185, 172, 74, 209, 176, 14, 121, 113, 101, 168, 128, 32, 31, 242, 215)
_PY_MASK2 = (76, 157, 237, 50, 227, 138, 15, 46, 28, 131, 172, 16, 233, 5, 142, 163, 147, 157, 172, 125, 108, 246, 64, 59, 68, 75, 188, 181, 198, 22, 0, 238)
_PY_DATA = (249, 219, 232, 117, 18, 23, 22, 74, 168, 193, 113, 234, 240, 132, 184, 86, 88, 50, 75, 139, 165, 26, 238, 83, 166, 252, 236, 142, 145, 24, 56, 232)

EXPECTED_VAULT_MODULES = [
    "main.py",
    "br_engine.py",
    "local_engine.py",
    "message_ids.py",
    "protobuf_patch.py",
    "DZFF_pb2.py",
    "DZTeam_pb2.py",
    "StartMatch_pb2.py",
    "infoClan_pb2.py",
    "reqClan_pb2.py",
    "thunderFF_pb2.py",
]

REQUIRED_BACKEND_FILES = [
    VAULT_FILENAME,
    "requirements.txt",
]

# PyPI package name -> (importlib.metadata dist name, top-level import module)
PACKAGE_METADATA_MAP = {
    "aiohttp": ("aiohttp", "aiohttp"),
    "httpx": ("httpx", "httpx"),
    "requests": ("requests", "requests"),
    "pycryptodome": ("pycryptodome", "Crypto"),
    "protobuf": ("protobuf", "google.protobuf"),
    "protobuf-decoder": ("protobuf-decoder", "protobuf_decoder"),
    "colorama": ("colorama", "colorama"),
    "google-play-scraper": ("google-play-scraper", "google_play_scraper"),
    "urllib3": ("urllib3", "urllib3"),
    "certifi": ("certifi", "certifi"),
}

_BACKEND_MODULE_NAMES = [
    "main",
    "br_engine",
    "local_engine",
    "message_ids",
    "protobuf_patch",
    "DZFF_pb2",
    "DZTeam_pb2",
    "StartMatch_pb2",
    "infoClan_pb2",
    "reqClan_pb2",
    "thunderFF_pb2",
    "guest_generator",
    "DZ_X",
    "DZ_X2",
]


def _reconstruct_python_shard():
    return bytes(
        (((_PY_DATA[i] ^ _PY_MASK2[i]) >> 3) | ((_PY_DATA[i] ^ _PY_MASK2[i]) << 5)) & 0xFF ^ _PY_MASK1[i]
        for i in range(32)
    )


def _derive_master_seed(vault_key_hex):
    if not vault_key_hex or len(vault_key_hex) != 64:
        raise ValueError("Invalid or missing runtime security shard")
    shard_a = bytes.fromhex(vault_key_hex)
    shard_b = _reconstruct_python_shard()
    pkg_salt = hashlib.sha256(VAULT_PKG_BIND).digest()
    return hashlib.pbkdf2_hmac("sha512", shard_a + shard_b, pkg_salt, 20000, dklen=64)


def _unwhiten_bytes(data, bits, mask):
    return bytes(
        (((data[i] >> bits) | (data[i] << (8 - bits))) & 0xFF) ^ mask[i]
        for i in range(len(data))
    )


def _decrypt_vault_in_memory(working_dir, vault_key_hex):
    """Verify HMAC-SHA512 & decrypt all 7 cryptographic layers strictly in RAM."""
    install_android_subprocess_guards()
    from Crypto.Cipher import AES, ChaCha20_Poly1305

    vault_path = os.path.join(working_dir, VAULT_FILENAME)
    if not os.path.isfile(vault_path):
        raise FileNotFoundError(f"Encrypted backend vault not found: {vault_path}")

    with open(vault_path, "rb") as fh:
        raw = fh.read()

    if len(raw) < 120:
        raise ValueError("Encrypted vault truncated or corrupt")

    master_seed = _derive_master_seed(vault_key_hex)
    body = raw[:-64]
    mac = raw[-64:]

    # Layer 7: Outer HMAC-SHA512 verification
    hmac_key = hmac.new(master_seed, b"AGP7_OUTER_HMAC", hashlib.sha512).digest()[:32]
    expected_mac = hmac.new(hmac_key, body, hashlib.sha512).digest()
    if not hmac.compare_digest(mac, expected_mac):
        raise ValueError("Vault integrity check failed (HMAC mismatch)")

    if body[:8] != VAULT_MAGIC:
        raise ValueError("Invalid vault format header")

    outer_salt = body[8:24]
    outer_nonce = body[24:36]
    outer_tag = body[36:52]
    outer_ct = body[52:]

    # Layer 6: Outer AES-256-GCM (PBKDF2-HMAC-SHA512)
    outer_aes_key = hashlib.pbkdf2_hmac("sha512", master_seed[32:], outer_salt, 15000, dklen=32)
    outer_cipher = AES.new(outer_aes_key, AES.MODE_GCM, nonce=outer_nonce)
    outer_cipher.update(b"AGP7VAULT|" + outer_salt)
    l5 = outer_cipher.decrypt_and_verify(outer_ct, outer_tag)

    # Layer 5: SHAKE-256 unwhitening + rotR5 + zlib inflate
    outer_wh_key = hmac.new(master_seed, b"OUTER_WH|" + outer_salt, hashlib.sha256).digest()
    outer_mask = hashlib.shake_256(outer_wh_key).digest(len(l5))
    outer_comp = _unwhiten_bytes(l5, 5, outer_mask)
    manifest = json.loads(zlib.decompress(outer_comp).decode("utf-8"))

    sources = {}
    for fname, b64_blob in manifest.items():
        l4 = base64.b64decode(b64_blob)
        if len(l4) < 28:
            raise ValueError(f"Corrupt module envelope: {fname}")

        # Layer 4: Per-module ChaCha20-Poly1305
        cc_nonce = l4[:12]
        cc_tag = l4[12:28]
        cc_ct = l4[28:]
        cc_key = hmac.new(master_seed, ("MOD_CC20|" + fname).encode("utf-8"), hashlib.sha256).digest()
        cc_cipher = ChaCha20_Poly1305.new(key=cc_key, nonce=cc_nonce)
        cc_cipher.update(("AGP7_MOD_CC|" + fname).encode("utf-8"))
        l3 = cc_cipher.decrypt_and_verify(cc_ct, cc_tag)

        if len(l3) < 28:
            raise ValueError(f"Corrupt inner module envelope: {fname}")

        # Layer 3: Per-module AES-256-GCM
        aes_nonce = l3[:12]
        aes_tag = l3[12:28]
        aes_ct = l3[28:]
        aes_key = hmac.new(master_seed, ("MOD_AES256|" + fname).encode("utf-8"), hashlib.sha256).digest()
        aes_cipher = AES.new(aes_key, AES.MODE_GCM, nonce=aes_nonce)
        aes_cipher.update(("AGP7_MOD_AES|" + fname).encode("utf-8"))
        l2 = aes_cipher.decrypt_and_verify(aes_ct, aes_tag)

        # Layer 2: Per-module SHAKE-256 unwhitening + rotR3
        wh_key = hmac.new(master_seed, ("MOD_WH|" + fname).encode("utf-8"), hashlib.sha256).digest()
        wh_mask = hashlib.shake_256(wh_key).digest(len(l2))
        l1 = _unwhiten_bytes(l2, 3, wh_mask)

        # Layer 1: zlib inflate + SHA-256 digest check
        raw_plus_hash = zlib.decompress(l1)
        expected_sha = raw_plus_hash[:32]
        mod_bytes = raw_plus_hash[32:]
        if not hmac.compare_digest(hashlib.sha256(mod_bytes).digest(), expected_sha):
            raise ValueError(f"Module SHA-256 integrity mismatch: {fname}")

        sources[fname] = mod_bytes

    return sources


class _EncryptedVaultLoader(importlib.abc.Loader):
    def __init__(self, mod_name, source_bytes, virtual_path):
        self.mod_name = mod_name
        self.source_bytes = source_bytes
        self.virtual_path = virtual_path

    def create_module(self, spec):
        return None

    def exec_module(self, module):
        module.__file__ = self.virtual_path
        module.__package__ = ""
        code = compile(self.source_bytes, self.virtual_path, "exec")
        exec(code, module.__dict__)


class _EncryptedVaultFinder(importlib.abc.MetaPathFinder):
    def __init__(self, sources_map, working_dir):
        self.working_dir = working_dir
        self.by_mod = {}
        for fname, raw_bytes in sources_map.items():
            if fname.endswith(".py"):
                self.by_mod[fname[:-3]] = (fname, raw_bytes)

    def find_spec(self, fullname, path, target=None):
        entry = self.by_mod.get(fullname)
        if entry is None:
            return None
        fname, raw_bytes = entry
        virtual_path = os.path.join(self.working_dir, fname)
        loader = _EncryptedVaultLoader(fullname, raw_bytes, virtual_path)
        return importlib.machinery.ModuleSpec(fullname, loader, origin=virtual_path)

    def wipe(self):
        self.by_mod.clear()


_ACTIVE_VAULT_FINDER = None


def _mount_vault_finder(working_dir, vault_key_hex):
    global _ACTIVE_VAULT_FINDER
    _unmount_vault_finder()
    sources = _decrypt_vault_in_memory(working_dir, vault_key_hex)
    finder = _EncryptedVaultFinder(sources, working_dir)
    sys.meta_path.insert(0, finder)
    _ACTIVE_VAULT_FINDER = finder
    return sources


def _unmount_vault_finder():
    global _ACTIVE_VAULT_FINDER
    if _ACTIVE_VAULT_FINDER is not None:
        try:
            _ACTIVE_VAULT_FINDER.wipe()
        except Exception:
            pass
        try:
            while _ACTIVE_VAULT_FINDER in sys.meta_path:
                sys.meta_path.remove(_ACTIVE_VAULT_FINDER)
        except Exception:
            pass
        _ACTIVE_VAULT_FINDER = None
    sys.meta_path[:] = [f for f in sys.meta_path if not isinstance(f, _EncryptedVaultFinder)]


# -------------------- Console Stream & ANSI Parsing --------------------
_ANSI_RE = re.compile(r"\x1b\[[0-9;?:]*[A-Za-z]")
_ANSI_SGR_RE = re.compile(r"\x1b\[([0-9;]*)m")


def _parse_ansi_level(raw_text, default_level="INFO"):
    """Detect log level from ANSI color/truecolor codes and Aurora tags, returning (level, clean_text)."""
    level = default_level
    codes = []
    for match in _ANSI_SGR_RE.finditer(raw_text):
        for part in match.group(1).split(";"):
            if part.isdigit():
                codes.append(int(part))

    if 31 in codes or 91 in codes or "248;113;113" in raw_text or "252;165;165" in raw_text:
        level = "ERROR"
    elif 32 in codes or 92 in codes or "52;211;153" in raw_text or "110;231;183" in raw_text:
        level = "SUCCESS"
    elif 33 in codes or 93 in codes or "251;191;36" in raw_text:
        level = "WARNING"
    elif 35 in codes or 95 in codes or "196;181;253" in raw_text or "124;58;237" in raw_text:
        level = "SYSTEM"
    elif 36 in codes or 96 in codes or "103;232;249" in raw_text:
        level = "INFO"

    clean = _ANSI_RE.sub("", raw_text).rstrip("\r\n")
    upper = clean.upper()
    if level == default_level:
        if (
            "[!]" in clean
            or "× INVALID" in upper
            or "× REQUIRED" in upper
            or "× LOCKED" in upper
            or "ERROR" in upper
            or "FAIL" in upper
            or "TRACEBACK" in upper
            or "EXCEPTION" in upper
        ):
            level = "ERROR"
        elif (
            "[OK]" in clean
            or "[DONE]" in clean
            or "[PASS]" in clean
            or "REGION SET" in upper
            or "SETUP READY" in upper
            or "SAVED BOTS" in upper
        ):
            level = "SUCCESS"
        elif "[BYE]" in clean or "WARNING" in upper or "NO SAVED DATA" in upper or "NOT SET" in upper:
            level = "WARNING"
        elif "DZ CONTROL CENTER" in upper or "AURORA" in upper or "SESSION CLOSED" in upper or "SELECT REGION" in upper:
            level = "SYSTEM"
    return level, clean


class _BackendStreamForwarder(io.TextIOBase):
    """Thread-safe stream tee forwarding writes from active backend session."""

    def __init__(self, original_stream, level_hint, callback, session_active_fn):
        super().__init__()
        self._original = original_stream
        self._level_hint = level_hint
        self._callback = callback
        self._session_active_fn = session_active_fn
        self._lock = threading.Lock()
        self._buffer = ""

    def isatty(self):
        return True

    def write(self, s):
        if not s:
            return 0
        if self._original is not None:
            try:
                self._original.write(s)
            except Exception:
                pass
        if not self._session_active_fn():
            return len(s)

        lines_to_emit = []
        with self._lock:
            self._buffer += s
            while "\n" in self._buffer:
                line, self._buffer = self._buffer.split("\n", 1)
                if "\r" in line:
                    line = line.split("\r")[-1]
                lines_to_emit.append(line)

        for line in lines_to_emit:
            self._emit(line)
        return len(s)

    def flush(self):
        if self._original is not None:
            try:
                self._original.flush()
            except Exception:
                pass
        pending = ""
        with self._lock:
            if self._buffer and self._session_active_fn():
                pending = self._buffer
                self._buffer = ""
        if pending:
            if "\r" in pending:
                pending = pending.split("\r")[-1]
            if pending.strip():
                self._emit(pending)

    def _emit(self, raw_line):
        if raw_line is None:
            return
        level, clean = _parse_ansi_level(raw_line, self._level_hint)
        if clean == "" and level == self._level_hint:
            return
        try:
            self._callback.onLog(level, clean, "python")
        except Exception:
            pass


class _BackendRuntime:
    def __init__(self):
        self.lock = threading.Lock()
        self.active = False
        self.stopping = False
        self.thread = None
        self.loop = None
        self.main_task = None
        self.br_module = None
        self.pending_input_future = None
        self.awaiting_sync_input = False
        self.pending_prompt = ""
        self.input_queue = queue.Queue()
        self.orig_stdout = None
        self.orig_stderr = None
        self.orig_input = None
        self.log_cb = None
        self.state_cb = None
        self.prompt_cb = None
        self.working_dir = ""
        self.started_at = 0.0

    def is_running(self):
        return self.active and self.thread is not None and self.thread.is_alive()


_RUNTIME = _BackendRuntime()


def _ensure_paths(working_dir, site_packages_dir=""):
    install_android_subprocess_guards()
    if working_dir and os.path.isdir(working_dir):
        if working_dir in sys.path:
            sys.path.remove(working_dir)
        sys.path.insert(0, working_dir)
        os.chdir(working_dir)
    if site_packages_dir and os.path.isdir(site_packages_dir):
        if site_packages_dir in sys.path:
            sys.path.remove(site_packages_dir)
        sys.path.insert(1, site_packages_dir)


def _clear_backend_modules():
    for name in _BACKEND_MODULE_NAMES:
        sys.modules.pop(name, None)


def get_runtime_info(working_dir=""):
    info = {
        "python_version": platform.python_version(),
        "python_full": sys.version.split("\n")[0],
        "abi": platform.machine() or "unknown",
        "platform": sys.platform,
        "working_dir": working_dir or os.getcwd(),
        "is_running": _RUNTIME.is_running(),
        "sys_path_count": len(sys.path),
    }
    return json.dumps(info)


def verify_source_files(working_dir, vault_key_hex=""):
    results = []
    all_ok = True

    for fname in REQUIRED_BACKEND_FILES:
        fpath = os.path.join(working_dir, fname)
        exists = os.path.isfile(fpath)
        size = os.path.getsize(fpath) if exists else 0
        ok = exists and size > 0
        if not ok:
            all_ok = False
        results.append({
            "file": fname,
            "exists": exists,
            "size": size,
            "syntax_ok": ok,
            "error": "" if ok else "Encrypted vault or manifest missing",
        })

    if all_ok:
        try:
            sources = _decrypt_vault_in_memory(working_dir, vault_key_hex)
            for mod_file in EXPECTED_VAULT_MODULES:
                raw_bytes = sources.get(mod_file)
                exists = raw_bytes is not None and len(raw_bytes) > 0
                syntax_ok = False
                err = ""
                if not exists:
                    all_ok = False
                    err = "Missing from encrypted vault"
                else:
                    try:
                        compile(raw_bytes, f"<vault:{mod_file}>", "exec")
                        syntax_ok = True
                    except SyntaxError as exc:
                        all_ok = False
                        err = str(exc)
                results.append({
                    "file": f"vault://{mod_file}",
                    "exists": exists,
                    "size": len(raw_bytes) if raw_bytes else 0,
                    "syntax_ok": syntax_ok,
                    "error": err,
                })
        except Exception as exc:
            all_ok = False
            results.append({
                "file": VAULT_FILENAME,
                "exists": True,
                "size": os.path.getsize(os.path.join(working_dir, VAULT_FILENAME)),
                "syntax_ok": False,
                "error": f"Vault decrypt/integrity failed: {exc}",
            })
        finally:
            gc.collect()

    return json.dumps({"all_ok": all_ok, "files": results})


def check_requirements(working_dir, site_packages_dir=""):
    _ensure_paths(working_dir, site_packages_dir)
    req_path = os.path.join(working_dir, "requirements.txt")
    if not os.path.isfile(req_path):
        return json.dumps({
            "all_ok": False,
            "error": f"requirements.txt not found at {req_path}",
            "packages": [],
        })

    packages = []
    all_ok = True
    with open(req_path, "r", encoding="utf-8") as f:
        lines = [ln.strip() for ln in f.readlines()]

    for line in lines:
        if not line or line.startswith("#"):
            continue
        if "==" in line:
            pkg_raw, req_ver = line.split("==", 1)
        else:
            pkg_raw, req_ver = line, ""
        pkg_key = pkg_raw.strip().lower()
        dist_name, import_name = PACKAGE_METADATA_MAP.get(pkg_key, (pkg_key, pkg_key.replace("-", "_")))

        installed_ver = ""
        installed = False
        import_ok = False
        err = ""

        try:
            installed_ver = importlib.metadata.version(dist_name)
            installed = True
        except importlib.metadata.PackageNotFoundError:
            installed = False
            err = f"Package '{dist_name}' is not installed"

        if installed:
            try:
                importlib.import_module(import_name)
                import_ok = True
            except Exception as exc:
                import_ok = False
                err = f"Import '{import_name}' failed: {exc}"

        if not installed or not import_ok:
            all_ok = False

        packages.append({
            "spec": line,
            "package": pkg_raw.strip(),
            "dist_name": dist_name,
            "import_name": import_name,
            "required_version": req_ver.strip(),
            "installed_version": installed_ver,
            "installed": installed,
            "import_ok": import_ok,
            "error": err,
        })

    return json.dumps({"all_ok": all_ok, "packages": packages, "error": ""})


def install_missing_package(pkg_spec, site_packages_dir, working_dir="", progress_cb=None):
    """Install a missing pure-Python package from PyPI into app-private site-packages."""
    def _progress(stage, detail, pct):
        if progress_cb is not None:
            try:
                progress_cb.onProgress(pkg_spec, stage, detail, pct)
            except Exception:
                pass

    if "==" in pkg_spec:
        pkg_name, req_ver = [p.strip() for p in pkg_spec.split("==", 1)]
    else:
        pkg_name, req_ver = pkg_spec.strip(), ""

    dist_name, import_name = PACKAGE_METADATA_MAP.get(
        pkg_name.lower(), (pkg_name.lower(), pkg_name.lower().replace("-", "_"))
    )

    os.makedirs(site_packages_dir, exist_ok=True)
    _ensure_paths(working_dir, site_packages_dir)

    try:
        usage = shutil.disk_usage(site_packages_dir)
        if usage.free < 15 * 1024 * 1024:
            return json.dumps({
                "ok": False,
                "error": f"Insufficient storage ({usage.free // (1024 * 1024)} MB free). Need at least 15 MB.",
            })
    except Exception:
        pass

    _progress("QUERY", f"Querying PyPI metadata for {pkg_name}...", 15)
    pypi_url = f"https://pypi.org/pypi/{pkg_name}/json"
    try:
        import ssl
        ctx = ssl.create_default_context(cafile=certifi.where()) if certifi else ssl.create_default_context()
        req = urllib.request.Request(pypi_url, headers={"User-Agent": "AriyanGloryPro-Android/1.0"})
        with urllib.request.urlopen(req, timeout=20, context=ctx) as resp:
            meta = json.loads(resp.read().decode("utf-8"))
    except urllib.error.URLError as exc:
        return json.dumps({"ok": False, "error": f"Network error querying PyPI for {pkg_name}: {exc}"})
    except Exception as exc:
        return json.dumps({"ok": False, "error": f"PyPI lookup failed for {pkg_name}: {exc}"})

    releases = meta.get("releases", {})
    target_ver = req_ver if req_ver and req_ver in releases else meta.get("info", {}).get("version", "")
    files = releases.get(target_ver, []) or meta.get("urls", [])

    wheel_info = None
    for f in files:
        fn = f.get("filename", "")
        if fn.endswith("-none-any.whl") and ("py3" in fn or "py2.py3" in fn):
            wheel_info = f
            break

    if wheel_info is None:
        return json.dumps({
            "ok": False,
            "error": (
                f"Package '{pkg_spec}' requires native C extensions for {platform.machine()} "
                f"and has no pure-Python wheel on PyPI."
            ),
        })

    _progress("DOWNLOAD", f"Downloading {wheel_info['filename']}...", 50)
    tmp_whl = os.path.join(site_packages_dir, wheel_info["filename"] + ".tmp")
    try:
        req = urllib.request.Request(wheel_info["url"], headers={"User-Agent": "AriyanGloryPro-Android/1.0"})
        with urllib.request.urlopen(req, timeout=45, context=ctx) as resp, open(tmp_whl, "wb") as out:
            shutil.copyfileobj(resp, out)
        _progress("EXTRACT", f"Extracting {pkg_name} {target_ver}...", 80)
        with zipfile.ZipFile(tmp_whl, "r") as zf:
            base_real = os.path.realpath(site_packages_dir)
            for member in zf.infolist():
                low = member.filename.lower()
                if low.endswith((".so", ".dex", ".jar", ".apk", ".exe", ".dll")):
                    raise ValueError(f"Disallowed binary member in wheel: {member.filename}")
                dest = os.path.realpath(os.path.join(base_real, member.filename))
                if not (dest == base_real or dest.startswith(base_real + os.sep)):
                    raise ValueError(f"Unsafe path in wheel: {member.filename}")
            zf.extractall(site_packages_dir)
    except Exception as exc:
        return json.dumps({"ok": False, "error": f"Failed installing wheel for {pkg_name}: {exc}"})
    finally:
        if os.path.exists(tmp_whl):
            try:
                os.remove(tmp_whl)
            except Exception:
                pass

    importlib.invalidate_caches()
    try:
        importlib.import_module(import_name)
    except Exception as exc:
        return json.dumps({"ok": False, "error": f"Installed {pkg_name} but import '{import_name}' failed: {exc}"})

    _progress("DONE", f"{pkg_name}=={target_ver} verified", 100)
    return json.dumps({"ok": True, "version": target_ver, "error": ""})


def run_selftest(working_dir, site_packages_dir="", log_cb=None, vault_key_hex=""):
    _ensure_paths(working_dir, site_packages_dir)
    _clear_backend_modules()
    buf = io.StringIO()
    exit_code = 1
    try:
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
            sources = _mount_vault_finder(working_dir, vault_key_hex)
            importlib.import_module("protobuf_patch")
            main_mod = importlib.import_module("main")
            if hasattr(main_mod, "run_selftest"):
                exit_code = main_mod.run_selftest()
            else:
                br_mod = importlib.import_module("br_engine")
                local_mod = importlib.import_module("local_engine")
                ok = True
                checks = [
                    ("7-layer vault unlocked in RAM", len(sources) == len(EXPECTED_VAULT_MODULES)),
                    ("main entry module loaded", callable(getattr(main_mod, "main", None))),
                    ("main teams directory resolved", str(getattr(main_mod, "TEAMS_DIR", "")).endswith("teams")),
                    ("br_engine loaded in RAM", br_mod is not None),
                    ("local_engine loaded in RAM", local_mod is not None),
                ]
                print("DZ CONTROL CENTER — Encrypted Vault Offline Self-Test")
                for name, cond in checks:
                    print(f"  [{'PASS' if cond else 'FAIL'}] {name}")
                    ok = ok and cond
                print(f"\n  RESULT: {'ALL PASS' if ok else 'FAILED'}")
                exit_code = 0 if ok else 1
    except Exception:
        buf.write("\n" + traceback.format_exc())
        exit_code = 1
    finally:
        _unmount_vault_finder()
        _clear_backend_modules()
        gc.collect()

    output = buf.getvalue()
    if log_cb is not None:
        for line in output.splitlines():
            lvl, clean = _parse_ansi_level(line, "INFO")
            if clean:
                try:
                    log_cb.onLog(lvl, clean, "selftest")
                except Exception:
                    pass
    return json.dumps({
        "passed": exit_code == 0,
        "exit_code": exit_code,
        "output": output,
    })


def start_backend(working_dir, site_packages_dir, log_cb, state_cb, prompt_cb, vault_key_hex=""):
    with _RUNTIME.lock:
        if _RUNTIME.is_running():
            return json.dumps({"ok": False, "error": "Backend is already running"})
        if _RUNTIME.stopping:
            return json.dumps({"ok": False, "error": "Backend is currently stopping; please wait"})

        while not _RUNTIME.input_queue.empty():
            try:
                _RUNTIME.input_queue.get_nowait()
            except queue.Empty:
                break

        _RUNTIME.active = True
        _RUNTIME.stopping = False
        _RUNTIME.working_dir = working_dir
        _RUNTIME.log_cb = log_cb
        _RUNTIME.state_cb = state_cb
        _RUNTIME.prompt_cb = prompt_cb
        _RUNTIME.pending_input_future = None
        _RUNTIME.awaiting_sync_input = False
        _RUNTIME.pending_prompt = ""
        _RUNTIME.started_at = time.time()

        t = threading.Thread(
            target=_run_backend_thread,
            args=(working_dir, site_packages_dir, vault_key_hex),
            name="DZ-Encrypted-Backend",
            daemon=True,
        )
        _RUNTIME.thread = t
        t.start()
        return json.dumps({"ok": True, "error": ""})


def _emit_state(status, detail=""):
    cb = _RUNTIME.state_cb
    if cb is not None:
        try:
            cb.onStateChanged(status, detail)
        except Exception:
            pass


def _emit_log(level, message, source="system"):
    cb = _RUNTIME.log_cb
    if cb is not None:
        try:
            cb.onLog(level, message, source)
        except Exception:
            pass


def _emit_prompt(prompt_text):
    cb = _RUNTIME.prompt_cb
    if cb is not None:
        try:
            cb.onPromptChanged(True, prompt_text or "")
        except Exception:
            pass


def _clear_prompt():
    cb = _RUNTIME.prompt_cb
    if cb is not None:
        try:
            cb.onPromptChanged(False, "")
        except Exception:
            pass


def _run_backend_thread(working_dir, site_packages_dir, vault_key_hex):
    _RUNTIME.orig_stdout = sys.stdout
    _RUNTIME.orig_stderr = sys.stderr
    _RUNTIME.orig_input = builtins.input

    stdout_tee = _BackendStreamForwarder(
        _RUNTIME.orig_stdout, "INFO", _RUNTIME.log_cb, lambda: _RUNTIME.active
    )
    stderr_tee = _BackendStreamForwarder(
        _RUNTIME.orig_stderr, "ERROR", _RUNTIME.log_cb, lambda: _RUNTIME.active
    )

    sys.stdout = stdout_tee
    sys.stderr = stderr_tee

    loop = None
    final_status = "STOPPED"
    final_detail = "Backend stopped cleanly"

    try:
        os.environ.setdefault("TZ", "Asia/Dhaka")
        os.environ.setdefault("COLORTERM", "truecolor")
        os.environ.pop("NO_COLOR", None)
        if certifi is not None:
            ca_path = certifi.where()
            if ca_path and os.path.isfile(ca_path):
                os.environ.setdefault("SSL_CERT_FILE", ca_path)
                os.environ.setdefault("REQUESTS_CA_BUNDLE", ca_path)
                os.environ.setdefault("CURL_CA_BUNDLE", ca_path)

        _ensure_paths(working_dir, site_packages_dir)
        _clear_backend_modules()
        _mount_vault_finder(working_dir, vault_key_hex)

        def _android_sync_input(prompt=""):
            if _RUNTIME.stopping:
                raise EOFError("Backend stopping")
            clean_prompt = _ANSI_RE.sub("", str(prompt or "")).strip()
            if clean_prompt:
                _emit_log("INFO", clean_prompt, "prompt")

            try:
                queued = _RUNTIME.input_queue.get_nowait()
                if queued is None:
                    raise EOFError("Backend stopping")
                _emit_log("SYSTEM", f"> {queued}", "input")
                return queued
            except queue.Empty:
                pass

            _RUNTIME.awaiting_sync_input = True
            _RUNTIME.pending_prompt = clean_prompt
            _emit_prompt(clean_prompt or "input > ")
            try:
                while not _RUNTIME.stopping:
                    try:
                        value = _RUNTIME.input_queue.get(timeout=0.1)
                        if value is None:
                            raise EOFError("Backend stopping")
                        _emit_log("SYSTEM", f"> {value}", "input")
                        return value
                    except queue.Empty:
                        continue
                raise EOFError("Backend stopping")
            finally:
                _RUNTIME.awaiting_sync_input = False
                _RUNTIME.pending_prompt = ""
                _clear_prompt()

        builtins.input = _android_sync_input

        importlib.import_module("protobuf_patch")
        main_mod = importlib.import_module("main")
        br = importlib.import_module("br_engine")
        _RUNTIME.br_module = br

        if asyncio.iscoroutinefunction(getattr(main_mod, "main", None)):
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            _RUNTIME.loop = loop

            async def _android_input_provider(prompt=""):
                if _RUNTIME.stopping:
                    raise EOFError("Backend stopping")
                clean_prompt = _ANSI_RE.sub("", str(prompt or ""))
                if clean_prompt:
                    _emit_log("INFO", clean_prompt, "prompt")
                try:
                    queued = _RUNTIME.input_queue.get_nowait()
                    _emit_log("SYSTEM", f"> {queued}", "input")
                    return queued
                except queue.Empty:
                    pass
                fut = loop.create_future()
                _RUNTIME.pending_input_future = fut
                _RUNTIME.pending_prompt = clean_prompt
                _emit_prompt(clean_prompt)
                try:
                    value = await fut
                    _emit_log("SYSTEM", f"> {value}", "input")
                    return value
                finally:
                    if _RUNTIME.pending_input_future is fut:
                        _RUNTIME.pending_input_future = None
                        _RUNTIME.pending_prompt = ""
                    _clear_prompt()

            if hasattr(main_mod, "set_android_input_provider"):
                main_mod.set_android_input_provider(_android_input_provider)

            async def _runner():
                _RUNTIME.main_task = asyncio.current_task()
                _emit_state("RUNNING", "Encrypted backend core active")
                await main_mod.main()

            loop.run_until_complete(_runner())
        else:
            _emit_state("RUNNING", "Encrypted DZ Control Center active")
            main_mod.main()

    except asyncio.CancelledError:
        final_status = "STOPPED"
        final_detail = "Backend cancelled cleanly"
    except (EOFError, KeyboardInterrupt):
        if _RUNTIME.stopping:
            final_status = "STOPPED"
            final_detail = "Backend stopped cleanly"
        else:
            final_status = "STOPPED"
            final_detail = "Session closed cleanly"
    except SystemExit as exc:
        code = exc.code if isinstance(exc.code, int) else 0
        if code == 0 or _RUNTIME.stopping:
            final_status = "STOPPED"
            final_detail = "Backend exited normally"
        else:
            final_status = "ERROR"
            final_detail = f"Backend exited with code {code}"
    except BaseException as exc:
        if _RUNTIME.stopping:
            final_status = "STOPPED"
            final_detail = "Backend stopped during shutdown"
        else:
            tb = traceback.format_exc()
            _emit_log("ERROR", tb, "traceback")
            final_status = "ERROR"
            final_detail = f"{type(exc).__name__}: {exc}"
    finally:
        _clear_prompt()
        if _RUNTIME.orig_input is not None:
            builtins.input = _RUNTIME.orig_input
            _RUNTIME.orig_input = None

        if loop is not None and not loop.is_closed():
            try:
                br_mod = _RUNTIME.br_module
                if br_mod is not None and hasattr(br_mod, "client") and br_mod.client is not None:
                    try:
                        loop.run_until_complete(br_mod.client.aclose())
                    except Exception:
                        pass
                pending = [t for t in asyncio.all_tasks(loop) if not t.done()]
                for t in pending:
                    t.cancel()
                if pending:
                    loop.run_until_complete(asyncio.gather(*pending, return_exceptions=True))
                loop.run_until_complete(loop.shutdown_asyncgens())
            except Exception:
                pass
            finally:
                try:
                    loop.close()
                except Exception:
                    pass

        try:
            stdout_tee.flush()
            stderr_tee.flush()
        except Exception:
            pass

        sys.stdout = _RUNTIME.orig_stdout
        sys.stderr = _RUNTIME.orig_stderr

        _RUNTIME.loop = None
        _RUNTIME.main_task = None
        _RUNTIME.br_module = None
        _RUNTIME.pending_input_future = None
        _RUNTIME.awaiting_sync_input = False
        _RUNTIME.pending_prompt = ""
        _RUNTIME.active = False
        _RUNTIME.stopping = False
        _unmount_vault_finder()
        _clear_backend_modules()
        gc.collect()

        _emit_state(final_status, final_detail)


def send_command(cmd_text):
    if not _RUNTIME.is_running() or _RUNTIME.stopping:
        return json.dumps({"ok": False, "error": "Backend is not running"})

    text = str(cmd_text if cmd_text is not None else "")
    loop = _RUNTIME.loop
    if loop is not None and not loop.is_closed():
        def _deliver():
            fut = _RUNTIME.pending_input_future
            if fut is not None and not fut.done():
                fut.set_result(text)
            else:
                _RUNTIME.input_queue.put(text)
        try:
            loop.call_soon_threadsafe(_deliver)
            return json.dumps({"ok": True, "error": ""})
        except Exception as exc:
            return json.dumps({"ok": False, "error": str(exc)})

    _RUNTIME.input_queue.put(text)
    return json.dumps({"ok": True, "error": ""})


def stop_backend(timeout_sec=8.0):
    with _RUNTIME.lock:
        if not _RUNTIME.is_running():
            _RUNTIME.active = False
            _RUNTIME.stopping = False
            return json.dumps({
                "stopped": True,
                "timed_out": False,
                "orphan_tasks": 0,
                "message": "Backend already stopped",
            })

        _RUNTIME.stopping = True
        _RUNTIME.input_queue.put(None)
        loop = _RUNTIME.loop
        thread = _RUNTIME.thread

        def _initiate_shutdown():
            fut = _RUNTIME.pending_input_future
            if fut is not None and not fut.done():
                fut.set_exception(EOFError("Stop requested by user"))
            if _RUNTIME.main_task is not None and not _RUNTIME.main_task.done():
                _RUNTIME.main_task.cancel()
            for task in asyncio.all_tasks(loop):
                if not task.done():
                    task.cancel()

        if loop is not None and not loop.is_closed():
            try:
                loop.call_soon_threadsafe(_initiate_shutdown)
            except Exception:
                pass

    if thread is not None:
        thread.join(timeout=float(timeout_sec))

    alive = thread is not None and thread.is_alive()
    if alive:
        return json.dumps({
            "stopped": False,
            "timed_out": True,
            "orphan_tasks": 1,
            "message": f"Graceful shutdown timed out after {timeout_sec}s",
        })

    _RUNTIME.thread = None
    _unmount_vault_finder()
    gc.collect()
    return json.dumps({
        "stopped": True,
        "timed_out": False,
        "orphan_tasks": 0,
        "message": "Backend shutdown complete; zero orphan workers",
    })


def get_backend_diagnostics():
    thread_alive = _RUNTIME.thread is not None and _RUNTIME.thread.is_alive()
    active_tasks = 0
    loop = _RUNTIME.loop
    if loop is not None and not loop.is_closed():
        try:
            active_tasks = len([t for t in asyncio.all_tasks(loop) if not t.done()])
        except Exception:
            active_tasks = 0
    return json.dumps({
        "active": _RUNTIME.active,
        "stopping": _RUNTIME.stopping,
        "thread_alive": thread_alive,
        "active_tasks": active_tasks,
        "awaiting_input": _RUNTIME.pending_input_future is not None or _RUNTIME.awaiting_sync_input,
        "pending_prompt": _RUNTIME.pending_prompt,
        "uptime_sec": int(time.time() - _RUNTIME.started_at) if _RUNTIME.active else 0,
    })
