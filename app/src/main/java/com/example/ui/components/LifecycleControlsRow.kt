package com.example.ui.components

import androidx.compose.animation.AnimatedContent
import androidx.compose.animation.animateColorAsState
import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.Spring
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.spring
import androidx.compose.animation.core.tween
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.togetherWith
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.interaction.collectIsPressedAsState
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.PlayArrow
import androidx.compose.material.icons.filled.Refresh
import androidx.compose.material.icons.filled.Stop
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.example.R
import com.example.backend.BackendStatus
import com.example.ui.theme.CyberPalette
import com.example.ui.theme.OrbitronFontFamily

@Composable
fun LifecycleControlsRow(
  status: BackendStatus,
  onStart: () -> Unit,
  onStop: () -> Unit,
  onRestart: () -> Unit,
  modifier: Modifier = Modifier,
) {
  val startEnabled =
    status == BackendStatus.IDLE ||
      status == BackendStatus.READY ||
      status == BackendStatus.STOPPED ||
      status == BackendStatus.ERROR

  val stopEnabled =
    status == BackendStatus.RUNNING ||
      status == BackendStatus.STARTING

  val restartEnabled =
    status == BackendStatus.RUNNING ||
      status == BackendStatus.ERROR

  val startBusy = status == BackendStatus.INSTALLING || status == BackendStatus.STARTING
  val stopBusy = status == BackendStatus.STOPPING

  Row(
    modifier = modifier.fillMaxWidth(),
    horizontalArrangement = Arrangement.spacedBy(10.dp),
    verticalAlignment = Alignment.CenterVertically,
  ) {
    NeonActionButton(
      label = stringResource(R.string.action_start),
      icon = Icons.Filled.PlayArrow,
      accent = CyberPalette.NeonGreen,
      enabled = startEnabled,
      loading = startBusy,
      glowPrimary = startEnabled,
      onClick = onStart,
      modifier = Modifier.weight(1f).testTag("start_button"),
    )
    NeonActionButton(
      label = stringResource(R.string.action_stop),
      icon = Icons.Filled.Stop,
      accent = CyberPalette.ErrorRed,
      enabled = stopEnabled,
      loading = stopBusy,
      glowPrimary = stopEnabled,
      onClick = onStop,
      modifier = Modifier.weight(1f).testTag("stop_button"),
    )
    NeonActionButton(
      label = stringResource(R.string.action_restart),
      icon = Icons.Filled.Refresh,
      accent = CyberPalette.NeonCyan,
      enabled = restartEnabled,
      loading = false,
      glowPrimary = false,
      onClick = onRestart,
      modifier = Modifier.weight(1f).testTag("restart_button"),
    )
  }
}

@Composable
private fun NeonActionButton(
  label: String,
  icon: ImageVector,
  accent: Color,
  enabled: Boolean,
  loading: Boolean,
  glowPrimary: Boolean,
  onClick: () -> Unit,
  modifier: Modifier = Modifier,
) {
  val interactionSource = remember { MutableInteractionSource() }
  val pressed by interactionSource.collectIsPressedAsState()
  val pressScale by
    animateFloatAsState(
      targetValue = if (pressed && enabled) 0.94f else 1f,
      animationSpec = spring(dampingRatio = Spring.DampingRatioMediumBouncy, stiffness = Spring.StiffnessMedium),
      label = "actionScale",
    )

  val activeColor by
    animateColorAsState(
      targetValue = if (enabled || loading) accent else CyberPalette.SecondaryText.copy(alpha = 0.4f),
      animationSpec = tween(250),
      label = "actionColor",
    )

  val glowPulse =
    if (glowPrimary) {
      val infinite = rememberInfiniteTransition(label = "actionGlow")
      val anim by
        infinite.animateFloat(
          initialValue = 0.55f,
          targetValue = 1f,
          animationSpec = infiniteRepeatable(tween(1_100), RepeatMode.Reverse),
          label = "glowVal",
        )
      anim
    } else {
      0.85f
    }

  val containerAlpha = if (enabled) 0.15f else 0.05f

  OutlinedButton(
    onClick = onClick,
    enabled = enabled,
    interactionSource = interactionSource,
    shape = RoundedCornerShape(14.dp),
    border =
      BorderStroke(
        width = if (glowPrimary) 1.4.dp else 1.2.dp,
        color = activeColor.copy(alpha = if (enabled) 0.85f * glowPulse else 0.25f),
      ),
    colors =
      ButtonDefaults.outlinedButtonColors(
        containerColor = activeColor.copy(alpha = containerAlpha),
        contentColor = activeColor,
        disabledContainerColor = CyberPalette.CardBackground.copy(alpha = 0.5f),
        disabledContentColor = CyberPalette.SecondaryText.copy(alpha = 0.45f),
      ),
    contentPadding = PaddingValues(horizontal = 8.dp, vertical = 12.dp),
    modifier =
      modifier
        .heightIn(min = 50.dp)
        .graphicsLayer {
          scaleX = pressScale
          scaleY = pressScale
        }
        .then(
          if (glowPrimary) {
            Modifier.shadow(
              elevation = 8.dp,
              shape = RoundedCornerShape(14.dp),
              ambientColor = accent.copy(alpha = 0.3f * glowPulse),
              spotColor = accent.copy(alpha = 0.35f * glowPulse),
            )
          } else {
            Modifier
          }
        ),
  ) {
    AnimatedContent(
      targetState = loading,
      transitionSpec = { fadeIn(tween(180)) togetherWith fadeOut(tween(150)) },
      label = "btnIconState",
    ) { isBusy ->
      if (isBusy) {
        CircularProgressIndicator(
          modifier = Modifier.size(16.dp),
          color = accent,
          strokeWidth = 2.dp,
        )
      } else {
        Icon(
          imageVector = icon,
          contentDescription = label,
          modifier = Modifier.size(18.dp),
        )
      }
    }
    Spacer(modifier = Modifier.width(5.dp))
    Text(
      text = label,
      style = MaterialTheme.typography.labelLarge.copy(
        fontFamily = OrbitronFontFamily,
        fontSize = 11.sp,
        fontWeight = FontWeight.Bold,
        letterSpacing = 0.6.sp,
      ),
      maxLines = 1,
      overflow = TextOverflow.Ellipsis,
    )
  }
}
