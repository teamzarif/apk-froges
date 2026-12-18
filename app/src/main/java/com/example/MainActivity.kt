package com.example

import android.graphics.Color
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.SystemBarStyle
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.activity.viewModels
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import com.example.ui.MainViewModel
import com.example.ui.screens.ConsoleScreen
import com.example.ui.screens.SettingsScreen
import com.example.ui.theme.DzGuildBotTheme

/**
 * Pure Compose host for the DZ Guild terminal. The previous WebView-based
 * site UI (assets/index.html + AndroidNative JS bridge) was removed; every
 * operation now runs from the native Live Console / CommandInputBar, which
 * feeds the Python backend's terminal command loop.
 */
class MainActivity : ComponentActivity() {

  private val viewModel: MainViewModel by viewModels {
    val app = application as DzGuildApplication
    MainViewModel.Factory(app.container.backendController)
  }

  override fun onCreate(savedInstanceState: Bundle?) {
    super.onCreate(savedInstanceState)
    enableEdgeToEdge(
      statusBarStyle = SystemBarStyle.dark(Color.TRANSPARENT),
      navigationBarStyle = SystemBarStyle.dark(Color.TRANSPARENT),
    )
    setContent {
      DzGuildBotTheme {
        var showSettings by remember { mutableStateOf(false) }
        if (showSettings) {
          SettingsScreen(
            viewModel = viewModel,
            onBack = { showSettings = false },
          )
        } else {
          ConsoleScreen(
            viewModel = viewModel,
            onNavigateToSettings = { showSettings = true },
          )
        }
      }
    }
  }
}
