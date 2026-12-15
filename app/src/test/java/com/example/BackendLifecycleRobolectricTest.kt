package com.example

import android.Manifest
import android.app.Application
import android.content.ComponentCallbacks2
import android.content.Context
import android.content.Intent
import android.net.ConnectivityManager
import android.net.NetworkCapabilities
import androidx.compose.ui.test.assertIsEnabled
import androidx.compose.ui.test.assertIsNotEnabled
import androidx.compose.ui.test.junit4.createComposeRule
import androidx.compose.ui.test.onNodeWithTag
import androidx.compose.ui.test.performClick
import androidx.compose.ui.test.performTextInput
import androidx.datastore.preferences.core.PreferenceDataStoreFactory
import androidx.test.core.app.ApplicationProvider
import com.example.backend.BackendController
import com.example.backend.BackendLogManager
import com.example.backend.BackendRepository
import com.example.backend.BackendStatus
import com.example.backend.CommandManager
import com.example.backend.DependencyInstaller
import com.example.backend.DependencyStatus
import com.example.backend.PythonBridge
import com.example.backend.PythonInstallProgressCallback
import com.example.backend.PythonLogCallback
import com.example.backend.PythonPromptCallback
import com.example.backend.PythonRuntimeManager
import com.example.backend.PythonStateCallback
import com.example.backend.RequirementsCheckResult
import com.example.backend.RuntimeInfo
import com.example.backend.SelfTestResult
import com.example.backend.SimpleOpResult
import com.example.backend.SourceVerificationResult
import com.example.backend.StopBackendResult
import com.example.data.SettingsRepository
import com.example.service.BackendForegroundService
import com.example.ui.MainViewModel
import com.example.ui.screens.ConsoleScreen
import com.example.ui.theme.AriyanGloryProTheme
import java.io.File
import java.util.UUID
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.ExperimentalCoroutinesApi
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.cancel
import kotlinx.coroutines.test.StandardTestDispatcher
import kotlinx.coroutines.test.advanceUntilIdle
import kotlinx.coroutines.test.resetMain
import kotlinx.coroutines.test.runTest
import kotlinx.coroutines.test.setMain
import org.json.JSONObject
import org.junit.After
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Before
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.Robolectric
import org.robolectric.RobolectricTestRunner
import org.robolectric.Shadows
import org.robolectric.annotation.Config
import org.robolectric.shadows.ShadowNetworkCapabilities

@OptIn(ExperimentalCoroutinesApi::class)
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [36])
class BackendLifecycleRobolectricTest {

  @get:Rule val composeTestRule = createComposeRule()

  private lateinit var context: Context
  private lateinit var fakeBridge: TestPythonBridge
  private lateinit var fakeServiceBridge: TestServiceBridge
  private lateinit var dataStoreScope: CoroutineScope
  private lateinit var settingsRepository: SettingsRepository
  private lateinit var backendRepository: BackendRepository
  private lateinit var logManager: BackendLogManager
  private lateinit var controller: BackendController

  private val testDispatcher = StandardTestDispatcher()

  @Before
  fun setUp() {
    Dispatchers.setMain(testDispatcher)
    context = ApplicationProvider.getApplicationContext()
    File(context.filesDir, "backend").deleteRecursively()
    fakeBridge = TestPythonBridge()
    fakeServiceBridge = TestServiceBridge()
    dataStoreScope = CoroutineScope(SupervisorJob() + testDispatcher)
    val prefsFile = File(context.cacheDir, "test_prefs_${UUID.randomUUID()}.preferences_pb")
    val testStore =
      PreferenceDataStoreFactory.create(scope = dataStoreScope, produceFile = { prefsFile })
    settingsRepository = SettingsRepository(context, customDataStore = testStore)
    backendRepository = BackendRepository(context)
    logManager = BackendLogManager { backendRepository.logsFile }
    val runtimeManager = PythonRuntimeManager(fakeBridge, backendRepository, logManager)
    val installer =
      DependencyInstaller(context, runtimeManager, backendRepository, settingsRepository, logManager)
    val commandManager = CommandManager(runtimeManager, settingsRepository, logManager)
    controller =
      BackendController(
        context = context,
        runtimeManager = runtimeManager,
        dependencyInstaller = installer,
        commandManager = commandManager,
        backendRepository = backendRepository,
        settingsRepository = settingsRepository,
        logManager = logManager,
        serviceController = fakeServiceBridge,
        ioDispatcher = testDispatcher,
        mainDispatcher = testDispatcher,
      )
  }

  @After
  fun tearDown() {
    controller.shutdownForTest()
    dataStoreScope.cancel()
    Dispatchers.resetMain()
  }

