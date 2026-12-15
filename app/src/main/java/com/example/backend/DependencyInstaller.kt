package com.example.backend

import android.content.Context
import android.net.ConnectivityManager
import android.net.NetworkCapabilities
import com.example.data.SettingsRepository
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.sync.Mutex
import kotlinx.coroutines.sync.withLock

data class VerificationReport(
  val success: Boolean,
  val dependencies: List<DependencyStatus> = emptyList(),
  val errorMessage: String = "",
)

class DependencyInstaller(
  private val context: Context,
  private val runtimeManager: PythonRuntimeManager,
  private val backendRepository: BackendRepository,
  private val settingsRepository: SettingsRepository,
  private val logManager: BackendLogManager,
) {

  private val installMutex = Mutex()

  private val _installProgress = MutableStateFlow(InstallProgress())
  val installProgress: StateFlow<InstallProgress> = _installProgress.asStateFlow()

  private val _dependencies = MutableStateFlow<List<DependencyStatus>>(emptyList())
  val dependencies: StateFlow<List<DependencyStatus>> = _dependencies.asStateFlow()

  suspend fun verifyDependencies(runSelfTest: Boolean = false): VerificationReport {
    val bridge = runtimeManager.getBridge()
    val workDir = backendRepository.backendDir.absolutePath
    val siteDir = backendRepository.sitePackagesDir.absolutePath

    return try {
      runtimeManager.initializeRuntime()
      val sync = runtimeManager.syncBackendSources(forceOverwriteScripts = false)
      if (!sync.ok) {
        return VerificationReport(success = false, errorMessage = sync.error)
      }

      val srcCheck = bridge.verifySourceFiles(workDir)
      if (!srcCheck.allOk) {
        return VerificationReport(
          success = false,
          errorMessage = "Missing/corrupt Python sources: ${srcCheck.missingOrBroken.joinToString("; ")}",
        )
      }

      val reqCheck = bridge.checkRequirements(workDir, siteDir)
      _dependencies.value = reqCheck.packages
      if (reqCheck.error.isNotBlank()) {
        return VerificationReport(
          success = false,
          dependencies = reqCheck.packages,
          errorMessage = reqCheck.error,
        )
      }
      if (!reqCheck.allOk) {
        val missing = reqCheck.packages.filter { !it.installed || !it.importOk }
        return VerificationReport(
          success = false,
          dependencies = reqCheck.packages,
          errorMessage = "Missing or broken dependencies: ${missing.joinToString { it.packageName }}",
        )
      }

      if (runSelfTest) {
        val selfTest =
          bridge.runSelftest(
            workingDir = workDir,
            sitePackagesDir = siteDir,
            logCallback =
              object : PythonLogCallback {
                override fun onLog(level: String, message: String, source: String) {
                  logManager.append(parseLevel(level), message, source)
                }
              },
          )
        if (!selfTest.passed) {
          return VerificationReport(
            success = false,
            dependencies = reqCheck.packages,
            errorMessage = "Backend self-test failed (exit=${selfTest.exitCode})",
          )
        }
      }

      VerificationReport(success = true, dependencies = reqCheck.packages)
    } catch (e: Exception) {
      VerificationReport(
        success = false,
        errorMessage = "Verification failed: ${e.message ?: e::class.java.simpleName}",
      )
    }
  }

  suspend fun installAndVerifyFirstTime(forceRepair: Boolean = false): VerificationReport {
    if (installMutex.isLocked) {
      logManager.append(LogLevel.WARNING, "Installation already in progress; ignoring duplicate request.", "installer")
      return VerificationReport(success = false, errorMessage = "Installation already in progress")
    }

    return installMutex.withLock {
      val workDir = backendRepository.backendDir.absolutePath
      val siteDir = backendRepository.sitePackagesDir.absolutePath
      val bridge = runtimeManager.getBridge()

      try {
        updateProgress(true, "python-3.11", "RUNTIME", "Step 1/10: Checking embedded Python runtime...", 5)
        logManager.append(LogLevel.SYSTEM, "[SETUP 1/10] Checking embedded Chaquopy Python runtime...", "installer")
        val runtimeInfo = runtimeManager.initializeRuntime()
        logManager.append(
          LogLevel.INFO,
          "Runtime: Python ${runtimeInfo.pythonVersion} (${runtimeInfo.abi})",
          "installer",
        )

        val freeMb = backendRepository.getFreeStorageMb()
        if (freeMb in 1L..24L) {
          val msg = "Insufficient storage (${freeMb} MB free). At least 25 MB is required."
          logManager.append(LogLevel.ERROR, msg, "installer")
          return@withLock VerificationReport(success = false, errorMessage = msg)
        }

        updateProgress(true, "backend-assets", "FILES", "Step 2/10: Syncing backend scripts...", 15)
        logManager.append(LogLevel.SYSTEM, "[SETUP 2/10] Preparing app-private backend workspace...", "installer")
        val syncResult = runtimeManager.syncBackendSources(forceOverwriteScripts = forceRepair)
        if (!syncResult.ok) {
          logManager.append(LogLevel.ERROR, syncResult.error, "installer")
          return@withLock VerificationReport(success = false, errorMessage = syncResult.error)
        }

        updateProgress(true, "requirements.txt", "READ", "Step 3/10: Reading requirements.txt...", 25)
        logManager.append(LogLevel.SYSTEM, "[SETUP 3-4/10] Reading requirements.txt & checking installed versions...", "installer")
        var reqCheck = bridge.checkRequirements(workDir, siteDir)
        _dependencies.value = reqCheck.packages
        if (reqCheck.error.isNotBlank()) {
          logManager.append(LogLevel.ERROR, reqCheck.error, "installer")
          return@withLock VerificationReport(success = false, errorMessage = reqCheck.error)
        }

        val missing = reqCheck.packages.filter { !it.installed || !it.importOk }
        if (missing.isEmpty()) {
          logManager.append(
            LogLevel.SUCCESS,
            "All ${reqCheck.packages.size} required dependencies verified in runtime cache.",
            "installer",
          )
          reqCheck.packages.forEach { dep ->
            logManager.append(
              LogLevel.INFO,
              "  [OK] ${dep.packageName}==${dep.installedVersion.ifBlank { dep.requiredVersion }}",
              "installer",
            )
          }
          updateProgress(true, "all-packages", "VERIFY", "Step 5-6/10: Imports verified.", 65)
        } else {
          if (!isNetworkConnected()) {
            val msg = "Network unavailable to install missing packages: ${missing.joinToString { it.packageName }}"
            logManager.append(LogLevel.ERROR, msg, "installer")
            return@withLock VerificationReport(
              success = false,
              dependencies = reqCheck.packages,
              errorMessage = msg,
            )
          }

          val totalMissing = missing.size
          missing.forEachIndexed { idx, dep ->
            val basePct = 30 + ((idx * 35) / totalMissing)
            updateProgress(true, dep.spec, "INSTALL", "Step 5/10: Installing ${dep.spec}...", basePct)
            logManager.append(LogLevel.INFO, "[SETUP 5/10] Installing missing package: ${dep.spec}...", "installer")
            val res =
              bridge.installMissingPackage(
                pkgSpec = dep.spec,
                sitePackagesDir = siteDir,
                workingDir = workDir,
                progressCallback =
                  object : PythonInstallProgressCallback {
                    override fun onProgress(pkgSpec: String, stage: String, detail: String, percent: Int) {
                      updateProgress(true, pkgSpec, stage, detail, basePct + (percent / (totalMissing * 3)))
                    }
                  },
              )
            if (!res.ok) {
              logManager.append(LogLevel.ERROR, "Failed installing ${dep.spec}: ${res.error}", "installer")
              return@withLock VerificationReport(
                success = false,
                dependencies = reqCheck.packages,
                errorMessage = res.error,
              )
            }
            logManager.append(LogLevel.SUCCESS, "Installed ${dep.spec} successfully.", "installer")
          }

          updateProgress(true, "imports", "VERIFY", "Step 6/10: Re-verifying package imports...", 70)
          reqCheck = bridge.checkRequirements(workDir, siteDir)
          _dependencies.value = reqCheck.packages
          if (!reqCheck.allOk) {
            val stillBad = reqCheck.packages.filter { !it.installed || !it.importOk }
            val msg = "Import verification failed for: ${stillBad.joinToString { "${it.packageName} (${it.error})" }}"
            logManager.append(LogLevel.ERROR, msg, "installer")
            return@withLock VerificationReport(
              success = false,
              dependencies = reqCheck.packages,
              errorMessage = msg,
            )
          }
        }

        updateProgress(true, "sources", "SYNTAX", "Step 7/10: Verifying 7-layer encrypted vault...", 80)
        logManager.append(LogLevel.SYSTEM, "[SETUP 7/10] Verifying 7-layer encrypted vault & RAM module integrity...", "installer")
        val srcCheck = bridge.verifySourceFiles(workDir)
        if (!srcCheck.allOk) {
          val msg = "Encrypted vault verification failed: ${srcCheck.missingOrBroken.joinToString("; ")}"
          logManager.append(LogLevel.ERROR, msg, "installer")
          return@withLock VerificationReport(
            success = false,
            dependencies = reqCheck.packages,
            errorMessage = msg,
          )
        }
        logManager.append(LogLevel.SUCCESS, "Verified ${srcCheck.checkedCount} protected vault modules in RAM.", "installer")

        updateProgress(true, "main.py", "SELFTEST", "Step 8/10: Running encrypted core self-test...", 90)
        logManager.append(LogLevel.SYSTEM, "[SETUP 8/10] Running main.py offline self-test...", "installer")
        val selfTest =
          bridge.runSelftest(
            workingDir = workDir,
            sitePackagesDir = siteDir,
            logCallback =
              object : PythonLogCallback {
                override fun onLog(level: String, message: String, source: String) {
                  logManager.append(parseLevel(level), message, source)
                }
              },
          )
        if (!selfTest.passed) {
          val msg = "Backend self-test failed (exit=${selfTest.exitCode})."
          logManager.append(LogLevel.ERROR, msg, "installer")
          return@withLock VerificationReport(
            success = false,
            dependencies = reqCheck.packages,
            errorMessage = msg,
          )
        }

        updateProgress(true, "complete", "DONE", "Step 9/10: Setup verified and cached.", 100)
        settingsRepository.setSetupCompleted(true)
        logManager.append(LogLevel.SUCCESS, "[SETUP 9/10] First-time setup verified and cached.", "installer")
        VerificationReport(success = true, dependencies = reqCheck.packages)
      } catch (e: Exception) {
        val msg = "Installation error: ${e.message ?: e::class.java.simpleName}"
        logManager.append(LogLevel.ERROR, msg, "installer")
        settingsRepository.setSetupCompleted(false)
        VerificationReport(success = false, errorMessage = msg)
      } finally {
        _installProgress.value = InstallProgress(active = false)
      }
    }
  }

  private fun updateProgress(active: Boolean, pkg: String, stage: String, detail: String, pct: Int) {
    _installProgress.value =
      InstallProgress(
        active = active,
        currentPackage = pkg,
        stage = stage,
        detail = detail,
        percent = pct.coerceIn(0, 100),
      )
  }

  private fun isNetworkConnected(): Boolean {
    return try {
      val cm = context.getSystemService(Context.CONNECTIVITY_SERVICE) as? ConnectivityManager ?: return true
      val net = cm.activeNetwork ?: return false
      val caps = cm.getNetworkCapabilities(net) ?: return false
      caps.hasCapability(NetworkCapabilities.NET_CAPABILITY_INTERNET)
    } catch (_: Exception) {
      true
    }
  }

  private fun parseLevel(raw: String): LogLevel {
    return when (raw.uppercase()) {
      "SUCCESS", "OK" -> LogLevel.SUCCESS
      "WARNING", "WARN" -> LogLevel.WARNING
      "ERROR", "ERR" -> LogLevel.ERROR
      "SYSTEM", "SYS" -> LogLevel.SYSTEM
      else -> LogLevel.INFO
    }
  }
}
