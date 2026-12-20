package com.example.backend

import android.content.Context
import com.chaquo.python.PyObject
import com.chaquo.python.Python
import com.chaquo.python.android.AndroidPlatform
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import org.json.JSONObject

interface PythonLogCallback {
  fun onLog(level: String, message: String, source: String)
}

interface PythonStateCallback {
  fun onStateChanged(status: String, detail: String)
}

interface PythonPromptCallback {
  fun onPromptChanged(awaiting: Boolean, prompt: String)
}

interface PythonInstallProgressCallback {
  fun onProgress(pkgSpec: String, stage: String, detail: String, percent: Int)
}

data class RequirementsCheckResult(
  val allOk: Boolean,
  val packages: List<DependencyStatus>,
  val error: String,
)

data class SourceVerificationResult(
  val allOk: Boolean,
  val missingOrBroken: List<String>,
  val checkedCount: Int,
)

data class SelfTestResult(
  val passed: Boolean,
  val exitCode: Int,
  val output: String,
)

data class StopBackendResult(
  val stopped: Boolean,
  val timedOut: Boolean,
  val orphanTasks: Int,
  val message: String,
)

data class SimpleOpResult(
  val ok: Boolean,
  val error: String = "",
)

interface PythonBridge {
  suspend fun ensureInitialized(): RuntimeInfo
  suspend fun verifySourceFiles(workingDir: String): SourceVerificationResult
  suspend fun checkRequirements(workingDir: String, sitePackagesDir: String): RequirementsCheckResult
  suspend fun installMissingPackage(
    pkgSpec: String,
    sitePackagesDir: String,
    workingDir: String,
    progressCallback: PythonInstallProgressCallback,
  ): SimpleOpResult
  suspend fun runSelftest(
    workingDir: String,
    sitePackagesDir: String,
    logCallback: PythonLogCallback,
  ): SelfTestResult
  suspend fun startBackend(
    workingDir: String,
    sitePackagesDir: String,
    logCallback: PythonLogCallback,
    stateCallback: PythonStateCallback,
    promptCallback: PythonPromptCallback,
  ): SimpleOpResult
  suspend fun sendCommand(command: String): SimpleOpResult
  suspend fun stopBackend(timeoutSec: Double = 8.0): StopBackendResult
  suspend fun getDiagnostics(): JSONObject
}

class ChaquopyPythonBridge(private val context: Context) : PythonBridge {

  @Volatile private var bridgeModule: PyObject? = null
  private val bridgeLock = Any()

  private fun getBridge(): PyObject {
    bridgeModule?.let { return it }
    synchronized(bridgeLock) {
      bridgeModule?.let { return it }
      if (!Python.isStarted()) {
        Python.start(AndroidPlatform(context.applicationContext))
      }
      val py = Python.getInstance()
      return py.getModule("android_bridge").also { bridgeModule = it }
    }
  }

  override suspend fun ensureInitialized(): RuntimeInfo =
    withContext(Dispatchers.IO) {
      val bridge = getBridge()
      val raw = bridge.callAttr("get_runtime_info", "").toString()
      val json = JSONObject(raw)
      RuntimeInfo(
        pythonVersion = json.optString("python_version", "3.11"),
        abi = json.optString("abi", "arm64-v8a"),
        workingDir = json.optString("working_dir", ""),
        entryPoint = json.optString("entry_point", "None"),
      )
    }

  override suspend fun verifySourceFiles(workingDir: String): SourceVerificationResult =
    withContext(Dispatchers.IO) {
      val raw = getBridge().callAttr("verify_source_files", workingDir).toString()
      val json = JSONObject(raw)
      val arr = json.optJSONArray("files")
      val broken = mutableListOf<String>()
      var count = 0
      if (arr != null) {
        count = arr.length()
        for (i in 0 until arr.length()) {
          val item = arr.getJSONObject(i)
          if (!item.optBoolean("exists") || !item.optBoolean("syntax_ok")) {
            broken.add("${item.optString("file")}: ${item.optString("error")}")
          }
        }
      }
      SourceVerificationResult(
        allOk = json.optBoolean("all_ok", false),
        missingOrBroken = broken,
        checkedCount = count,
      )
    }