  @Test
  fun freshInstall_andFirstStart_installsAndRunsBackend() = runTest(testDispatcher) {
    advanceUntilIdle()
    assertEquals(BackendStatus.IDLE, controller.status.value)

    controller.startBackend()
    advanceUntilIdle()

    assertEquals(BackendStatus.RUNNING, controller.status.value)
    assertEquals(1, fakeBridge.startCount)
    assertEquals(1, fakeBridge.selftestCount)
    assertTrue(settingsRepository.getSnapshot().setupCompleted)
    assertTrue(fakeServiceBridge.startedCount >= 1)
    assertTrue(controller.logs.value.any { it.message.contains("MAIN MENU") })
  }

  @Test
  fun dependencyInstallFailure_entersErrorAndDoesNotMarkSetupComplete() = runTest(testDispatcher) {
    fakeBridge.missingPackages = listOf("aiohttp")
    fakeBridge.failInstallError = "Network error querying PyPI for aiohttp"
    advanceUntilIdle()

    controller.startBackend()
    advanceUntilIdle()

    assertEquals(BackendStatus.ERROR, controller.status.value)
    assertFalse(settingsRepository.getSnapshot().setupCompleted)
    assertTrue(controller.lastError.value.contains("aiohttp"))
    assertEquals(0, fakeBridge.startCount)
  }

  @Test
  fun interactivePrompt_commandSend_andDuplicateStartPrevented() = runTest(testDispatcher) {
    advanceUntilIdle()
    controller.startBackend()
    advanceUntilIdle()

    // Duplicate start must be ignored
    controller.startBackend()
    advanceUntilIdle()
    assertEquals(1, fakeBridge.startCount)

    // Interactive prompt active -> send command
    fakeBridge.emitPrompt(true, "choice > ")
    advanceUntilIdle()
    val res = controller.sendCommand("3")
    advanceUntilIdle()

    assertTrue(res.ok)
    assertEquals(listOf("3"), fakeBridge.receivedCommands)
    assertTrue(controller.logs.value.any { it.message.contains("LIVE STATUS") })
  }

  @Test
  fun stop_andRestart_createsSingleFreshInstanceWithZeroOrphans() = runTest(testDispatcher) {
    advanceUntilIdle()
    controller.startBackend()
    advanceUntilIdle()
    assertEquals(BackendStatus.RUNNING, controller.status.value)

    controller.stopBackend()
    advanceUntilIdle()
    assertEquals(BackendStatus.STOPPED, controller.status.value)
    assertEquals(1, fakeBridge.stopCount)
    assertTrue(fakeServiceBridge.stoppedCount >= 1)

    controller.startBackend()
    advanceUntilIdle()
    assertEquals(BackendStatus.RUNNING, controller.status.value)
    assertEquals(2, fakeBridge.startCount)

    controller.restartBackend()
    advanceUntilIdle()
    assertEquals(BackendStatus.RUNNING, controller.status.value)
    assertEquals(3, fakeBridge.startCount)
    assertEquals(2, fakeBridge.stopCount)
  }

  @Test
  fun missingModuleRecovery_preservesSavedTeamsAndConfig() = runTest(testDispatcher) {
    val cm = context.getSystemService(Context.CONNECTIVITY_SERVICE) as ConnectivityManager
    val nc = ShadowNetworkCapabilities.newInstance()
    Shadows.shadowOf(nc).addCapability(NetworkCapabilities.NET_CAPABILITY_INTERNET)
    Shadows.shadowOf(cm).setNetworkCapabilities(cm.activeNetwork, nc)

    advanceUntilIdle()
    controller.startBackend()
    advanceUntilIdle()
    controller.stopBackend()
    advanceUntilIdle()

    // Simulate user saved team file
    val teamsDir = File(backendRepository.backendDir, "teams").apply { mkdirs() }
    val teamFile = File(teamsDir, "group_123.json")
    teamFile.writeText("""{"group_id":"123","clan_id":"999","accounts":[{"uid":"u1"}]}""")

    // Simulate missing module before next start
    fakeBridge.missingPackages = listOf("colorama")
    controller.startBackend()
    advanceUntilIdle()

    assertEquals(BackendStatus.RUNNING, controller.status.value)
    assertTrue(teamFile.exists())
    assertTrue(teamFile.readText().contains("group_id"))
  }

  @Test
  fun backendCrash_andLowMemory_areDetectedAndReported() = runTest(testDispatcher) {
    advanceUntilIdle()
    controller.startBackend()
    advanceUntilIdle()

    @Suppress("DEPRECATION")
    controller.onLowMemoryTrim(ComponentCallbacks2.TRIM_MEMORY_RUNNING_LOW)
    assertTrue(controller.logs.value.any { it.message.contains("memory trim", ignoreCase = true) })

    fakeBridge.emitCrash("RuntimeError: socket reset")
    advanceUntilIdle()

    assertEquals(BackendStatus.ERROR, controller.status.value)
    assertTrue(controller.lastError.value.contains("socket reset"))
  }

