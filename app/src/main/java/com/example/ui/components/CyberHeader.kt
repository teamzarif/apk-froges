package com.example.ui.components

import androidx.compose.animation.AnimatedContent
import androidx.compose.animation.animateColorAsState
import androidx.compose.animation.core.LinearEasing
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
import androidx.compose.animation.slideInVertically
import androidx.compose.animation.slideOutVertically
import androidx.compose.animation.togetherWith
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.interaction.collectIsPressedAsState
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Bolt
import androidx.compose.material.icons.outlined.Bolt
import androidx.compose.material.icons.outlined.Settings
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.material3.minimumInteractiveComponentSize
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.example.R
import com.example.backend.BackendStatus
import com.example.ui.theme.CyberPalette
import com.example.ui.theme.OrbitronFontFamily

fun statusNeonColor(status: BackendStatus): Color {
  return when (status) {
    BackendStatus.IDLE -> CyberPalette.SecondaryText
    BackendStatus.INSTALLING -> CyberPalette.NeonPurple
    BackendStatus.READY -> CyberPalette.NeonCyan
    BackendStatus.STARTING -> CyberPalette.WarningYellow
    BackendStatus.RUNNING -> CyberPalette.NeonGreen
    BackendStatus.STOPPING -> CyberPalette.WarningYellow
    BackendStatus.STOPPED -> CyberPalette.SecondaryText
    BackendStatus.ERROR -> CyberPalette.ErrorRed
  }
}

