# -*- coding: utf-8 -*-
"""Android integration layer for ARIYAN GLORY PRO Python backend.

Bridges Chaquopy embedded CPython runtime with Kotlin/Compose UI without
altering the original backend engine semantics:
  - Scoped stdout/stderr stream forwarding with ANSI color -> log level parsing
  - Injectable asynchronous input provider for cli.ainput()
  - Real dependency verification & missing pure-Python wheel installer
  - Offline backend self-test runner (cli.run_selftest)
  - Cooperative single-instance lifecycle & clean shutdown (zero orphan workers)
"""

import asyncio
import contextlib
import ctypes
import ctypes.util
import errno
import gc
import importlib
import importlib.metadata
import importlib.util
import io
import json
import os
import platform
import py_compile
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

    if not getattr(platform.architecture, "_a9x_android_safe", False):
        _android_safe_architecture._a9x_android_safe = True
        platform.architecture = _android_safe_architecture
    platform._syscmd_file = lambda target="", default="": default

    if not getattr(ctypes.util.find_library, "_a9x_android_safe", False):
        _android_safe_find_library._a9x_android_safe = True
        ctypes.util.find_library = _android_safe_find_library

    # Pre-seed PyCryptodome's ctypes loader cache if already loaded
    raw_api = sys.modules.get("Crypto.Util._raw_api")
    if raw_api is not None and hasattr(raw_api, "cached_architecture") and not raw_api.cached_architecture:
        raw_api.cached_architecture[:] = list(_android_safe_architecture())

    if _posixsubprocess is not None and not getattr(_posixsubprocess.fork_exec, "_a9x_android_blocked", False):
        def _blocked_fork_exec(*_args, **_kwargs):
            raise PermissionError(errno.EPERM, "fork_exec is disabled inside Android ART runtime")

        _blocked_fork_exec._a9x_android_blocked = True
        _posixsubprocess.fork_exec = _blocked_fork_exec

    if not getattr(subprocess.Popen, "_a9x_android_blocked", False):
        class _BlockedAndroidPopen:
            _a9x_android_blocked = True

            def __init__(self, *args, **kwargs):
                raise PermissionError(errno.EPERM, "subprocess.Popen is disabled inside Android ART runtime")

        subprocess.Popen = _BlockedAndroidPopen

    return True


install_android_subprocess_guards()


