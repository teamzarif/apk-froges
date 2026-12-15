package com.example.ui.components

import androidx.compose.animation.core.LinearEasing
import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.tween
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxScope
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp
import com.example.ui.theme.CyberPalette
import kotlin.math.cos
import kotlin.math.sin

@Composable
fun AnimatedCyberBackground(
  modifier: Modifier = Modifier,
  content: @Composable BoxScope.() -> Unit,
) {
  val infinite = rememberInfiniteTransition(label = "cyberBg")
  val driftPhase by
    infinite.animateFloat(
      initialValue = 0f,
      targetValue = (Math.PI * 2.0).toFloat(),
      animationSpec = infiniteRepeatable(tween(18_000, easing = LinearEasing), RepeatMode.Restart),
      label = "orbDrift",
    )
  val scanProgress by
    infinite.animateFloat(
      initialValue = 0f,
      targetValue = 1f,
      animationSpec = infiniteRepeatable(tween(7_500, easing = LinearEasing), RepeatMode.Restart),
      label = "scanSweep",
    )

  Box(
    modifier =
      modifier
        .fillMaxSize()
        .background(CyberPalette.Background)
  ) {
    Canvas(modifier = Modifier.fillMaxSize()) {
      val w = size.width
      val h = size.height
      if (w <= 0f || h <= 0f) return@Canvas

      // Subtle drifting neon cyan aurora orb
      val cyanCenter =
        Offset(
          x = w * (0.22f + 0.14f * cos(driftPhase)),
          y = h * (0.18f + 0.08f * sin(driftPhase)),
        )
      drawCircle(
        brush =
          Brush.radialGradient(
            colors =
              listOf(
                CyberPalette.NeonCyan.copy(alpha = 0.16f),
                CyberPalette.NeonCyan.copy(alpha = 0.04f),
                Color.Transparent,
              ),
            center = cyanCenter,
            radius = w * 0.72f,
          ),
        radius = w * 0.72f,
        center = cyanCenter,
      )

      // Subtle drifting neon purple aurora orb
      val purpleCenter =
        Offset(
          x = w * (0.78f + 0.12f * sin(driftPhase)),
          y = h * (0.72f + 0.10f * cos(driftPhase)),
        )
      drawCircle(
        brush =
          Brush.radialGradient(
            colors =
              listOf(
                CyberPalette.NeonPurple.copy(alpha = 0.17f),
                CyberPalette.NeonPurple.copy(alpha = 0.04f),
                Color.Transparent,
              ),
            center = purpleCenter,
            radius = w * 0.78f,
          ),
        radius = w * 0.78f,
        center = purpleCenter,
      )

      // Faint cyber HUD micro-grid
      val step = 38.dp.toPx()
      val gridColor = CyberPalette.NeonCyan.copy(alpha = 0.035f)
      var x = 0f
      while (x <= w) {
        drawLine(
          color = gridColor,
          start = Offset(x, 0f),
          end = Offset(x, h),
          strokeWidth = 1f,
        )
        x += step
      }
      var y = 0f
      while (y <= h) {
        drawLine(
          color = gridColor,
          start = Offset(0f, y),
          end = Offset(w, y),
          strokeWidth = 1f,
        )
        y += step
      }

      // Soft ambient scanline sweep
      val scanY = h * scanProgress
      val bandHeight = 76.dp.toPx()
      drawRect(
        brush =
          Brush.verticalGradient(
            colors =
              listOf(
                Color.Transparent,
                CyberPalette.NeonCyan.copy(alpha = 0.045f),
                Color.Transparent,
              ),
            startY = scanY - bandHeight / 2f,
            endY = scanY + bandHeight / 2f,
          ),
        topLeft = Offset(0f, (scanY - bandHeight / 2f).coerceAtLeast(0f)),
        size = androidx.compose.ui.geometry.Size(w, bandHeight),
      )
    }

    content()
  }
}