@Composable
fun CyberHeader(
  status: BackendStatus,
  isWakeLockHeld: Boolean,
  onToggleWakeLock: () -> Unit,
  onOpenSettings: () -> Unit,
  modifier: Modifier = Modifier,
) {
  val statusColor by
    animateColorAsState(
      targetValue = statusNeonColor(status),
      animationSpec = tween(350),
      label = "headerStatusColor",
    )

  val isAnimated =
    status == BackendStatus.RUNNING ||
      status == BackendStatus.STARTING ||
      status == BackendStatus.INSTALLING

  val infinite = rememberInfiniteTransition(label = "headerAnimations")
  val avatarRingRotation by
    infinite.animateFloat(
      initialValue = 0f,
      targetValue = 360f,
      animationSpec = infiniteRepeatable(tween(4_200, easing = LinearEasing), RepeatMode.Restart),
      label = "avatarRingRot",
    )
  val pulseVal by
    infinite.animateFloat(
      initialValue = 0.45f,
      targetValue = 1f,
      animationSpec = infiniteRepeatable(tween(900), RepeatMode.Reverse),
      label = "pulseVal",
    )
  val sonarScale by
    infinite.animateFloat(
      initialValue = 1f,
      targetValue = 2.3f,
      animationSpec = infiniteRepeatable(tween(1_300, easing = LinearEasing), RepeatMode.Restart),
      label = "sonarScale",
    )
  val sonarAlpha by
    infinite.animateFloat(
      initialValue = 0.65f,
      targetValue = 0f,
      animationSpec = infiniteRepeatable(tween(1_300, easing = LinearEasing), RepeatMode.Restart),
      label = "sonarAlpha",
    )

  val activePulse = if (isAnimated) pulseVal else 1f

  Box(
    modifier =
      modifier
        .fillMaxWidth()
        .shadow(
          elevation = 12.dp,
          shape = RoundedCornerShape(20.dp),
          ambientColor = statusColor.copy(alpha = 0.25f),
          spotColor = CyberPalette.NeonPurple.copy(alpha = 0.28f),
        )
        .clip(RoundedCornerShape(20.dp))
        .background(
          Brush.linearGradient(
            listOf(CyberPalette.CardBackground, CyberPalette.SecondaryBackground)
          )
        )
        .border(
          width = 1.2.dp,
          brush =
            Brush.linearGradient(
              listOf(
                CyberPalette.NeonCyan.copy(alpha = 0.55f),
                statusColor.copy(alpha = 0.45f),
                CyberPalette.NeonPurple.copy(alpha = 0.55f),
              )
            ),
          shape = RoundedCornerShape(20.dp),
        )
        .padding(horizontal = 12.dp, vertical = 10.dp)
  ) {
    Row(
      modifier = Modifier.fillMaxWidth(),
      verticalAlignment = Alignment.CenterVertically,
      horizontalArrangement = Arrangement.SpaceBetween,
    ) {
      Row(
        modifier = Modifier.weight(1f),
        verticalAlignment = Alignment.CenterVertically,
      ) {
        // Rotating neon cyber ring around logo
        Box(
          contentAlignment = Alignment.Center,
          modifier = Modifier.size(48.dp),
        ) {
          Canvas(
            modifier =
              Modifier.matchParentSize().graphicsLayer { rotationZ = avatarRingRotation }
          ) {
            val stroke = Stroke(width = 2.dp.toPx(), cap = StrokeCap.Round)
            drawArc(
              brush =
                Brush.sweepGradient(
                  listOf(CyberPalette.NeonCyan, CyberPalette.NeonPurple, CyberPalette.NeonGreen, CyberPalette.NeonCyan)
                ),
              startAngle = 0f,
              sweepAngle = 290f,
              useCenter = false,
              style = stroke,
            )
          }
          Image(
            painter = painterResource(id = R.drawable.app_icon_foreground_1797300808355),
            contentDescription = stringResource(R.string.app_name),
            contentScale = ContentScale.Crop,
            modifier = Modifier.size(40.dp).clip(CircleShape),
          )
        }

        Spacer(modifier = Modifier.width(10.dp))

        Column(modifier = Modifier.weight(1f)) {
          Row(
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.spacedBy(6.dp),
          ) {
            Text(
              text = stringResource(R.string.header_title),
              style = MaterialTheme.typography.titleMedium.copy(
                fontFamily = OrbitronFontFamily,
                fontWeight = FontWeight.Bold,
                fontSize = 13.5.sp,
                letterSpacing = 0.9.sp,
              ),
              color = CyberPalette.PrimaryText,
              maxLines = 1,
              overflow = TextOverflow.Ellipsis,
              modifier = Modifier.weight(1f, fill = false),
            )
            Box(
              modifier =
                Modifier
                  .clip(RoundedCornerShape(6.dp))
                  .background(
                    Brush.horizontalGradient(
                      listOf(
                        CyberPalette.NeonPurple.copy(alpha = 0.45f),
                        CyberPalette.NeonCyan.copy(alpha = 0.3f),
                      )
                    )
                  )
                  .border(1.dp, CyberPalette.NeonPurple.copy(alpha = 0.85f), RoundedCornerShape(6.dp))
                  .padding(horizontal = 6.dp, vertical = 2.dp)
            ) {
              Text(
                text = stringResource(R.string.vip_badge),
                style = MaterialTheme.typography.labelSmall.copy(
                  fontFamily = OrbitronFontFamily,
                  fontSize = 9.sp,
                  fontWeight = FontWeight.Bold,
                ),
                color = CyberPalette.PrimaryText,
              )
            }
          }

          Row(
            verticalAlignment = Alignment.CenterVertically,
            modifier = Modifier.padding(top = 4.dp),
          ) {
            Box(contentAlignment = Alignment.Center, modifier = Modifier.size(14.dp)) {
              if (isAnimated) {
                Box(
                  modifier =
                    Modifier
                      .size(8.dp)
                      .graphicsLayer {
                        scaleX = sonarScale
                        scaleY = sonarScale
                        alpha = sonarAlpha
                      }
                      .clip(CircleShape)
                      .background(statusColor)
                )
              }
              Box(
                modifier =
                  Modifier
                    .size(8.dp)
                    .alpha(activePulse)
                    .clip(CircleShape)
                    .background(statusColor)
              )
            }
            Spacer(modifier = Modifier.width(5.dp))
            AnimatedContent(
              targetState = status.label,
              transitionSpec = {
                (slideInVertically { it / 2 } + fadeIn(tween(200))) togetherWith
                  (slideOutVertically { -it / 2 } + fadeOut(tween(150)))
              },
              label = "statusLabel",
            ) { label ->
              Text(
                text = "STATUS: $label",
                style = MaterialTheme.typography.labelSmall.copy(fontSize = 11.sp),
                color = statusColor,
                maxLines = 1,
                overflow = TextOverflow.Ellipsis,
                modifier = Modifier.testTag("header_status_text"),
              )
            }
          }
        }
      }

      Spacer(modifier = Modifier.width(6.dp))

      Row(verticalAlignment = Alignment.CenterVertically) {
        WakeLockPillButton(
          isHeld = isWakeLockHeld,
          pulseVal = pulseVal,
          onClick = onToggleWakeLock,
        )

        val settingsInteraction = remember { MutableInteractionSource() }
        val settingsPressed by settingsInteraction.collectIsPressedAsState()
        val settingsScale by
          animateFloatAsState(
            targetValue = if (settingsPressed) 0.88f else 1f,
            animationSpec = spring(dampingRatio = Spring.DampingRatioMediumBouncy),
            label = "settingsScale",
          )

        IconButton(
          onClick = onOpenSettings,
          interactionSource = settingsInteraction,
          modifier =
            Modifier
              .size(48.dp)
              .graphicsLayer {
                scaleX = settingsScale
                scaleY = settingsScale
              }
              .testTag("settings_button"),
        ) {
          Icon(
            imageVector = Icons.Outlined.Settings,
            contentDescription = stringResource(R.string.settings_title),
            tint = CyberPalette.NeonCyan,
          )
        }
      }
    }
  }
}

