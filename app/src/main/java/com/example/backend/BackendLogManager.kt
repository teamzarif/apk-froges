package com.example.backend

import java.io.File
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale
import java.util.concurrent.atomic.AtomicLong
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update

class BackendLogManager(private val logFileProvider: () -> File) {

  private val idGen = AtomicLong(0L)
  private val timeFormat = ThreadLocal.withInitial {
    SimpleDateFormat("HH:mm:ss", Locale.US)
  }

  private val _logs = MutableStateFlow<List<ConsoleLogEntry>>(emptyList())
  val logs: StateFlow<List<ConsoleLogEntry>> = _logs.asStateFlow()

  @Volatile var persistToFile: Boolean = false

  private val fileLock = Any()

  fun append(level: LogLevel, rawMessage: String, source: String = "system") {
    val sanitized = sanitizeSensitiveTokens(rawMessage)
    if (sanitized.isBlank() && level != LogLevel.INFO) return

    val stamp = timeFormat.get()?.format(Date()) ?: "00:00:00"
    val entry =
      ConsoleLogEntry(
        id = idGen.incrementAndGet(),
        timestamp = stamp,
        level = level,
        message = sanitized,
        source = source,
      )

    _logs.update { current ->
      val next = current + entry
      if (next.size > MAX_CONSOLE_ENTRIES) {
        next.drop(next.size - MAX_CONSOLE_ENTRIES)
      } else {
        next
      }
    }

    if (persistToFile) {
      appendToDisk("[$stamp] [${level.tag}] [$source] $sanitized")
    }
  }

  fun clear() {
    _logs.value = emptyList()
  }

  fun formatAllForCopy(): String {
    val entries = _logs.value
    if (entries.isEmpty()) return ""
    return entries.joinToString("\n") { "[${it.timestamp}] [${it.level.tag}] ${it.message}" }
  }

  fun buildDiagnosticReport(
    status: BackendStatus,
    runtimeInfo: RuntimeInfo,
    dependencies: List<DependencyStatus>,
    dataSummary: BackendDataSummary,
    lastError: String,
  ): String {
    val sb = StringBuilder()
    sb.appendLine("=== ARIYAN GLORY PRO DIAGNOSTIC REPORT ===")
    sb.appendLine("Status: ${status.label}")
    sb.appendLine("Entry Point: ${runtimeInfo.entryPoint}")
    sb.appendLine("Python Runtime: ${runtimeInfo.pythonVersion}")
    sb.appendLine("ABI: ${runtimeInfo.abi}")
    sb.appendLine("Working Dir: ${runtimeInfo.workingDir}")
    sb.appendLine("Free Storage: ${dataSummary.freeStorageMb} MB | Available RAM: ${dataSummary.availableRamMb} MB")
    sb.appendLine("Saved Teams: ${dataSummary.savedTeamsCount}")
    if (lastError.isNotBlank()) {
      sb.appendLine("Last Error: ${sanitizeSensitiveTokens(lastError)}")
    }
    sb.appendLine("\n--- Dependencies ---")
    dependencies.forEach { dep ->
      val state = if (dep.installed && dep.importOk) "OK" else "MISSING/ERR"
      sb.appendLine(" - ${dep.spec}: $state (installed=${dep.installedVersion.ifBlank { "none" }})")
    }
    sb.appendLine("\n--- Console Logs ---")
    sb.appendLine(formatAllForCopy())
    return sb.toString()
  }

  fun sanitizeSensitiveTokens(input: String): String {
    return input
      .replace(Regex("(?i)(password|pwd|token|jwt_token|access_token|secret|aes_ak|iv_i)\\s*[:=]\\s*[^\\s,;\"']+")) { match ->
        val key = match.value.substringBefore("=").substringBefore(":")
        "$key=***"
      }
  }

  private fun appendToDisk(line: String) {
    synchronized(fileLock) {
      try {
        val file = logFileProvider()
        file.parentFile?.mkdirs()
        if (file.exists() && file.length() > MAX_LOG_FILE_BYTES) {
          val rotated = File(file.parentFile, "runtime.prev.log")
          if (rotated.exists()) rotated.delete()
          file.renameTo(rotated)
        }
        file.appendText(line + "\n")
      } catch (_: Exception) {
        // Never crash the app due to disk log failure
      }
    }
  }

  companion object {
    private const val MAX_CONSOLE_ENTRIES = 1200
    private const val MAX_LOG_FILE_BYTES = 1024L * 1024L
  }
}
