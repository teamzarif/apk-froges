# DZ GUILD BOT — Android Controller

Native Android Jetpack Compose application embedding the Python 3.11 backend via **Chaquopy (`com.chaquo.python` 17.2.0)** with zero Termux, root, or external VPS requirements.

## 1. Backend Source Analysis

Bundled backend (DZ series, `app/src/main/assets/backend/`):
- **Primary Entry Point**: `app.py` — plain-Python launcher that exposes `async def main()`: on START it runs a **terminal setup wizard** (STEP 1 Region select: `1. Bangladesh(BD)` / `2. India(IN)`; STEP 2 Account step: `1. 1 Squad` / `2. 2 Squad` / `3. Use Existing Accounts (N found / not found)`; STEP 3 Guild Clan ID), creates guest squads via `guest_generator.py`, persists them as `teams/` squad files and starts the account workers; afterward a **terminal command loop** takes over, so every operation (status, accounts, teams, logs, pause/resume, engine tuning, portal users/coupons/notices, re-running setup) is driven from the app console. The command loop also accepts **numeric quick keys** matching the WebView quick chips: `1` = setup (squad), `2` = add accounts (region → count → clan → generate → start), `3` = status, `4` = pause all, `5` = resume all, `6` = stop bots (cancel workers, console stays on), `0` = exit. Importing it as a module is side-effect free until `main()` is awaited. (Previously distributed as a PYCRYPT `DZ-SHIELD v5.0` self-decrypting blob — the shield's machine-fingerprint anti-tamper tripped its `chr()` tripwire inside the Android runtime and crashed the self-test, so the decrypted sources are committed directly. The backend's embedded aiohttp web portal/admin panel was removed; the WebView UI itself was later replaced with the new `assets/index.html` "DZ Guild Bot — Obsidian Prime" interface.)
- **Entry Adapter**: `main.py` — thin adapter for the Android bridge: exposes async `main()` delegating to `app.main()` and `run_selftest()` (imports the whole module graph, returns 0 on success). `android_bridge.py` imports `main` and awaits `main()` on its own cancellable event loop.
- **Core Engine**: `br_engine.py` — UDP match engine module (imports `aiohttp`, `httpx`, `requests`, `pycryptodome`, `google.protobuf`, `urllib3`; multiprocessing-safe: imported but never forked).
- **Guest Account Generator**: `guest_generator.py` — creates Free Fire guest accounts (default squads of 4, DZ prefix). **Unlimited-retry guarantee**: a slot is only "done" when its account is 100% created; every failed slot is retried forever with escalating backoff (6s → 45s, 429 rate-limit friendly) plus unlimited top-up rounds, and `generate_batch` only returns when 100% of the requested accounts exist (4/4) — squads never come up short. The wizard, `add accounts` flow and app generation all retry whole waves until complete as well.
- **Protobuf & Message Definitions**: `message_ids.py`, `DZFF_pb2.py`, `DZTeam_pb2.py`, `StartMatch_pb2.py`, `infoClan_pb2.py`, `reqClan_pb2.py`, `thunderFF_pb2.py` (gencode `Protobuf Python Version: 7.35.1`; `DZ_X.py`/`DZ_XT.py` are backward-compatibility aliases).
- **Data Files**: `users.json` (default operator accounts) and the preserved config files below.

### Interactive I/O & Persistence Adaptations
- **Input Hook**: `android_bridge.py` replaces `builtins.input` with a queue-backed provider for the active backend session, so commands typed in the WebView command bar feed the backend's terminal command loop (`help`, `status`, `accounts`, `pause all`, `engine set ...`, `exit`, numeric quick keys, ...) and any interactive prompt (wizard steps included), all without a console window.
- **Scoped Output Bridge**: `app/src/main/python/android_bridge.py` installs a thread-safe stream tee only while the backend runtime session is active, parses ANSI colors (`\033[...]`) into `INFO` / `SUCCESS` / `WARNING` / `ERROR` / `SYSTEM` log levels, and forwards real Python stdout/stderr to Kotlin.
- **App-Private Writable Storage**: Backend scripts are synced into `context.filesDir/backend/` (preserving existing non-empty `cli_settings.json`, `accounts.json`, `token_cache.json`, `devices.json`, `clan_state.json`, `glory.json`, and `teams/`), ensuring `app.py` and `br_engine.py` can read/write team and config files without broad storage permissions.

## 2. Chaquopy Runtime & Dependency Notes

- **Embedded Python**: Python `3.11` (`abiFilters += ["arm64-v8a", "armeabi-v7a", "x86_64"]`).
- **Pre-bundled Packages**: All packages from `requirements.txt` are bundled into the APK via Chaquopy `pip { install(...) }`:
  - `aiohttp==3.10.10` and `pycryptodome==3.21.0` use Chaquopy's prebuilt Android `cp311` native wheels (`aiohttp==3.9.5` and `pycryptodome==3.20.0` do not have `cp311` native Android wheels in Chaquopy's wheel index; API compatibility with `br_engine.py` is preserved).
  - `httpx==0.27.0`, `requests==2.31.0`, `protobuf==7.35.1` (pure-Python wheel; exact match for the `*_pb2.py` gencode version check), `protobuf-decoder==0.3.0`, `colorama==0.4.6`, `google-play-scraper==1.2.4`, `urllib3==2.2.1`, `certifi`.
- **First-Time Verification & Recovery**: On first `START`, `DependencyInstaller` verifies the runtime, syncs files, checks `requirements.txt` via `importlib.metadata` and imports (dist-name → import-name overrides for `pycryptodome` → `Crypto` and `protobuf` → `google.protobuf`), installs any missing pure-Python wheel from PyPI if needed, compiles `.py` files, runs `main.run_selftest()`, and caches completion in Jetpack DataStore.

## 3. Android Architecture

- `com.example.DzGuildApplication` & `AppContainer` — Single shared runtime container + `onTrimMemory` low-memory observer.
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
