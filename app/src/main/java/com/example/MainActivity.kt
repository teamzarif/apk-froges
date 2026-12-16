package com.example

import android.Manifest
import android.annotation.SuppressLint
import android.content.ClipData
import android.content.ClipboardManager
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.graphics.Color
import android.net.Uri
import android.os.Build
import android.os.Bundle
import android.os.PowerManager
import android.provider.Settings
import android.view.View
import android.view.ViewGroup
import android.webkit.JavascriptInterface
import android.webkit.WebResourceRequest
import android.webkit.WebSettings
import android.webkit.WebView
import android.webkit.WebViewClient
import android.widget.FrameLayout
import androidx.activity.ComponentActivity
import androidx.activity.OnBackPressedCallback
import androidx.activity.SystemBarStyle
import androidx.activity.enableEdgeToEdge
import androidx.activity.result.contract.ActivityResultContracts
import androidx.activity.viewModels
import androidx.core.content.ContextCompat
import androidx.core.view.ViewCompat
import androidx.core.view.WindowInsetsCompat
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.lifecycleScope
import androidx.lifecycle.repeatOnLifecycle
import com.example.backend.BackendDataSummary
import com.example.backend.BackendStatus
import com.example.backend.ConsoleLogEntry
import com.example.backend.DependencyStatus
import com.example.backend.InstallProgress
import com.example.backend.PromptState
import com.example.backend.RuntimeInfo
import com.example.data.AppSettings
import com.example.ui.MainViewModel
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.flow.combine
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import org.json.JSONArray
import org.json.JSONObject

class MainActivity : ComponentActivity() {

  private val viewModel: MainViewModel by viewModels {
    val app = application as DzGuildApplication
    MainViewModel.Factory(app.container.backendController)
  }

  private lateinit var webView: WebView
  private var pageLoaded = false
  private var latestTopInsetDp = 0f
  private var latestBottomInsetDp = 0f
  private var batteryPromptedThisSession = false

  private val backPressedCallback =
    object : OnBackPressedCallback(false) {
      override fun handleOnBackPressed() {
        if (::webView.isInitialized) {
          webView.evaluateJavascript("window.__handleBackPress && window.__handleBackPress();", null)
        }
      }
    }

  private val notificationPermissionLauncher =
    registerForActivityResult(ActivityResultContracts.RequestPermission()) { _ ->
      requestBatteryOptimizationExemptionIfNeeded()
      viewModel.onStartClicked()
    }

  private val exportLogsLauncher =
    registerForActivityResult(ActivityResultContracts.CreateDocument("text/plain")) { uri ->
      if (uri != null) {
        lifecycleScope.launch {
          try {
            val report = viewModel.buildDiagnosticReport()
            withContext(Dispatchers.IO) {
              contentResolver.openOutputStream(uri)?.use { out ->
                out.write(report.toByteArray(Charsets.UTF_8))
              }
            }
            viewModel.notifyMessage("Diagnostic report exported.")
          } catch (e: Exception) {
            viewModel.notifyMessage("Export failed: ${e.message}")
          }
        }
      }
    }

  private val exportBackupLauncher =
    registerForActivityResult(ActivityResultContracts.CreateDocument("application/zip")) { uri ->
      if (uri != null) {
        lifecycleScope.launch {
          try {
            val fileCount =
              withContext(Dispatchers.IO) {
                contentResolver.openOutputStream(uri)?.use { out ->
                  viewModel.writeBackupZip(out)
                } ?: 0
              }
            viewModel.notifyMessage("Backup exported ($fileCount file(s)).")
          } catch (e: Exception) {
            viewModel.notifyMessage("Backup failed: ${e.message}")
          }
        }
      }
    }

