package com.example.ui.components

import androidx.compose.animation.animateColorAsState
import androidx.compose.animation.core.Spring
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.spring
import androidx.compose.animation.core.tween
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.interaction.collectIsPressedAsState
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyRow
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.outlined.Memory
import androidx.compose.material.icons.outlined.Terminal
import androidx.compose.material.icons.outlined.Timer
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableLongStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.example.backend.BackendDataSummary
import com.example.backend.BackendStatus
import com.example.ui.theme.CyberPalette
import com.example.ui.theme.JetBrainsMonoFontFamily
import com.example.ui.theme.OrbitronFontFamily
import kotlinx.coroutines.delay

private data class QuickCommandChip(
  val code: String,
  val label: String,
  val accent: Color,
)

private val QUICK_COMMANDS =
  listOf(
    QuickCommandChip("1", "1 • SQUAD", CyberPalette.NeonCyan),
    QuickCommandChip("2", "2 • ADD ACC", CyberPalette.NeonPurple),
    QuickCommandChip("3", "3 • STATUS", CyberPalette.NeonGreen),
    QuickCommandChip("4", "4 • PAUSE", CyberPalette.WarningYellow),
    QuickCommandChip("5", "5 • RESUME", CyberPalette.NeonCyan),
    QuickCommandChip("6", "6 • STOP BOTS", CyberPalette.ErrorRed),
    QuickCommandChip("0", "0 • EXIT", CyberPalette.SecondaryText),
  )

@Composable
fun TelemetryStrip(
  status: BackendStatus,
  startedAtMs: Long?,
  logCount: Int,
  dataSummary: BackendDataSummary,
  onQuickCommand: (String) -> Unit,
  modifier: Modifier = Modifier,
) {
  var nowMs by remember { mutableLongStateOf(System.currentTimeMillis()) }

  LaunchedEffect(startedAtMs, status) {
    if (startedAtMs != null && (status == BackendStatus.RUNNING || status == BackendStatus.STARTING)) {
      while (true) {
        nowMs = System.currentTimeMillis()
        delay(1_000L)
      }
    }
  }

  val uptimeLabel =
    if (startedAtMs != null && (status == BackendStatus.RUNNING || status == BackendStatus.STARTING)) {
      formatElapsedDuration((nowMs - startedAtMs).coerceAtLeast(0L))
    } else {
      "STANDBY"
    }

  val commandsEnabled = status == BackendStatus.RUNNING

  Column(
    modifier =
      modifier
        .fillMaxWidth()
        .clip(RoundedCornerShape(16.dp))
        .background(
          Brush.horizontalGradient(
            listOf(
              CyberPalette.CardBackground.copy(alpha = 0.85f),
              CyberPalette.SecondaryBackground.copy(alpha = 0.85f),
            )
          )
        )
        .border(1.dp, CyberPalette.SubtleBorder, RoundedCornerShape(16.dp))
        .padding(vertical = 7.dp),
    verticalArrangement = Arrangement.spacedBy(6.dp),
  ) {
    Row(
      modifier = Modifier.fillMaxWidth().padding(horizontal = 10.dp),
      horizontalArrangement = Arrangement.spacedBy(6.dp),
      verticalAlignment = Alignment.CenterVertically,
    ) {
      TelemetryBadge(
        icon = Icons.Outlined.Timer,
        label = uptimeLabel,
        accent = if (startedAtMs != null) CyberPalette.NeonGreen else CyberPalette.SecondaryText,
        modifier = Modifier.weight(1f),
      )
      TelemetryBadge(
        icon = Icons.Outlined.Terminal,
        label = "$logCount LOGS • ${dataSummary.savedTeamsCount} TEAMS",
        accent = CyberPalette.NeonCyan,
        modifier = Modifier.weight(1.25f),
      )
      TelemetryBadge(
        icon = Icons.Outlined.Memory,
        label = "${dataSummary.availableRamMb}MB",
        accent = CyberPalette.NeonPurple,
        modifier = Modifier.weight(0.85f),
      )
    }

    LazyRow(
      contentPadding = PaddingValues(horizontal = 10.dp),
      horizontalArrangement = Arrangement.spacedBy(6.dp),
      modifier = Modifier.fillMaxWidth().testTag("quick_commands_row"),
    ) {
      items(QUICK_COMMANDS, key = { it.code }) { chip ->
        QuickCommandPill(
          chip = chip,
          enabled = commandsEnabled,
          onClick = { onQuickCommand(chip.code) },
        )
      }
    }
  }
}