@Composable
private fun WakeLockPillButton(
  isHeld: Boolean,
  pulseVal: Float,
  onClick: () -> Unit,
) {
  val interactionSource = remember { MutableInteractionSource() }
  val pressed by interactionSource.collectIsPressedAsState()
  val scale by
    animateFloatAsState(
      targetValue = if (pressed) 0.9f else 1f,
      animationSpec = spring(dampingRatio = Spring.DampingRatioMediumBouncy),
      label = "wakeScale",
    )
  val accent by
    animateColorAsState(
      targetValue = if (isHeld) CyberPalette.NeonGreen else CyberPalette.SecondaryText,
      animationSpec = tween(260),
      label = "wakeAccent",
    )

  Row(
    verticalAlignment = Alignment.CenterVertically,
    horizontalArrangement = Arrangement.Center,
    modifier =
      Modifier
        .minimumInteractiveComponentSize()
        .heightIn(min = 36.dp)
        .graphicsLayer {
          scaleX = scale
          scaleY = scale
        }
        .clip(RoundedCornerShape(12.dp))
        .background(
          if (isHeld) CyberPalette.NeonGreen.copy(alpha = 0.16f)
          else CyberPalette.SecondaryBackground.copy(alpha = 0.8f)
        )
        .border(
          width = 1.dp,
          color = accent.copy(alpha = if (isHeld) 0.85f else 0.35f),
          shape = RoundedCornerShape(12.dp),
        )
        .clickable(
          interactionSource = interactionSource,
          indication = null,
          role = Role.Button,
          onClick = onClick,
        )
        .padding(horizontal = 8.dp, vertical = 6.dp)
        .semantics {
          contentDescription = if (isHeld) "Release CPU WakeLock" else "Acquire CPU WakeLock"
        }
        .testTag("wakelock_toggle_button"),
  ) {
    Icon(
      imageVector = if (isHeld) Icons.Filled.Bolt else Icons.Outlined.Bolt,
      contentDescription = null,
      tint = accent,
      modifier = Modifier.size(15.dp).alpha(if (isHeld) pulseVal else 0.75f),
    )
    Spacer(modifier = Modifier.width(3.dp))
    Text(
      text = stringResource(if (isHeld) R.string.wakelock_on else R.string.wakelock_off),
      style = MaterialTheme.typography.labelSmall.copy(
        fontFamily = OrbitronFontFamily,
        fontSize = 9.sp,
        fontWeight = FontWeight.Bold,
        letterSpacing = 0.4.sp,
      ),
      color = accent,
      maxLines = 1,
    )
  }
}
