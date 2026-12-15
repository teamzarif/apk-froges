package com.example.backend

import android.os.SystemClock
import com.example.data.SettingsRepository
import kotlinx.coroutines.sync.Mutex
import kotlinx.coroutines.sync.withLock

class CommandManager(
  private val runtimeManager: PythonRuntimeManager,
  private val settingsRepository: SettingsRepository,
  private val logManager: BackendLogManager,
) {
  private val sendMutex = Mutex()
  private var lastSubmittedText: String? = null
  private var lastSubmittedAtMs: Long = 0L

  suspend fun submitCommand(
    rawInput: String,
    currentStatus: BackendStatus,
    promptState: PromptState,
  ): SimpleOpResult {
    val canAcceptInput =
      currentStatus == BackendStatus.RUNNING ||
        (currentStatus == BackendStatus.STARTING && promptState.awaitingInput)

    if (!canAcceptInput) {
      val err = "Cannot send command while backend is ${currentStatus.label}."
      logManager.append(LogLevel.WARNING, err, "command")
      return SimpleOpResult(ok = false, error = err)
    }

    val normalized = rawInput.trimEnd('\r', '\n')
    // Allow blank submission ONLY when an interactive backend prompt explicitly accepts Enter (e.g. skip/cancel)
    if (normalized.isEmpty() && !promptState.awaitingInput) {
      return SimpleOpResult(ok = false, error = "Enter a command first.")
    }

    return sendMutex.withLock {
      val now = SystemClock.elapsedRealtime()
      if (normalized.isNotEmpty() && normalized == lastSubmittedText && (now - lastSubmittedAtMs) < 350L) {
        return@withLock SimpleOpResult(ok = false, error = "Duplicate rapid submission ignored.")
      }
      lastSubmittedText = normalized
      lastSubmittedAtMs = now

      val result = runtimeManager.getBridge().sendCommand(normalized)
      if (!result.ok) {
        logManager.append(LogLevel.ERROR, "Command delivery failed: ${result.error}", "command")
      } else if (normalized.isNotEmpty()) {
        settingsRepository.recordCommand(normalized)
      }
      result
    }
  }
}
