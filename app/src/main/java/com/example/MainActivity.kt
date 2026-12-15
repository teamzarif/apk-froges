package com.example

import android.graphics.Color
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.SystemBarStyle
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.activity.viewModels
import androidx.compose.animation.core.tween
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.slideInHorizontally
import androidx.compose.animation.slideOutHorizontally
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import androidx.navigation.compose.rememberNavController
import com.example.ui.MainViewModel
import com.example.ui.screens.ConsoleScreen
import com.example.ui.screens.SettingsScreen
import com.example.ui.theme.AriyanGloryProTheme

class MainActivity : ComponentActivity() {

  private val viewModel: MainViewModel by viewModels {
    val app = application as AriyanGloryApplication
    MainViewModel.Factory(app.container.backendController)
  }

  override fun onCreate(savedInstanceState: Bundle?) {
    super.onCreate(savedInstanceState)
    enableEdgeToEdge(
      statusBarStyle = SystemBarStyle.dark(Color.TRANSPARENT),
      navigationBarStyle = SystemBarStyle.dark(Color.TRANSPARENT),
    )

    setContent {
      AriyanGloryProTheme {
        val navController = rememberNavController()
        NavHost(
          navController = navController,
          startDestination = ROUTE_CONSOLE,
          enterTransition = {
            slideInHorizontally(initialOffsetX = { it / 4 }, animationSpec = tween(280)) +
              fadeIn(tween(260))
          },
          exitTransition = {
            slideOutHorizontally(targetOffsetX = { -it / 6 }, animationSpec = tween(240)) +
              fadeOut(tween(200))
          },
          popEnterTransition = {
            slideInHorizontally(initialOffsetX = { -it / 4 }, animationSpec = tween(280)) +
              fadeIn(tween(260))
          },
          popExitTransition = {
            slideOutHorizontally(targetOffsetX = { it / 4 }, animationSpec = tween(240)) +
              fadeOut(tween(200))
          },
        ) {
          composable(ROUTE_CONSOLE) {
            ConsoleScreen(
              viewModel = viewModel,
              onNavigateToSettings = {
                navController.navigate(ROUTE_SETTINGS) {
                  launchSingleTop = true
                }
              },
            )
          }
          composable(ROUTE_SETTINGS) {
            SettingsScreen(
              viewModel = viewModel,
              onBack = { navController.popBackStack() },
            )
          }
        }
      }
    }
  }

  companion object {
    const val ROUTE_CONSOLE = "console"
    const val ROUTE_SETTINGS = "settings"
  }
}