  @SuppressLint("SetJavaScriptEnabled")
  override fun onCreate(savedInstanceState: Bundle?) {
    super.onCreate(savedInstanceState)
    enableEdgeToEdge(
      statusBarStyle = SystemBarStyle.dark(Color.TRANSPARENT),
      navigationBarStyle = SystemBarStyle.dark(Color.TRANSPARENT),
    )

    onBackPressedDispatcher.addCallback(this, backPressedCallback)

    val root =
      FrameLayout(this).apply {
        setBackgroundColor(0xFF050812.toInt())
        layoutParams =
          ViewGroup.LayoutParams(
            ViewGroup.LayoutParams.MATCH_PARENT,
            ViewGroup.LayoutParams.MATCH_PARENT,
          )
      }

    webView =
      WebView(this).apply {
        setBackgroundColor(0xFF050812.toInt())
        overScrollMode = View.OVER_SCROLL_NEVER
        isVerticalScrollBarEnabled = false
        isHorizontalScrollBarEnabled = false
        settings.apply {
          javaScriptEnabled = true
          domStorageEnabled = false
          databaseEnabled = false
          allowFileAccess = false
          allowContentAccess = false
          @Suppress("DEPRECATION")
          allowFileAccessFromFileURLs = false
          @Suppress("DEPRECATION")
          allowUniversalAccessFromFileURLs = false
          mixedContentMode = WebSettings.MIXED_CONTENT_NEVER_ALLOW
          setSupportZoom(false)
          builtInZoomControls = false
          displayZoomControls = false
          useWideViewPort = true
          loadWithOverviewMode = true
        }
        addJavascriptInterface(NativeUiBridge(), "AndroidNative")
        webViewClient =
          object : WebViewClient() {
            override fun shouldOverrideUrlLoading(
              view: WebView?,
              request: WebResourceRequest?,
            ): Boolean {
              val url = request?.url?.toString().orEmpty()
              return url != ASSET_URL
            }

            override fun onPageFinished(view: WebView?, url: String?) {
              pageLoaded = true
              pushSafeInsets()
              pushStateSnapshot()
            }
          }
      }

    root.addView(
      webView,
      FrameLayout.LayoutParams(
        FrameLayout.LayoutParams.MATCH_PARENT,
        FrameLayout.LayoutParams.MATCH_PARENT,
      ),
    )
    setContentView(root)

    val density = resources.displayMetrics.density.coerceAtLeast(1f)
    ViewCompat.setOnApplyWindowInsetsListener(root) { _, insets ->
      val barsAndIme =
        insets.getInsets(WindowInsetsCompat.Type.systemBars() or WindowInsetsCompat.Type.ime())
      latestTopInsetDp = barsAndIme.top / density
      latestBottomInsetDp = barsAndIme.bottom / density
      pushSafeInsets()
      insets
    }

    webView.loadUrl(ASSET_URL)
    observeViewModelState()
  }

  private fun observeViewModelState() {
    lifecycleScope.launch {
      repeatOnLifecycle(Lifecycle.State.STARTED) {
        launch {
          combine(
            combine(
              viewModel.status,
              viewModel.logs,
              viewModel.installProgress,
              viewModel.dependencies,
              viewModel.runtimeInfo,
            ) { status, logs, progress, deps, runtime ->
              CoreSnapshot(status, logs, progress, deps, runtime)
            },
            combine(
              viewModel.promptState,
              viewModel.dataSummary,
              viewModel.lastError,
              viewModel.isWakeLockHeld,
              viewModel.startedAtMs,
            ) { prompt, summary, err, wake, startedAt ->
              TelemetrySnapshot(prompt, summary, err, wake, startedAt)
            },
            viewModel.settings,
            viewModel.commandInput,
          ) { core, telemetry, settings, cmdInput ->
            buildStateJson(core, telemetry, settings, cmdInput)
          }.collect { payload ->
            if (pageLoaded) {
              webView.evaluateJavascript("window.__onNativeState && window.__onNativeState($payload);", null)
            }
          }
        }

        launch {
          viewModel.uiMessages.collect { message ->
            if (pageLoaded) {
              val quoted = JSONObject.quote(message)
              webView.evaluateJavascript("window.__onNativeToast && window.__onNativeToast($quoted);", null)
            }
          }
        }
      }
    }
  }

  private fun pushSafeInsets() {
    if (!pageLoaded || !::webView.isInitialized) return
    webView.evaluateJavascript(
      "window.__setSafeInsets && window.__setSafeInsets($latestTopInsetDp, $latestBottomInsetDp);",
      null,
    )
  }