@Composable
private fun TelemetryBadge(
  icon: ImageVector,
  label: String,
  accent: Color,
  modifier: Modifier = Modifier,
) {
  Row(
    modifier =
      modifier
        .clip(RoundedCornerShape(10.dp))
        .background(accent.copy(alpha = 0.09f))
        .border(0.8.dp, accent.copy(alpha = 0.35f), RoundedCornerShape(10.dp))
        .padding(horizontal = 7.dp, vertical = 4.dp),
    verticalAlignment = Alignment.CenterVertically,
    horizontalArrangement = Arrangement.Center,
  ) {
    Icon(
      imageVector = icon,
      contentDescription = null,
      tint = accent,
      modifier = Modifier.size(12.dp),
    )
    Spacer(modifier = Modifier.width(4.dp))
    Text(
      text = label,
      style = MaterialTheme.typography.labelSmall.copy(
        fontFamily = JetBrainsMonoFontFamily,
        fontSize = 10.sp,
        fontWeight = FontWeight.Medium,
      ),
      color = CyberPalette.PrimaryText,
      maxLines = 1,
    )
  }
}

@Composable
private fun QuickCommandPill(
  chip: QuickCommandChip,
  enabled: Boolean,
  onClick: () -> Unit,
) {
  val interactionSource = remember { MutableInteractionSource() }
  val pressed by interactionSource.collectIsPressedAsState()
  val scale by
    animateFloatAsState(
      targetValue = if (pressed && enabled) 0.92f else 1f,
      animationSpec = spring(dampingRatio = Spring.DampingRatioMediumBouncy, stiffness = Spring.StiffnessMedium),
      label = "chipScale",
    )
  val borderColor by
    animateColorAsState(
      targetValue = if (enabled) chip.accent.copy(alpha = 0.7f) else CyberPalette.SecondaryText.copy(alpha = 0.2f),
      animationSpec = tween(250),
      label = "chipBorder",
    )

  Box(
    contentAlignment = Alignment.Center,
    modifier =
      Modifier
        .graphicsLayer {
          scaleX = scale
          scaleY = scale
        }
        .heightIn(min = 32.dp)
        .clip(RoundedCornerShape(10.dp))
        .background(
          if (enabled) chip.accent.copy(alpha = 0.14f)
          else CyberPalette.CardBackground.copy(alpha = 0.55f)
        )
        .border(1.dp, borderColor, RoundedCornerShape(10.dp))
        .clickable(
          interactionSource = interactionSource,
          indication = null,
          enabled = enabled,
          role = Role.Button,
          onClick = onClick,
        )
        .padding(horizontal = 10.dp, vertical = 5.dp)
        .testTag("quick_cmd_${chip.code}"),
  ) {
    Text(
      text = chip.label,
      style = MaterialTheme.typography.labelSmall.copy(
        fontFamily = OrbitronFontFamily,
        fontSize = 9.5.sp,
        fontWeight = FontWeight.Bold,
        letterSpacing = 0.5.sp,
      ),
      color = if (enabled) chip.accent else CyberPalette.SecondaryText.copy(alpha = 0.42f),
    )
  }
}

private fun formatElapsedDuration(elapsedMs: Long): String {
  val totalSeconds = elapsedMs / 1000L
  val hours = totalSeconds / 3600L
  val minutes = (totalSeconds % 3600L) / 60L
  val seconds = totalSeconds % 60L
  return String.format("%02d:%02d:%02d", hours, minutes, seconds)
}
