package com.example

import android.app.Application
import android.content.ComponentCallbacks2
import android.content.Context
import com.example.backend.BackendController
import com.example.backend.BackendLogManager
import com.example.backend.BackendRepository
import com.example.backend.ChaquopyPythonBridge
import com.example.backend.CommandManager
import com.example.backend.DependencyInstaller
import com.example.backend.PythonRuntimeManager
import com.example.data.SettingsRepository

class AppContainer(context: Context) {
  private val appContext = context.applicationContext

  val settingsRepository = SettingsRepository(appContext)
  val backendRepository = BackendRepository(appContext)
  val logManager = BackendLogManager { backendRepository.logsFile }
  val pythonBridge = ChaquopyPythonBridge(appContext)
  val runtimeManager = PythonRuntimeManager(pythonBridge, backendRepository, logManager)
  val dependencyInstaller =
    DependencyInstaller(appContext, runtimeManager, backendRepository, settingsRepository, logManager)
  val commandManager = CommandManager(runtimeManager, settingsRepository, logManager)
  val wakeLockManager = com.example.backend.WakeLockManager(appContext)
  val backendController =
    BackendController(
      context = appContext,
      runtimeManager = runtimeManager,
      dependencyInstaller = dependencyInstaller,
      commandManager = commandManager,
      backendRepository = backendRepository,
      settingsRepository = settingsRepository,
      logManager = logManager,
      wakeLockManager = wakeLockManager,
    )
}

class AriyanGloryApplication : Application() {
  lateinit var container: AppContainer
    private set

  override fun onCreate() {
    super.onCreate()
    container = AppContainer(this)
  }

  override fun onTrimMemory(level: Int) {
    super.onTrimMemory(level)
    if (::container.isInitialized && level >= ComponentCallbacks2.TRIM_MEMORY_RUNNING_LOW) {
      container.backendController.onLowMemoryTrim(level)
    }
  }
}