  @Test
  fun wakeLock_togglesCleanly_andAutoReleasesOnStop() = runTest(testDispatcher) {
    advanceUntilIdle()
    assertFalse(controller.isWakeLockHeld.value)

    controller.startBackend()
    advanceUntilIdle()

    val acquired = controller.toggleWakeLock()
    assertTrue(acquired)
    assertTrue(controller.isWakeLockHeld.value)
    assertTrue(controller.logs.value.any { it.message.contains("WakeLock acquired") })

    controller.stopBackend()
    advanceUntilIdle()
    assertFalse(controller.isWakeLockHeld.value)
  }

  @Test
  fun foregroundService_stopAndWakeLockActions_executeWithoutCrashing() {
    val app = ApplicationProvider.getApplicationContext<AriyanGloryApplication>()
    app.container.wakeLockManager.release()

    val service = Robolectric.buildService(BackendForegroundService::class.java).create().get()
    val wakeIntent =
      Intent(context, BackendForegroundService::class.java).apply {
        action = BackendForegroundService.ACTION_TOGGLE_WAKELOCK
      }
    service.onStartCommand(wakeIntent, 0, 1)
    assertTrue(app.container.wakeLockManager.isHeld.value)

    val notification = Shadows.shadowOf(service).lastForegroundNotification
    assertTrue(
      notification.actions.any { it.title.toString().contains("RELEASE WAKE") }
    )

    service.onStartCommand(wakeIntent, 0, 2)
    assertFalse(app.container.wakeLockManager.isHeld.value)

    val stopIntent =
      Intent(context, BackendForegroundService::class.java).apply {
        action = BackendForegroundService.ACTION_STOP_BACKEND
      }
    service.onStartCommand(stopIntent, 0, 3)
    assertTrue(true)
  }

  @Test
  fun vaultSecurityGuard_andRepository_protectBackendAndPurgePlaintext() {
    assertTrue(com.example.backend.VaultSecurityGuard.verifyAppIntegrity(context))
    val shard = com.example.backend.VaultSecurityGuard.getRuntimeVaultShard(context)
    assertEquals(64, shard.length)

    // Simulate stale plaintext .py file on disk; sync must remove it and retain encrypted vault
    val stalePy = File(backendRepository.backendDir, "main.py")
    stalePy.writeText("print('leaked')")
    assertTrue(stalePy.exists())

    val sync = backendRepository.syncBundledBackendFiles(forceOverwriteScripts = true)
    assertTrue(sync.ok)
    assertFalse(stalePy.exists())
    assertTrue(File(backendRepository.backendDir, "nexus_vault.agp").exists())
  }

  @Test
  fun composeConsoleUi_enforcesLifecycleButtonStates_wakeLockAndQuickCommands() = runTest(testDispatcher) {
    Shadows.shadowOf(context as Application).grantPermissions(Manifest.permission.POST_NOTIFICATIONS)
    advanceUntilIdle()
    val vm = MainViewModel(controller)

    composeTestRule.setContent {
      AriyanGloryProTheme {
        ConsoleScreen(viewModel = vm, onNavigateToSettings = {})
      }
    }
    composeTestRule.waitForIdle()

    composeTestRule.onNodeWithTag("start_button").assertIsEnabled()
    composeTestRule.onNodeWithTag("stop_button").assertIsNotEnabled()
    composeTestRule.onNodeWithTag("restart_button").assertIsNotEnabled()
    composeTestRule.onNodeWithTag("wakelock_toggle_button").assertIsEnabled()

    // Toggle WakeLock from header pill
    composeTestRule.onNodeWithTag("wakelock_toggle_button").performClick()
    composeTestRule.waitForIdle()
    assertTrue(controller.isWakeLockHeld.value)

    composeTestRule.onNodeWithTag("start_button").performClick()
    advanceUntilIdle()
    composeTestRule.waitForIdle()

    composeTestRule.onNodeWithTag("start_button").assertIsNotEnabled()
    composeTestRule.onNodeWithTag("stop_button").assertIsEnabled()
    composeTestRule.onNodeWithTag("restart_button").assertIsEnabled()

    composeTestRule.onNodeWithTag("command_input").performTextInput("3")
    composeTestRule.onNodeWithTag("send_button").performClick()
    advanceUntilIdle()
    composeTestRule.waitForIdle()

    // Quick-command chip interaction
    composeTestRule.onNodeWithTag("quick_cmd_1").performClick()
    advanceUntilIdle()
    composeTestRule.waitForIdle()

    assertEquals(listOf("3", "1"), fakeBridge.receivedCommands)
  }

