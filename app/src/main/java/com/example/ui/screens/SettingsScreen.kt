package com.example.ui.screens

import androidx.activity.compose.BackHandler
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ArrowBack
import androidx.compose.material.icons.outlined.Archive
import androidx.compose.material.icons.outlined.Build
import androidx.compose.material.icons.outlined.DeleteSweep
import androidx.compose.material.icons.outlined.Download
import androidx.compose.material.icons.outlined.RestartAlt
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Scaffold
import androidx.compose.material3.SnackbarHost
import androidx.compose.material3.SnackbarHostState
import androidx.compose.material3.Switch
import androidx.compose.material3.SwitchDefaults
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import com.example.R
import com.example.backend.BackendStatus
import com.example.ui.MainViewModel
import com.example.ui.components.AnimatedCyberBackground
import com.example.ui.theme.CyberPalette
import com.example.ui.theme.JetBrainsMonoFontFamily
import com.example.ui.theme.OrbitronFontFamily
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext

@Composable
fun SettingsScreen(
  viewModel: MainViewModel,
  onBack: () -> Unit,
) {
  BackHandler(onBack = onBack)

  val context = LocalContext.current
  val scope = rememberCoroutineScope()
  val status by viewModel.status.collectAsStateWithLifecycle()
  val runtimeInfo by viewModel.runtimeInfo.collectAsStateWithLifecycle()
  val dependencies by viewModel.dependencies.collectAsStateWithLifecycle()
  val dataSummary by viewModel.dataSummary.collectAsStateWithLifecycle()
  val settings by viewModel.settings.collectAsStateWithLifecycle()
  val isWakeLockHeld by viewModel.isWakeLockHeld.collectAsStateWithLifecycle()

  val snackbarHostState = remember { SnackbarHostState() }
  var showResetDialog by remember { mutableStateOf(false) }
  var showRemoveAccountsDialog by remember { mutableStateOf(false) }

  val exportLogsLauncher =
    rememberLauncherForActivityResult(
      contract = ActivityResultContracts.CreateDocument("text/plain"),
    ) { uri ->
      if (uri != null) {
        scope.launch {
          try {
            val report = viewModel.buildDiagnosticReport()
            withContext(Dispatchers.IO) {
              context.contentResolver.openOutputStream(uri)?.use { out ->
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

  val exportBackupLauncher =
    rememberLauncherForActivityResult(
      contract = ActivityResultContracts.CreateDocument("application/zip"),
    ) { uri ->
      if (uri != null) {
        scope.launch {
          try {
            val fileCount =
              withContext(Dispatchers.IO) {
                context.contentResolver.openOutputStream(uri)?.use { out ->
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

  LaunchedEffect(Unit) {
    viewModel.onVerifyDependencies()
  }

  LaunchedEffect(Unit) {
    viewModel.uiMessages.collect { msg ->
      snackbarHostState.showSnackbar(msg)
    }
  }



  Scaffold(
    containerColor = CyberPalette.Background,
    contentWindowInsets = WindowInsets(0, 0, 0, 0),
    snackbarHost = { SnackbarHost(hostState = snackbarHostState) },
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
            .padding(horizontal = 12.dp, vertical = 8.dp),
      ) {
        // Top navigation header
        Row(
          modifier =
            Modifier
              .fillMaxWidth()
              .clip(RoundedCornerShape(18.dp))
              .background(
                Brush.horizontalGradient(
                  listOf(CyberPalette.CardBackground, CyberPalette.SecondaryBackground)
                )
              )
              .border(1.2.dp, CyberPalette.NeonCyan.copy(alpha = 0.5f), RoundedCornerShape(18.dp))
              .padding(horizontal = 6.dp, vertical = 6.dp),
          verticalAlignment = Alignment.CenterVertically,
        ) {
          IconButton(
            onClick = onBack,
            modifier = Modifier.size(48.dp).testTag("settings_back_button"),
          ) {
            Icon(
              imageVector = Icons.AutoMirrored.Filled.ArrowBack,
              contentDescription = "Back",
              tint = CyberPalette.NeonCyan,
            )
          }
          Spacer(modifier = Modifier.width(6.dp))
          Text(
            text = stringResource(R.string.settings_title),
            style = MaterialTheme.typography.titleLarge.copy(
              fontFamily = OrbitronFontFamily,
              fontSize = 16.sp,
            ),
            color = CyberPalette.PrimaryText,
          )
        }

        Spacer(modifier = Modifier.height(10.dp))

        LazyColumn(
          modifier = Modifier.fillMaxSize(),
          contentPadding = PaddingValues(bottom = 24.dp),
          verticalArrangement = Arrangement.spacedBy(12.dp),
        ) {
          item {
            SettingsCard(title = "POWER & WAKELOCK CONTROL", accent = CyberPalette.NeonGreen) {
              ToggleRow(
                title = "CPU Partial WakeLock",
                subtitle = "Keep Python engine active with screen off (also toggleable via notification bar)",
                checked = isWakeLockHeld,
                onCheckedChange = { wantHeld ->
                  if (wantHeld != isWakeLockHeld) {
                    viewModel.onToggleWakeLock()
                  }
                },
                switchTestTag = "settings_wakelock_switch",
              )
            }
          }

          item {
            SettingsCard(title = "RUNTIME & ENVIRONMENT", accent = CyberPalette.NeonCyan) {
              InfoRow("Entry Point", runtimeInfo.entryPoint)
              InfoRow("Python Runtime", "Python ${runtimeInfo.pythonVersion} (Chaquopy)")
              InfoRow("Target ABI", runtimeInfo.abi)
              InfoRow(
                "Installation Status",
                if (settings.setupCompleted) "Verified & Cached" else "Setup Required",
                valueColor = if (settings.setupCompleted) CyberPalette.NeonGreen else CyberPalette.WarningYellow,
              )
              InfoRow("Backend State", status.label)
              InfoRow("Working Directory", runtimeInfo.workingDir.ifBlank { "App-private files/backend" })
              InfoRow("Saved Teams", "${dataSummary.savedTeamsCount} team file(s)")
              InfoRow("Free Storage / RAM", "${dataSummary.freeStorageMb} MB / ${dataSummary.availableRamMb} MB")
            }
          }

          item {
            SettingsCard(title = "DEPENDENCY STATUS", accent = CyberPalette.NeonPurple) {
              if (dependencies.isEmpty()) {
                Text(
                  text = "Press Repair / Verify below or Start on Console to inspect packages.",
                  style = MaterialTheme.typography.bodySmall,
                  color = CyberPalette.SecondaryText,
                )
              } else {
                dependencies.forEachIndexed { idx, dep ->
                  val ok = dep.installed && dep.importOk
                  Row(
                    modifier = Modifier.fillMaxWidth().padding(vertical = 4.dp),
                    horizontalArrangement = Arrangement.SpaceBetween,
                    verticalAlignment = Alignment.CenterVertically,
                  ) {
                    Column(modifier = Modifier.weight(1f)) {
                      Text(
                        text = dep.packageName,
                        style = MaterialTheme.typography.bodySmall.copy(fontWeight = FontWeight.Bold),
                        color = CyberPalette.PrimaryText,
                      )
                      Text(
                        text = "installed: ${dep.installedVersion.ifBlank { "none" }} | req: ${dep.requiredVersion.ifBlank { "any" }}",
                        style = MaterialTheme.typography.labelSmall,
                        color = CyberPalette.SecondaryText,
                        maxLines = 1,
                        overflow = TextOverflow.Ellipsis,
                      )
                    }
                    Text(
                      text = if (ok) "OK" else "MISSING",
                      style = MaterialTheme.typography.labelSmall,
                      color = if (ok) CyberPalette.NeonGreen else CyberPalette.ErrorRed,
                    )
                  }
                  if (idx < dependencies.lastIndex) {
                    HorizontalDivider(color = CyberPalette.SubtleBorder.copy(alpha = 0.25f))
                  }
                }
              }
            }
          }

          item {
            SettingsCard(title = "CONSOLE & STORAGE PREFERENCES", accent = CyberPalette.NeonGreen) {
              ToggleRow(
                title = "Auto-scroll Live Console",
                subtitle = "Keep terminal locked to latest Python output",
                checked = settings.autoScrollConsole,
                onCheckedChange = viewModel::onToggleAutoScroll,
              )
              HorizontalDivider(color = CyberPalette.SubtleBorder.copy(alpha = 0.25f))
              ToggleRow(
                title = "Persist Runtime Logs",
                subtitle = "Save sanitized logs in app-private storage",
                checked = settings.persistRuntimeLogs,
                onCheckedChange = viewModel::onTogglePersistLogs,
              )
            }
          }

          item {
            SettingsCard(title = "MAINTENANCE & TOOLS", accent = CyberPalette.NeonCyan) {
              SettingsActionButton(
                label = "Verify Dependencies",
                icon = Icons.Outlined.RestartAlt,
                accent = CyberPalette.NeonCyan,
                enabled = true,
                onClick = { viewModel.onVerifyDependencies() },
              )
              SettingsActionButton(
                label = "Repair Dependencies",
                icon = Icons.Outlined.Build,
                accent = CyberPalette.NeonPurple,
                enabled = true,
                onClick = { viewModel.onRepairDependencies() },
              )
              SettingsActionButton(
                label = "Remove Saved Accounts",
                icon = Icons.Outlined.DeleteSweep,
                accent = CyberPalette.ErrorRed,
                enabled = true,
                onClick = { showRemoveAccountsDialog = true },
              )
              HorizontalDivider(color = CyberPalette.SubtleBorder.copy(alpha = 0.25f))
              SettingsActionButton(
                label = "Export Diagnostics Report",
                icon = Icons.Outlined.Download,
                accent = CyberPalette.NeonGreen,
                enabled = true,
                onClick = { exportLogsLauncher.launch("dz_guild_bot_diagnostics.txt") },
              )
              SettingsActionButton(
                label = "Export Backup (ZIP)",
                icon = Icons.Outlined.Archive,
                accent = CyberPalette.NeonGreen,
                enabled = true,
                onClick = { exportBackupLauncher.launch("dz_guild_bot_backup.zip") },
              )
            }
          }

          item {
            SettingsCard(title = "ABOUT APPLICATION", accent = CyberPalette.NeonPurple) {
              Text(
                text = "DZ GUILD BOT v1.0",
                style = MaterialTheme.typography.titleMedium.copy(fontFamily = OrbitronFontFamily),
                color = CyberPalette.PrimaryText,
              )
              Text(
                text = "Native Android controller embedding Python 3.11 via Chaquopy with interactive CLI bridging, Foreground Service WakeLock execution, and app-private team/settings persistence.",
                style = MaterialTheme.typography.bodyMedium,
                color = CyberPalette.SecondaryText,
              )
            }
          }
        }
      }
    }
  }

  if (showResetDialog) {
    AlertDialog(
      onDismissRequest = { showResetDialog = false },
      containerColor = CyberPalette.CardBackground,
      titleContentColor = CyberPalette.ErrorRed,
      textContentColor = CyberPalette.PrimaryText,
      title = { Text("Reset App Configuration?") },
      text = {
        Text(
          "This clears cached setup flags, UI preferences, and command history. Your saved backend teams and accounts in app-private storage will NOT be deleted.",
          style = MaterialTheme.typography.bodyMedium,
        )
      },
      confirmButton = {
        TextButton(
          onClick = {
            showResetDialog = false
            viewModel.onResetConfiguration()
          }
        ) {
          Text("RESET", color = CyberPalette.ErrorRed)
        }
      },
      dismissButton = {
        TextButton(onClick = { showResetDialog = false }) {
          Text("CANCEL", color = CyberPalette.NeonCyan)
        }
      },
    )
  }

  if (showRemoveAccountsDialog) {
    AlertDialog(
      onDismissRequest = { showRemoveAccountsDialog = false },
      containerColor = CyberPalette.CardBackground,
      titleContentColor = CyberPalette.ErrorRed,
      textContentColor = CyberPalette.PrimaryText,
      title = { Text("Remove Saved Accounts?") },
      text = {
        Text(
          "This deletes the backend's saved account list. Team files and console logs are kept.",
          style = MaterialTheme.typography.bodyMedium,
        )
      },
      confirmButton = {
        TextButton(
          onClick = {
            showRemoveAccountsDialog = false
            viewModel.removeExistingAccounts()
          }
        ) {
          Text("REMOVE", color = CyberPalette.ErrorRed)
        }
      },
      dismissButton = {
        TextButton(onClick = { showRemoveAccountsDialog = false }) {
          Text("CANCEL", color = CyberPalette.NeonCyan)
        }
      },
    )
  }
}

@Composable
private fun SettingsCard(
  title: String,
  accent: Color,
  content: @Composable () -> Unit,
) {
  Column(
    modifier =
      Modifier
        .fillMaxWidth()
        .clip(RoundedCornerShape(18.dp))
        .background(CyberPalette.GlassSurface)
        .border(1.dp, accent.copy(alpha = 0.4f), RoundedCornerShape(18.dp))
        .padding(14.dp),
    verticalArrangement = Arrangement.spacedBy(8.dp),
  ) {
    Text(
      text = title,
      style = MaterialTheme.typography.labelLarge.copy(
        fontFamily = OrbitronFontFamily,
        fontSize = 12.sp,
      ),
      color = accent,
    )
    content()
  }
}

@Composable
private fun InfoRow(
  label: String,
  value: String,
  valueColor: Color = CyberPalette.PrimaryText,
) {
  Column(modifier = Modifier.fillMaxWidth()) {
    Text(
      text = label,
      style = MaterialTheme.typography.labelSmall,
      color = CyberPalette.SecondaryText,
    )
    Text(
      text = value,
      style = MaterialTheme.typography.bodySmall.copy(fontFamily = JetBrainsMonoFontFamily),
      color = valueColor,
    )
  }
}

@Composable
private fun ToggleRow(
  title: String,
  subtitle: String,
  checked: Boolean,
  onCheckedChange: (Boolean) -> Unit,
  switchTestTag: String? = null,
) {
  Row(
    modifier = Modifier.fillMaxWidth(),
    horizontalArrangement = Arrangement.SpaceBetween,
    verticalAlignment = Alignment.CenterVertically,
  ) {
    Column(modifier = Modifier.weight(1f).padding(end = 12.dp)) {
      Text(text = title, style = MaterialTheme.typography.bodyLarge, color = CyberPalette.PrimaryText)
      Text(text = subtitle, style = MaterialTheme.typography.bodyMedium, color = CyberPalette.SecondaryText)
    }
    Switch(
      checked = checked,
      onCheckedChange = onCheckedChange,
      modifier = if (switchTestTag != null) Modifier.testTag(switchTestTag) else Modifier,
      colors =
        SwitchDefaults.colors(
          checkedThumbColor = CyberPalette.Background,
          checkedTrackColor = CyberPalette.NeonCyan,
          uncheckedThumbColor = CyberPalette.SecondaryText,
          uncheckedTrackColor = CyberPalette.SecondaryBackground,
        ),
    )
  }
}

@Composable
private fun SettingsActionButton(
  label: String,
  icon: ImageVector,
  accent: Color,
  enabled: Boolean,
  onClick: () -> Unit,
  modifier: Modifier = Modifier,
) {
  OutlinedButton(
    onClick = onClick,
    enabled = enabled,
    shape = RoundedCornerShape(14.dp),
    border = BorderStroke(1.dp, accent.copy(alpha = if (enabled) 0.7f else 0.25f)),
    colors =
      ButtonDefaults.outlinedButtonColors(
        containerColor = accent.copy(alpha = if (enabled) 0.12f else 0.04f),
        contentColor = accent,
        disabledContentColor = CyberPalette.SecondaryText.copy(alpha = 0.45f),
      ),
    contentPadding = PaddingValues(horizontal = 14.dp, vertical = 12.dp),
    modifier = modifier.fillMaxWidth(),
  ) {
    Icon(imageVector = icon, contentDescription = null, modifier = Modifier.size(18.dp))
    Spacer(modifier = Modifier.width(10.dp))
    Text(
      text = label,
      style = MaterialTheme.typography.bodyLarge.copy(fontWeight = FontWeight.Medium),
      modifier = Modifier.weight(1f),
    )
  }
}
