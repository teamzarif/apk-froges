package com.example.ui.screens

import android.Manifest
import android.content.ClipData
import android.content.ClipboardManager
import android.content.Context
import android.content.pm.PackageManager
import android.os.Build
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.core.tween
import androidx.compose.animation.expandVertically
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.shrinkVertically
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.imePadding
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Scaffold
import androidx.compose.material3.SnackbarHost
import androidx.compose.material3.SnackbarHostState
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.core.content.ContextCompat
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import com.example.backend.BackendStatus
import com.example.ui.MainViewModel
import com.example.ui.components.AnimatedCyberBackground
import com.example.ui.components.CommandInputBar
import com.example.ui.components.CyberHeader
import com.example.ui.components.LifecycleControlsRow
import com.example.ui.components.LiveConsolePanel
import com.example.ui.components.TelemetryStrip
import com.example.ui.theme.CyberPalette

@Composable
fun ConsoleScreen(
  viewModel: MainViewModel,
  onNavigateToSettings: () -> Unit,
) {
  val context = LocalContext.current
  val status by viewModel.status.collectAsStateWithLifecycle()
  val logs by viewModel.logs.collectAsStateWithLifecycle()
  val installProgress by viewModel.installProgress.collectAsStateWithLifecycle()
  val runtimeInfo by viewModel.runtimeInfo.collectAsStateWithLifecycle()
  val promptState by viewModel.promptState.collectAsStateWithLifecycle()
  val dataSummary by viewModel.dataSummary.collectAsStateWithLifecycle()
  val lastError by viewModel.lastError.collectAsStateWithLifecycle()
  val settings by viewModel.settings.collectAsStateWithLifecycle()
  val commandInput by viewModel.commandInput.collectAsStateWithLifecycle()
  val isWakeLockHeld by viewModel.isWakeLockHeld.collectAsStateWithLifecycle()
  val startedAtMs by viewModel.startedAtMs.collectAsStateWithLifecycle()

  val snackbarHostState = remember { SnackbarHostState() }
  var showDiagnosticsDialog by remember { mutableStateOf(false) }

  val notificationPermissionLauncher =
    rememberLauncherForActivityResult(
      contract = ActivityResultContracts.RequestPermission(),
      onResult = { _ ->
        viewModel.onStartClicked()
      },
    )

  LaunchedEffect(Unit) {
    viewModel.uiMessages.collect { message ->
      snackbarHostState.showSnackbar(message)
    }
  }

  val handleStartWithPermission = {
    if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) {
      val granted =
        ContextCompat.checkSelfPermission(context, Manifest.permission.POST_NOTIFICATIONS) ==
          PackageManager.PERMISSION_GRANTED
      if (!granted) {
        notificationPermissionLauncher.launch(Manifest.permission.POST_NOTIFICATIONS)
      } else {
        viewModel.onStartClicked()
      }
    } else {
      viewModel.onStartClicked()
    }
  }

  Scaffold(
    containerColor = CyberPalette.Background,
    contentWindowInsets = WindowInsets(0, 0, 0, 0),
  ) { _ ->
    AnimatedCyberBackground(modifier = Modifier.fillMaxSize()) {
      Column(
        modifier =
          Modifier
            .align(Alignment.TopCenter)
            .fillMaxSize()
            .widthIn(max = 840.dp)
            .statusBarsPadding()
            .navigationBarsPadding()
            .imePadding()
            .padding(horizontal = 12.dp, vertical = 8.dp),
        verticalArrangement = Arrangement.spacedBy(9.dp),
      ) {
        CyberHeader(
          status = status,
          isWakeLockHeld = isWakeLockHeld,
          onToggleWakeLock = { viewModel.onToggleWakeLock() },
          onOpenSettings = onNavigateToSettings,
        )

        TelemetryStrip(
          status = status,
          startedAtMs = startedAtMs,
          logCount = logs.size,
          dataSummary = dataSummary,
          onQuickCommand = { code -> viewModel.onQuickCommand(code) },
        )

        AnimatedVisibility(
          visible = installProgress.active,
          enter = expandVertically(tween(240)) + fadeIn(tween(220)),
          exit = shrinkVertically(tween(200)) + fadeOut(tween(180)),
        ) {
          Column(
            modifier =
              Modifier
                .fillMaxWidth()
                .clip(RoundedCornerShape(14.dp))
                .background(CyberPalette.CardBackground.copy(alpha = 0.92f))
                .border(
                  1.dp,
                  CyberPalette.NeonPurple.copy(alpha = 0.65f),
                  RoundedCornerShape(14.dp),
                )
                .padding(horizontal = 12.dp, vertical = 10.dp)
                .testTag("install_progress_card"),
            verticalArrangement = Arrangement.spacedBy(6.dp),
          ) {
            Row(
              modifier = Modifier.fillMaxWidth(),
              horizontalArrangement = Arrangement.SpaceBetween,
              verticalAlignment = Alignment.CenterVertically,
            ) {
              Text(
                text = "${installProgress.stage}: ${installProgress.currentPackage}",
                style = MaterialTheme.typography.labelSmall,
                color = CyberPalette.NeonCyan,
                maxLines = 1,
                overflow = TextOverflow.Ellipsis,
                modifier = Modifier.weight(1f),
              )
              Text(
                text = "${installProgress.percent}%",
                style = MaterialTheme.typography.labelSmall,
                color = CyberPalette.NeonGreen,
              )
            }
            LinearProgressIndicator(
              progress = { installProgress.percent / 100f },
              color = CyberPalette.NeonCyan,
              trackColor = CyberPalette.SecondaryBackground,
              modifier = Modifier.fillMaxWidth().height(5.dp).clip(RoundedCornerShape(4.dp)),
            )
            Text(
              text = installProgress.detail,
              style = MaterialTheme.typography.bodySmall,
              color = CyberPalette.SecondaryText,
              maxLines = 2,
              overflow = TextOverflow.Ellipsis,
            )
          }
        }

        AnimatedVisibility(
          visible = status == BackendStatus.ERROR && lastError.isNotBlank(),
          enter = expandVertically(tween(240)) + fadeIn(tween(220)),
          exit = shrinkVertically(tween(200)) + fadeOut(tween(180)),
        ) {
          Row(
            modifier =
              Modifier
                .fillMaxWidth()
                .clip(RoundedCornerShape(14.dp))
                .background(CyberPalette.ErrorRed.copy(alpha = 0.14f))
                .border(
                  1.dp,
                  CyberPalette.ErrorRed.copy(alpha = 0.7f),
                  RoundedCornerShape(14.dp),
                )
                .padding(horizontal = 12.dp, vertical = 8.dp)
                .testTag("error_banner"),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.SpaceBetween,
          ) {
            Text(
              text = lastError,
              style = MaterialTheme.typography.bodySmall,
              color = CyberPalette.ErrorRed,
              maxLines = 2,
              overflow = TextOverflow.Ellipsis,
              modifier = Modifier.weight(1f),
            )
            TextButton(onClick = { viewModel.onRepairDependencies() }) {
              Text("REPAIR", color = CyberPalette.NeonCyan)
            }
          }
        }

        LiveConsolePanel(
          logs = logs,
          status = status,
          autoScroll = settings.autoScrollConsole,
          onCopyLogs = {
            val text = viewModel.getLogsForCopy()
            if (text.isBlank()) {
              viewModel.notifyMessage("No console logs to copy.")
            } else {
              val cm = context.getSystemService(Context.CLIPBOARD_SERVICE) as ClipboardManager
              cm.setPrimaryClip(ClipData.newPlainText("Ariyan Glory Pro Logs", text))
              viewModel.notifyMessage("Console logs copied to clipboard.")
            }
          },
          onClearLogs = { viewModel.onClearLogs() },
          onWidgetClick = { showDiagnosticsDialog = true },
          modifier = Modifier.weight(1f),
        )

        LifecycleControlsRow(
          status = status,
          onStart = handleStartWithPermission,
          onStop = { viewModel.onStopClicked() },
          onRestart = { viewModel.onRestartClicked() },
        )

        CommandInputBar(
          value = commandInput,
          onValueChange = viewModel::onCommandInputChange,
          status = status,
          promptState = promptState,
          hasHistory = settings.commandHistory.isNotEmpty(),
          onHistoryPrev = { viewModel.onHistoryPrevious() },
          onHistoryNext = { viewModel.onHistoryNext() },
          onSend = { viewModel.onSendCommand() },
        )
      }

      SnackbarHost(
        hostState = snackbarHostState,
        modifier =
          Modifier
            .align(Alignment.TopCenter)
            .statusBarsPadding()
            .padding(top = 4.dp, start = 12.dp, end = 12.dp),
      )
    }
  }

  if (showDiagnosticsDialog) {
    AlertDialog(
      onDismissRequest = { showDiagnosticsDialog = false },
      containerColor = CyberPalette.CardBackground,
      titleContentColor = CyberPalette.NeonCyan,
      textContentColor = CyberPalette.PrimaryText,
      shape = RoundedCornerShape(20.dp),
      title = { Text("A9X RUNTIME TELEMETRY") },
      text = {
        Column(verticalArrangement = Arrangement.spacedBy(6.dp)) {
          Text("Status: ${status.label}", style = MaterialTheme.typography.bodySmall)
          Text(
            "CPU WakeLock: ${if (isWakeLockHeld) "ACTIVE (Partial)" else "OFF"}",
            style = MaterialTheme.typography.bodySmall,
            color = if (isWakeLockHeld) CyberPalette.NeonGreen else CyberPalette.SecondaryText,
          )
          Text("Entry Point: ${runtimeInfo.entryPoint}", style = MaterialTheme.typography.bodySmall)
          Text("Python: ${runtimeInfo.pythonVersion} (${runtimeInfo.abi})", style = MaterialTheme.typography.bodySmall)
          Text("Saved Teams: ${dataSummary.savedTeamsCount}", style = MaterialTheme.typography.bodySmall)
          Text("Free Storage: ${dataSummary.freeStorageMb} MB", style = MaterialTheme.typography.bodySmall)
          Text("Available RAM: ${dataSummary.availableRamMb} MB", style = MaterialTheme.typography.bodySmall)
          Spacer(modifier = Modifier.height(2.dp))
          Text(
            text = "Console Auto-Scroll: ${if (settings.autoScrollConsole) "ON" else "OFF"}",
            style = MaterialTheme.typography.bodySmall,
            color = CyberPalette.SecondaryText,
          )
        }
      },
      confirmButton = {
        TextButton(onClick = { showDiagnosticsDialog = false }) {
          Text("CLOSE", color = CyberPalette.NeonCyan)
        }
      },
      dismissButton = {
        TextButton(onClick = {
          viewModel.onToggleAutoScroll(!settings.autoScrollConsole)
        }) {
          Text(
            text = if (settings.autoScrollConsole) "PAUSE SCROLL" else "RESUME SCROLL",
            color = CyberPalette.NeonPurple,
          )
        }
      },
    )
  }
}
