# ARIYAN GLORY PRO — Android Controller

Native Android Jetpack Compose application embedding the Python 3.11 backend via **Chaquopy (`com.chaquo.python` 17.2.0)** with zero Termux, root, or external VPS requirements.

## 1. Backend Source Analysis

Inspected archive contents:
- **Primary Entry Point**: `cli.py` (interactive `asyncio` CLI driving `br_engine.py`, implementing `CLIState`, `menu_loop()`, `ainput()`, `run_selftest()`, and `./teams/group_*.json` + `cli_settings.json` persistence).
- **Core Engine**: `br_engine.py` (uses `aiohttp`, `httpx`, `requests`, `pycryptodome`, `google.protobuf`, `protobuf-decoder`, `google-play-scraper`, `urllib3`, `certifi`, and bundles inline protobuf modules).
- **Auxiliary Tooling**: `a9x_local_engine.py` (standalone payload unpacker/runner—preserved alongside the engine, not launched simultaneously).
- **Protobuf & Message Definitions**: `message_ids.py`, `protobuf_patch.py`, `DZFF_pb2.py`, `DZTeam_pb2.py`, `StartMatch_pb2.py`, `infoClan_pb2.py`, `reqClan_pb2.py`, `thunderFF_pb2.py`.

### Interactive I/O & Persistence Adaptations
- **`cli.py` `ainput()` Hook**: Added an injectable `android_input_provider` in `cli.py` (`set_android_input_provider(...)`) while keeping standard `loop.run_in_executor(None, input, prompt)` intact when run outside Android.
- **Scoped Output Bridge**: `app/src/main/python/android_bridge.py` installs a thread-safe stream tee only while the backend runtime session is active, parses ANSI colors (`\033[...]`) into `INFO` / `SUCCESS` / `WARNING` / `ERROR` / `SYSTEM` log levels, and forwards real Python stdout/stderr to Kotlin.
- **App-Private Writable Storage**: Backend scripts are synced into `context.filesDir/backend/` (preserving existing non-empty `cli_settings.json`, `accounts.json`, `token_cache.json`, `devices.json`, `clan_state.json`, `glory.json`, and `teams/`), ensuring `cli.py` and `br_engine.py` can read/write team and config files without broad storage permissions.

## 2. Chaquopy Runtime & Dependency Notes

- **Embedded Python**: Python `3.11` (`abiFilters += ["arm64-v8a", "x86_64"]`).
- **Pre-bundled Packages**: All packages from `requirements.txt` are bundled into the APK via Chaquopy `pip { install(...) }`:
  - `aiohttp==3.10.10` and `pycryptodome==3.21.0` use Chaquopy's prebuilt Android `cp311` native wheels (`aiohttp==3.9.5` and `pycryptodome==3.20.0` do not have `cp311` native Android wheels in Chaquopy's wheel index; API compatibility with `br_engine.py` is preserved).
  - `httpx==0.27.0`, `requests==2.31.0`, `protobuf==4.25.3`, `protobuf-decoder==0.3.0`, `colorama==0.4.6`, `google-play-scraper==1.2.4`, `urllib3==2.2.1`, `certifi`.
- **First-Time Verification & Recovery**: On first `START`, `DependencyInstaller` verifies the runtime, syncs files, checks `requirements.txt` via `importlib.metadata` and imports, installs any missing pure-Python wheel from PyPI if needed, compiles `.py` files, runs `cli.run_selftest()`, and caches completion in Jetpack DataStore.

## 3. Android Architecture

- `com.example.AriyanGloryApplication` & `AppContainer` — Single shared runtime container + `onTrimMemory` low-memory observer.
- `com.example.backend.PythonRuntimeManager` — `PythonBridge` abstraction + `ChaquopyPythonBridge`.
- `com.example.backend.DependencyInstaller` — 10-step verification, pure-Python PyPI fallback installer, and non-destructive repair.
- `com.example.backend.BackendController` — Lifecycle state machine (`IDLE`, `INSTALLING`, `READY`, `STARTING`, `RUNNING`, `STOPPING`, `STOPPED`, `ERROR`), `Mutex` concurrency guards, graceful shutdown & restart.
- `com.example.backend.CommandManager` — Interactive prompt input delivery, duplicate-tap debounce, and persisted command history.
- `com.example.backend.BackendLogManager` — Thread-safe 1,200-line console buffer, credential redaction, file rotation, and diagnostic report builder.
- `com.example.service.BackendForegroundService` — `dataSync` foreground service with persistent notification and direct `STOP` action.
- `com.example.ui.*` — Jetpack Compose Material 3 cyber-terminal UI (`ConsoleScreen`, `SettingsScreen`, `CyberHeader`, `LiveConsolePanel`, `FloatingA9XWidget`, `LifecycleControlsRow`, `CommandInputBar`).

## 4. Building & Installing APKs

```bash
# Build Debug APK
./gradlew :app:assembleDebug
# Output: app/build/outputs/apk/debug/app-debug.apk

# Build Release APK (requires KEYSTORE_PATH, STORE_PASSWORD, KEY_PASSWORD env vars)
./gradlew :app:assembleRelease
# Output: app/build/outputs/apk/release/app-release.apk

# Run JVM + Robolectric tests
./gradlew :app:testDebugUnitTest
```
