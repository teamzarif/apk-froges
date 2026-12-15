#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
A9X Local Engine v5.0 — pure-Python port.

Recovered from the modded Telegram APK terminal (assets/chaquopy/app.imy ->
a9x_local_engine.pyc, CPython 3.11 bytecode) and reconstructed line-by-line
from its disassembly.

What it does (same as the original terminal engine):
  * unlocks password-protected script payloads:
      A9X_AES_V9 / A9X_AES_V7 / A9XBD_AES_V5 / ARAPP501 / ARLOCK01 /
      PYLOCK01 / STEALTH_PY_V8 / STEALTH_PY_V9
  * unpacks plain .py or .zip payloads (main.py + requirements.txt) in RAM
  * executes the script in-memory with a virtual terminal
    (stdout/stderr forwarder, queue stdin, virtual getpass/input/term-size)
  * auto-installs missing pure-python packages from PyPI into a local dir

CLI:
  python3 a9x_local_engine.py run  <payload-file> [options]
  python3 a9x_local_engine.py inspect <payload-file> [options]

options:
  --secret S      unlock secret   (default: engine default password)
  --shield-pwd P  shield password (default: engine default password)
  --app-key HEX   32-byte master key for A9X/ARAPP501 formats
                  (default: sha256(secret) — pass the app key if you have it)
  --args A B C    extra argv for the script
"""
import os
import sys
import re
import io
import json
import zlib
import time
import hmac as _hmac
import hashlib
import base64
import struct
import queue
import shutil
import ctypes
import threading
import getpass
import builtins
import posixpath
import zipfile
import tarfile
import traceback
import importlib
import importlib.util
import importlib.machinery
import importlib.abc
from urllib.request import Request, urlopen

try:
    import certifi
except Exception:
    certifi = None

# ------------------------- engine default password -------------------------
# Owner-provided unlock password, used when no --secret/--shield-pwd is given.
DEFAULT_PASSWORD = "Nobita@#$321"

_LOCK = threading.Lock()
_PIP_LOCK = threading.Lock()
_ACTIVE_SESSION = None

# ----------------------------- constants ----------------------------------
_PRESERVE_STATE_NAMES = {
    'accounts.json', 'accounts.txt', 'cookies.json', 'users.json',
    'config.json', 'state.json', 'tokens.json', 'sessions.json',
    'db.json', 'data.json',
}

_PRESERVE_STATE_EXTS = {
    '.leveldb', '.session-journal', '.sqlite3', '.session', '.db', '.sqlite',
}

_KNOWN_DATA_EXTS = {
    '.png', '.cfg', '.session-journal', '.dat', '.tsv', '.db', '.csv',
    '.txt', '.leveldb', '.html', '.yml', '.yaml', '.session', '.key',
    '.css', '.ico', '.jpeg', '.gif', '.env', '.sqlite3', '.pem', '.json',
    '.crt', '.toml', '.log', '.bin', '.jpg', '.ini', '.xml', '.conf',
    '.webp', '.sqlite',
}

_SKIP_INSTALL_TOP_MODS = {
    'ujson', 'cryptg', 'ntpath', 'pycurl', 'msvcrt', 'lxml', 'winreg',
    'uvloop', 'nt', 'orjson', 'posixpath', '_winapi',
}

_IMPORT_TO_PYPI = {
    "Crypto": "pycryptodome", "Cryptodome": "pycryptodomex", "PIL": "pillow",
    "bs4": "beautifulsoup4", "yaml": "pyyaml", "dotenv": "python-dotenv",
    "socks": "PySocks", "jwt": "pyjwt", "dns": "dnspython",
    "websocket": "websocket-client", "telegram": "python-telegram-bot",
    "dateutil": "python-dateutil", "attr": "attrs", "cv2": "opencv-python",
    "OpenSSL": "pyOpenSSL", "nacl": "pynacl", "telethon": "telethon",
    "pyrogram": "pyrogram", "pyaes": "pyaes", "rsa": "rsa", "rich": "rich",
    "httpx": "httpx", "aiohttp": "aiohttp",
    "cloudscraper": "cloudscraper", "colorama": "colorama",
    "requests": "requests", "urllib3": "urllib3", "certifi": "certifi",
    "idna": "idna", "charset_normalizer": "charset-normalizer",
    "tqdm": "tqdm", "tabulate": "tabulate", "termcolor": "termcolor",
    "pyfiglet": "pyfiglet",
    "fake_useragent": "fake-useragent", "user_agent": "user-agent",
    "curl_cffi": "curl-cffi", "tls_client": "tls-client",
    "psutil": "psutil", "pydantic": "pydantic", "protobuf": "protobuf",
    "google": "protobuf",
}

_ARAPP_SCRIPT_RE = re.compile(
    'ARAPP501_PAYLOAD\\s*=\\s*(?:"""|\'\'\'|"|\')([A-Za-z0-9+/=\\s]+)(?:"""|\'\'\'|"|\')'
)
_PYLOCK_SALT_RE = re.compile('SALT\\s*=\\s*bytes\\.fromhex\\(\\s*["\\\']([0-9a-fA-F]+)["\\\']\\s*\\)')
_PYLOCK_ENC_RE = re.compile('ENCRYPTED\\s*=\\s*base64\\.b64decode\\(\\s*(?:"""|\'\'\'|"|\')([A-Za-z0-9+/=\\s]+)(?:"""|\'\'\'|"|\')\\s*\\)')
_PYLOCK_ITER_RE = re.compile("ITERATIONS\\s*=\\s*(\\d+)")
_STEALTH_VARS_RE = re.compile(
    '_([0-9a-f]{4})_S1\\s*=\\s*[\'"]([0-9a-fA-F]{32})[\'"][\\s\\S]*?'
    '_\\1_S2\\s*=\\s*[\'"]([0-9a-fA-F]{32})[\'"][\\s\\S]*?'
    '_\\1_IV\\s*=\\s*[\'"]([0-9a-fA-F]{24})[\'"][\\s\\S]*?'
    '_\\1_HT\\s*=\\s*[\'"]([0-9a-fA-F]{24})[\'"][\\s\\S]*?'
    '_\\1_IT\\s*=\\s*(\\d+)[\\s\\S]*?'
    '_\\1_BIN\\s*=\\s*[\'"]([A-Za-z0-9+/=]+)[\'"]'
)


# --------------------------- small helpers --------------------------------
def _is_nonempty_state_file(path: str) -> bool:
    try:
        if not os.path.isfile(path) or os.path.getsize(path) == 0:
            return False
        with open(path, "rb") as f:
            head = f.read(64).strip()
        return head not in (b'', b'{}', b'[]', b'null', b'None')
    except Exception:
        return False


def _ensure_nomedia(directory: str):
    if not directory:
        return
    try:
        os.makedirs(directory, exist_ok=True)
        nomedia = os.path.join(directory, ".nomedia")
        if not os.path.exists(nomedia):
            with open(nomedia, "wb"):
                pass
    except Exception:
        return


def _sanitize_runtime_text(text: str) -> str:
    if not text:
        return ""
    cleaned = re.sub(
        '/data/(?:user/\\d+|data)/[^/\\"\'<>:]+(?:/(?:no_backup|code_cache|files|cache)(?:/\\.[^/\\"\'<>:]+)*)?',
        "~/app", text)
    cleaned = re.sub('/storage/emulated/\\d+/[^/\\"\'<>:]+', "~/storage", cleaned)
    return cleaned


