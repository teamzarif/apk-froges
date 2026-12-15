package com.example.backend

enum class BackendStatus(val label: String) {
  IDLE("IDLE"),
  INSTALLING("INSTALLING"),
  READY("READY"),
  STARTING("STARTING"),
  RUNNING("RUNNING"),
  STOPPING("STOPPING"),
  STOPPED("STOPPED"),
  ERROR("ERROR"),
}

enum class LogLevel(val tag: String) {
  INFO("INFO"),
  SUCCESS("OK"),
  WARNING("WARN"),
  ERROR("ERR"),
  SYSTEM("SYS"),
}

data class ConsoleLogEntry(
  val id: Long,
  val timestamp: String,
  val level: LogLevel,
  val message: String,
  val source: String = "system",
)

data class DependencyStatus(
  val spec: String,
  val packageName: String,
  val requiredVersion: String,
  val installedVersion: String,
  val installed: Boolean,
  val importOk: Boolean,
  val error: String = "",
)

data class InstallProgress(
  val active: Boolean = false,
  val currentPackage: String = "",
  val stage: String = "",
  val detail: String = "",
  val percent: Int = 0,
)

data class RuntimeInfo(
  val pythonVersion: String = "3.11 (Chaquopy)",
  val abi: String = "arm64-v8a",
  val workingDir: String = "",
  val entryPoint: String = "main.py",
)

data class PromptState(
  val awaitingInput: Boolean = false,
  val promptText: String = "",
)

data class BackendDataSummary(
  val savedTeamsCount: Int = 0,
  val hasAccountsFile: Boolean = false,
  val hasSettingsFile: Boolean = false,
  val freeStorageMb: Long = 0L,
  val availableRamMb: Long = 0L,
)
