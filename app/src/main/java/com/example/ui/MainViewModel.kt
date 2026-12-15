package com.example.ui

import androidx.lifecycle.ViewModel
import androidx.lifecycle.ViewModelProvider
import androidx.lifecycle.viewModelScope
import com.example.backend.BackendController
import com.example.backend.BackendDataSummary
import com.example.backend.BackendStatus
import com.example.backend.ConsoleLogEntry
import com.example.backend.DependencyStatus
import com.example.backend.InstallProgress
import com.example.backend.PromptState
import com.example.backend.RuntimeInfo
import com.example.data.AppSettings
import java.io.OutputStream
import kotlinx.coroutines.flow.MutableSharedFlow
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharedFlow
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asSharedFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch

class MainViewModel(private val controller: BackendController) : ViewModel() {

  val status: StateFlow<BackendStatus> = controller.status
  val logs: StateFlow<List<ConsoleLogEntry>> = controller.logs
  val installProgress: StateFlow<InstallProgress> = controller.installProgress
  val dependencies: StateFlow<List<DependencyStatus>> = controller.dependencies
  val runtimeInfo: StateFlow<RuntimeInfo> = controller.runtimeInfo
  val promptState: StateFlow<PromptState> = controller.promptState
  val dataSummary: StateFlow<BackendDataSummary> = controller.dataSummary
  val lastError: StateFlow<String> = controller.lastError
  val isWakeLockHeld: StateFlow<Boolean> = controller.isWakeLockHeld
  val startedAtMs: StateFlow<Long?> = controller.startedAtMs

  val settings: StateFlow<AppSettings> =
    controller.settingsFlow.stateIn(
      scope = viewModelScope,
      started = SharingStarted.WhileSubscribed(5_000),
      initialValue = AppSettings(),
    )

  private val _commandInput = MutableStateFlow("")
  val commandInput: StateFlow<String> = _commandInput.asStateFlow()

  private val _uiMessages = MutableSharedFlow<String>(extraBufferCapacity = 8)
  val uiMessages: SharedFlow<String> = _uiMessages.asSharedFlow()

  private var historyCursor = -1

  fun onToggleWakeLock() {
    val held = controller.toggleWakeLock()
    _uiMessages.tryEmit(if (held) "CPU WakeLock acquired." else "CPU WakeLock released.")
  }

  fun onCommandInputChange(text: String) {
    _commandInput.value = text
    historyCursor = -1
  }

  fun onStartClicked() {
    viewModelScope.launch {
      controller.startBackend()
    }
  }

  fun onStopClicked() {
    viewModelScope.launch {
      controller.stopBackend()
    }
  }

  fun onRestartClicked() {
    viewModelScope.launch {
      controller.restartBackend()
    }
  }

  fun onSendCommand() {
    val raw = _commandInput.value
    viewModelScope.launch {
      val result = controller.sendCommand(raw)
      if (result.ok) {
        _commandInput.value = ""
        historyCursor = -1
      } else if (result.error.isNotBlank()) {
        _uiMessages.tryEmit(result.error)
      }
    }
  }

  fun onQuickCommand(command: String) {
    viewModelScope.launch {
      val result = controller.sendCommand(command)
      if (!result.ok && result.error.isNotBlank()) {
        _uiMessages.tryEmit(result.error)
      }
    }
  }

  fun onHistoryPrevious() {
    val history = settings.value.commandHistory
    if (history.isEmpty()) return
    val nextIdx = (historyCursor + 1).coerceAtMost(history.lastIndex)
    historyCursor = nextIdx
    _commandInput.value = history[nextIdx]
  }

  fun onHistoryNext() {
    val history = settings.value.commandHistory
    if (history.isEmpty() || historyCursor <= 0) {
      historyCursor = -1
      _commandInput.value = ""
      return
    }
    historyCursor -= 1
    _commandInput.value = history[historyCursor]
  }

  fun onClearLogs() {
    controller.clearLogs()
  }

  fun getLogsForCopy(): String = controller.formatLogsForClipboard()

  fun onRepairDependencies() {
    viewModelScope.launch {
      val report = controller.installDependencies()
      if (report.success) {
        _uiMessages.tryEmit("Dependencies and backend sources verified.")
      } else {
        _uiMessages.tryEmit("Repair failed: ${report.errorMessage}")
      }
    }
  }

  fun onVerifyDependencies() {
    viewModelScope.launch {
      val report = controller.verifyDependencies()
      _uiMessages.tryEmit(
        if (report.success) "All dependencies verified." else report.errorMessage
      )
    }
  }

  fun removeExistingAccounts() {
    viewModelScope.launch {
      controller.removeExistingAccounts()
      _uiMessages.tryEmit("Existing accounts and teams removed.")
    }
  }

  fun onResetConfiguration() {
    viewModelScope.launch {
      controller.resetConfiguration()
      _uiMessages.tryEmit("Configuration reset. Saved teams preserved.")
    }
  }

  fun onToggleAutoScroll(enabled: Boolean) {
    viewModelScope.launch { controller.setAutoScroll(enabled) }
  }

  fun onTogglePersistLogs(enabled: Boolean) {
    viewModelScope.launch { controller.setPersistLogs(enabled) }
  }

  suspend fun buildDiagnosticReport(): String = controller.exportDiagnosticsText()

  suspend fun writeBackupZip(outputStream: OutputStream): Int =
    controller.exportBackupZip(outputStream)

  fun notifyMessage(msg: String) {
    _uiMessages.tryEmit(msg)
  }

  class Factory(private val controller: BackendController) : ViewModelProvider.Factory {
    @Suppress("UNCHECKED_CAST")
    override fun <T : ViewModel> create(modelClass: Class<T>): T {
      return MainViewModel(controller) as T
    }
  }
}
