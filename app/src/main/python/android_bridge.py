# -*- coding: utf-8 -*-
"""Android integration layer for DZ GUILD BOT Python backend.

Bridges Chaquopy embedded CPython runtime with Kotlin/Compose UI and provides:
  - 7-layer encrypted vault (nexus_vault.agp) in-memory RAM loader (zero plaintext on disk)
  - Split-custody key derivation combining Kotlin runtime shard + obfuscated Python shard
  - Scoped stdout/stderr stream forwarding with full ANSI/truecolor CSI -> log level parsing
  - Both synchronous (builtins.input) and asynchronous input bridging for main.py
  - Real dependency verification & missing pure-Python wheel installer
  - Offline encrypted vault & module self-test runner
  - Cooperative single-instance lifecycle & clean shutdown (zero orphan workers & RAM wipe)
  - 4-step VIP UI (screenshot 1-4): Region setup -> Account setup -> Guild setup
    -> live OVERVIEW panel (engine logs hidden, panel refreshes every 3s)
"""

import asyncio
import base64
import builtins
import contextlib
import ctypes
import ctypes.util
import errno
import gc
import glob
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
import random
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
from urllib.parse import urlparse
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
        self._suppress = False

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
        if self._suppress or not self._session_active_fn():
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
            if self._buffer and self._session_active_fn() and not self._suppress:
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


# =====================================================================
#  DZ GUILD BOT — VIP UI LAYER  (4-step UI, screenshots 1-4)
#    Step 1 : Country / Region box        -> screenshot 1
#    Step 2 : Account Create / Load box   -> screenshot 2
#    Step 3 : Build (Clan) Join box       -> screenshot 3
#    Step 4 : Live OVERVIEW panel         -> screenshot 4
#             (engine logs hidden; console clears + refreshes every 3s)
#  Notes:
#    - UI lines go straight to the Kotlin log callback with an explicit
#      level, so the app console colors each line like the screenshots.
#    - A prompt callback with empty text makes the app clear its console;
#      that is how each setup screen / panel frame appears on its own.
# =====================================================================
GLORY_SYNC_SEC = 3.0
try:
    GLORY_SYNC_SEC = float(os.environ.get("GLORY_SYNC_SEC", "3"))
except Exception:
    GLORY_SYNC_SEC = 3.0

GLORY_UI_WIDTH = 44                # inner width between vertical bars
GLORY_UI_EXT = 2                   # horizontal border protrusion per side
GLORY_ACC_DIR_NAME = "accounts"
GLORY_CFG_FILENAME = "glory_setup.json"
GLORY_ENGINE_IDLE_FALLBACK_SEC = 75.0

_UI_LOCK = threading.Lock()
_GLORY_KEYWORD_ANSWERS = []        # [(keyword tuple, answer)] for vault prompts
_GLORY_FIFO_ANSWERS = []           # ordered fallback answers
_OVERVIEW_THREAD = None


def _ui_log(level, text):
    """Direct UI emission — app console colors the line by level."""
    cb = _RUNTIME.log_cb
    if cb is not None:
        try:
            cb.onLog(level, str(text), "ui")
            return
        except Exception:
            pass
    try:
        stream = _RUNTIME.orig_stdout or sys.stdout
        stream.write(str(text) + "\n")
        stream.flush()
    except Exception:
        pass


def _ui_row(content):
    pad = " " * max(0, GLORY_UI_WIDTH - len(content))
    return " " * GLORY_UI_EXT + "║" + content + pad + "║"


def _ui_hline(left, right):
    return left + "═" * (GLORY_UI_WIDTH + 2 * GLORY_UI_EXT) + right


def _ui_top():
    return _ui_hline("╔", "╗")


def _ui_sep():
    return _ui_hline("╠", "╣")


def _ui_bot():
    return _ui_hline("╚", "╝")