  private fun pushStateSnapshot() {
    if (!pageLoaded || !::webView.isInitialized) return
    val core =
      CoreSnapshot(
        status = viewModel.status.value,
        logs = viewModel.logs.value,
        installProgress = viewModel.installProgress.value,
        dependencies = viewModel.dependencies.value,
        runtimeInfo = viewModel.runtimeInfo.value,
      )
    val telemetry =
      TelemetrySnapshot(
        promptState = viewModel.promptState.value,
        dataSummary = viewModel.dataSummary.value,
        lastError = viewModel.lastError.value,
        isWakeLockHeld = viewModel.isWakeLockHeld.value,
        startedAtMs = viewModel.startedAtMs.value,
      )
    val payload =
      buildStateJson(
        core = core,
        telemetry = telemetry,
        settings = viewModel.settings.value,
        commandInput = viewModel.commandInput.value,
      )
    webView.evaluateJavascript("window.__onNativeState && window.__onNativeState($payload);", null)
  }

  private fun buildStateJson(
    core: CoreSnapshot,
    telemetry: TelemetrySnapshot,
    settings: AppSettings,
    commandInput: String,
  ): String {
    val root = JSONObject()
    root.put("status", core.status.name)
    root.put("lastError", telemetry.lastError)
    root.put("isWakeLockHeld", telemetry.isWakeLockHeld)
    root.put("startedAtMs", telemetry.startedAtMs ?: JSONObject.NULL)
    root.put("commandInput", commandInput)

    val logsArr = JSONArray()
    core.logs.forEach { entry ->
      logsArr.put(
        JSONObject()
          .put("id", entry.id)
          .put("timestamp", entry.timestamp)
          .put("level", entry.level.name)
          .put("message", entry.message)
      )
    }
    root.put("logs", logsArr)

    root.put(
      "installProgress",
      JSONObject()
        .put("active", core.installProgress.active)
        .put("currentPackage", core.installProgress.currentPackage)
        .put("stage", core.installProgress.stage)
        .put("detail", core.installProgress.detail)
        .put("percent", core.installProgress.percent),
    )

    val depsArr = JSONArray()
    core.dependencies.forEach { dep ->
      depsArr.put(
        JSONObject()
          .put("packageName", dep.packageName)
          .put("requiredVersion", dep.requiredVersion)
          .put("installedVersion", dep.installedVersion)
          .put("installed", dep.installed)
          .put("importOk", dep.importOk)
      )
    }
    root.put("dependencies", depsArr)

    root.put(
      "runtimeInfo",
      JSONObject()
        .put("pythonVersion", core.runtimeInfo.pythonVersion)
        .put("abi", core.runtimeInfo.abi)
        .put("workingDir", core.runtimeInfo.workingDir)
        .put("entryPoint", core.runtimeInfo.entryPoint),
    )

    root.put(
      "promptState",
      JSONObject()
        .put("awaitingInput", telemetry.promptState.awaitingInput)
        .put("promptText", telemetry.promptState.promptText),
    )

    root.put(
      "dataSummary",
      JSONObject()
        .put("savedTeamsCount", telemetry.dataSummary.savedTeamsCount)
        .put("freeStorageMb", telemetry.dataSummary.freeStorageMb)
        .put("availableRamMb", telemetry.dataSummary.availableRamMb),
    )

    root.put(
      "settings",
      JSONObject()
        .put("setupCompleted", settings.setupCompleted)
        .put("autoScrollConsole", settings.autoScrollConsole)
        .put("persistRuntimeLogs", settings.persistRuntimeLogs)
        .put("hasHistory", settings.commandHistory.isNotEmpty()),
    )

    return root.toString()
  }

