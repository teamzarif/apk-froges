package com.example.backend

import android.content.Context
import android.content.Intent
import android.os.Build
import androidx.core.content.ContextCompat
import com.example.data.AppSettings
import com.example.data.SettingsRepository
import com.example.service.BackendForegroundService
import java.io.OutputStream
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.launch
import kotlinx.coroutines.sync.Mutex
import kotlinx.coroutines.sync.withLock
import kotlinx.coroutines.withContext

class BackendController(
  private val context: Context,
  private val runtimeManager: PythonRuntimeManager,
  private val dependencyInstaller: DependencyInstaller,
  private val commandManager: CommandManager,
  private val backendRepository: BackendRepository,
  private val settingsRepository: SettingsRepository,
  private val logManager: BackendLogManager,
  private val serviceController: ServiceControlBridge = AndroidServiceControlBridge(context),
  private val wakeLockManager: WakeLockManager = WakeLockManager(context),
  private val ioDispatcher: kotlinx.coroutines.CoroutineDispatcher = Dispatchers.IO,
  mainDispatcher: kotlinx.coroutines.CoroutineDispatcher = Dispatchers.Main.immediate,
) {
  interface ServiceControlBridge {
    fun startForeground(statusText: String)
    fun updateNotification(statusText: String)
    fun stopForeground()
  }

  private val scope = CoroutineScope(SupervisorJob() + mainDispatcher)
  private val lifecycleMutex = Mutex()

  private val _status = MutableStateFlow(BackendStatus.IDLE)
  val status: StateFlow<BackendStatus> = _status.asStateFlow()

  private val _runtimeInfo = MutableStateFlow(RuntimeInfo())
  val runtimeInfo: StateFlow<RuntimeInfo> = _runtimeInfo.asStateFlow()

  private val _promptState = MutableStateFlow(PromptState())
  val promptState: StateFlow<PromptState> = _promptState.asStateFlow()

  private val _dataSummary = MutableStateFlow(BackendDataSummary())
  val dataSummary: StateFlow<BackendDataSummary> = _dataSummary.asStateFlow()

  private val _lastError = MutableStateFlow("")
  val lastError: StateFlow<String> = _lastError.asStateFlow()

  private val _startedAtMs = MutableStateFlow<Long?>(null)
  val startedAtMs: StateFlow<Long?> = _startedAtMs.asStateFlow()

  val isWakeLockHeld: StateFlow<Boolean> = wakeLockManager.isHeld
  val logs: StateFlow<List<ConsoleLogEntry>> = logManager.logs
  val installProgress: StateFlow<InstallProgress> = dependencyInstaller.installProgress
  val dependencies: StateFlow<List<DependencyStatus>> = dependencyInstaller.dependencies
  val settingsFlow = settingsRepository.settingsFlow

  init {
    scope.launch(ioDispatcher) {
      val settings = settingsRepository.getSnapshot()
      logManager.persistToFile = settings.persistRuntimeLogs
      _lastError.value = settings.lastError
      _dataSummary.value = backendRepository.readDataSummary()
      if (settings.setupCompleted && _status.value == BackendStatus.IDLE) {
        val verify = dependencyInstaller.verifyDependencies(runSelfTest = false)
        if (verify.success) {
          _status.value = BackendStatus.READY
          _runtimeInfo.value = runtimeManager.initializeRuntime()
          logManager.append(LogLevel.INFO, "Cached Python environment ready. Press START to launch.", "system")
        } else {
          settingsRepository.setSetupCompleted(false)
          logManager.append(
            LogLevel.WARNING,
            "Cached setup requires verification (${verify.errorMessage}). Press START to install/repair.",
            "system",
          )
        }
      } else {
        logManager.append(
          LogLevel.INFO,
          "DZ GUILD BOT initialized. Press START to verify runtime & launch backend.",
          "system",
        )
      }
    }
  }

  fun getBackendStatus(): StateFlow<BackendStatus> = status

  suspend fun installDependencies(): VerificationReport {
    return lifecycleMutex.withLock {
      if (_status.value == BackendStatus.RUNNING || _status.value == BackendStatus.STARTING) {
        return@withLock VerificationReport(
          success = false,
          errorMessage = "Stop the running backend before installing or repairing dependencies.",
        )
      }
      _status.value = BackendStatus.INSTALLING
      val result = dependencyInstaller.installAndVerifyFirstTime(forceRepair = true)
      if (result.success) {
        _runtimeInfo.value = runtimeManager.initializeRuntime()
        _lastError.value = ""
        settingsRepository.setLastError("")
        _status.value = BackendStatus.READY
      } else {
        _lastError.value = result.errorMessage
        settingsRepository.setLastError(result.errorMessage)
        _status.value = BackendStatus.ERROR
      }
      refreshDataSummary()
      result
    }
  }

  suspend fun verifyDependencies(): VerificationReport {
    val report = dependencyInstaller.verifyDependencies(runSelfTest = false)
    if (report.success) {
      _runtimeInfo.value = runtimeManager.initializeRuntime()
    }
    refreshDataSummary()
    return report
  }

  suspend fun startBackend() {
    lifecycleMutex.withLock {
      val current = _status.value
      if (current == BackendStatus.INSTALLING ||
        current == BackendStatus.STARTING ||
        current == BackendStatus.RUNNING ||
        current == BackendStatus.STOPPING
      ) {
        logManager.append(
          LogLevel.WARNING,
          "Start ignored: backend is currently ${current.label}.",
          "controller",
        )
        return
      }

      if (backendRepository.isLowMemory()) {
        // Suppress low memory terminal warning as requested
      }

      val settings = settingsRepository.getSnapshot()
      val needsSetup = !settings.setupCompleted || settings.setupVersion < SettingsRepository.CURRENT_SETUP_VERSION

      if (needsSetup) {
        _status.value = BackendStatus.INSTALLING
        logManager.append(LogLevel.SYSTEM, "First-time setup initiated...", "controller")
        val installResult = dependencyInstaller.installAndVerifyFirstTime(forceRepair = false)
        if (!installResult.success) {
          _lastError.value = installResult.errorMessage
          settingsRepository.setLastError(installResult.errorMessage)
          _status.value = BackendStatus.ERROR
          logManager.append(LogLevel.ERROR, "Setup failed: ${installResult.errorMessage}", "controller")
          return
        }
        _status.value = BackendStatus.READY
      } else {
        // Fast verification without reinstalling packages on subsequent launches
        val quickVerify = dependencyInstaller.verifyDependencies(runSelfTest = false)
        if (!quickVerify.success) {
          logManager.append(
            LogLevel.WARNING,
            "Missing or damaged module detected: ${quickVerify.errorMessage}. Attempting recovery...",
            "controller",
          )
          _status.value = BackendStatus.INSTALLING
          val recovered = dependencyInstaller.installAndVerifyFirstTime(forceRepair = true)
          if (!recovered.success) {
            _lastError.value = recovered.errorMessage
            settingsRepository.setLastError(recovered.errorMessage)
            _status.value = BackendStatus.ERROR
            return
          }
        }
      }

      _status.value = BackendStatus.STARTING
      _lastError.value = ""
      settingsRepository.setLastError("")
      _promptState.value = PromptState()

      try {
        val info = runtimeManager.initializeRuntime()
        _runtimeInfo.value = info
        wakeLockManager.acquire()
        serviceController.startForeground("Starting Python backend...")

        val workDir = backendRepository.backendDir.absolutePath
        val siteDir = backendRepository.sitePackagesDir.absolutePath
        logManager.append(LogLevel.SYSTEM, "Launching encrypted backend entry point: main.py", "controller")

        val startOp =
          runtimeManager.getBridge().startBackend(
            workingDir = workDir,
            sitePackagesDir = siteDir,
            logCallback =
              object : PythonLogCallback {
                override fun onLog(level: String, message: String, source: String) {
                  val mapped =
                    when (level.uppercase()) {
                      "SUCCESS", "OK" -> LogLevel.SUCCESS
                      "WARNING", "WARN" -> LogLevel.WARNING
                      "ERROR", "ERR" -> LogLevel.ERROR
                      "SYSTEM", "SYS" -> LogLevel.SYSTEM
                      else -> LogLevel.INFO
                    }
                  logManager.append(mapped, message, source)
                }
              },
            stateCallback =
              object : PythonStateCallback {
                override fun onStateChanged(status: String, detail: String) {
                  scope.launch {
                    handlePythonStateEvent(status, detail)
                  }
                }
              },
            promptCallback =
              object : PythonPromptCallback {
                override fun onPromptChanged(awaiting: Boolean, prompt: String) {
                  _promptState.value = PromptState(awaitingInput = awaiting, promptText = prompt)
                  if (awaiting) {
                    logManager.clear()
                  }
                }
              },
          )

        if (!startOp.ok) {
          _lastError.value = startOp.error
          settingsRepository.setLastError(startOp.error)
          _status.value = BackendStatus.ERROR
          serviceController.stopForeground()
          logManager.append(LogLevel.ERROR, "Failed to start backend: ${startOp.error}", "controller")
        }
      } catch (e: Exception) {
        val msg = "Startup exception: ${e.message ?: e::class.java.simpleName}"
        _lastError.value = msg
        settingsRepository.setLastError(msg)
        _status.value = BackendStatus.ERROR
        serviceController.stopForeground()
        logManager.append(LogLevel.ERROR, msg, "controller")
      }
      refreshDataSummary()
    }
  }

  suspend fun stopBackend() {
    lifecycleMutex.withLock {
      stopBackendInternal()
    }
  }

  private suspend fun stopBackendInternal(): Boolean {
    val current = _status.value
    if (current == BackendStatus.IDLE || current == BackendStatus.READY || current == BackendStatus.STOPPED) {
      logManager.append(LogLevel.INFO, "Backend is already stopped.", "controller")
      serviceController.stopForeground()
      return true
    }
    if (current == BackendStatus.STOPPING) {
      logManager.append(LogLevel.WARNING, "Shutdown already in progress.", "controller")
      return false
    }

    _status.value = BackendStatus.STOPPING
    _promptState.value = PromptState(awaitingInput = false, promptText = "")
    serviceController.updateNotification("Stopping backend...")
    logManager.append(LogLevel.WARNING, "Initiating graceful backend shutdown...", "controller")

    return try {
      val stopResult = runtimeManager.getBridge().stopBackend(timeoutSec = 8.0)
      wakeLockManager.release()
      _startedAtMs.value = null
      serviceController.stopForeground()
      refreshDataSummary()

      if (stopResult.stopped && stopResult.orphanTasks == 0) {
        _status.value = BackendStatus.STOPPED
        logManager.append(LogLevel.SUCCESS, stopResult.message, "controller")
        true
      } else {
        val err = stopResult.message.ifBlank { "Backend shutdown timed out" }
        _lastError.value = err
        settingsRepository.setLastError(err)
        _status.value = BackendStatus.ERROR
        logManager.append(LogLevel.ERROR, err, "controller")
        false
      }
    } catch (e: Exception) {
      serviceController.stopForeground()
      val err = "Shutdown error: ${e.message ?: e::class.java.simpleName}"
      _lastError.value = err
      settingsRepository.setLastError(err)
      _status.value = BackendStatus.ERROR
      logManager.append(LogLevel.ERROR, err, "controller")
      false
    }
  }

  suspend fun restartBackend() {
    lifecycleMutex.withLock {
      logManager.append(LogLevel.SYSTEM, "Restarting backend gracefully...", "controller")
      val current = _status.value
      if (current == BackendStatus.RUNNING || current == BackendStatus.STARTING || current == BackendStatus.ERROR) {
        val stopped = stopBackendInternal()
        if (!stopped && _status.value == BackendStatus.ERROR) {
          logManager.append(LogLevel.WARNING, "Proceeding with fresh reinitialization after error state.", "controller")
        }
      }
    }
    startBackend()
  }

  suspend fun sendCommand(command: String): SimpleOpResult {
    val res = commandManager.submitCommand(command, _status.value, _promptState.value)
    refreshDataSummary()
    return res
  }

  fun clearLogs() {
    logManager.clear()
    logManager.append(LogLevel.SYSTEM, "Console buffer cleared.", "system")
  }

  suspend fun resetConfiguration() {
    if (_status.value == BackendStatus.RUNNING || _status.value == BackendStatus.STARTING) {
      stopBackend()
    }
    settingsRepository.resetConfiguration()
    _lastError.value = ""
    _status.value = BackendStatus.IDLE
    logManager.append(
      LogLevel.WARNING,
      "App configuration reset. Saved backend teams and account data were preserved.",
      "settings",
    )
  }

  suspend fun removeExistingAccounts() {
    if (_status.value == BackendStatus.RUNNING || _status.value == BackendStatus.STARTING) {
      stopBackend()
    }
    val count = withContext(ioDispatcher) { backendRepository.removeExistingAccounts() }
    refreshDataSummary()
    logManager.clear()
    logManager.append(LogLevel.SUCCESS, "Cleared all existing accounts and saved teams ($count files removed).", "system")
  }

  suspend fun setAutoScroll(enabled: Boolean) {
    settingsRepository.setAutoScrollConsole(enabled)
  }

  suspend fun setPersistLogs(enabled: Boolean) {
    logManager.persistToFile = enabled
    settingsRepository.setPersistRuntimeLogs(enabled)
  }

  suspend fun exportDiagnosticsText(): String {
    refreshDataSummary()
    return logManager.buildDiagnosticReport(
      status = _status.value,
      runtimeInfo = _runtimeInfo.value,
      dependencies = dependencyInstaller.dependencies.value,
      dataSummary = _dataSummary.value,
      lastError = _lastError.value,
    )
  }

  suspend fun exportBackupZip(outputStream: OutputStream): Int =
    withContext(ioDispatcher) {
      backendRepository.exportBackupZip(outputStream)
    }

  fun onLowMemoryTrim(level: Int) {
    // Suppressed per user request
  }

  fun toggleWakeLock(): Boolean {
    val held = wakeLockManager.toggle()
    logManager.append(
      if (held) LogLevel.SUCCESS else LogLevel.WARNING,
      if (held) "CPU WakeLock acquired (PARTIAL_WAKE_LOCK)." else "CPU WakeLock released.",
      "power",
    )
    val isActiveBackend =
      _status.value == BackendStatus.RUNNING || _status.value == BackendStatus.STARTING
    if (isActiveBackend) {
      serviceController.updateNotification(
        if (_status.value == BackendStatus.RUNNING) "Backend is running" else "Starting Python backend..."
      )
    } else if (held) {
      serviceController.startForeground("CPU WakeLock active")
    } else {
      serviceController.stopForeground()
    }
    return held
  }

  fun releaseWakeLock() {
    if (wakeLockManager.isHeld.value) {
      wakeLockManager.release()
      logManager.append(LogLevel.INFO, "CPU WakeLock released.", "power")
      val isActiveBackend =
        _status.value == BackendStatus.RUNNING || _status.value == BackendStatus.STARTING
      if (isActiveBackend) {
        serviceController.updateNotification(
          if (_status.value == BackendStatus.RUNNING) "Backend is running" else "Starting Python backend..."
        )
      }
    }
  }

  fun formatLogsForClipboard(): String = logManager.formatAllForCopy()

  fun shutdownForTest() {
    wakeLockManager.release()
    kotlinx.coroutines.CoroutineScope(scope.coroutineContext).let {
      (scope.coroutineContext[kotlinx.coroutines.Job])?.cancel()
    }
  }

  private suspend fun handlePythonStateEvent(statusStr: String, detail: String) {
    when (statusStr.uppercase()) {
      "RUNNING" -> {
        _status.value = BackendStatus.RUNNING
        if (_startedAtMs.value == null) _startedAtMs.value = System.currentTimeMillis()
        serviceController.updateNotification("Backend is running")
        logManager.append(LogLevel.SUCCESS, detail.ifBlank { "Backend running." }, "runtime")
      }
      "STOPPED" -> {
        _promptState.value = PromptState()
        _startedAtMs.value = null
        wakeLockManager.release()
        serviceController.stopForeground()
        if (_status.value != BackendStatus.STOPPED && _status.value != BackendStatus.ERROR) {
          _status.value = BackendStatus.STOPPED
        }
        logManager.append(LogLevel.WARNING, detail.ifBlank { "Backend stopped." }, "runtime")
      }
      "ERROR" -> {
        _promptState.value = PromptState()
        _startedAtMs.value = null
        wakeLockManager.release()
        serviceController.stopForeground()
        _lastError.value = detail
        settingsRepository.setLastError(detail)
        _status.value = BackendStatus.ERROR
        logManager.append(LogLevel.ERROR, "Backend crashed/errored: $detail", "runtime")
      }
    }
    refreshDataSummary()
  }

  private fun refreshDataSummary() {
    scope.launch(ioDispatcher) {
      _dataSummary.value = backendRepository.readDataSummary()
    }
  }

  class AndroidServiceControlBridge(private val context: Context) : ServiceControlBridge {
    override fun startForeground(statusText: String) {
      try {
        val intent =
          Intent(context, BackendForegroundService::class.java).apply {
            action = BackendForegroundService.ACTION_START_OR_UPDATE
            putExtra(BackendForegroundService.EXTRA_STATUS_TEXT, statusText)
          }
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
          ContextCompat.startForegroundService(context, intent)
        } else {
          context.startService(intent)
        }
      } catch (_: Exception) {
        // Fallback if OS temporarily restricts background FGS start
      }
    }

    override fun updateNotification(statusText: String) {
      startForeground(statusText)
    }

    override fun stopForeground() {
      try {
        val intent =
          Intent(context, BackendForegroundService::class.java).apply {
            action = BackendForegroundService.ACTION_STOP_SERVICE_ONLY
          }
        context.startService(intent)
      } catch (_: Exception) {
        try {
          context.stopService(Intent(context, BackendForegroundService::class.java))
        } catch (_: Exception) {}
      }
    }
  }
}