def _screen_region_lines():
    title = "DZ GUILD BOT  -  SETUP"
    lead = max(1, (GLORY_UI_WIDTH - len(title)) // 2)
    return [
        ("WARNING", _ui_top()),
        ("INFO", _ui_row(" " * lead + title)),
        ("WARNING", _ui_sep()),
        ("INFO", _ui_row(" Select Your Country / Region:")),
        ("SUCCESS", _ui_row("   [1] Bangladesh (BD)")),
        ("SYSTEM", _ui_row("   [2] India (IND)")),
        ("WARNING", _ui_bot()),
    ]


def _screen_accounts_lines():
    return [
        ("WARNING", _ui_top()),
        ("INFO", _ui_row(" Account Create / Load:")),
        ("INFO", _ui_row("   [1] Create 4 new accounts")),
        ("SUCCESS", _ui_row("   [0] Skip (Use folder files)")),
        ("WARNING", _ui_bot()),
    ]


def _screen_guild_lines():
    return [
        ("WARNING", _ui_top()),
        ("INFO", _ui_row(" Build (Clan) Join Setup:")),
        ("INFO", _ui_row("   Enter Guild UID or 0 to skip")),
        ("WARNING", _ui_bot()),
    ]


def _glory_acc_dir():
    wd = _RUNTIME.working_dir or os.getcwd()
    return os.path.join(wd, GLORY_ACC_DIR_NAME)


def _sleep_cancellable(seconds):
    """Sleep cooperatively, aborting immediately if the backend is stopping."""
    end = time.time() + max(0.0, float(seconds))
    while True:
        if _RUNTIME.stopping:
            raise EOFError("Backend stopping")
        rem = end - time.time()
        if rem <= 0:
            return
        time.sleep(min(0.25, rem))


_OB56_APP_VERSION = "1.135.1"
_OB56_GAME_VERSION = "1.135.3"
_OB56_VERSION_CODE = "2019121488"
_CLAN_STATE_LOCK = threading.RLock()
_CLAN_INFO_CACHE = {}  # clan_id -> {"name": ..., "region": ..., "members": ..., "capacity": ...}
_OB56_DEFAULT_MAPS = [
    {1: 3, 2: 395},
    {1: 4, 2: 392},
    {1: 5, 2: 192},
    {1: 29, 2: 204},
    {1: 22, 2: 120},
    {1: 14, 2: 175},
    {1: 21},
]
_OB55_DEFAULT_MAPS = [
    {1: 3, 2: 394},
    {1: 4, 2: 391},
    {1: 5, 2: 192},
    {1: 29, 2: 204},
    {1: 22, 2: 120},
    {1: 14, 2: 175},
    {1: 21},
]
_LIVE_NEGOTIATED_RELEASE = {}   # region/host -> "OB56" or "OB55"


def _parse_ob_map_resources(astc_str):
    """Build protobuf map-resource list dynamically from ver.php remote_option_version_astc."""
    if not astc_str:
        return [dict(m) for m in _OB56_DEFAULT_MAPS]
    kv = {}
    for part in str(astc_str).split("|"):
        if ":" in part:
            k, v = part.split(":", 1)
            k = k.strip().lower()
            v = v.strip()
            if v.isdigit():
                kv[k] = int(v)
    return [
        {1: 3, 2: kv.get("optionalmapres", 395)},
        {1: 4, 2: kv.get("optionalmap1res", 392)},
        {1: 5, 2: kv.get("optionalmap2res", 192)},
        {1: 29, 2: kv.get("optionalmapponyres", 204)},
        {1: 22, 2: kv.get("optionalmaphippores", 120)},
        {1: 14, 2: kv.get("optionalmap4res", 175)},
        {1: 21},
    ]


def _apply_ob56_runtime_patches(br_mod):
    """Upgrade in-memory br_engine & guest_generator to OB56 (1.135.1/1.135.3) with live OB56<->OB55 auto-negotiation."""
    if getattr(br_mod, "_ob56_patched", False):
        return br_mod

    gg = sys.modules.get("guest_generator")
    if gg is not None:
        if hasattr(gg, "Config"):
            gg.Config.GAME_VERSION = _OB56_GAME_VERSION
            gg.Config.APP_VERSION = _OB56_APP_VERSION
            gg.Config.TIMEOUT = 10

        acc_gen_cls = getattr(gg, "AccountGenerator", None)
        if acc_gen_cls is not None:
            orig_create_one = getattr(acc_gen_cls, "create_one", None)
            if callable(orig_create_one) and not getattr(orig_create_one, "_ob56_wrapped", False):
                def _random_device_profile():
                    brands = [
                        ("Samsung", ["SM-S911B", "SM-G998B", "SM-A546B", "SM-M336B", "SM-E135F"]),
                        ("Xiaomi", ["22101316C", "M2102K1G", "23127PN0CC", "2201123C"]),
                        ("OPPO", ["CPH2451", "CPH2389", "CPH2573"]),
                        ("VIVO", ["V2227A", "V2183A", "V2309A"]),
                        ("Realme", ["RMX3708", "RMX3561", "RMX3370"])
                    ]
                    brand, models = random.choice(brands)
                    model = random.choice(models)
                    rand_uuid = f"{random.randint(1000,9999):04x}{random.randint(1000,9999):04x}-{random.randint(1000,9999):04x}-{random.randint(1000,9999):04x}-{random.randint(100000,999999):06x}{random.randint(10000,99999):05x}"
                    gpu_list = ["Adreno (TM) 740", "Adreno (TM) 650", "Mali-G710 MC10", "Mali-G52", "Adreno (TM) 610"]
                    ip_octets = [random.randint(103, 115), random.randint(10, 250), random.randint(10, 250), random.randint(10, 250)]
                    return {
                        "unique_device_id": f"{brand}|{rand_uuid}",
                        "brand": brand,
                        "model": model,
                        "gpu_renderer": random.choice(gpu_list),
                        "system_software": f"Android OS {random.choice([12, 13, 14])} / API-{random.choice([31, 33, 34])}",
                        "screen_width": random.choice([2400, 2340, 1920, 1672]),
                        "screen_height": random.choice([1080, 1080, 1080, 750]),
                        "screen_dpi": str(random.choice([320, 380, 420, 480])),
                        "memory": random.randint(4096, 12288),
                        "processor_details": f"ARMv8 VFPv3 NEON | {random.randint(2000, 3200)} | {random.choice([8, 10])}",
                        "client_ip": f"{ip_octets[0]}.{ip_octets[1]}.{ip_octets[2]}.{ip_octets[3]}"
                    }

                @classmethod
                def _smart_create_one(cls, region="BD", prefix="DZ", output_filename=None, active_mode=True):
                    for attempt in range(3):
                        try:
                            dev = _random_device_profile()
                            if hasattr(gg, "load_devices") and hasattr(gg, "save_devices"):
                                try:
                                    devs = gg.load_devices() or {}
                                    test_key = str(random.randint(1000000000, 9999999999))
                                    devs[test_key] = dev
                                    gg.save_devices(devs)
                                except Exception:
                                    pass
                            acc = orig_create_one(region=region, prefix=prefix, output_filename=output_filename, active_mode=active_mode)
                            if acc and isinstance(acc, dict):
                                st = str(acc.get("status", "ACTIVE")).upper()
                                if "BANNED" not in st and "SUSPEND" not in st:
                                    acc["status"] = "ACTIVE"
                                    return acc
                        except Exception as exc:
                            if attempt == 2:
                                raise exc
                        time.sleep(1.0)
                    return None

                _smart_create_one._ob56_wrapped = True
                acc_gen_cls.create_one = _smart_create_one

        orig_fetch_vc = getattr(gg, "fetch_version_config", None)
        if callable(orig_fetch_vc) and not getattr(orig_fetch_vc, "_ob56_wrapped", False):
            ver_cache = getattr(gg, "_VERSION_CONFIG_CACHE", {})
            sign_cache = getattr(gg, "_VERCFG_SIGN_CACHE", {})

            def _ob56_fetch_version_config(region="BD", session=None):
                import urllib3
                urllib3.disable_warnings()
                import requests as _req
                reg = str(region or "BD").upper()
                neg_rel = _LIVE_NEGOTIATED_RELEASE.get(reg)
                if reg in ver_cache and not neg_rel:
                    return ver_cache[reg]
                app_ver = _OB56_APP_VERSION
                if hasattr(gg, "Config") and hasattr(gg.Config, "REGION_LANG"):
                    lang = gg.Config.REGION_LANG.get(reg, "en")
                else:
                    lang = "en"
                url = (
                    f"https://version.ggwhitehawk.com/live/ver.php?version={app_ver}"
                    f"&lang={lang}&device=android&channel=android&appstore=googleplay"
                    f"&region={reg}&whitelist_version=1.3.0&whitelist_sp_version=1.0.0"
                )
                s = session or _req.Session()
                rel_out = "OB56"
                rv_out = _OB56_GAME_VERSION
                su_out = "https://loginbp.ppmainecoonghj.com/"
                gop_out = "https://ffmconnect.ppmainecoonghj.com"
                try:
                    r = s.get(url, timeout=8, verify=False)
                    if r.status_code == 200:
                        j = r.json()
                        su_out = j.get("server_url") or su_out
                        rv_out = j.get("remote_version") or rv_out
                        rel_out = j.get("latest_release_version") or rel_out
                        gops = [u.strip() for u in str(j.get("gop_url", "")).split(";") if u.strip()]
                        if gops:
                            gop_out = gops[0]
                        if j.get("vercfg_sign"):
                            sign_cache[reg] = str(j["vercfg_sign"])
                            if hasattr(br_mod, "_VERCFG_SIGN_CACHE"):
                                br_mod._VERCFG_SIGN_CACHE[reg] = str(j["vercfg_sign"])
                        if j.get("remote_option_version_astc"):
                            br_mod._OB56_PARSED_MAPS = _parse_ob_map_resources(j["remote_option_version_astc"])
                            br_mod.OB55_MAP_RESOURCES = list(br_mod._OB56_PARSED_MAPS)
                except Exception:
                    pass
                if neg_rel == "OB55":
                    rel_out = "OB55"
                    rv_out = "1.134.21" if reg == "IND" else "1.132.21"
                res = (rel_out, rv_out, su_out, gop_out, app_ver)
                ver_cache[reg] = res
                return res

            _ob56_fetch_version_config._ob56_wrapped = True
            gg.fetch_version_config = _ob56_fetch_version_config

        gc_cls = getattr(gg, "GarenaClient", None)
        if gc_cls is not None:
            gc_cls._active_release_override = None
            orig_base_gap = getattr(gc_cls, "_base_gap", None)
            if callable(orig_base_gap):
                @classmethod
                def _tuned_base_gap(cls):
                    try:
                        return float(os.environ.get("GARENA_QUOTA_GAP") or 6.0)
                    except Exception:
                        return 6.0
                gc_cls._base_gap = _tuned_base_gap

            orig_mreg = getattr(gc_cls, "major_register", None)
            if callable(orig_mreg) and not getattr(orig_mreg, "_ob56_wrapped", False):
                def _smart_major_register(self, release_v, access_token, open_id, nick, game_version, login_url, lang):
                    cand = type(self)._active_release_override or release_v
                    alt = "OB55" if cand != "OB55" else "OB56"
                    reg_hint = "IND" if str(lang).lower() == "hi" else "BD"
                    alt_gv = "1.134.21" if reg_hint == "IND" else "1.132.21"

                    # Mute PROGRESS_HOOK during fallback probes so transient OB56 500s do not flash as red errors
                    saved_hook = type(self).PROGRESS_HOOK
                    type(self).PROGRESS_HOOK = None
                    try:
                        if orig_mreg(self, cand, access_token, open_id, nick, game_version, login_url, lang):
                            type(self)._active_release_override = cand
                            _LIVE_NEGOTIATED_RELEASE["DEFAULT"] = cand
                            return True
                        if orig_mreg(self, alt, access_token, open_id, nick, game_version, login_url, lang):
                            type(self)._active_release_override = alt
                            _LIVE_NEGOTIATED_RELEASE["DEFAULT"] = alt
                            return True
                        if game_version != alt_gv and orig_mreg(self, alt, access_token, open_id, nick, alt_gv, login_url, lang):
                            type(self)._active_release_override = alt
                            _LIVE_NEGOTIATED_RELEASE["DEFAULT"] = alt
                            return True
                    finally:
                        type(self).PROGRESS_HOOK = saved_hook

                    if saved_hook:
                        try:
                            saved_hook("MajorRegister failed on both OB56 and OB55 — retrying...")
                        except Exception:
                            pass
                    return False
                _smart_major_register._ob56_wrapped = True
                gc_cls.major_register = _smart_major_register

            orig_mlog = getattr(gc_cls, "major_login", None)
            if callable(orig_mlog) and not getattr(orig_mlog, "_ob56_wrapped", False):
                def _smart_major_login(self, payload, login_url, release_version, retries=3):
                    cand = type(self)._active_release_override or release_version
                    alt = "OB55" if cand != "OB55" else "OB56"
                    saved_hook = type(self).PROGRESS_HOOK
                    type(self).PROGRESS_HOOK = None
                    fallback_urls = [
                        login_url,
                        "https://loginbp.ppmainecoonghj.com/",
                        "https://loginbp.freefiremobile.com/",
                        "https://clientbp.ppmainecoonghj.com/"
                    ]
                    seen_urls = set()
                    try:
                        for l_url in fallback_urls:
                            if not l_url or l_url in seen_urls:
                                continue
                            seen_urls.add(l_url)
                            for rel_cand in (cand, alt):
                                res = orig_mlog(self, payload, l_url, rel_cand, retries=1)
                                if res is not None:
                                    type(self)._active_release_override = rel_cand
                                    _LIVE_NEGOTIATED_RELEASE["DEFAULT"] = rel_cand
                                    return res
                    finally:
                        type(self).PROGRESS_HOOK = saved_hook
                    return orig_mlog(self, payload, login_url, cand, retries=1)
                _smart_major_login._ob56_wrapped = True
                gc_cls.major_login = _smart_major_login

            for mname in ("choose_region", "get_login_data"):
                orig_fn = getattr(gc_cls, mname, None)
                if callable(orig_fn) and not getattr(orig_fn, "_ob56_wrapped", False):
                    def _make_rel_wrapper(fn):
                        def _wrapped(self, a, b, c, release_version):
                            rel = type(self)._active_release_override or release_version
                            res = fn(self, a, b, c, rel)
                            if res:
                                return res
                            alt = "OB55" if rel != "OB55" else "OB56"
                            res2 = fn(self, a, b, c, alt)
                            if res2:
                                type(self)._active_release_override = alt
                            return res2
                        _wrapped._ob56_wrapped = True
                        return _wrapped
                    setattr(gc_cls, mname, _make_rel_wrapper(orig_fn))

            orig_newbie = getattr(gc_cls, "choose_newbie_choice", None)
            if callable(orig_newbie) and not getattr(orig_newbie, "_ob56_wrapped", False):
                def _smart_newbie(self, access_token, jwt_token, login_url, release_version):
                    rel = type(self)._active_release_override or release_version
                    if orig_newbie(self, access_token, jwt_token, login_url, rel):
                        return True
                    alt = "OB55" if rel != "OB55" else "OB56"
                    return orig_newbie(self, access_token, jwt_token, login_url, alt)
                _smart_newbie._ob56_wrapped = True
                gc_cls.choose_newbie_choice = _smart_newbie

    # Update br_engine REGION_PROFILES & live OB56 config
    profiles = getattr(br_mod, "REGION_PROFILES", None)
    if isinstance(profiles, dict):
        for reg_key, prof in profiles.items():
            if isinstance(prof, dict):
                prof["default_client_version"] = _OB56_GAME_VERSION
                prof["client_version_code"] = _OB56_VERSION_CODE

    br_mod._OB56_PARSED_MAPS = [dict(m) for m in _OB56_DEFAULT_MAPS]
    br_mod.OB55_MAP_RESOURCES = list(br_mod._OB56_PARSED_MAPS)

    orig_get_app_ver = getattr(br_mod, "get_app_version", None)
    if callable(orig_get_app_ver) and not getattr(orig_get_app_ver, "_ob56_wrapped", False):
        def _ob56_get_app_version(region="ID"):
            try:
                v = orig_get_app_ver(region)
                if v and tuple(int(p) for p in v.split(".")[:2]) >= (1, 135):
                    return v
            except Exception:
                pass
            return _OB56_APP_VERSION
        _ob56_get_app_version._ob56_wrapped = True
        br_mod.get_app_version = _ob56_get_app_version

    orig_vc = getattr(br_mod, "version_config", None)
    if callable(orig_vc) and not getattr(orig_vc, "_ob56_wrapped", False):
        async def _ob56_version_config(region="ID"):
            reg = str(region or "BD").upper()
            res = await orig_vc(reg)
            rel, rv, su, gop_1, app_ver = res
            neg = _LIVE_NEGOTIATED_RELEASE.get(reg) or _LIVE_NEGOTIATED_RELEASE.get("DEFAULT")
            # Ensure remote_option_version_astc is parsed when available
            try:
                lang = getattr(br_mod, "REGION_LANG", {}).get(reg, "en")
                vurl = (
                    f"https://version.ggwhitehawk.com/live/ver.php?version={_OB56_APP_VERSION}"
                    f"&lang={lang}&device=android&channel=android&appstore=googleplay"
                    f"&region={reg}&whitelist_version=1.3.0&whitelist_sp_version=1.0.0"
                )
                r2 = await asyncio.to_thread(br_mod.requests.get, vurl, timeout=8, verify=False)
                if r2.status_code == 200:
                    j2 = r2.json()
                    if j2.get("remote_version"):
                        rv = str(j2["remote_version"])
                    if j2.get("latest_release_version"):
                        rel = str(j2["latest_release_version"])
                    if j2.get("server_url"):
                        su = str(j2["server_url"])
                    if j2.get("vercfg_sign") and hasattr(br_mod, "_VERCFG_SIGN_CACHE"):
                        br_mod._VERCFG_SIGN_CACHE[reg] = str(j2["vercfg_sign"])
                    if j2.get("remote_option_version_astc"):
                        br_mod._OB56_PARSED_MAPS = _parse_ob_map_resources(j2["remote_option_version_astc"])
            except Exception:
                pass
            if neg == "OB55":
                rel = "OB55"
                rv = "1.134.21" if reg == "IND" else "1.132.21"
                br_mod.OB55_MAP_RESOURCES = [dict(m) for m in _OB55_DEFAULT_MAPS]
            else:
                br_mod.OB55_MAP_RESOURCES = list(getattr(br_mod, "_OB56_PARSED_MAPS", _OB56_DEFAULT_MAPS))
            return (rel, rv, su, gop_1, app_ver or _OB56_APP_VERSION)
        _ob56_version_config._ob56_wrapped = True
        br_mod.version_config = _ob56_version_config

    orig_send_ml = getattr(br_mod, "send_majorlogin", None)
    if callable(orig_send_ml) and not getattr(orig_send_ml, "_ob56_wrapped", False):
        async def _smart_send_majorlogin(data, release_version, server_url):
            cand = _LIVE_NEGOTIATED_RELEASE.get("DEFAULT") or release_version
            m = await orig_send_ml(data, cand, server_url)
            if m is not None:
                return m
            alt = "OB55" if cand != "OB55" else "OB56"
            m2 = await orig_send_ml(data, alt, server_url)
            if m2 is not None and m2 != "BANNED":
                _LIVE_NEGOTIATED_RELEASE["DEFAULT"] = alt
                if alt == "OB55":
                    br_mod.OB55_MAP_RESOURCES = [dict(x) for x in _OB55_DEFAULT_MAPS]
                else:
                    br_mod.OB55_MAP_RESOURCES = list(getattr(br_mod, "_OB56_PARSED_MAPS", _OB56_DEFAULT_MAPS))
                return m2
            return m2
        _smart_send_majorlogin._ob56_wrapped = True
        br_mod.send_majorlogin = _smart_send_majorlogin

    orig_send_cr = getattr(br_mod, "send_choose_region", None)
    if callable(orig_send_cr) and not getattr(orig_send_cr, "_ob56_wrapped", False):
        async def _smart_send_choose_region(region, jwt_token, server_url, release_version):
            rel = _LIVE_NEGOTIATED_RELEASE.get("DEFAULT") or release_version
            if await orig_send_cr(region, jwt_token, server_url, rel):
                return True
            alt = "OB55" if rel != "OB55" else "OB56"
            if await orig_send_cr(region, jwt_token, server_url, alt):
                _LIVE_NEGOTIATED_RELEASE["DEFAULT"] = alt
                return True
            return False
        _smart_send_choose_region._ob56_wrapped = True
        br_mod.send_choose_region = _smart_send_choose_region

    orig_send_gl = getattr(br_mod, "send_getlogin", None)
    if callable(orig_send_gl) and not getattr(orig_send_gl, "_ob56_wrapped", False):
        async def _smart_send_getlogin(data, base_url, token, release_version):
            rel = _LIVE_NEGOTIATED_RELEASE.get("DEFAULT") or release_version
            res = await orig_send_gl(data, base_url, token, rel)
            if res is not None:
                return res
            alt = "OB55" if rel != "OB55" else "OB56"
            res2 = await orig_send_gl(data, base_url, token, alt)
            if res2 is not None:
                _LIVE_NEGOTIATED_RELEASE["DEFAULT"] = alt
            return res2
        _smart_send_getlogin._ob56_wrapped = True
        br_mod.send_getlogin = _smart_send_getlogin

    orig_proc_up = getattr(br_mod, "process_account_uid_pass", None)
    if callable(orig_proc_up) and not getattr(orig_proc_up, "_ob56_wrapped", False):
        async def _smart_proc_up(uid, password, region_hint=None):
            ad = await orig_proc_up(uid, password, region_hint=region_hint)
            if isinstance(ad, dict):
                neg = _LIVE_NEGOTIATED_RELEASE.get("DEFAULT")
                if neg == "OB55" and ad.get("release_version") != "OB55":
                    reg = str(ad.get("region") or region_hint or "BD").upper()
                    ad["release_version"] = "OB55"
                    ad["client_version"] = "1.134.21" if reg == "IND" else "1.132.21"
                    br_mod.OB55_MAP_RESOURCES = [dict(x) for x in _OB55_DEFAULT_MAPS]
                    if hasattr(br_mod, "cache_set"):
                        try:
                            br_mod.cache_set(uid, ad)
                        except Exception:
                            pass
            return ad
        _smart_proc_up._ob56_wrapped = True
        br_mod.process_account_uid_pass = _smart_proc_up

    # Fix build_login_and_data_payloads client_version_code (field 83) for OB56 vs OB55
    orig_bld_payloads = getattr(br_mod, "build_login_and_data_payloads", None)
    if callable(orig_bld_payloads) and not getattr(orig_bld_payloads, "_ob56_wrapped", False):
        def _ob56_build_login_and_data_payloads(access_token, open_id, platform, game_version, lang_code, region, client_ip, device_id=None, device_profile=None):
            prof_map = getattr(br_mod, "REGION_PROFILES", None)
            reg_u = str(region or "BD").upper()
            if isinstance(prof_map, dict) and isinstance(prof_map.get(reg_u), dict):
                prof_map[reg_u]["client_version_code"] = (
                    _OB56_VERSION_CODE if str(game_version).startswith("1.135") else "2019121229"
                )
            return orig_bld_payloads(
                access_token, open_id, platform, game_version, lang_code, region,
                client_ip, device_id=device_id, device_profile=device_profile,
            )
        _ob56_build_login_and_data_payloads._ob56_wrapped = True
        br_mod.build_login_and_data_payloads = _ob56_build_login_and_data_payloads

    # Fix _get_region_url: IND uses clientbp.freefireind.in (client.ind returns 401 signature is invalid)
    if hasattr(br_mod, "_get_region_url"):
        def _fixed_get_region_url(region):
            r = str(region or "BD").upper()
            if r == "IND":
                return "https://clientbp.freefireind.in"
            if r in ("BR", "US", "NA"):
                return "https://client.us.freefiremobile.com"
            return "https://clientbp.ppmainecoonghj.com"
        br_mod._get_region_url = _fixed_get_region_url

    def _decode_pb_varint(buf, off):
        res, shift = 0, 0
        while off < len(buf):
            b = buf[off]
            off += 1
            res |= (b & 0x7F) << shift
            if not (b & 0x80):
                return res, off
            shift += 7
            if shift > 64:
                return None, off
        return None, off

    def _decode_clan_info_pb(raw_bytes):
        off, out = 0, {}
        while off < len(raw_bytes):
            tag, off = _decode_pb_varint(raw_bytes, off)
            if tag is None:
                break
            fn, wt = tag >> 3, tag & 7
            if wt == 0:
                val, off = _decode_pb_varint(raw_bytes, off)
                if val is None:
                    break
                out[fn] = val
            elif wt == 2:
                ln, off = _decode_pb_varint(raw_bytes, off)
                if ln is None or off + ln > len(raw_bytes):
                    break
                chunk = raw_bytes[off:off + ln]
                off += ln
                try:
                    out[fn] = chunk.decode("utf-8")
                except Exception:
                    out[fn] = chunk
            elif wt == 5:
                off += 4
            elif wt == 1:
                off += 8
            else:
                break
        if not out:
            return None
        return {
            "id": str(out.get(1) or ""),
            "name": str(out.get(2) or "").strip(),
            "level": int(out.get(5) or 1),
            "capacity": int(out.get(6) or 0),
            "members": int(out.get(7) or 0),
            "approval": int(out.get(8) or 0),
            "region": str(out.get(13) or "").strip(),
        }

    def _jwt_claims(jwt_token):
        try:
            seg = str(jwt_token or "").split(".")[1]
            seg += "=" * (-len(seg) % 4)
            return json.loads(base64.urlsafe_b64decode(seg))
        except Exception:
            return {}

    async def _fetch_clan_info(jwt_token, clan_id, server_url=None, release_version=None):
        cid_str = str(clan_id or "").strip()
        if not cid_str.isdigit():
            return None, "Invalid Guild UID"
        if cid_str in _CLAN_INFO_CACHE:
            return _CLAN_INFO_CACHE[cid_str], ""
        claims = _jwt_claims(jwt_token)
        region = str(claims.get("lock_region") or claims.get("noti_region") or "BD").upper()
        rel = str(release_version or claims.get("release_version") or "OB55")
        base_url = (server_url or br_mod._get_region_url(region)).rstrip("/")
        try:
            pb = br_mod.create_proto({1: int(cid_str), 2: 1})
            enc = br_mod.encrypt_api_bytes(pb)
            hdrs = {
                "Authorization": f"Bearer {jwt_token}",
                "X-Unity-Version": "2018.4.12f1",
                "X-GA": "v1 1",
                "X-GA-SV": str(int(time.time())),
                "ReleaseVersion": rel,
                "Content-Type": "application/x-www-form-urlencoded",
                "User-Agent": "UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)",
                "Host": urlparse(base_url).hostname or "clientbp.ppmainecoonghj.com",
                "Connection": "Keep-Alive",
                "Accept": "*/*",
                "Accept-Encoding": "deflate, gzip",
            }
            r = await br_mod.client.post(f"{base_url}/GetClanInfoByClanID", headers=hdrs, content=enc, timeout=12.0)
            if r.status_code == 200 and r.content:
                info = _decode_clan_info_pb(r.content)
                if info and info.get("id"):
                    _CLAN_INFO_CACHE[cid_str] = info
                    return info, ""
            if r.status_code != 200:
                return None, r.text.strip()[:120]
        except Exception as exc:
            return None, str(exc)
        return None, ""

    br_mod.get_clan_info = _fetch_clan_info

    # Upgrade join_clan: use account's live server_url + matching release_version, clean form headers, no Expect: 100-continue
    async def _fixed_join_clan(jwt_token, clan_id, server_url=None, release_version=None):
        cid_str = str(clan_id or "").strip()
        if not cid_str.isdigit():
            return False, "Invalid Guild UID"
        claims = _jwt_claims(jwt_token)
        region = str(claims.get("lock_region") or claims.get("noti_region") or "BD").upper()
        rel = str(release_version or claims.get("release_version") or "OB55")
        base_url = (server_url or br_mod._get_region_url(region)).rstrip("/")
        host_hdr = urlparse(base_url).hostname or "clientbp.ppmainecoonghj.com"

        last_err = ""
        for fields in ({1: int(cid_str)}, {1: int(cid_str), 2: 1}):
            try:
                enc = br_mod.encrypt_api_bytes(br_mod.create_proto(fields))
                hdrs = {
                    "Authorization": f"Bearer {jwt_token}",
                    "X-Unity-Version": "2018.4.12f1",
                    "X-GA": "v1 1",
                    "X-GA-SV": str(int(time.time())),
                    "ReleaseVersion": rel,
                    "Content-Type": "application/x-www-form-urlencoded",
                    "User-Agent": "UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)",
                    "Host": host_hdr,
                    "Connection": "Keep-Alive",
                    "Accept": "*/*",
                    "Accept-Encoding": "deflate, gzip",
                }
                r = await br_mod.client.post(f"{base_url}/RequestJoinClan", headers=hdrs, content=enc, timeout=15.0)
                body_txt = (r.text or "").strip()[:140]
                if r.status_code == 200:
                    return True, "JOINED"
                upper_err = body_txt.upper()
                if "ALREADY_IN" in upper_err or "ALREADY IN" in upper_err:
                    return True, "ALREADY_IN"
                if "PROTOCOL_NOT_AVAILABLE" in upper_err:
                    return False, f"BR_PROTOCOL_NOT_AVAILABLE ({rel} RequestJoinClan disabled on Garena server; OB56 key required)"
                if "NOT_FOUND" in upper_err or "CLAN_NOT_FOUND" in upper_err:
                    return False, f"NF_CLAN_CLAN_NOT_FOUND (Guild {cid_str} not found)"
                if "FULL" in upper_err or "LIMIT" in upper_err or "LEVEL" in upper_err:
                    return False, body_txt
                last_err = f"HTTP {r.status_code}: {body_txt}".strip()
            except Exception as exc:
                last_err = str(exc)
        return False, (last_err or "Join request failed")

    br_mod.join_clan = _fixed_join_clan

    def _clan_state_has(auid, cid):
        key = f"{auid}:{cid}"
        with _CLAN_STATE_LOCK:
            path = getattr(br_mod, "CLAN_STATE_FILE", "")
            if not path or not os.path.exists(path):
                return False
            try:
                with open(path, "r", encoding="utf-8") as fh:
                    items = json.load(fh)
                return isinstance(items, list) and key in items
            except Exception:
                return False

    def _clan_state_mark(auid, cid):
        key = f"{auid}:{cid}"
        with _CLAN_STATE_LOCK:
            path = getattr(br_mod, "CLAN_STATE_FILE", "")
            if not path:
                return
            items = []
            if os.path.exists(path):
                try:
                    with open(path, "r", encoding="utf-8") as fh:
                        raw = json.load(fh)
                    if isinstance(raw, list):
                        # keep composite auid:cid entries cleanly
                        items = [str(x) for x in raw if ":" in str(x)]
                except Exception:
                    items = []
            if key not in items:
                items.append(key)
                try:
                    tmp = path + ".tmp"
                    with open(tmp, "w", encoding="utf-8") as fh:
                        json.dump(sorted(items), fh, indent=2)
                    os.replace(tmp, path)
                except Exception:
                    pass

    async def _run_managed_guild_join(ad, label, clan_id):
        bs = getattr(br_mod, "bot_state", None)
        cid_str = str(clan_id or "").strip()
        if not cid_str or not cid_str.isdigit():
            return
        auid = str(ad.get("auth_uid") or ad.get("account_id") or label)
        tok = str(ad.get("token") or "")
        srv = ad.get("server_url")
        rel = ad.get("release_version")
        if not tok:
            return

        # Fetch live guild info once (non-blocking) for accurate UI display
        info, info_err = await _fetch_clan_info(tok, cid_str, server_url=srv, release_version=rel)
        if info and bs is not None and hasattr(bs, "set_guild_info"):
            bs.set_guild_info(cid_str, info)
        elif info_err and "NOT_FOUND" in info_err.upper():
            if bs is not None:
                bs.log(f"[CLAN] Guild {cid_str} not found on server ({info_err})", level="error")
            return

        if _clan_state_has(auid, cid_str):
            if bs is not None:
                bs.log(f"[CLAN] {auid} already joined guild {cid_str}", level="info")
            return

        okj, msgj = False, ""
        for attempt in range(2):
            await asyncio.sleep(0.4 if attempt == 0 else 4.0)
            okj, msgj = await _fixed_join_clan(tok, cid_str, server_url=srv, release_version=rel)
            if okj:
                break
            up_m = str(msgj).upper()
            if any(x in up_m for x in ("PROTOCOL_NOT_AVAILABLE", "NOT_FOUND", "FULL", "LEVEL", "INVALID")):
                break

        if okj:
            _clan_state_mark(auid, cid_str)
            if bs is not None:
                bs.log(f"[CLAN] {auid} JOINED guild {cid_str} ({msgj})", level="success")
        else:
            if bs is not None:
                bs.log(f"[CLAN] {auid} FAIL join guild {cid_str}: {msgj}", level="error")

    orig_run_worker = getattr(br_mod, "run_account_worker", None)
    if callable(orig_run_worker) and not getattr(orig_run_worker, "_ob56_wrapped", False):
        async def _managed_run_account_worker(ad, label, group_id=None):
            managed_cid = str(getattr(br_mod, "_ANDROID_MANAGED_CLAN_ID", "") or getattr(br_mod, "CLAN_ID", "") or "").strip()
            want_join = bool(getattr(br_mod, "_ANDROID_MANAGED_AUTO_JOIN", False) or getattr(br_mod, "AUTO_JOIN_CLAN", False))
            if want_join and managed_cid.isdigit():
                br_mod._ANDROID_MANAGED_CLAN_ID = managed_cid
                br_mod._ANDROID_MANAGED_AUTO_JOIN = True
            # Prevent br_engine's internal racy/OB55-hardcoded clan join block from running
            br_mod.AUTO_JOIN_CLAN = False
            join_task = None
            if want_join and managed_cid.isdigit():
                join_task = asyncio.create_task(_run_managed_guild_join(ad, label, managed_cid))
            try:
                return await orig_run_worker(ad, label, group_id=group_id)
            finally:
                if join_task is not None and not join_task.done():
                    join_task.cancel()
        _managed_run_account_worker._ob56_wrapped = True
        br_mod.run_account_worker = _managed_run_account_worker

    orig_alg = getattr(br_mod, "account_loop_guest", None)
    if callable(orig_alg) and not getattr(orig_alg, "_ob56_wrapped", False):
        async def _managed_account_loop_guest(uid, password, region_override=None, clan_override=None, group_id=None):
            if clan_override and str(clan_override).strip().isdigit():
                br_mod._ANDROID_MANAGED_CLAN_ID = str(clan_override).strip()
                br_mod._ANDROID_MANAGED_AUTO_JOIN = True
            return await orig_alg(uid, password, region_override=region_override, clan_override=None, group_id=group_id)
        _managed_account_loop_guest._ob56_wrapped = True
        br_mod.account_loop_guest = _managed_account_loop_guest

    br_mod._ob56_patched = True
    return br_mod


def _bind_br_engine_paths(br_mod, working_dir):
    """Ensure br_engine and inline guest_generator write only into app-private working_dir."""
    wd = working_dir or _RUNTIME.working_dir or os.getcwd()
    os.makedirs(wd, exist_ok=True)
    accounts_path = os.path.join(wd, "accounts.json")
    devices_path = os.path.join(wd, "devices.json")
    teams_dir = os.path.join(wd, "teams")
    os.makedirs(teams_dir, exist_ok=True)

    br_mod.CURRENT_DIR = wd
    br_mod.ACCOUNTS_FILE = accounts_path
    br_mod.TOKEN_CACHE_FILE = os.path.join(wd, "token_cache.json")
    br_mod.DEVICES_FILE = devices_path
    br_mod.CLAN_STATE_FILE = os.path.join(wd, "clan_state.json")
    br_mod.GLORY_FILE = os.path.join(wd, "glory.json")
    br_mod.TEAMS_DIR = teams_dir
    try:
        br_mod.GLORY_COUNT = br_mod._load_glory()
    except Exception:
        pass

    gg = sys.modules.get("guest_generator")
    if gg is not None:
        gg.CURRENT_DIR = wd
        gg.ACCOUNTS_FILE = accounts_path
        gg.DEVICES_FILE = devices_path
        if hasattr(gg, "Config"):
            gg.Config.ACCOUNTS_FILE = accounts_path
        gc_cls = getattr(gg, "GarenaClient", None)
        if gc_cls is not None and not getattr(gc_cls._quota_wait, "_android_cancellable", False):
            @classmethod
            def _coop_quota_wait(cls, ctx=""):
                if cls._gap <= 0:
                    cls._gap = cls._base_gap()
                left = cls._last_quota_ts + cls._gap - time.time()
                if left > 1.0:
                    if cls.PROGRESS_HOOK:
                        try:
                            cls.PROGRESS_HOOK(
                                f"Garena pacing — waiting {int(left)}s ({ctx or 'quota'})"
                            )
                        except Exception:
                            pass
                    _sleep_cancellable(left)
                cls._last_quota_ts = time.time()

            _coop_quota_wait._android_cancellable = True
            gc_cls._quota_wait = _coop_quota_wait

    _apply_ob56_runtime_patches(br_mod)
    return br_mod


def _ensure_br_engine_loaded():
    wd = _RUNTIME.working_dir or os.getcwd()
    if _RUNTIME.br_module is not None:
        return _bind_br_engine_paths(_RUNTIME.br_module, wd)
    importlib.import_module("protobuf_patch")
    br_mod = importlib.import_module("br_engine")
    _RUNTIME.br_module = br_mod
    return _bind_br_engine_paths(br_mod, wd)


def _is_real_account_record(rec):
    if not isinstance(rec, dict):
        return False
    uid = str(rec.get("uid", "")).strip()
    if not uid:
        return False
    has_pwd = bool(str(rec.get("password", "")).strip())
    has_tok = bool(str(rec.get("token", "") or rec.get("access_token", "")).strip())
    return has_pwd or has_tok


def _purge_legacy_dummy_accounts():
    """Remove old dummy acc_*.json files that lack real Garena credentials."""
    acc_dir = _glory_acc_dir()
    if not os.path.isdir(acc_dir):
        return
    for path in glob.glob(os.path.join(acc_dir, "acc_*.json")):
        try:
            with open(path, "r", encoding="utf-8") as fh:
                data = json.load(fh)
            if not _is_real_account_record(data):
                os.remove(path)
        except Exception:
            pass


def _mirror_account_to_dir(record):
    """Save a real account snapshot into accounts/acc_<uid>.json alongside accounts.json."""
    if not _is_real_account_record(record):
        return
    uid = str(record["uid"]).strip()
    acc_dir = _glory_acc_dir()
    os.makedirs(acc_dir, exist_ok=True)
    entry = dict(record)
    entry.setdefault("created", record.get("date_created") or time.strftime("%Y-%m-%d %H:%M:%S"))
    try:
        tmp = os.path.join(acc_dir, f"acc_{uid}.json.tmp")
        dst = os.path.join(acc_dir, f"acc_{uid}.json")
        with open(tmp, "w", encoding="utf-8") as fh:
            json.dump(entry, fh, indent=2)
        os.replace(tmp, dst)
    except Exception:
        pass


def _sync_accounts_json(records):
    """Ensure accounts.json contains all real account records, deduplicated by uid."""
    wd = _RUNTIME.working_dir or os.getcwd()
    accounts_path = os.path.join(wd, "accounts.json")
    existing = []
    if os.path.isfile(accounts_path):
        try:
            with open(accounts_path, "r", encoding="utf-8") as fh:
                data = json.load(fh)
            if isinstance(data, list):
                existing = [r for r in data if _is_real_account_record(r)]
        except Exception:
            existing = []
    by_uid = {str(r["uid"]).strip(): r for r in existing}
    changed = False
    for rec in records:
        if not _is_real_account_record(rec):
            continue
        uid = str(rec["uid"]).strip()
        if uid not in by_uid:
            by_uid[uid] = rec
            changed = True
    if changed or not os.path.isfile(accounts_path):
        try:
            tmp = accounts_path + ".tmp"
            with open(tmp, "w", encoding="utf-8") as fh:
                json.dump(list(by_uid.values()), fh, indent=2)
            os.replace(tmp, accounts_path)
        except Exception:
            pass


def _glory_create_accounts(count, region="BD"):
    """Create `count` real Garena Free Fire guest accounts via br_engine.AccountGenerator."""
    _purge_legacy_dummy_accounts()
    br_mod = _ensure_br_engine_loaded()
    gg = sys.modules.get("guest_generator")
    if gg is None or not hasattr(gg, "AccountGenerator"):
        raise RuntimeError("Real account generator module unavailable in vault")

    wd = _RUNTIME.working_dir or os.getcwd()
    accounts_path = os.path.join(wd, "accounts.json")
    reg = str(region or "BD").upper()
    acc_gen = gg.AccountGenerator
    garena_client = gg.GarenaClient

    prev_hook = getattr(garena_client, "PROGRESS_HOOK", None)

    def _progress_hook(msg):
        txt = str(msg or "").strip()
        if txt:
            lvl = "ERROR" if ("failed" in txt.lower() or "limit" in txt.lower()) else "WARNING"
            _ui_log(lvl, f"[GEN] {txt}")

    garena_client.PROGRESS_HOOK = _progress_hook
    made = []
    pending = list(range(1, int(count) + 1))
    max_passes = 3
    try:
        inter_gap = float(os.environ.get("GEN_ACCOUNT_GAP") or 3.5)
    except Exception:
        inter_gap = 3.5

    _ui_log(
        "INFO",
        f"[GEN] Creating {count} real Garena Free Fire OB56 accounts (Region: {reg})...",
    )
    try:
        t0 = time.time()
        deadline = 420.0
        passth = 0
        while pending and passth < max_passes and (time.time() - t0) < deadline:
            if _RUNTIME.stopping:
                raise EOFError("Backend stopping")
            passth += 1
            if passth > 1:
                nap = min(25.0, max(10.0, float(getattr(garena_client, "_gap", 10.0) or 10.0)))
                _ui_log(
                    "WARNING",
                    f"[GEN] Pass {passth}/{max_passes}: cooling down {int(nap)}s for {len(pending)} remaining account(s)...",
                )
                _sleep_cancellable(nap)

            for idx in list(pending):
                if _RUNTIME.stopping:
                    raise EOFError("Backend stopping")
                if (time.time() - t0) >= deadline:
                    break
                _ui_log(
                    "INFO",
                    f"[GEN] [{idx}/{count}] Registering real Garena OAuth + OB56 activation ({reg})...",
                )
                acc = acc_gen.create_one(
                    region=reg,
                    prefix="DZ",
                    output_filename=accounts_path,
                    active_mode=True,
                )
                if acc and _is_real_account_record(acc):
                    _mirror_account_to_dir(acc)
                    _sync_accounts_json([acc])
                    made.append(
                        {
                            "uid": str(acc["uid"]),
                            "password": str(acc.get("password", "")),
                            "account_id": str(acc.get("account_id", "")),
                            "name": str(acc.get("name", f"DZ{str(acc['uid'])[-4:]}")),
                            "region": str(acc.get("region", reg)),
                            "level": int(acc.get("level", 2) or 2),
                            "exp": int(acc.get("exp", 0) or 0),
                            "status": str(acc.get("status", "ACTIVE")),
                        }
                    )
                    pending.remove(idx)
                    game_uid = str(acc.get("account_id") or "").strip() or "-"
                    _ui_log(
                        "SUCCESS",
                        f"[OK] [{idx}/{count}] {acc.get('name')} | Game UID: {game_uid} | Auth: {acc.get('uid')} | Lv{acc.get('level', 2)} | {acc.get('status', 'ACTIVE')}",
                    )
                    if pending and inter_gap > 0:
                        _ui_log(
                            "SYSTEM",
                            f"[GEN] Pacing {inter_gap:.1f}s before next account...",
                        )
                        _sleep_cancellable(inter_gap)
                else:
                    rl = getattr(garena_client, "last_error", "") == "rate_limited"
                    _ui_log(
                        "WARNING",
                        f"[!] [{idx}/{count}] {'Garena IP rate limit (429) — cooling down' if rl else 'Attempt failed — retrying'}",
                    )
                    if rl:
                        break
    finally:
        garena_client.PROGRESS_HOOK = prev_hook

    if made:
        _sync_accounts_json(made)
        _ui_log(
            "INFO",
            "[OK] Verify any Game UID above on https://shop.garena.my/ or FF ID Checker.",
        )
    return made


def _glory_load_accounts():
    """Load real saved accounts from accounts.json and accounts/acc_*.json."""
    _purge_legacy_dummy_accounts()
    wd = _RUNTIME.working_dir or os.getcwd()
    accounts_path = os.path.join(wd, "accounts.json")
    by_uid = {}
    loaded_raw = []

    if os.path.isfile(accounts_path):
        try:
            with open(accounts_path, "r", encoding="utf-8") as fh:
                data = json.load(fh)
            if isinstance(data, list):
                for item in data:
                    if _is_real_account_record(item):
                        uid = str(item["uid"]).strip()
                        by_uid[uid] = item
        except Exception:
            pass

    acc_dir = _glory_acc_dir()
    if os.path.isdir(acc_dir):
        for path in sorted(glob.glob(os.path.join(acc_dir, "acc_*.json"))):
            try:
                with open(path, "r", encoding="utf-8") as fh:
                    data = json.load(fh)
                if _is_real_account_record(data):
                    uid = str(data["uid"]).strip()
                    if uid not in by_uid:
                        by_uid[uid] = data
                        loaded_raw.append(data)
            except Exception:
                pass

    if loaded_raw:
        _sync_accounts_json(loaded_raw)

    accs = []
    for uid, item in by_uid.items():
        accs.append(
            {
                "uid": uid,
                "password": str(item.get("password", "")),
                "account_id": str(item.get("account_id", "")),
                "name": str(item.get("name", f"DZ{uid[-4:]}")),
                "region": str(item.get("region", "BD")),
                "level": int(item.get("level", 2) or 2),
                "exp": int(item.get("exp", 0) or 0),
                "token": str(item.get("token", "")),
                "access_token": str(item.get("access_token", "")),
                "status": str(item.get("status", "ACTIVE")),
            }
        )
    return accs


def _save_glory_config(cfg):
    try:
        wd = _RUNTIME.working_dir or os.getcwd()
        os.makedirs(wd, exist_ok=True)
        with open(os.path.join(wd, GLORY_CFG_FILENAME), "w",
                  encoding="utf-8") as fh:
            json.dump({
                "region": cfg.get("region"),
                "guild": cfg.get("guild"),
                "account_mode": cfg.get("account_mode"),
                "accounts": [a["uid"] for a in cfg.get("accounts", [])],
                "saved_at": time.strftime("%Y-%m-%d %H:%M:%S"),
            }, fh, indent=2)
    except Exception:
        pass


def _ui_wait_input():
    """Wait for the next app command (wizard answer)."""
    while True:
        if _RUNTIME.stopping:
            raise EOFError("Backend stopping")
        try:
            value = _RUNTIME.input_queue.get(timeout=0.2)
        except queue.Empty:
            continue
        if value is None:
            raise EOFError("Backend stopping")
        return str(value).strip()


def _ui_show_step(prompt_text, screen_lines, prompt_level):
    """App console clear (empty prompt) -> chip -> draw the step screen."""
    if _RUNTIME.stopping:
        raise EOFError("Backend stopping")
    _emit_prompt(prompt_text)
    _RUNTIME.awaiting_sync_input = True
    _RUNTIME.pending_prompt = prompt_text
    time.sleep(0.35)
    with _UI_LOCK:
        for lvl, txt in screen_lines:
            _ui_log(lvl, txt)
        _ui_log("INFO", "")
        _ui_log(prompt_level, prompt_text)


def _ui_close_step():
    _RUNTIME.awaiting_sync_input = False
    _RUNTIME.pending_prompt = ""
    _clear_prompt()


def run_glory_setup():
    """Screenshots 1-3 — Region, Accounts, Guild. Returns setup config."""
    cfg = {
        "region": "BD", "region_choice": "1",
        "account_mode": "skip", "account_choice": "0",
        "guild": "SKIPPED", "guild_choice": "0",
        "accounts": [],
    }

    # ---------- STEP 1 : Country / Region ----------
    _ui_show_step("> Choice (1/2) [1]:", _screen_region_lines(), "INFO")
    ans = "1"
    while True:
        ans = _ui_wait_input() or "1"
        if ans in ("1", "2"):
            break
        _ui_log("ERROR", "× INVALID — enter 1 or 2")
    cfg["region_choice"] = ans
    cfg["region"] = "BD" if ans == "1" else "IND"
    _ui_close_step()
    _ui_log("SUCCESS", "[OK] REGION SET: " + cfg["region"])

    # ---------- STEP 2 : Account Create / Load ----------
    _ui_show_step("> Choice (1=4 Acc / 0=Skip) [0]:",
                  _screen_accounts_lines(), "SYSTEM")
    a2 = "0"
    while True:
        a2 = _ui_wait_input() or "0"
        if a2 in ("0", "1"):
            break
        _ui_log("ERROR", "× INVALID — enter 1 or 0")
    cfg["account_choice"] = a2
    _ui_close_step()
    if a2 == "1":
        cfg["account_mode"] = "create"
        created = _glory_create_accounts(4, cfg["region"])
        if created:
            cfg["accounts"] = created
            _ui_log(
                "SUCCESS",
                f"[OK] {len(created)}/4 REAL ACCOUNTS CREATED & SAVED",
            )
        else:
            existing = _glory_load_accounts()
            if existing:
                cfg["accounts"] = existing[:4]
                _ui_log(
                    "WARNING",
                    f"[!] RATE-LIMITED — USING {len(cfg['accounts'])} SAVED REAL ACCOUNT(S)",
                )
            else:
                _ui_log(
                    "ERROR",
                    "× FAILED TO CREATE REAL ACCOUNTS (Check network or Garena IP rate limit)",
                )
                raise RuntimeError(
                    "Real account creation failed (0 accounts created). Check network or wait for Garena IP quota reset."
                )
    else:
        cfg["account_mode"] = "skip"
        cfg["accounts"] = _glory_load_accounts()
        if cfg["accounts"]:
            _ui_log("SUCCESS",
                    "[OK] SAVED REAL ACCOUNTS LOADED: %d" % len(cfg["accounts"]))
        else:
            _ui_log("WARNING", "NO SAVED REAL ACCOUNTS — CREATING 4 REAL ACCOUNTS...")
            created = _glory_create_accounts(4, cfg["region"])
            if created:
                cfg["accounts"] = created
                _ui_log(
                    "SUCCESS",
                    f"[OK] AUTO CREATED {len(created)}/4 REAL ACCOUNTS",
                )
            else:
                _ui_log(
                    "ERROR",
                    "× NO SAVED REAL ACCOUNTS AND CREATION FAILED",
                )
                raise RuntimeError(
                    "No saved real accounts found and Garena creation failed. Check network or try again later."
                )

    # ---------- STEP 3 : Build (Clan) Join Setup ----------
    _ui_show_step("> Guild UID (0 to skip) [0]:", _screen_guild_lines(),
                  "WARNING")
    a3 = "0"
    while True:
        a3 = _ui_wait_input() or "0"
        if a3 == "0":
            cfg["guild"] = "SKIPPED"
            _ui_log("WARNING", "GUILD JOIN: NOT SET — SKIPPED")
            break
        if a3.isdigit() and len(a3) >= 3:
            cfg["guild"] = a3
            _ui_log("SUCCESS", "[OK] GUILD SET: " + a3)
            break
        _ui_log("ERROR", "× INVALID — numeric Guild UID or 0")
    cfg["guild_choice"] = a3
    _ui_close_step()
    return cfg


def _arm_engine_auto_answers(cfg):
    """Silent pre-answers so the vault engine's own menus never block or show."""
    region_choice = str(cfg.get("region_choice", "1"))
    account_choice = str(cfg.get("account_choice", "0"))
    guild_choice = str(cfg.get("guild_choice", "0"))
    _GLORY_KEYWORD_ANSWERS.clear()
    _GLORY_KEYWORD_ANSWERS.extend([
        (("region", "country", "bangladesh", "india"), region_choice),
        (("guild", "clan", "build"), guild_choice),
        (("account", "create 4", "folder", "guest"), account_choice),
        (("menu", "option", "start", "enter", "proceed", "launch"), "1"),
    ])
    _GLORY_FIFO_ANSWERS.clear()
    _GLORY_FIFO_ANSWERS.extend([region_choice, account_choice, guild_choice,
                                "1"])


def _glory_engine_answer(prompt_text):
    p = (prompt_text or "").lower()
    for kws, ans in _GLORY_KEYWORD_ANSWERS:
        if ans and any(k in p for k in kws):
            if ans in _GLORY_FIFO_ANSWERS:
                _GLORY_FIFO_ANSWERS.remove(ans)
            return ans
    if _GLORY_FIFO_ANSWERS:
        return _GLORY_FIFO_ANSWERS.pop(0)
    return None


def _android_engine_input(prompt=""):
    """Silent input bridge for the vault engine (logs stay hidden)."""
    if _RUNTIME.stopping:
        raise EOFError("Backend stopping")
    answer = _glory_engine_answer(prompt)
    if answer is not None:
        return answer
    deadline = time.time() + GLORY_ENGINE_IDLE_FALLBACK_SEC
    while not _RUNTIME.stopping:
        try:
            value = _RUNTIME.input_queue.get(timeout=0.25)
            if value is None:
                raise EOFError("Backend stopping")
            return str(value)
        except queue.Empty:
            if time.time() >= deadline:
                return "1"          # keep engine alive when user is idle
            continue
    raise EOFError("Backend stopping")


def _make_android_auto_input_async(loop):
    """Async variant of the silent engine input bridge."""
    async def _auto_async_input(prompt=""):
        if _RUNTIME.stopping:
            raise EOFError("Backend stopping")
        answer = _glory_engine_answer(prompt)
        if answer is not None:
            return answer
        fut = loop.create_future()
        _RUNTIME.pending_input_future = fut
        _RUNTIME.pending_prompt = ""
        try:
            value = await fut
            return str(value)
        finally:
            if _RUNTIME.pending_input_future is fut:
                _RUNTIME.pending_input_future = None
                _RUNTIME.pending_prompt = ""
    return _auto_async_input


class _AndroidBotState:
    """Real bot_state adapter bridging br_engine live telemetry into _GloryOverview."""

    def __init__(self, overview, br_mod):
        self._lock = threading.RLock()
        self._overview = overview
        self._br = br_mod
        self.accounts = {}
        self.account_workers = {}
        self.account_credentials = {}
        self.refresh_callbacks = {}
        self.auth_to_game_id = {}
        self.game_to_auth_id = {}
        self.logs = []
        self._paused = set()
        self._all_paused = False
        self._writers = {}
        self.matches_completed = 0
        self.matches_started = 0
        self.reconnects = 0
        self.failures = 0
        self.groups_created = 0
        self.clan_joined = 0
        self.clan_failed = 0
        self.guild_name = ""
        self.guild_members_text = ""
        self.clan_last_error = ""
        self.last_note = "Connecting accounts..."

    def set_guild_info(self, clan_id, info):
        with self._lock:
            self.guild_name = str((info or {}).get("name") or "").strip()
            m = int((info or {}).get("members") or 0)
            c = int((info or {}).get("capacity") or 0)
            lv = int((info or {}).get("level") or 0)
            if c > 0:
                self.guild_members_text = f"Lv{lv} · {m}/{c}"
        self._overview.sync_metrics(self)
        self._overview.trigger_refresh()

    def log(self, msg, level="info"):
        txt = _ANSI_RE.sub("", str(msg or "")).strip()
        if not txt:
            return
        with self._lock:
            self.logs.append((level, txt))
            if len(self.logs) > 200:
                self.logs = self.logs[-120:]
            up = txt.upper()
            if "FORMING TEAM" in up or "CREATING TEAM" in up:
                self.groups_created += 1
                self.last_note = "Forming BR Squad..."
            elif "RECONNECT" in up or "SESSION END" in up:
                self.reconnects += 1
                self.last_note = "Reconnecting bot..."
            elif "MATCH FOUND" in up:
                self.last_note = "In BR Match — LIVE"
            elif "SEARCH" in up or "MATCHMAKING" in up:
                self.last_note = "Searching BR Match..."
            elif "[CLAN]" in up:
                if "JOINED" in up or "ALREADY JOINED" in up:
                    self.clan_joined += 1
                    self.last_note = f"Guild Joined ({self.clan_joined})"
                elif "FAIL" in up or "NOT FOUND" in up:
                    self.clan_failed += 1
                    self.failures += 1
                    if "PROTOCOL_NOT_AVAILABLE" in up:
                        self.clan_last_error = "OB56 proto blocked on server"
                        self.last_note = "Guild: OB56 proto blocked"
                    elif "NOT_FOUND" in up:
                        self.clan_last_error = "Guild UID not found"
                        self.last_note = "Guild UID not found"
                    else:
                        self.clan_last_error = txt.split(":", 1)[-1].strip()[:32]
                        self.last_note = f"Guild: {self.clan_last_error}"
            elif "FAIL" in up or "ERROR" in up or "BANNED" in up:
                self.failures += 1
        if "[CLAN]" in txt.upper():
            self._overview.sync_metrics(self)
            self._overview.trigger_refresh()

    def register_account(self, uid, nickname="", region="BD", level=1, exp=0, likes=0, token=None, auth_uid=None):
        acc_id = str(uid)
        auth_key = str(auth_uid or "")
        with self._lock:
            if auth_key:
                self.auth_to_game_id[auth_key] = acc_id
                self.game_to_auth_id[acc_id] = auth_key
            rec = self.accounts.get(acc_id, {})
            rec.update({
                "uid": acc_id,
                "auth_uid": auth_key or rec.get("auth_uid", ""),
                "nickname": nickname or rec.get("nickname", f"DZ{acc_id[-4:]}"),
                "region": region or rec.get("region", "BD"),
                "level": int(level or rec.get("level", 1) or 1),
                "exp": int(exp or rec.get("exp", 0) or 0),
                "likes": int(likes or rec.get("likes", 0) or 0),
                "status": rec.get("status", "ONLINE"),
            })
            self.accounts[acc_id] = rec
        self._overview.on_account_registered(acc_id, auth_key, rec["level"], rec["status"], rec["nickname"])

    def update_status(self, uid, status, active_matches=0):
        key = str(uid)
        st = str(status or "ONLINE").upper()
        with self._lock:
            acc_id = self.auth_to_game_id.get(key, key)
            auth_id = self.game_to_auth_id.get(key, key)
            if acc_id in self.accounts:
                self.accounts[acc_id]["status"] = st
        self._overview.on_status_changed(acc_id, auth_id, st, active_matches)

    def update_exp(self, uid, exp, level):
        key = str(uid)
        with self._lock:
            acc_id = self.auth_to_game_id.get(key, key)
            auth_id = self.game_to_auth_id.get(key, key)
            if acc_id in self.accounts:
                self.accounts[acc_id]["exp"] = int(exp or 0)
                self.accounts[acc_id]["level"] = int(level or 1)
        self._overview.on_exp_updated(acc_id, auth_id, int(level or 1))

    def increment_match(self, uid=None):
        with self._lock:
            self.matches_completed += 1
        self._overview.sync_metrics(self)

    def increment_match_started(self):
        with self._lock:
            self.matches_started += 1
        self._overview.sync_metrics(self)

    def is_paused(self, uid):
        key = str(uid)
        with self._lock:
            if self._all_paused:
                return True
            acc_id = self.auth_to_game_id.get(key, key)
            return key in self._paused or acc_id in self._paused

    def toggle_pause(self, uid):
        key = str(uid)
        with self._lock:
            if key in self._paused:
                self._paused.remove(key)
                return False
            self._paused.add(key)
            return True

    def set_all_paused(self, paused):
        with self._lock:
            self._all_paused = bool(paused)
            if not paused:
                self._paused.clear()
        self._overview.trigger_refresh()

    def register_writer(self, uid, writer):
        key = str(uid)
        with self._lock:
            self._writers.setdefault(key, set()).add(writer)

    def unregister_writer(self, uid, writer):
        key = str(uid)
        with self._lock:
            s = self._writers.get(key)
            if s:
                s.discard(writer)

    def close_writers_for_account(self, uid):
        key = str(uid)
        with self._lock:
            writers = list(self._writers.pop(key, ()))
        for w in writers:
            try:
                w.close()
            except Exception:
                pass


class _GloryOverview(threading.Thread):
    """Screenshot 4 — live OVERVIEW panel backed by real br_engine bot_state."""

    def __init__(self, cfg, br_mod=None):
        super().__init__(name="Glory-Overview", daemon=True)
        self._stop_evt = threading.Event()
        self._refresh_evt = threading.Event()
        self._lock = threading.RLock()
        self._br = br_mod
        self.t0 = time.time()
        self.region = str(cfg.get("region", "BD"))
        self.guild = str(cfg.get("guild", "SKIPPED"))
        self.bots = [
            {
                "auth_uid": str(a["uid"]),
                "display_uid": str(a.get("account_id") or a["uid"]),
                "level": int(a.get("level", 2) or 2),
                "status": "CONNECTING",
            }
            for a in cfg.get("accounts", [])
        ]
        self.groups = 0
        self.started = 0
        self.failed = 0
        self.complete = 0
        self.glory = int(getattr(br_mod, "GLORY_COUNT", 0) or 0) if br_mod else 0
        self.reconnects = 0
        self.fail_join = 0
        self.clan_joined = 0
        self.guild_name = ""
        self.guild_members_text = ""
        self.clan_last_error = ""
        self.now_text = "Logging in real bots..."
        self._state_ref = None

    def attach_state(self, state):
        self._state_ref = state

    def stop(self):
        self._stop_evt.set()
        self._refresh_evt.set()

    def trigger_refresh(self):
        self._refresh_evt.set()

    def _find_bot(self, acc_id, auth_id):
        for b in self.bots:
            if b["auth_uid"] == auth_id or b["display_uid"] == acc_id or b["auth_uid"] == acc_id:
                return b
        return None

    def on_account_registered(self, acc_id, auth_id, level, status, nickname):
        with self._lock:
            b = self._find_bot(acc_id, auth_id)
            if b is None:
                b = {"auth_uid": auth_id or acc_id, "display_uid": acc_id, "level": level, "status": status}
                self.bots.append(b)
            else:
                b["display_uid"] = acc_id or b["display_uid"]
                b["level"] = max(1, int(level or b["level"]))
                if status:
                    b["status"] = status

    def on_status_changed(self, acc_id, auth_id, status, active_matches=0):
        with self._lock:
            b = self._find_bot(acc_id, auth_id)
            if b is not None:
                b["status"] = status
                if acc_id and acc_id != b["auth_uid"]:
                    b["display_uid"] = acc_id
            if status == "IN_MATCH":
                self.now_text = "In BR Match — LIVE"
            elif status == "SEARCHING":
                self.now_text = "Searching BR Match..."
            elif status == "IN_TEAM":
                self.now_text = "Forming BR Squad..."
            elif status == "PAUSED":
                self.now_text = "Bots paused by user"
            elif status == "CONNECTING":
                self.now_text = "Logging in real bots..."

    def on_exp_updated(self, acc_id, auth_id, level):
        with self._lock:
            b = self._find_bot(acc_id, auth_id)
            if b is not None:
                b["level"] = max(1, int(level or b["level"]))

    def sync_metrics(self, state=None):
        st = state or self._state_ref
        with self._lock:
            if st is not None:
                self.started = st.matches_started
                self.complete = st.matches_completed
                self.reconnects = st.reconnects
                self.failed = st.failures
                self.groups = st.groups_created
                self.clan_joined = st.clan_joined
                self.fail_join = st.clan_failed
                if st.guild_name:
                    self.guild_name = st.guild_name
                if st.guild_members_text:
                    self.guild_members_text = st.guild_members_text
                if st.clan_last_error:
                    self.clan_last_error = st.clan_last_error
                if st.last_note:
                    self.now_text = st.last_note
            if self._br is not None:
                try:
                    self.glory = int(getattr(self._br, "GLORY_COUNT", self.glory) or self.glory)
                except Exception:
                    pass

    def _panel(self):
        self.sync_metrics()
        with self._lock:
            bots_snap = [dict(b) for b in self.bots]
            up = max(0, int(time.time() - self.t0))
            up_s = "%02d:%02d:%02d" % (up // 3600, (up % 3600) // 60, up % 60)
            online_n = sum(
                1 for b in bots_snap if b["status"] not in ("OFFLINE", "ERROR")
            )
            total = len(bots_snap)
            in_team_n = sum(
                1 for b in bots_snap if b["status"] in ("IN_TEAM", "SEARCHING", "IN_MATCH", "ONLINE")
            )
            guild_line = self.guild
            if self.guild != "SKIPPED":
                if self.guild_name:
                    guild_line = f"{self.guild} ({self.guild_name[:14]})"
                if self.clan_joined > 0:
                    guild_line += f" [OK {self.clan_joined}/{total}]"
                elif self.fail_join > 0:
                    guild_line += f" [FAIL {self.fail_join}]"
            P = []
            P.append(("WARNING", _ui_top()))
            P.append(("WARNING", _ui_row("  DZ GUILD BOT · OB56 ENGINE")))
            P.append(("INFO", _ui_row("Region: %s  |  Up: %s"
                                      % (self.region, up_s))))
            P.append(("WARNING", _ui_row("Guild : %s" % guild_line[:35])))
            if self.guild != "SKIPPED":
                clan_meta = self.guild_members_text
                if self.fail_join > 0 and self.clan_last_error:
                    clan_meta = (f"{clan_meta} · {self.clan_last_error}" if clan_meta else self.clan_last_error)
                if clan_meta:
                    P.append(("WARNING" if self.fail_join > 0 else "INFO", _ui_row("Clan  : %s" % clan_meta[:35])))
            P.append(("WARNING", _ui_sep()))
            P.append(("WARNING", _ui_row("  LIVE SUMMARY")))
            P.append(("SUCCESS", _ui_row("  %-16s: %d / %d"
                                         % ("Online Bots", online_n, total))))
            P.append(("INFO", _ui_row("  %-16s: %d"
                                      % ("Groups Created", self.groups))))
            P.append(("WARNING", _ui_row("  %-16s: %d / %d"
                                         % ("Match Started", self.started,
                                            self.failed))))
            P.append(("SYSTEM", _ui_row("  %-16s: %d"
                                        % ("Match Complete", self.complete))))
            P.append(("SUCCESS", _ui_row("  %-16s: %d"
                                         % ("Total Glory", self.glory))))
            P.append(("INFO", _ui_row("  %-16s: %d"
                                      % ("Full Reconnect", self.reconnects))))
            P.append(("WARNING", _ui_sep()))
            P.append(("INFO", _ui_row("  SQUAD ACTIVITY")))
            P.append(("INFO", _ui_row(" [SQUAD_1]")))
            P.append(("INFO", _ui_row("  On: %d/%d  Grp: %d/%d  Fail: %d/%d" % (
                online_n, total, in_team_n, total, self.fail_join,
                self.failed))))
            P.append(("SYSTEM", _ui_row("  Now: %s" % self.now_text[:34])))
            P.append(("WARNING", _ui_sep()))
            P.append(("SYSTEM", _ui_row("  BOTS LIVE STATUS")))
            for i, b in enumerate(bots_snap, 1):
                P.append(("SYSTEM", _ui_row(" %d. %s  Lv%d  %s"
                                            % (i, b["display_uid"], b["level"],
                                               b["status"]))))
            P.append(("WARNING", _ui_sep()))
            P.append(("SUCCESS", _ui_row("Live Sync: %gs  |  Logs: Hidden"
                                         % GLORY_SYNC_SEC)))
            P.append(("WARNING", _ui_bot()))
            return P

    def run(self):
        try:
            _emit_prompt("")       # app clears console -> panel is the UI
            time.sleep(0.35)
            while (not self._stop_evt.is_set() and not _RUNTIME.stopping
                   and _RUNTIME.active):
                for lvl, txt in self._panel():
                    _ui_log(lvl, txt)
                self._refresh_evt.clear()
                self._refresh_evt.wait(timeout=GLORY_SYNC_SEC)
                if (self._stop_evt.is_set() or _RUNTIME.stopping
                        or not _RUNTIME.active):
                    break
                _emit_prompt("")   # clear console for the next frame
                time.sleep(0.25)
        except Exception:
            pass


def _start_overview_renderer(cfg, br_mod=None):
    global _OVERVIEW_THREAD
    if _OVERVIEW_THREAD is not None:
        try:
            _OVERVIEW_THREAD.stop()
        except Exception:
            pass
    _OVERVIEW_THREAD = _GloryOverview(cfg, br_mod=br_mod)
    _OVERVIEW_THREAD.start()
    return _OVERVIEW_THREAD


def _stop_overview_renderer():
    global _OVERVIEW_THREAD
    th = _OVERVIEW_THREAD
    _OVERVIEW_THREAD = None
    if th is not None:
        try:
            th.stop()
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
        req = urllib.request.Request(pypi_url, headers={"User-Agent": "DzGuildBot-Android/1.0"})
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
        req = urllib.request.Request(wheel_info["url"], headers={"User-Agent": "DzGuildBot-Android/1.0"})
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

        # ========== DZ GUILD BOT — 4-step UI (screenshots 1-4) ==========
        # Step 1/2/3: setup screens through the app console + prompt chips,
        # then the real br_engine executes with its raw logs behind the live OVERVIEW.
        _emit_state("RUNNING", "DZ GUILD BOT — setup wizard active")
        try:
            _glory_cfg = run_glory_setup()
        finally:
            _ui_close_step()
        _save_glory_config(_glory_cfg)
        _arm_engine_auto_answers(_glory_cfg)
        stdout_tee._suppress = True    # raw engine logs hidden (Logs: Hidden)
        stderr_tee._suppress = True
        builtins.input = _android_engine_input
        # ====================================================================

        br = _ensure_br_engine_loaded()
        run_accs = list(_glory_cfg.get("accounts") or [])[:4]
        if not run_accs:
            run_accs = _glory_load_accounts()[:4]
        if not run_accs:
            raise RuntimeError("No real accounts available to launch DZ Guild Bot engine.")

        bot_count = max(1, min(4, len(run_accs)))
        br.TEAM_BOTS = bot_count
        br.TEAM_SIZE = bot_count
        br.TEAM_MODE = (bot_count >= 2)
        br.USER_GAME_UID = ""
        guild_uid = str(_glory_cfg.get("guild", "SKIPPED") or "SKIPPED")
        if guild_uid != "SKIPPED" and guild_uid.isdigit():
            br.CLAN_ID = guild_uid
            br.AUTO_JOIN_CLAN = True
            br._ANDROID_MANAGED_CLAN_ID = guild_uid
            br._ANDROID_MANAGED_AUTO_JOIN = True
        else:
            br.CLAN_ID = ""
            br.AUTO_JOIN_CLAN = False
            br._ANDROID_MANAGED_CLAN_ID = ""
            br._ANDROID_MANAGED_AUTO_JOIN = False

        overview = _start_overview_renderer(_glory_cfg, br_mod=br)
        bot_state = _AndroidBotState(overview, br)
        overview.attach_state(bot_state)
        br.set_bot_state(bot_state)

        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        _RUNTIME.loop = loop

        async def _runner():
            _RUNTIME.main_task = asyncio.current_task()
            _emit_state("RUNNING", f"DZ Guild Bot Engine Active ({bot_count} bots · {_glory_cfg['region']})")
            region_ovr = str(_glory_cfg.get("region", "BD"))
            clan_ovr = br.CLAN_ID if br.AUTO_JOIN_CLAN else None

            for acc in run_accs:
                if acc.get("uid") and acc.get("password"):
                    u = str(acc["uid"])
                    t = asyncio.create_task(
                        br.account_loop_guest(
                            u,
                            acc["password"],
                            region_override=region_ovr,
                            clan_override=clan_ovr,
                        )
                    )
                    bot_state.account_workers[u] = t
                elif acc.get("token") or acc.get("access_token"):
                    tok = str(acc.get("token") or acc.get("access_token"))
                    t = asyncio.create_task(br.account_loop_token(tok))
                    bot_state.account_workers[tok[:10]] = t

            try:
                while not _RUNTIME.stopping and _RUNTIME.active:
                    try:
                        cmd = _RUNTIME.input_queue.get_nowait()
                    except queue.Empty:
                        cmd = None
                    if cmd is not None:
                        c = str(cmd).strip()
                        if c == "4":
                            bot_state.set_all_paused(True)
                        elif c == "5":
                            bot_state.set_all_paused(False)
                        elif c == "3":
                            overview.trigger_refresh()
                        elif c in ("6", "0"):
                            _RUNTIME.stopping = True
                            break
                    await asyncio.sleep(0.5)
            finally:
                for t in list(bot_state.account_workers.values()):
                    t.cancel()
                if bot_state.account_workers:
                    await asyncio.gather(*bot_state.account_workers.values(), return_exceptions=True)

        loop.run_until_complete(_runner())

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
        _stop_overview_renderer()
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