def _configure_ssl_and_env():
    os.environ["PYTHONUNBUFFERED"] = "1"
    os.environ["TERM"] = "xterm-256color"
    os.environ["COLORTERM"] = "truecolor"
    os.environ["COLUMNS"] = "80"
    os.environ["LINES"] = "24"
    os.environ["TZ"] = "Asia/Dhaka"
    try:
        if hasattr(time, "tzset"):
            time.tzset()
    except Exception:
        pass
    if certifi is None:
        return
    try:
        ca_path = certifi.where()
        if ca_path and os.path.isfile(ca_path):
            os.environ.setdefault("SSL_CERT_FILE", ca_path)
            os.environ.setdefault("REQUESTS_CA_BUNDLE", ca_path)
            os.environ.setdefault("CURL_CA_BUNDLE", ca_path)
            ssl = __import__('ssl')
            ssl._create_default_https_context = \
                (lambda cafile=ca_path: ssl.create_default_context(cafile=cafile))
    except Exception:
        return


def apply_proxy_env(route_mode: str, proxy_url: str):
    mode = (route_mode or "DIRECT_ASIA").strip().upper()
    proxy = (proxy_url or "").strip()
    os.environ["AR_ROUTE_MODE"] = mode
    os.environ["NO_PROXY"] = "localhost,127.0.0.1,::1"
    os.environ["no_proxy"] = "localhost,127.0.0.1,::1"
    if mode == "CUSTOM_PROXY" and proxy:
        for k in ('HTTP_PROXY', 'HTTPS_PROXY', 'http_proxy', 'https_proxy',
                  'ALL_PROXY', 'all_proxy'):
            os.environ[k] = proxy
    else:
        for k in ('HTTP_PROXY', 'HTTPS_PROXY', 'http_proxy', 'https_proxy',
                  'ALL_PROXY', 'all_proxy'):
            os.environ.pop(k, None)


# ----------------------------- crypto core --------------------------------
def _h256(k: bytes, m: bytes) -> bytes:
    return _hmac.new(k, m, hashlib.sha256).digest()