REQUIRED_BACKEND_FILES = [
    "cli.py",
    "br_engine.py",
    "a9x_local_engine.py",
    "message_ids.py",
    "protobuf_patch.py",
    "DZFF_pb2.py",
    "DZTeam_pb2.py",
    "StartMatch_pb2.py",
    "infoClan_pb2.py",
    "reqClan_pb2.py",
    "thunderFF_pb2.py",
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
    "cli",
    "br_engine",
    "a9x_local_engine",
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

_ANSI_RE = re.compile(r"\x1b\[([0-9;]*)m")


def _parse_ansi_level(raw_text, default_level="INFO"):
    """Detect log level from ANSI color codes and message tags, returning (level, clean_text)."""
    level = default_level
    codes = []
    for match in _ANSI_RE.finditer(raw_text):
        for part in match.group(1).split(";"):
            if part.isdigit():
                codes.append(int(part))

    if 31 in codes or 91 in codes:
        level = "ERROR"
    elif 32 in codes or 92 in codes:
        level = "SUCCESS"
    elif 33 in codes or 93 in codes:
        level = "WARNING"
    elif 35 in codes or 95 in codes:
        level = "SYSTEM"
    elif 36 in codes or 96 in codes:
        level = "INFO"

    clean = _ANSI_RE.sub("", raw_text).rstrip("\r\n")
    upper = clean.upper()
    if level == default_level:
        if "[!]" in clean or "ERROR" in upper or "FAIL" in upper or "TRACEBACK" in upper or "EXCEPTION" in upper:
            level = "ERROR"
        elif "[OK]" in clean or "[DONE]" in clean or "[PASS]" in clean or "[TEAM SAVED]" in clean:
            level = "SUCCESS"
        elif "[BYE]" in clean or "WARNING" in upper or "RETRY" in upper or "PAUSED" in upper:
            level = "WARNING"
        elif "[AUTOLOAD]" in upper or "MAIN MENU" in upper or "SETTINGS" in upper or "TEAM MANAGER" in upper:
            level = "SYSTEM"
    return level, clean


class _BackendStreamForwarder(io.TextIOBase):
    """Thread-safe stream tee forwarding writes from active backend session without breaking other tasks."""

    def __init__(self, original_stream, level_hint, callback, session_active_fn):
        super().__init__()
        self._original = original_stream
        self._level_hint = level_hint
        self._callback = callback
        self._session_active_fn = session_active_fn
        self._lock = threading.Lock()
        self._buffer = ""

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
            self._emit(pending)

    def _emit(self, raw_line):
        if raw_line is None:
            return
        level, clean = _parse_ansi_level(raw_line, self._level_hint)
        if clean or raw_line.strip() == "":
            # Skip completely empty duplicate lines unless meaningful formatting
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
        self.cli_state = None
        self.br_module = None
        self.pending_input_future = None
        self.pending_prompt = ""
        self.input_queue = queue.Queue()
        self.orig_stdout = None
        self.orig_stderr = None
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


def verify_source_files(working_dir):
    results = []
    all_ok = True
    for fname in REQUIRED_BACKEND_FILES:
        fpath = os.path.join(working_dir, fname)
        exists = os.path.isfile(fpath)
        size = os.path.getsize(fpath) if exists else 0
        syntax_ok = True
        err = ""
        if not exists or size == 0:
            all_ok = False
            syntax_ok = False
            err = "File missing or empty"
        elif fname.endswith(".py"):
            try:
                py_compile.compile(fpath, doraise=True)
            except py_compile.PyCompileError as exc:
                all_ok = False
                syntax_ok = False
                err = str(exc)
        results.append({
            "file": fname,
            "exists": exists,
            "size": size,
            "syntax_ok": syntax_ok,
            "error": err,
        })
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

    # Apply protobuf compatibility patch before importing protobuf packages
    patch_path = os.path.join(working_dir, "protobuf_patch.py")
    if os.path.isfile(patch_path) and "google.protobuf.runtime_version" not in sys.modules:
        try:
            importlib.import_module("protobuf_patch")
        except Exception:
            pass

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

    # Check storage space (at least 15 MB free)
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
                f"and has no pure-Python wheel on PyPI. Reinstall the APK or use Repair to restore bundled wheels."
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


def run_selftest(working_dir, site_packages_dir="", log_cb=None):
    _ensure_paths(working_dir, site_packages_dir)
    _clear_backend_modules()
    buf = io.StringIO()
    exit_code = 1
    try:
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
            importlib.import_module("protobuf_patch")
            cli = importlib.import_module("cli")
            exit_code = cli.run_selftest()
    except Exception:
        buf.write("\n" + traceback.format_exc())
        exit_code = 1
    finally:
        _clear_backend_modules()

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


def start_backend(working_dir, site_packages_dir, log_cb, state_cb, prompt_cb):
    with _RUNTIME.lock:
        if _RUNTIME.is_running():
            return json.dumps({"ok": False, "error": "Backend is already running"})
        if _RUNTIME.stopping:
            return json.dumps({"ok": False, "error": "Backend is currently stopping; please wait"})

        # Drain stale queued inputs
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
        _RUNTIME.pending_prompt = ""
        _RUNTIME.started_at = time.time()

        t = threading.Thread(
            target=_run_backend_thread,
            args=(working_dir, site_packages_dir),
            name="A9X-Python-Backend",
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


def _run_backend_thread(working_dir, site_packages_dir):
    _RUNTIME.orig_stdout = sys.stdout
    _RUNTIME.orig_stderr = sys.stderr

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
        if certifi is not None:
            ca_path = certifi.where()
            if ca_path and os.path.isfile(ca_path):
                os.environ.setdefault("SSL_CERT_FILE", ca_path)
                os.environ.setdefault("REQUESTS_CA_BUNDLE", ca_path)
                os.environ.setdefault("CURL_CA_BUNDLE", ca_path)
        _ensure_paths(working_dir, site_packages_dir)
        _clear_backend_modules()

        importlib.import_module("protobuf_patch")
        cli = importlib.import_module("cli")
        br = importlib.import_module("br_engine")
        _RUNTIME.br_module = br

        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        _RUNTIME.loop = loop

        async def _android_input_provider(prompt=""):
            if _RUNTIME.stopping:
                raise EOFError("Backend stopping")

            clean_prompt = _ANSI_RE.sub("", str(prompt or ""))
            if clean_prompt:
                _emit_log("INFO", clean_prompt, "prompt")

            # Check if a command was already queued before prompt arrived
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

        cli.set_android_input_provider(_android_input_provider)

        async def _runner():
            _RUNTIME.main_task = asyncio.current_task()
            _emit_state("RUNNING", "Backend CLI active")
            await cli.main()

        loop.run_until_complete(_runner())

    except asyncio.CancelledError:
        final_status = "STOPPED"
        final_detail = "Backend cancelled cleanly"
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
        if loop is not None and not loop.is_closed():
            try:
                # Close httpx AsyncClient inside br_engine if present
                br_mod = _RUNTIME.br_module
                if br_mod is not None and hasattr(br_mod, "client") and br_mod.client is not None:
                    try:
                        loop.run_until_complete(br_mod.client.aclose())
                    except Exception:
                        pass

                # Cancel any remaining tasks so zero orphan workers survive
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
        _RUNTIME.cli_state = None
        _RUNTIME.pending_input_future = None
        _RUNTIME.pending_prompt = ""
        _RUNTIME.active = False
        _RUNTIME.stopping = False
        _clear_backend_modules()
        gc.collect()

        _emit_state(final_status, final_detail)


def send_command(cmd_text):
    if not _RUNTIME.is_running() or _RUNTIME.stopping:
        return json.dumps({"ok": False, "error": "Backend is not running"})

    loop = _RUNTIME.loop
    if loop is None or loop.is_closed():
        return json.dumps({"ok": False, "error": "Backend event loop is unavailable"})

    text = str(cmd_text if cmd_text is not None else "")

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

    # Join outside lock so callbacks don't deadlock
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
        "awaiting_input": _RUNTIME.pending_input_future is not None,
        "pending_prompt": _RUNTIME.pending_prompt,
        "uptime_sec": int(time.time() - _RUNTIME.started_at) if _RUNTIME.active else 0,
    })