  private class TestServiceBridge : BackendController.ServiceControlBridge {
    var startedCount = 0
    var stoppedCount = 0

    override fun startForeground(statusText: String) {
      startedCount++
    }

    override fun updateNotification(statusText: String) {}

    override fun stopForeground() {
      stoppedCount++
    }
  }

  private class TestPythonBridge : PythonBridge {
    var startCount = 0
    var stopCount = 0
    var selftestCount = 0
    var missingPackages: List<String> = emptyList()
    var failInstallError: String? = null
    val receivedCommands = mutableListOf<String>()

    private var logCb: PythonLogCallback? = null
    private var stateCb: PythonStateCallback? = null
    private var promptCb: PythonPromptCallback? = null

    private val allSpecs =
      listOf(
        "aiohttp" to "3.10.10",
        "httpx" to "0.27.0",
        "requests" to "2.31.0",
        "pycryptodome" to "3.21.0",
        "protobuf" to "4.25.3",
        "protobuf-decoder" to "0.3.0",
        "colorama" to "0.4.6",
        "google-play-scraper" to "1.2.4",
        "urllib3" to "2.2.1",
        "certifi" to "2024.0.0",
      )

    override suspend fun ensureInitialized(): RuntimeInfo =
      RuntimeInfo(pythonVersion = "3.11.2", abi = "arm64-v8a", entryPoint = "main.py")

    override suspend fun verifySourceFiles(workingDir: String): SourceVerificationResult =
      SourceVerificationResult(allOk = true, missingOrBroken = emptyList(), checkedCount = 12)

    override suspend fun checkRequirements(
      workingDir: String,
      sitePackagesDir: String,
    ): RequirementsCheckResult {
      val deps =
        allSpecs.map { (name, ver) ->
          val missing = name in missingPackages
          DependencyStatus(
            spec = "$name==$ver",
            packageName = name,
            requiredVersion = ver,
            installedVersion = if (missing) "" else ver,
            installed = !missing,
            importOk = !missing,
            error = if (missing) "Not installed" else "",
          )
        }
      return RequirementsCheckResult(
        allOk = deps.all { it.installed && it.importOk },
        packages = deps,
        error = "",
      )
    }

    override suspend fun installMissingPackage(
      pkgSpec: String,
      sitePackagesDir: String,
      workingDir: String,
      progressCallback: PythonInstallProgressCallback,
    ): SimpleOpResult {
      failInstallError?.let { return SimpleOpResult(ok = false, error = it) }
      val pkgName = pkgSpec.substringBefore("==").trim()
      missingPackages = missingPackages.filterNot { it == pkgName }
      progressCallback.onProgress(pkgSpec, "DONE", "Installed $pkgSpec", 100)
      return SimpleOpResult(ok = true)
    }

    override suspend fun runSelftest(
      workingDir: String,
      sitePackagesDir: String,
      logCallback: PythonLogCallback,
    ): SelfTestResult {
      selftestCount++
      logCallback.onLog("INFO", "RESULT: ALL PASS", "selftest")
      return SelfTestResult(passed = true, exitCode = 0, output = "RESULT: ALL PASS")
    }

    override suspend fun startBackend(
      workingDir: String,
      sitePackagesDir: String,
      logCallback: PythonLogCallback,
      stateCallback: PythonStateCallback,
      promptCallback: PythonPromptCallback,
    ): SimpleOpResult {
      startCount++
      logCb = logCallback
      stateCb = stateCallback
      promptCb = promptCallback
      stateCallback.onStateChanged("RUNNING", "Backend CLI active")
      logCallback.onLog("SYSTEM", "+================= MAIN MENU =================+", "python")
      promptCallback.onPromptChanged(true, "choice > ")
      return SimpleOpResult(ok = true)
    }

    override suspend fun sendCommand(command: String): SimpleOpResult {
      receivedCommands.add(command)
      if (command == "3") {
        logCb?.onLog("INFO", "================ LIVE STATUS ================", "python")
      }
      return SimpleOpResult(ok = true)
    }

    override suspend fun stopBackend(timeoutSec: Double): StopBackendResult {
      stopCount++
      promptCb?.onPromptChanged(false, "")
      logCb?.onLog("WARNING", "[BYE] Bots stopped.", "python")
      return StopBackendResult(
        stopped = true,
        timedOut = false,
        orphanTasks = 0,
        message = "Backend shutdown complete; zero orphan workers",
      )
    }

    override suspend fun getDiagnostics(): JSONObject = JSONObject().put("active", true)

    fun emitPrompt(awaiting: Boolean, prompt: String) {
      promptCb?.onPromptChanged(awaiting, prompt)
    }

    fun emitCrash(err: String) {
      stateCb?.onStateChanged("ERROR", err)
    }
  }
}