def _whitening_stream(key_bytes: bytes, length: int) -> bytes:
    if length <= 0:
        return b''
    blocks = [_h256(key_bytes, c.to_bytes(8, "big"))
              for c in range((length + 31) // 32)]
    return b''.join(blocks)[:length]


def _v9_rotl(v: int, n: int) -> int:
    return ((v << n) | (v >> (8 - n))) & 255


def _v9_rotr(v: int, n: int) -> int:
    return ((v >> n) | (v << (8 - n))) & 255


def _v9_keyed_sbox(wh_key: bytes):
    inv = list(range(256))
    seed_stream = _whitening_stream(_h256(wh_key, b'SBOX9|'), 512)
    sbox = list(range(256))
    j = 0
    for i in range(255, 0, -1):
        val = (seed_stream[i * 2] << 8) | seed_stream[i * 2 + 1]
        j = (j + val + i + 1) % 256
        sbox[j], sbox[i] = sbox[i], sbox[j]
    for i, v in enumerate(sbox):
        inv[v] = i
    return sbox, inv


def _is_a9x_v9(raw: bytes, mk: bytes) -> bool:
    return bool(
        raw and len(raw) >= 53 and mk and len(mk) == 32 and
        _hmac.compare_digest(raw[:8], _h256(mk, b'A9X_HDR_V9|' + raw[8:24])[:8]))


def _unlock_a9x_v9(raw: bytes, mk: bytes, now_ms: int = 0):
    if not _is_a9x_v9(raw, mk):
        return ("NOT_A9X", raw, "")
    from Crypto.Cipher import AES
    try:
        masked_tag, salt, iv, whitened = raw[:8], raw[8:24], raw[24:36], raw[36:]
        aes_key = _h256(mk, b'A9X_AES_V9|' + salt + masked_tag)
        wh_key = _h256(mk, b'A9X_WH_V9|' + iv + masked_tag + salt)
        w_stream = _whitening_stream(wh_key, len(whitened))
        _sbox, inv_sbox = _v9_keyed_sbox(wh_key)
        gcm_out = bytearray(len(whitened))
        for i, b in enumerate(whitened):
            u = inv_sbox[b]
            tw = (i * 73 + iv[i % 12] * 11 + salt[i % 16] * 5 +
                  masked_tag[i % 8]) & 255
            rot_bits = (i % 5) + 2
            mid = _v9_rotr((u - tw) & 255, rot_bits)
            gcm_out[i] = mid ^ w_stream[i]
        cipher = AES.new(aes_key, AES.MODE_GCM, nonce=iv)
        cipher.update(salt + masked_tag + b'A9X_V9')
        envelope = zlib.decompress(
            cipher.decrypt_and_verify(bytes(gcm_out[:-16]), bytes(gcm_out[-16:])))
        first_u16 = struct.unpack(">H", envelope[:2])[0]
        if first_u16 != 59673 or len(envelope) < 24:
            return ("AUTH_ERROR", None, "")
        _cm, expires_ms, _dy, nl = struct.unpack(">qqIH", envelope[2:24])
        eff_now = int(now_ms) if (now_ms and int(now_ms) > 0) \
            else int(time.time() * 1000)
        if expires_ms > 0 and eff_now >= expires_ms:
            return ("EXPIRED", None, "")
        return ("OK", envelope[24:24 + nl],
                envelope[24:24 + nl].decode('utf-8', errors='replace'))
    except Exception:
        return ("AUTH_ERROR", None, "")


def _is_a9x_v7(raw: bytes, mk: bytes) -> bool:
    return bool(
        raw and len(raw) >= 53 and mk and len(mk) == 32 and
        _hmac.compare_digest(raw[:8], _h256(mk, b'A9X_HDR_V7|' + raw[8:24])[:8]))


def _unlock_a9x_v7(raw: bytes, mk: bytes, now_ms: int = 0):
    if not _is_a9x_v7(raw, mk):
        return ("NOT_A9X", raw, "")
    from Crypto.Cipher import AES
    try:
        masked_tag, salt, iv, whitened = raw[:8], raw[8:24], raw[24:36], raw[36:]
        aes_key = _h256(mk, b'A9X_AES_V7|' + salt)
        wh_key = _h256(mk, b'A9X_WH_V7|' + iv + masked_tag)
        w_stream = _whitening_stream(wh_key, len(whitened))
        gcm_out = bytearray(len(whitened))
        for i, b in enumerate(whitened):
            tw = (i * 53 + iv[i % 12] * 7 + salt[i % 16]) & 255
            rot = (b - tw) & 255
            x = ((rot >> 3) | (rot << 5)) & 255
            gcm_out[i] = x ^ w_stream[i]
        cipher = AES.new(aes_key, AES.MODE_GCM, nonce=iv)
        cipher.update(salt + masked_tag + b'A9X_V7')
        envelope = zlib.decompress(
            cipher.decrypt_and_verify(bytes(gcm_out[:-16]), bytes(gcm_out[-16:])))
        if len(envelope) < 2:
            return ("AUTH_ERROR", None, "")
        first_u16 = struct.unpack(">H", envelope[:2])[0]
        if first_u16 == 59161:
            if len(envelope) < 24:
                return ("AUTH_ERROR", None, "")
            _cm, expires_ms, _dy, nl = struct.unpack(">qqIH", envelope[2:24])
            eff_now = int(now_ms) if (now_ms and int(now_ms) > 0) \
                else int(time.time() * 1000)
            if expires_ms > 0 and eff_now >= expires_ms:
                return ("EXPIRED", None, "")
            offset = 24
        else:
            nl = first_u16
            offset = 2
        if nl > 240 or len(envelope) < offset + nl:
            return ("AUTH_ERROR", None, "")
        return ("OK", envelope[offset:offset + nl],
                envelope[offset:offset + nl].decode('utf-8', errors='replace'))
    except Exception:
        return ("AUTH_ERROR", None, "")


def _is_a9xbd_v5(raw: bytes, mk: bytes) -> bool:
    return bool(
        raw and len(raw) >= 53 and mk and len(mk) == 32 and
        _hmac.compare_digest(raw[:8],
                             _h256(mk, b'A9XBD_HDR_V5|' + raw[8:24])[:8]))


def _unlock_a9xbd_v5(raw: bytes, mk: bytes):
    try:
        from Crypto.Cipher import AES
        masked_tag, salt, iv, whitened = raw[:8], raw[8:24], raw[24:36], raw[36:]
        w_stream = _whitening_stream(_h256(mk, b'A9XBD_WH_V5|' + iv), len(whitened))
        gcm_out = bytearray(len(whitened))
        for i, b in enumerate(whitened):
            u = ((b & 15) << 4) | (b >> 4)
            gcm_out[i] = ((u - i * 29 + iv[i % 12]) & 255) ^ w_stream[i]
        cipher = AES.new(_h256(mk, b'A9XBD_AES_V5|' + salt), AES.MODE_GCM,
                         nonce=iv)
        cipher.update(salt + masked_tag + b'A9XBD_V5')
        env = zlib.decompress(
            cipher.decrypt_and_verify(bytes(gcm_out[:-16]), bytes(gcm_out[-16:])))
        nl = struct.unpack(">H", env[:2])[0]
        return ("OK", env[2:2 + nl], env[2:2 + nl].decode('utf-8', errors='replace'))
    except Exception:
        return ("AUTH_ERROR", None, "")


def _is_arapp501_bytes(raw: bytes) -> bool:
    return bool(raw and len(raw) >= 54 and raw.startswith(b'ARAPP501'))


def _unlock_arapp501_bytes(raw: bytes, mk: bytes):
    if not _is_arapp501_bytes(raw) or not mk or len(mk) != 32:
        return ("AUTH_ERROR", None, "")
    try:
        from Crypto.Cipher import AES
        salt = raw[8:24]
        iv = raw[24:36]
        nl = struct.unpack(">H", raw[36:38])[0]
        if nl > 240 or len(raw) <= 38 + nl + 16:
            return ("AUTH_ERROR", None, "")
        orig_name = raw[38:38 + nl].decode("utf-8", errors="replace")
        ct = raw[38 + nl:]
        file_key = _h256(mk, b'ARAPP501_FILE_V1|' + salt)
        cipher = AES.new(file_key, AES.MODE_GCM, nonce=iv)
        cipher.update(f"ARAPP501|{orig_name}".encode("utf-8"))
        dec = zlib.decompress(
            cipher.decrypt_and_verify(ct[:-16], ct[-16:]))
        return ("OK", dec, orig_name)
    except Exception:
        return ("AUTH_ERROR", None, "")


def _unlock_arapp501_script(text: str, mk: bytes):
    if "ARAPP501" not in text:
        return ("NOT_ARAPP", None, "")
    m = _ARAPP_SCRIPT_RE.search(text)
    if not m:
        return ("NOT_ARAPP", None, "")
    try:
        blob = base64.b64decode(re.sub("\\s+", "", m.group(1)))
    except Exception:
        return ("AUTH_ERROR", None, "")
    return _unlock_arapp501_bytes(blob, mk)


def _is_arlock01(raw: bytes) -> bool:
    return bool(raw and len(raw) >= 58 and raw.startswith(b'ARLOCK01'))


def _unlock_arlock01(raw: bytes, secret: str, shield_pwd: str):
    if not _is_arlock01(raw):
        return ("NOT_ARLOCK", None, "")
    from Crypto.Cipher import AES
    try:
        salt = raw[8:24]
        iters = struct.unpack(">I", raw[24:28])[0]
        if iters < 1000 or iters > 2000000:
            return ("AUTH_ERROR", None, "")
        iv = raw[28:40]
        nl = struct.unpack(">H", raw[40:42])[0]
        if nl > 240 or len(raw) <= 42 + nl + 16:
            return ("AUTH_ERROR", None, "")
        orig_name = raw[42:42 + nl].decode("utf-8", errors="replace")
        ct = raw[42 + nl:]
    except Exception:
        return ("AUTH_ERROR", None, "")
    pwds = [p for p in dict.fromkeys([secret, shield_pwd]) if p]
    for pwd in pwds:
        try:
            key = hashlib.pbkdf2_hmac("sha256", pwd.encode("utf-8"), salt,
                                      iters, dklen=32)
            cipher = AES.new(key, AES.MODE_GCM, nonce=iv)
            cipher.update(f"ARLOCK01|{iters}|{orig_name}".encode("utf-8"))
            dec = zlib.decompress(
                cipher.decrypt_and_verify(ct[:-16], ct[-16:]))
            return ("OK", dec, orig_name)
        except Exception:
            continue
    return ("AUTH_ERROR", None, "")


def _unlock_pylock01_script(text: str, secret: str, shield_pwd: str):
    if "PYLOCK01" not in text:
        return ("NOT_PYLOCK", None, "")
    ms = _PYLOCK_SALT_RE.search(text)
    me = _PYLOCK_ENC_RE.search(text)
    if not ms or not me:
        return ("NOT_PYLOCK", None, "")
    try:
        salt = bytes.fromhex(ms.group(1))
        encrypted = base64.b64decode(re.sub("\\s+", "", me.group(1)))
    except Exception:
        return ("AUTH_ERROR", None, "")
    mi = _PYLOCK_ITER_RE.search(text)
    iters = max(1000, min(1000000,
                          int(mi.group(1)) if mi else 200000))
    pwds = [p for p in dict.fromkeys([secret, shield_pwd]) if p]
    for pwd in pwds:
        try:
            key = hashlib.pbkdf2_hmac("sha256", pwd.encode("utf-8"), salt,
                                      iters, dklen=32)
            ks = _whitening_stream(key, len(encrypted))
            dec = bytes(a ^ b for a, b in zip(encrypted, ks))
            if dec.startswith(b'PYLOCK01'):
                raw = zlib.decompress(dec[8:])
                return ("OK", raw, "")
        except Exception:
            continue
    return ("AUTH_ERROR", None, "")


def _unlock_stealth_py_v9(text: str, shield_pwd: str, secret: str,
                          now_ms: int = 0):
    m = _STEALTH_VARS_RE.search(text)
    if not m or "_A9X_V9" not in text:
        return ("NOT_STEALTH", None, "")
    from Crypto.Cipher import AES
    try:
        s1 = bytes.fromhex(m.group(2))
        s2 = bytes.fromhex(m.group(3))
        iv = bytes.fromhex(m.group(4))
        ht = m.group(5).lower()
        iters = max(1000, min(1000000, int(m.group(6))))
        whitened = base64.b64decode(m.group(7))
    except Exception:
        return ("AUTH_ERROR", None, "")
    pwds = [p for p in dict.fromkeys([shield_pwd, secret]) if p and len(p) >= 4]
    for pwd in pwds:
        try:
            kp = hashlib.pbkdf2_hmac("sha256", pwd.encode("utf-8"), s1,
                                     iters, dklen=32)
            if not _hmac.compare_digest(
                    _h256(kp, b'K_H9|' + s1 + s2)[:12].hex(), ht):
                continue
            ak = _h256(kp, b'K_A9|' + s2 + s1[:4])
            wk = _h256(kp, b'K_W9|' + iv + s1 + s2)
            ws = _whitening_stream(wk, len(whitened))
            _sbox, inv_sbox = _v9_keyed_sbox(wk)
            g = bytearray(len(whitened))
            for i, bv in enumerate(whitened):
                u = inv_sbox[bv]
                tw = (i * 73 + iv[i % 12] * 11 + s1[i % 16] * 5 +
                      s2[i % 16]) & 255
                rot_bits = (i % 5) + 2
                mid = _v9_rotr((u - tw) & 255, rot_bits)
                g[i] = mid ^ ws[i]
            cp = AES.new(ak, AES.MODE_GCM, nonce=iv)
            cp.update(s1 + s2 + b'K_ENV9')
            env = zlib.decompress(
                cp.decrypt_and_verify(bytes(g[:-16]), bytes(g[-16:])))
            sg, _cr, ex, _dy, nl = struct.unpack(">HqqIH", env[:24])
            if sg != 43422:
                return ("AUTH_ERROR", None, "")
            eff_now = int(now_ms) if (now_ms and int(now_ms) > 0) \
                else int(time.time() * 1000)
            if ex > 0 and eff_now >= ex:
                return ("EXPIRED", None, "")
            return ("OK", env[24:24 + nl],
                    env[24:24 + nl].decode("utf-8", errors='replace'))
        except Exception:
            continue
    return ("AUTH_ERROR", None, "")


def _unlock_stealth_py_v8(text: str, shield_pwd: str, secret: str,
                          now_ms: int = 0):
    m = _STEALTH_VARS_RE.search(text)
    if not m or "_A9X_V9" in text:
        return ("NOT_STEALTH", None, "")
    from Crypto.Cipher import AES
    try:
        s1 = bytes.fromhex(m.group(2))
        s2 = bytes.fromhex(m.group(3))
        iv = bytes.fromhex(m.group(4))
        ht = m.group(5).lower()
        iters = max(1000, min(1000000, int(m.group(6))))
        whitened = base64.b64decode(m.group(7))
    except Exception:
        return ("AUTH_ERROR", None, "")
    pwds = [p for p in dict.fromkeys([shield_pwd, secret]) if p and len(p) >= 4]
    aes_inputs = [s2 + s1[:4], s2, s1]
    wh_inputs = [iv + s1 + s2, iv + s1, iv]
    aad_candidates = [s1 + s2 + b'K_ENV', s1 + s2 + b'A9X_V8']
    eff_now = int(now_ms) if (now_ms and int(now_ms) > 0) \
        else int(time.time() * 1000)
    for pwd in pwds:
        try:
            kp = hashlib.pbkdf2_hmac("sha256", pwd.encode("utf-8"), s1,
                                     iters, dklen=32)
            if not any(_hmac.compare_digest(
                    _h256(kp, b'K_H|' + cand)[:12].hex(), ht)
                    for cand in (s1 + s2, s1)):
                continue
            for aes_in in aes_inputs:
                ak = _h256(kp, b'K_A|' + aes_in)
                for wh_in in wh_inputs:
                    wk = _h256(kp, b'K_W|' + wh_in)
                    ws = _whitening_stream(wk, len(whitened))
                    for use_s2 in (True, False):
                        g = bytearray(len(whitened))
                        for i, bv in enumerate(whitened):
                            if use_s2:
                                tw = (i * 53 + iv[i % 12] * 7 +
                                      s1[i % 16] * 5 + s2[i % 16]) & 255
                            else:
                                tw = (i * 53 + iv[i % 12] * 7 +
                                      s1[i % 16]) & 255
                            rot = (bv - tw) & 255
                            x = ((rot >> 3) | (rot << 5)) & 255
                            g[i] = x ^ ws[i]
                        for aad in aad_candidates:
                            try:
                                cp = AES.new(ak, AES.MODE_GCM, nonce=iv)
                                cp.update(aad)
                                env = zlib.decompress(cp.decrypt_and_verify(
                                    bytes(g[:-16]), bytes(g[-16:])))
                            except Exception:
                                continue
                            if len(env) < 2:
                                continue
                            first_u16 = struct.unpack(">H", env[:2])[0]
                            if first_u16 in (43390, 43422):
                                if len(env) < 24:
                                    continue
                                _cr, ex, _dy, nl = struct.unpack(
                                    ">qqIH", env[2:24])
                                if ex > 0 and eff_now >= ex:
                                    return ("EXPIRED", None, "")
                                offset = 24
                            else:
                                nl = first_u16
                                offset = 2
                            if nl > 240 or len(env) < offset + nl:
                                continue
                            return ("OK", env[offset:offset + nl],
                                    env[offset:offset + nl].decode(
                                        "utf-8", errors='replace'))
        except Exception:
            continue
    return ("AUTH_ERROR", None, "")


def _unwrap_layers(data: bytes, name: str, secret: str, shield_pwd: str,
                   app_key: bytes, now_ms: int):
    cur, cur_name = data, name
    did_unwrap = False
    for _ in range(5):
        changed = False
        if _is_a9x_v9(cur, app_key):
            st, dec, oname = _unlock_a9x_v9(cur, app_key, now_ms)
            if st != "OK" or dec is None:
                return (st, None, cur_name, did_unwrap)
            cur, cur_name, changed, did_unwrap = \
                dec, (oname or cur_name), True, True
        elif _is_a9x_v7(cur, app_key):
            st, dec, oname = _unlock_a9x_v7(cur, app_key, now_ms)
            if st != "OK" or dec is None:
                return (st, None, cur_name, did_unwrap)
            cur, cur_name, changed, did_unwrap = \
                dec, (oname or cur_name), True, True
        elif _is_a9xbd_v5(cur, app_key):
            st, dec, oname = _unlock_a9xbd_v5(cur, app_key)
            if st != "OK" or dec is None:
                return (st, None, cur_name, did_unwrap)
            cur, cur_name, changed, did_unwrap = \
                dec, (oname or cur_name), True, True
        elif _is_arapp501_bytes(cur):
            st, dec, oname = _unlock_arapp501_bytes(cur, app_key)
            if st != "OK" or dec is None:
                return (st, None, cur_name, did_unwrap)
            cur, cur_name, changed, did_unwrap = \
                dec, (oname or cur_name), True, True
        elif _is_arlock01(cur):
            st, dec, oname = _unlock_arlock01(cur, secret, shield_pwd)
            if st != "OK" or dec is None:
                return (st, None, cur_name, did_unwrap)
            cur, cur_name, changed, did_unwrap = \
                dec, (oname or cur_name), True, True
        elif len(cur) <= 2500000:
            txt = cur.decode("utf-8", errors="ignore").lstrip("\ufeff")
            if "_A9X_V9" in txt and _STEALTH_VARS_RE.search(txt):
                st, dec, oname = _unlock_stealth_py_v9(txt, shield_pwd,
                                                       secret, now_ms)
                if st != "OK" or dec is None:
                    return (st, None, cur_name, did_unwrap)
                cur, cur_name, changed, did_unwrap = \
                    dec, (oname or cur_name), True, True
            elif _STEALTH_VARS_RE.search(txt):
                st, dec, oname = _unlock_stealth_py_v8(txt, shield_pwd,
                                                       secret, now_ms)
                if st != "OK" or dec is None:
                    return (st, None, cur_name, did_unwrap)
                cur, cur_name, changed, did_unwrap = \
                    dec, (oname or cur_name), True, True
            elif "ARAPP501" in txt and _ARAPP_SCRIPT_RE.search(txt):
                st, dec, oname = _unlock_arapp501_script(txt, app_key)
                if st != "OK" or dec is None:
                    return (st, None, cur_name, did_unwrap)
                cur, cur_name, changed, did_unwrap = \
                    dec, (oname or cur_name), True, True
            elif ("PYLOCK01" in txt and _PYLOCK_SALT_RE.search(txt)
                  and _PYLOCK_ENC_RE.search(txt)):
                st, dec, oname = _unlock_pylock01_script(txt, secret,
                                                         shield_pwd)
                if st != "OK" or dec is None:
                    return (st, None, cur_name, did_unwrap)
                cur, cur_name, changed, did_unwrap = \
                    dec, (oname or cur_name), True, True
        if not changed:
            break
    if cur.startswith(b'\xef\xbb\xbf') and \
            str(cur_name).lower().endswith(".py"):
        cur = cur[3:]
    return ("OK", cur, cur_name, did_unwrap)


def _looks_like_python_source(raw: bytes, fname: str,
                              was_encrypted: bool) -> bool:
    if raw and raw.startswith(b'PK\x03\x04'):
        return False
    lower_name = (fname or "").lower()
    if lower_name.endswith(".py"):
        return True
    ext = os.path.splitext(lower_name)[1]
    if ext in _KNOWN_DATA_EXTS:
        return False
    if b'\x00' in raw[:512]:
        return False
    head = raw[:4096].lstrip(b'\xef\xbb\xbf \t\r\n')
    if head.startswith(b'#!') and b'python' in head.splitlines()[0].lower():
        return True
    markers = (b'import ', b'from ', b'def ', b'class ', b'print(',
               b'async def ', b'if __name__')
    if any(m in raw[:4096] for m in markers):
        return True
    if was_encrypted and not ext:
        try:
            text = raw.decode("utf-8")
            compile(text, fname or "script.py", "exec")
            return True
        except Exception:
            return False
    return False


# --------------------------- RAM import system -----------------------------
class _RamLoader(importlib.abc.Loader):
    def __init__(self, mod_map, key, virtual_path, is_pkg, package_name):
        self.mod_map = mod_map
        self.key = key
        self.virtual_path = virtual_path
        self.is_pkg = is_pkg
        self.package_name = package_name

    def create_module(self, spec):
        return None

    def exec_module(self, module):
        module.__file__ = self.virtual_path
        module.__package__ = self.package_name
        if self.is_pkg:
            module.__path__ = [os.path.dirname(self.virtual_path)]
        src = self.mod_map[self.key].decode("utf-8", errors="replace")
        code = compile(src, self.virtual_path, "exec")
        exec(code, module.__dict__)


class _A9xRamModuleFinder(importlib.abc.MetaPathFinder):
    def __init__(self, mod_map, workdir, extra_root):
        self.mod_map = mod_map
        self.workdir = workdir
        self.extra_root = (extra_root or "").strip("/")

    def has_module(self, top_name: str) -> bool:
        prefixes = []
        if self.extra_root:
            prefixes.append(f"{self.extra_root}/")
        for p in prefixes:
            if f"{p}{top_name}/__init__.py" in self.mod_map:
                return True
            if f"{p}{top_name}.py" in self.mod_map:
                return True
        if f"{top_name}/__init__.py" in self.mod_map:
            return True
        if f"{top_name}.py" in self.mod_map:
            return True
        return False

    def find_spec(self, fullname, path=None, target=None):
        parts = fullname.split(".")
        candidates = []
        rel_pkg = "/".join(parts) + "/__init__.py"
        rel_mod = "/".join(parts) + ".py"
        if self.extra_root:
            candidates.append((f"{self.extra_root}/{rel_pkg}", True, fullname))
            candidates.append((f"{self.extra_root}/{rel_mod}", False,
                               ".".join(parts[:-1])))
        candidates.append((rel_pkg, True, fullname))
        candidates.append((rel_mod, False, ".".join(parts[:-1])))
        for key, is_pkg, pkg_name in candidates:
            if key in self.mod_map:
                vpath = os.path.join(self.workdir, key)
                loader = _RamLoader(self.mod_map, key, vpath, is_pkg, pkg_name)
                return importlib.machinery.ModuleSpec(
                    fullname, loader, origin=vpath, is_package=is_pkg)
        return None


def _stdlib_names_set() -> set:
    s = set(getattr(sys, 'stdlib_module_names', ()) or ())
    s.update(sys.builtin_module_names)
    return s


def _canonical_dist_name(raw_name: str) -> str:
    raw_name = (raw_name or "").strip()
    if not raw_name:
        return ""
    raw_name = raw_name.split('[')[0]
    return re.sub('[-_.]+', '-', raw_name).lower()


def _parse_requirements_lines(raw_bytes: bytes) -> list:
    out = []
    try:
        for line in raw_bytes.decode('utf-8', 'ignore').splitlines():
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            if ';' in line:
                line = line.split(';', 1)[0].strip()
            m = re.match('^([A-Za-z0-9_.\\-]+)(?:\\[[^\\]]+\\])?', line.strip())
            if m:
                out.append(m.group(1))
    except Exception:
        pass
    return out


def _extract_top_imports_from_source(src_text: str) -> list:
    mods = set()
    try:
        import ast
        tree = ast.parse(src_text)
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for nm in node.names:
                    mods.add(nm.name.split('.')[0].strip())
            elif isinstance(node, ast.ImportFrom):
                if (node.level or 0) == 0 and node.module:
                    mods.add(node.module.split('.')[0].strip())
    except Exception:
        pass
    return list(mods)


def _is_module_available_locally(mod_name: str, extra_pkg_dir=None,
                                 ram_finder=None) -> bool:
    if mod_name.replace('-', '_') in _stdlib_names_set():
        return True
    if mod_name.replace('-', '_') in sys.modules:
        return True
    if ram_finder is not None:
        try:
            if ram_finder.has_module(mod_name.replace('-', '_')):
                return True
        except Exception:
            pass
    if extra_pkg_dir:
        try:
            p = os.path.join(extra_pkg_dir, mod_name.replace('-', '_'))
            if os.path.isdir(p) or os.path.isfile(p + '.py'):
                return True
            if importlib.util.find_spec(mod_name) is not None:
                return True
        except Exception:
            pass
    else:
        try:
            if importlib.util.find_spec(mod_name) is not None:
                return True
        except Exception:
            pass
    return False


def _marker_allows_install(marker_str: str) -> bool:
    marker_str = (marker_str or '').strip().replace('extra==', '').replace(
        "extra ==", '').replace("'", '').strip()
    if not marker_str:
        return True
    low = marker_str.lower().replace(' ', '')
    if 'win32' in low or 'darwin' in low or 'windows' in low:
        return False
    if '!=linux' in low or '!="linux"' in low.replace('"', ''):
        return False
    return True


def _http_get_bytes(url: str, timeout: float = 15.0) -> bytes:
    req = Request(url, headers={
        'User-Agent': 'A9X-PyRunner/5.0',
        'Accept': 'application/json, application/octet-stream, */*',
    })
    with urlopen(req, timeout=timeout) as resp:
        return resp.read()


def _install_wheel_or_sdist(pkg_name: str, extra_pkg_dir: str,
                            pypi_base_url: str = 'https://pypi.org',
                            visited=None) -> list:
    if visited is None:
        visited = set()
    canon = _canonical_dist_name(pkg_name)
    if not canon or canon in _SKIP_INSTALL_TOP_MODS or canon in visited:
        return []
    visited.add(canon)
    tops = []
    try:
        raw = _http_get_bytes(f"{pypi_base_url}/pypi/{canon}/json",
                              timeout=25.0)
        data = json.loads(raw.decode('utf-8', 'ignore'))
    except Exception:
        return []
    info = data.get('info') or {}
    deps = []
    for rd in (info.get('requires_dist') or []):
        if not isinstance(rd, str):
            continue
        m = re.match('^\\s*([A-Za-z0-9_.\\-]+)', rd)
        if not m:
            continue
        marker = rd.split(';', 1)[1].strip() if ';' in rd else ''
        if not _marker_allows_install(marker):
            continue
        deps.append(m.group(1))
    urls = data.get('urls') or []
    wheel = None
    sdist = None
    for u in urls:
        fn = str(u.get('filename') or '')
        pt = u.get('packagetype')
        if pt == 'bdist_wheel':
            if fn.endswith('-none-any.whl'):
                wheel = u
                break
            if '-none-' in fn and wheel is None:
                wheel = u
        elif pt == 'sdist' and fn.endswith(('.tar.gz', '.zip')) and sdist is None:
            sdist = u
    pick = wheel or sdist
    if not pick:
        return []
    dl_url = str(pick.get('url') or '')
    fn = str(pick.get('filename') or '')
    if not dl_url or '..' in fn:
        return []
    os.makedirs(extra_pkg_dir, exist_ok=True)
    try:
        blob = _http_get_bytes(dl_url, timeout=25.0)
    except Exception:
        return []
    try:
        if fn.endswith('.whl'):
            with zipfile.ZipFile(io.BytesIO(blob)) as zf:
                for m in [m for m in zf.infolist() if m.isfile()]:
                    n = m.filename.replace('\\', '/')
                    if '.dist-info/' in n or '.data/' in n:
                        continue
                    if not n.endswith('.py'):
                        continue
                    parts = [p for p in n.split('/') if p and p != '..']
                    if not parts:
                        continue
                    target = os.path.join(extra_pkg_dir, *parts)
                    os.makedirs(os.path.dirname(target), exist_ok=True)
                    with open(target, 'wb') as f:
                        f.write(zf.read(m))
                    if len(parts) >= 2:
                        top = parts[0]
                        if top not in tops:
                            tops.append(top)
        else:
            with tarfile.open(fileobj=io.BytesIO(blob), mode='r:gz') as tf:
                members = tf.getmembers()
                src_layout = any('/src/' in m.name for m in members)
                for m in [m for m in members if m.isfile()]:
                    if not m.name.endswith('.py'):
                        continue
                    parts = [p for p in m.name.replace('\\', '/').split('/')
                             if p and p != '..']
                    if src_layout and 'src' in parts:
                        parts = parts[parts.index('src') + 1:]
                    else:
                        parts = parts[1:]
                    if not parts or '..' in parts:
                        continue
                    target = os.path.join(extra_pkg_dir, *parts)
                    os.makedirs(os.path.dirname(target), exist_ok=True)
                    with open(target, 'wb') as f:
                        f.write(tf.extractfile(m).read())
                    if len(parts) >= 2:
                        top = parts[0]
                        if top not in tops:
                            tops.append(top)
    except Exception:
        return tops
    # recursive dependencies that are still missing
    for dep in deps:
        dep_canon = _canonical_dist_name(dep)
        if dep_canon and dep_canon not in _SKIP_INSTALL_TOP_MODS and \
                not _is_module_available_locally(
                    dep.replace('-', '_'), extra_pkg_dir, None):
            try:
                _install_wheel_or_sdist(dep, extra_pkg_dir, pypi_base_url,
                                        visited)
            except Exception:
                continue
    return tops


def _auto_install_packages(targets, extra_pkg_dir, pypi_base_url,
                           ram_finder, out_stream, banner_printed):
    if not targets or not extra_pkg_dir:
        return
    _ensure_nomedia(extra_pkg_dir)
    try:
        if extra_pkg_dir not in sys.path:
            sys.path.insert(0, extra_pkg_dir)
    except Exception:
        pass
    todo = set()
    for t in targets:
        t = str(t).strip()
        if not t or t in _SKIP_INSTALL_TOP_MODS:
            continue
        mod = t.replace('-', '_')
        if _is_module_available_locally(mod, extra_pkg_dir, ram_finder):
            continue
        todo.add(_canonical_dist_name(t) or t)
    todo = [t for t in todo if t]
    if not todo:
        return
    with _PIP_LOCK:
        for pkg in todo:
            try:
                installed = _install_wheel_or_sdist(pkg, extra_pkg_dir,
                                                    pypi_base_url or
                                                    'https://pypi.org')
                if installed:
                    try:
                        out_stream.write('[+] Installed module: ' +
                                         ', '.join(installed) + '\n')
                        out_stream.flush()
                    except Exception:
                        pass
            except Exception:
                continue
        try:
            importlib.invalidate_caches()
        except Exception:
            pass


class _A9xAutoPipFinder(importlib.abc.MetaPathFinder):
    def __init__(self, extra_pkg_dir, pypi_base_url, ram_finder, out_stream,
                 banner_printed):
        self.extra_pkg_dir = extra_pkg_dir
        self.pypi_base_url = pypi_base_url
        self.ram_finder = ram_finder
        self.out_stream = out_stream
        self.banner_printed = banner_printed
        self._failed_cache = set()
        self._local = threading.local()

    def find_spec(self, fullname, path=None, target=None):
        if not self.extra_pkg_dir:
            return None
        if getattr(self._local, 'busy', False):
            return None
        top = fullname.split('.')[0].strip()
        if not top:
            return None
        if top in self._failed_cache or top in _SKIP_INSTALL_TOP_MODS:
            return None
        if top in _stdlib_names_set():
            return None
        try:
            if self.ram_finder is not None and self.ram_finder.has_module(top):
                return None
        except Exception:
            pass
        self._local.busy = True
        try:
            try:
                _auto_install_packages([top], self.extra_pkg_dir,
                                       self.pypi_base_url, self.ram_finder,
                                       self.out_stream, self.banner_printed)
            except Exception:
                self._failed_cache.add(top)
                return None
        finally:
            self._local.busy = False
        try:
            return importlib.machinery.PathFinder.find_spec(
                fullname, [self.extra_pkg_dir])
        except Exception:
            return None


# --------------------------- virtual terminal ------------------------------
class _StreamForwarder:
    def __init__(self, sink, lock):
        super().__init__()
        self._sink = sink
        self._lock = lock

    @property
    def encoding(self):
        return 'utf-8'

    @property
    def errors(self):
        return 'replace'

    def writable(self):
        return True

    def isatty(self):
        return True

    def fileno(self):
        raise io.UnsupportedOperation("virtual tty")

    def write(self, s):
        if not s:
            return 0
        with self._lock:
            try:
                self._sink.onOutput(_sanitize_runtime_text(str(s)))
            except Exception:
                pass
        return len(s)

    def writelines(self, lines):
        self.write(''.join(str(x) for x in lines))

    def flush(self):
        pass


class _QueueStdin:
    def __init__(self, q, stop_ev):
        super().__init__()
        self._q = q
        self._stop_ev = stop_ev
        self._buf = ''

    @property
    def encoding(self):
        return 'utf-8'

    @property
    def errors(self):
        return 'replace'

    def readable(self):
        return True

    def isatty(self):
        return True

    def readline(self, size=-1):
        if self._buf:
            line, self._buf = self._buf, ''
            return line
        while True:
            if self._stop_ev.is_set():
                raise KeyboardInterrupt('Stopped by user')
            try:
                item = self._q.get(timeout=0.15)
            except queue.Empty:
                continue
            if item is None:
                raise KeyboardInterrupt('Stopped by user')
            self._buf += str(item)
            if '\n' in self._buf:
                idx = self._buf.index('\n')
                line, self._buf = self._buf[:idx + 1], self._buf[idx + 1:]
                return line

    def read(self, size=-1):
        chunks = []
        got = 0
        while size < 0 or got < size:
            chunks.append(self.readline())
            got += len(chunks[-1])
        return ''.join(chunks)


class _SessionHandle:
    def __init__(self, token=None, stdin_q=None, stop_ev=None):
        self.token = token
        self.stdin_q = stdin_q
        self.stop_ev = stop_ev
        self.tid = 0


def feed_input(raw_line: str) -> bool:
    with _LOCK:
        sess = _ACTIVE_SESSION
    if sess is None:
        return False
    text = raw_line or ""
    if not text.endswith("\n"):
        text += "\n"
    sess.stdin_q.put(text)
    return True


def request_stop():
    with _LOCK:
        sess = _ACTIVE_SESSION
    if sess is None:
        return None
    sess.stop_ev.set()
    try:
        sess.stdin_q.put_nowait(None)
    except Exception:
        pass
    tid = sess.tid
    if tid:
        try:
            ctypes.pythonapi.PyThreadState_SetAsyncExc(
                ctypes.c_ulong(tid), ctypes.py_object(KeyboardInterrupt))
        except Exception:
            return None
    return None


# ------------------------------ unpacking ----------------------------------
def _pick_entry_in_ram(mod_map) -> str:
    if not mod_map:
        return ""
    priority = ('main.py', 'main3.py', 'app.py', 'run.py', 'start.py',
                'bot.py')
    for p in priority:
        if p in mod_map:
            return p
    sorted_keys = sorted(mod_map.keys(),
                         key=lambda x: (x.count('/'), len(x), x))
    for p in priority:
        for k in sorted_keys:
            if os.path.basename(k) == p:
                return k
    usable = [k for k in sorted_keys
              if os.path.basename(k) not in ('__init__.py', 'setup.py')]
    return usable[0] if usable else sorted_keys[0]


def _write_data_file(target: str, data: bytes):
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    name_lower = os.path.basename(target).lower()
    ext_lower = os.path.splitext(target)[1].lower()
    if ext_lower in ('.py', '.pyc', '.pyo', '.a9x', '.a9xbd', '.arlock'):
        return
    if (name_lower in _PRESERVE_STATE_NAMES or
            ext_lower in _PRESERVE_STATE_EXTS) and \
            _is_nonempty_state_file(target):
        return
    with open(target, "wb") as f:
        f.write(data)


def _unpack_in_ram(workdir, payload_bytes, orig_name, secret, shield_pwd,
                   app_key, now_ms, mod_map, req_packages, depth=0):
    cur_name = orig_name or "main.py"
    st, cur, cur_name, did_unwrap = _unwrap_layers(
        payload_bytes, cur_name, secret, shield_pwd, app_key, now_ms)
    if st != "OK" or cur is None:
        return (st, "")
    if cur.startswith(b'PK\x03\x04'):
        if depth > 3:
            return ("AUTH_ERROR", "")
        pwd_candidates = [p.encode('utf-8')
                          for p in dict.fromkeys([secret, shield_pwd]) if p]
        pwd_candidates += [None]
        try:
            with zipfile.ZipFile(io.BytesIO(cur)) as zf:
                for info in zf.infolist():
                    if info.is_dir():
                        continue
                    rel = posixpath.normpath(
                        info.filename.replace("\\", "/").lstrip("/"))
                    if (not rel or rel == "." or
                            rel.startswith("__MACOSX/") or
                            rel.startswith("..") or "/../" in rel):
                        continue
                    data = None
                    for cand in pwd_candidates:
                        try:
                            data = zf.read(info, pwd=cand)
                            break
                        except Exception:
                            continue
                    if data is None:
                        return ("AUTH_ERROR", "")
                    st2, dec2, oname2, was_enc2 = _unwrap_layers(
                        data, os.path.basename(rel), secret, shield_pwd,
                        app_key, now_ms)
                    if st2 != "OK" or dec2 is None:
                        return (st2, "")
                    rel_dir = posixpath.dirname(rel)
                    effective_base = os.path.basename(oname2) \
                        if oname2 else os.path.basename(rel)
                    effective_rel = (f"{rel_dir}/{effective_base}"
                                     if rel_dir else effective_base)
                    if dec2.startswith(b'PK\x03\x04') and depth < 3 and \
                            (effective_rel.lower().endswith(".zip") or
                             '.' not in effective_base):
                        sub_st, _ = _unpack_in_ram(
                            workdir=workdir, payload_bytes=dec2,
                            orig_name=effective_base, secret=secret,
                            shield_pwd=shield_pwd, app_key=app_key,
                            now_ms=now_ms, mod_map=mod_map,
                            req_packages=req_packages, depth=depth + 1)
                        if sub_st != "OK":
                            return (sub_st, "")
                        continue
                    lower_eff = effective_rel.lower()
                    if posixpath.basename(lower_eff) == "requirements.txt":
                        req_packages.extend(_parse_requirements_lines(dec2))
                        continue
                    if lower_eff.endswith(('.pyc', '.pyo')):
                        continue
                    was_protected = was_enc2 or rel.lower().endswith(
                        ('.a9x', '.a9xbd', '.arlock'))
                    if _looks_like_python_source(dec2, effective_base,
                                                 was_protected):
                        if dec2.startswith(b'\xef\xbb\xbf'):
                            dec2 = dec2[3:]
                        mod_key = effective_rel \
                            if lower_eff.endswith(".py") \
                            else f"{effective_rel}.py"
                        mod_map[mod_key] = dec2
                    else:
                        _write_data_file(os.path.join(workdir, effective_rel),
                                         dec2)
        except Exception:
            return ("AUTH_ERROR", "")
        return ("OK", _pick_entry_in_ram(mod_map))
    if _looks_like_python_source(cur, cur_name, did_unwrap):
        if cur.startswith(b'\xef\xbb\xbf'):
            cur = cur[3:]
        entry = os.path.basename(cur_name)
        if not entry.lower().endswith(".py"):
            if entry and '.' not in entry:
                entry = f"{entry}.py"
            else:
                entry = "main.py"
        mod_map[entry] = cur
        return ("OK", entry)
    _write_data_file(os.path.join(workdir, os.path.basename(cur_name)), cur)
    return ("NOT_PYTHON", "")


# ------------------------------ execution ----------------------------------
def execute_in_memory(token, workdir, payload_bytes, orig_filename,
                      secret, shield_pwd, app_key_bytes, route_mode,
                      proxy_url, extra_args, sink, extra_pkg_dir=None,
                      pypi_base_url=None):
    """Run a (possibly locked) payload in-memory. Returns 'EXIT:<code>'."""
    global _ACTIVE_SESSION
    _configure_ssl_and_env()
    apply_proxy_env(route_mode, proxy_url)
    raw_bytes = bytes(payload_bytes)
    app_key = bytes(app_key_bytes) if app_key_bytes else b''
    now_ms = int(time.time() * 1000)

    _ensure_nomedia(workdir)
    if extra_pkg_dir:
        _ensure_nomedia(extra_pkg_dir)

    mod_map = {}
    req_packages = []
    st, entry_key = _unpack_in_ram(
        workdir=workdir, payload_bytes=raw_bytes,
        orig_name=orig_filename or "main.py",
        secret=secret or "", shield_pwd=shield_pwd or "",
        app_key=app_key, now_ms=now_ms, mod_map=mod_map,
        req_packages=req_packages)

    if st == "EXPIRED":
        return "EXPIRED:1"
    if st == "AUTH_ERROR":
        return "AUTH_ERROR:1"
    if st != "OK" or not entry_key or entry_key not in mod_map:
        return "ERROR:No runnable Python script found in payload."

    stdin_q = queue.Queue()
    stop_ev = threading.Event()
    sess = _SessionHandle(token=token, stdin_q=stdin_q, stop_ev=stop_ev)
    sess.tid = threading.get_ident()

    io_lock = threading.Lock()
    out_stream = _StreamForwarder(sink, io_lock)
    in_stream = _QueueStdin(stdin_q, stop_ev)

    old_stdout, old_stderr, old_stdin = sys.stdout, sys.stderr, sys.stdin
    old_argv = list(sys.argv)
    old_cwd = os.getcwd()
    old_getpass = getpass.getpass
    old_input = builtins.input
    old_term_size = shutil.get_terminal_size
    old_os_term_size = getattr(os, "get_terminal_size", None)
    old_meta = list(sys.meta_path)
    old_sys_path = list(sys.path)

    entry_dir = posixpath.dirname(entry_key).strip("/")
    ram_finder = _A9xRamModuleFinder(mod_map, workdir, extra_root=entry_dir)
    banner_printed = [False]
    eff_pypi = (pypi_base_url or "").strip() or "https://pypi.org"
    auto_pip_finder = _A9xAutoPipFinder(extra_pkg_dir, eff_pypi, ram_finder,
                                        out_stream, banner_printed) \
        if extra_pkg_dir else None

    with _LOCK:
        global _ACTIVE_SESSION
        _ACTIVE_SESSION = sess

    exit_code = 0
    before_mods = set(sys.modules.keys())
    try:
        os.chdir(workdir)
        if extra_pkg_dir and extra_pkg_dir not in sys.path:
            sys.path.insert(0, extra_pkg_dir)
        sys.path.insert(0, workdir)
        sys.meta_path.insert(0, ram_finder)
        if auto_pip_finder is not None:
            sys.meta_path.append(auto_pip_finder)
        sys.stdout = out_stream
        sys.stderr = out_stream
        sys.stdin = in_stream
        virtual_entry = os.path.join(workdir, entry_key)
        sys.argv = [virtual_entry] + [str(a) for a in (extra_args or [])]

        def _virtual_input(prompt=''):
            if prompt:
                out_stream.write(str(prompt))
                out_stream.flush()
            if stop_ev.is_set():
                raise KeyboardInterrupt("Stopped by user")
            line = in_stream.readline()
            return line.rstrip("\r\n")

        _virtual_getpass = \
            lambda prompt='Password: ', stream=None: _virtual_input(prompt)
        _virtual_term_size = \
            lambda *_a, **_kw: os.terminal_size((80, 24))

        builtins.input = _virtual_input
        getpass.getpass = _virtual_getpass
        shutil.get_terminal_size = _virtual_term_size
        os.get_terminal_size = _virtual_term_size

        try:
            sink.onStarted()
        except Exception:
            pass

        if extra_pkg_dir:
            static_targets = list(req_packages)
            for mod_bytes in mod_map.values():
                static_targets.extend(
                    _extract_top_imports_from_source(
                        mod_bytes.decode("utf-8", errors="ignore")))
            _auto_install_packages(static_targets, extra_pkg_dir, eff_pypi,
                                   ram_finder, out_stream, banner_printed)

        src_text = mod_map[entry_key].decode("utf-8", errors="replace")
        code_obj = compile(src_text, virtual_entry, "exec")

        for attempt in range(4):
            globs = {'__name__': '__main__', '__file__': virtual_entry,
                     '__package__': '', '__builtins__': builtins}
            try:
                exec(code_obj, globs)
                break
            except ModuleNotFoundError as mnfe:
                missing_name = (getattr(mnfe, "name", "") or "").split(
                    ".", 1)[0].strip()
                if extra_pkg_dir and missing_name and attempt < 3 and \
                        not stop_ev.is_set() and \
                        missing_name not in _SKIP_INSTALL_TOP_MODS:
                    added = _auto_install_packages(
                        [missing_name], extra_pkg_dir, eff_pypi, ram_finder,
                        out_stream, banner_printed)
                    if added > 0:
                        sys.modules.pop(missing_name, None)
                        continue
                raise
    except SystemExit as e:
        code = e.code
        exit_code = code if isinstance(code, int) else \
            (code if code is not None else 0) or 0
        if not isinstance(code, int):
            exit_code = 0 if code is None else 1
    except KeyboardInterrupt:
        exit_code = 130
        try:
            out_stream.write("\n[!] Execution stopped.\n")
        except Exception:
            pass
    except Exception:
        exit_code = 1
        try:
            out_stream.write(_sanitize_runtime_text(traceback.format_exc()))
        except Exception:
            pass
    finally:
        with _LOCK:
            if _ACTIVE_SESSION is sess:
                _ACTIVE_SESSION = None
        after_mods = set(sys.modules.keys()) - before_mods
        for mod_name in after_mods:
            mod = sys.modules.get(mod_name)
            if mod is not None and isinstance(
                    getattr(mod, "__loader__", None), _RamLoader):
                sys.modules.pop(mod_name, None)
        sys.meta_path[:] = old_meta
        sys.path[:] = old_sys_path
        sys.stdout, sys.stderr, sys.stdin = old_stdout, old_stderr, old_stdin
        sys.argv = old_argv
        builtins.input = old_input
        getpass.getpass = old_getpass
        shutil.get_terminal_size = old_term_size
        if old_os_term_size is not None:
            os.get_terminal_size = old_os_term_size
        try:
            os.chdir(old_cwd)
        except Exception:
            pass
        mod_map.clear()

    return f"EXIT:{exit_code}"


# --------------------------------- CLI -------------------------------------
def _load_payload(path: str) -> bytes:
    with open(path, 'rb') as f:
        return f.read()


class _PrintSink:
    """CLI sink — writes to the REAL stdout captured before the engine
    replaces sys.stdout (writing to sys.stdout here would deadlock on the
    non-reentrant forwarder lock)."""
    def __init__(self, stream=None):
        self._stream = stream

    def onStarted(self):
        pass

    def onOutput(self, text):
        try:
            if self._stream is not None:
                self._stream.write(text)
                self._stream.flush()
        except Exception:
            pass


def _parse_cli(argv):
    opts = {'secret': None, 'shield': None, 'app_key': None, 'args': [],
            'workdir': None}
    cmd = None
    path = None
    i = 0
    while i < len(argv):
        a = argv[i]
        if cmd is None and a in ('run', 'inspect'):
            cmd = a
        elif path is None and not a.startswith('--'):
            path = a
        elif a == '--secret':
            i += 1
            opts['secret'] = argv[i]
        elif a == '--shield-pwd':
            i += 1
            opts['shield'] = argv[i]
        elif a == '--app-key':
            i += 1
            opts['app_key'] = argv[i]
        elif a == '--workdir':
            i += 1
            opts['workdir'] = argv[i]
        elif a == '--args':
            opts['args'] = list(argv[i + 1:])
            break
        i += 1
    return cmd, path, opts


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv:
        print(__doc__)
        return 2
    cmd, path, opts = _parse_cli(argv)
    if cmd is None or not path:
        print("usage: a9x_local_engine.py run|inspect <payload> "
              "[--secret S] [--shield-pwd P] [--app-key HEX] [--args ...]")
        return 2
    secret = opts['secret'] or os.environ.get('A9X_SECRET') or DEFAULT_PASSWORD
    shield = opts['shield'] or os.environ.get('A9X_SHIELD') or DEFAULT_PASSWORD
    payload = _load_payload(path)

    key_candidates = []
    if opts['app_key']:
        key_candidates.append(bytes.fromhex(opts['app_key']))
    key_candidates.append(hashlib.sha256(secret.encode('utf-8')).digest())
    key_candidates.append(hashlib.sha256(shield.encode('utf-8')).digest())
    key_candidates.append(b'')  # plain / ARLOCK / PYLOCK / STEALTH need no key

    st = dec = oname = None
    used_key = b''
    for cand in key_candidates:
        st, dec, oname, _ = _unwrap_layers(payload, os.path.basename(path),
                                           secret, shield, cand,
                                           int(time.time() * 1000))
        if st == "OK":
            used_key = cand
            break
        if st in ("NOT_A9X", "NOT_ARAPP", "NOT_ARLOCK", "NOT_PYLOCK",
                  "NOT_STEALTH"):
            # format not matched with this key; next candidate
            continue
        break  # AUTH_ERROR / EXPIRED are definitive for this format

    if cmd == 'inspect':
        print(f"status={st} name={oname!r} size={len(dec or b'')} "
              f"app_key={'yes' if used_key else 'no'}")
        return 0 if st == "OK" else 1

    # run
    workdir = opts['workdir'] or os.path.join(
        os.path.dirname(os.path.abspath(path)), '.a9x_run')
    real_stdout = sys.stdout  # capture before execute_in_memory replaces it
    code_ret = execute_in_memory(
        token=0, workdir=workdir, payload_bytes=payload,
        orig_filename=os.path.basename(path), secret=secret,
        shield_pwd=shield, app_key_bytes=used_key, route_mode='DIRECT_ASIA',
        proxy_url='', extra_args=opts['args'], sink=_PrintSink(real_stdout),
        extra_pkg_dir=workdir, pypi_base_url='https://pypi.org')
    print(code_ret)
    try:
        return int(code_ret.split(':', 1)[1])
    except Exception:
        return 1


if __name__ == '__main__':
    sys.exit(main())
