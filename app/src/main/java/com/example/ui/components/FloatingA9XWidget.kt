package com.example.ui.components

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
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.interaction.collectIsPressedAsState
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.material3.minimumInteractiveComponentSize
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.example.backend.BackendStatus
import com.example.ui.theme.CyberPalette
import com.example.ui.theme.OrbitronFontFamily

@Composable
fun FloatingA9XWidget(
  status: BackendStatus,
  onClick: () -> Unit,
  modifier: Modifier = Modifier,
) {
  val statusColor by
    animateColorAsState(
      targetValue = statusNeonColor(status),
      animationSpec = tween(350),
      label = "a9xStatusColor",
    )
  val isRunningOrTransition =
    status == BackendStatus.RUNNING ||
      status == BackendStatus.STARTING ||
      status == BackendStatus.INSTALLING ||
      status == BackendStatus.STOPPING

  val interactionSource = remember { MutableInteractionSource() }
  val pressed by interactionSource.collectIsPressedAsState()
  val pressScale by
    animateFloatAsState(
      targetValue = if (pressed) 0.88f else 1f,
      animationSpec = spring(dampingRatio = Spring.DampingRatioMediumBouncy, stiffness = Spring.StiffnessMedium),
      label = "a9xPressScale",
    )

  val infinite = rememberInfiniteTransition(label = "a9xOrbit")
  val animRotation by
    infinite.animateFloat(
      initialValue = 0f,
      targetValue = 360f,
      animationSpec = infiniteRepeatable(tween(2_400, easing = LinearEasing), RepeatMode.Restart),
      label = "a9xRot",
    )
  val animPulse by
    infinite.animateFloat(
      initialValue = 0.55f,
      targetValue = 1f,
      animationSpec = infiniteRepeatable(tween(800), RepeatMode.Reverse),
      label = "a9xPulse",
    )
  val rippleProgress by
    infinite.animateFloat(
      initialValue = 0f,
      targetValue = 1f,
      animationSpec = infiniteRepeatable(tween(1_700, easing = LinearEasing), RepeatMode.Restart),
      label = "a9xRipple",
    )

  val rotation = if (isRunningOrTransition) animRotation else 28f
  val pulse = if (isRunningOrTransition) animPulse else 0.75f

  Box(
    contentAlignment = Alignment.Center,
    modifier = modifier.size(72.dp),
  ) {
    if (isRunningOrTransition) {
      Box(
        modifier =
          Modifier
            .size(62.dp)
            .graphicsLayer {
              val s = 1f + rippleProgress * 0.34f
              scaleX = s
              scaleY = s
              alpha = (1f - rippleProgress) * 0.42f
            }
            .clip(CircleShape)
            .background(statusColor)
      )
    }

    Box(
      contentAlignment = Alignment.Center,
      modifier =
        Modifier
          .size(62.dp)
          .minimumInteractiveComponentSize()
          .graphicsLayer {
            scaleX = pressScale
            scaleY = pressScale
          }
          .shadow(
            elevation = 14.dp,
            shape = CircleShape,
            ambientColor = statusColor.copy(alpha = 0.5f),
            spotColor = CyberPalette.NeonPurple.copy(alpha = 0.5f),
          )
          .clip(CircleShape)
          .background(CyberPalette.CardBackground.copy(alpha = 0.95f))
          .clickable(
            interactionSource = interactionSource,
            indication = null,
            role = Role.Button,
            onClick = onClick,
          )
          .semantics { contentDescription = "A9X Runtime Widget (${status.label})" }
          .testTag("a9x_floating_widget"),
    ) {
      Canvas(modifier = Modifier.matchParentSize().padding(3.dp)) {
        val outerStroke = Stroke(width = 2.6.dp.toPx(), cap = StrokeCap.Round)
        val innerStroke = Stroke(width = 1.6.dp.toPx(), cap = StrokeCap.Round)

        drawCircle(
          color = statusColor.copy(alpha = 0.16f),
          style = outerStroke,
        )
        drawArc(
          color = statusColor,
          startAngle = rotation,
          sweepAngle = 112f,
          useCenter = false,
          style = outerStroke,
        )
        drawArc(
          color = CyberPalette.NeonPurple,
          startAngle = rotation + 180f,
          sweepAngle = 112f,
          useCenter = false,
          style = outerStroke,
        )
        val inset = 5.dp.toPx()
        drawArc(
          color = CyberPalette.NeonCyan.copy(alpha = pulse),
          startAngle = -rotation * 1.4f,
          sweepAngle = 220f,
          useCenter = false,
          topLeft = Offset(inset, inset),
          size = Size(size.width - inset * 2f, size.height - inset * 2f),
          style = innerStroke,
        )
      }

      Column(horizontalAlignment = Alignment.CenterHorizontally) {
        Text(
          text = "A9X",
          style = MaterialTheme.typography.labelLarge.copy(
            fontFamily = OrbitronFontFamily,
            fontSize = 11.sp,
            fontWeight = FontWeight.Bold,
            letterSpacing = 0.8.sp,
          ),
          color = CyberPalette.PrimaryText,
        )
        Box(
          modifier =
            Modifier
              .padding(top = 2.dp)
              .size(6.dp)
              .clip(CircleShape)
              .background(statusColor.copy(alpha = pulse))
        )
      }
    }
  }
}