  private fun startBackendWithPermissionCheck() {
    if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) {
      val granted =
        ContextCompat.checkSelfPermission(this, Manifest.permission.POST_NOTIFICATIONS) ==
          PackageManager.PERMISSION_GRANTED
      if (!granted) {
        notificationPermissionLauncher.launch(Manifest.permission.POST_NOTIFICATIONS)
        return
      }
    }
    requestBatteryOptimizationExemptionIfNeeded()
    viewModel.onStartClicked()
  }

  @SuppressLint("BatteryLife")
  private fun requestBatteryOptimizationExemptionIfNeeded() {
    if (batteryPromptedThisSession) return
    batteryPromptedThisSession = true
    if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M) {
      try {
        val pm = getSystemService(Context.POWER_SERVICE) as? PowerManager ?: return
        if (!pm.isIgnoringBatteryOptimizations(packageName)) {
          val intent =
            Intent(Settings.ACTION_REQUEST_IGNORE_BATTERY_OPTIMIZATIONS).apply {
              data = Uri.parse("package:$packageName")
            }
          startActivity(intent)
        }
      } catch (_: Exception) {
        // Ignore on devices without standard battery optimization dialog
      }
    }
  }

  override fun onDestroy() {
    if (::webView.isInitialized) {
      webView.removeJavascriptInterface("AndroidNative")
      webView.destroy()
    }
    super.onDestroy()
  }

  private inner class NativeUiBridge {
    @JavascriptInterface
    fun startBackend() {
      runOnUiThread { startBackendWithPermissionCheck() }
    }

    @JavascriptInterface
    fun stopBackend() {
      runOnUiThread { viewModel.onStopClicked() }
    }

    @JavascriptInterface
    fun restartBackend() {
      runOnUiThread { viewModel.onRestartClicked() }
    }

    @JavascriptInterface
    fun sendCommand(command: String?) {
      runOnUiThread {
        viewModel.onCommandInputChange(command.orEmpty())
        viewModel.onSendCommand()
      }
    }

    @JavascriptInterface
    fun quickCommand(code: String?) {
      val cmd = code.orEmpty()
      if (cmd.isNotEmpty()) {
        runOnUiThread { viewModel.onQuickCommand(cmd) }
      }
    }

    @JavascriptInterface
    fun onCommandInputChange(text: String?) {
      runOnUiThread { viewModel.onCommandInputChange(text.orEmpty()) }
    }

    @JavascriptInterface
    fun historyPrev() {
      runOnUiThread { viewModel.onHistoryPrevious() }
    }

    @JavascriptInterface
    fun historyNext() {
      runOnUiThread { viewModel.onHistoryNext() }
    }

    @JavascriptInterface
    fun toggleWakeLock() {
      runOnUiThread { viewModel.onToggleWakeLock() }
    }

    @JavascriptInterface
    fun clearLogs() {
      runOnUiThread { viewModel.onClearLogs() }
    }

    @JavascriptInterface
    fun copyLogs() {
      runOnUiThread {
        val text = viewModel.getLogsForCopy()
        if (text.isBlank()) {
          viewModel.notifyMessage("No console logs to copy.")
        } else {
          val cm = getSystemService(Context.CLIPBOARD_SERVICE) as ClipboardManager
          cm.setPrimaryClip(ClipData.newPlainText("DZ Guild Bot Logs", text))
          viewModel.notifyMessage("Console logs copied to clipboard.")
        }
      }
    }

    @JavascriptInterface
    fun repairDependencies() {
      runOnUiThread { viewModel.onRepairDependencies() }
    }

    @JavascriptInterface
    fun verifyDependencies() {
      runOnUiThread { viewModel.onVerifyDependencies() }
    }

    @JavascriptInterface
    fun removeExistingAccounts() {
      runOnUiThread {
        lifecycleScope.launch {
          viewModel.removeExistingAccounts()
        }
      }
    }

    @JavascriptInterface
    fun resetConfiguration() {
      runOnUiThread { viewModel.onResetConfiguration() }
    }

    @JavascriptInterface
    fun setAutoScroll(enabled: Boolean) {
      runOnUiThread { viewModel.onToggleAutoScroll(enabled) }
    }

    @JavascriptInterface
    fun setPersistLogs(enabled: Boolean) {
      runOnUiThread { viewModel.onTogglePersistLogs(enabled) }
    }

    @JavascriptInterface
    fun exportDiagnostics() {
      runOnUiThread { exportLogsLauncher.launch("dz_guild_diagnostics.txt") }
    }

    @JavascriptInterface
    fun exportBackup() {
      runOnUiThread { exportBackupLauncher.launch("dz_guild_backup.zip") }
    }

    @JavascriptInterface
    fun onUiNavState(canGoBack: Boolean) {
      runOnUiThread { backPressedCallback.isEnabled = canGoBack }
    }
  }

  private data class CoreSnapshot(
    val status: BackendStatus,
    val logs: List<ConsoleLogEntry>,
    val installProgress: InstallProgress,
    val dependencies: List<DependencyStatus>,
    val runtimeInfo: RuntimeInfo,
  )

  private data class TelemetrySnapshot(
    val promptState: PromptState,
    val dataSummary: BackendDataSummary,
    val lastError: String,
    val isWakeLockHeld: Boolean,
    val startedAtMs: Long?,
  )

  companion object {
    private const val ASSET_URL = "file:///android_asset/index.html"
  }
}