  override suspend fun checkRequirements(
    workingDir: String,
    sitePackagesDir: String,
  ): RequirementsCheckResult =
    withContext(Dispatchers.IO) {
      val raw = getBridge().callAttr("check_requirements", workingDir, sitePackagesDir).toString()
      val json = JSONObject(raw)
      val arr = json.optJSONArray("packages")
      val deps = buildList {
        if (arr != null) {
          for (i in 0 until arr.length()) {
            val o = arr.getJSONObject(i)
            add(
              DependencyStatus(
                spec = o.optString("spec"),
                packageName = o.optString("package"),
                requiredVersion = o.optString("required_version"),
                installedVersion = o.optString("installed_version"),
                installed = o.optBoolean("installed"),
                importOk = o.optBoolean("import_ok"),
                error = o.optString("error"),
              )
            )
          }
        }
      }
      RequirementsCheckResult(
        allOk = json.optBoolean("all_ok", false),
        packages = deps,
        error = json.optString("error"),
      )
    }

  override suspend fun installMissingPackage(
    pkgSpec: String,
    sitePackagesDir: String,
    workingDir: String,
    progressCallback: PythonInstallProgressCallback,
  ): SimpleOpResult =
    withContext(Dispatchers.IO) {
      val raw =
        getBridge()
          .callAttr(
            "install_missing_package",
            pkgSpec,
            sitePackagesDir,
            workingDir,
            progressCallback,
          )
          .toString()
      val json = JSONObject(raw)
      SimpleOpResult(
        ok = json.optBoolean("ok", false),
        error = json.optString("error"),
      )
    }

  override suspend fun runSelftest(
    workingDir: String,
    sitePackagesDir: String,
    logCallback: PythonLogCallback,
  ): SelfTestResult =
    withContext(Dispatchers.IO) {
      val raw =
        getBridge()
          .callAttr("run_selftest", workingDir, sitePackagesDir, logCallback)
          .toString()
      val json = JSONObject(raw)
      SelfTestResult(
        passed = json.optBoolean("passed", false),
        exitCode = json.optInt("exit_code", 1),
        output = json.optString("output"),
      )
    }

  override suspend fun startBackend(
    workingDir: String,
    sitePackagesDir: String,
    logCallback: PythonLogCallback,
    stateCallback: PythonStateCallback,
    promptCallback: PythonPromptCallback,
  ): SimpleOpResult =
    withContext(Dispatchers.IO) {
      val raw =
        getBridge()
          .callAttr(
            "start_backend",
            workingDir,
            sitePackagesDir,
            logCallback,
            stateCallback,
            promptCallback,
          )
          .toString()
      val json = JSONObject(raw)
      SimpleOpResult(
        ok = json.optBoolean("ok", false),
        error = json.optString("error"),
      )
    }

  override suspend fun sendCommand(command: String): SimpleOpResult =
    withContext(Dispatchers.IO) {
      val raw = getBridge().callAttr("send_command", command).toString()
      val json = JSONObject(raw)
      SimpleOpResult(
        ok = json.optBoolean("ok", false),
        error = json.optString("error"),
      )
    }

  override suspend fun stopBackend(timeoutSec: Double): StopBackendResult =
    withContext(Dispatchers.IO) {
      val raw = getBridge().callAttr("stop_backend", timeoutSec).toString()
      val json = JSONObject(raw)
      StopBackendResult(
        stopped = json.optBoolean("stopped", false),
        timedOut = json.optBoolean("timed_out", false),
        orphanTasks = json.optInt("orphan_tasks", 0),
        message = json.optString("message"),
      )
    }

  override suspend fun getDiagnostics(): JSONObject =
    withContext(Dispatchers.IO) {
      val raw = getBridge().callAttr("get_backend_diagnostics").toString()
      JSONObject(raw)
    }
}

class PythonRuntimeManager(
  private val pythonBridge: PythonBridge,
  private val backendRepository: BackendRepository,
  private val logManager: BackendLogManager,
) {
  suspend fun initializeRuntime(): RuntimeInfo {
    val info = pythonBridge.ensureInitialized()
    val backendDir = backendRepository.backendDir.absolutePath
    // ensureInitialized() has no working dir yet, so get_runtime_info("")
    // always reported entry_point = "None" ("Launching backend entry point:
    // None" in the console). Resolve the real entry adapter against the
    // synced backend directory instead.
    val entryPoint = if (java.io.File(backendDir, "main.py").isFile) "main.py" else info.entryPoint
    return info.copy(workingDir = backendDir, entryPoint = entryPoint)
  }

  fun syncBackendSources(forceOverwriteScripts: Boolean): BackendRepository.SyncResult {
    val result = backendRepository.syncBundledBackendFiles(forceOverwriteScripts)
    if (result.ok && result.copiedFiles.isNotEmpty()) {
      logManager.append(
        LogLevel.SYSTEM,
        "Synced ${result.copiedFiles.size} backend file(s) to app-private storage.",
        "runtime",
      )
    }
    return result
  }

  fun getBridge(): PythonBridge = pythonBridge
}
