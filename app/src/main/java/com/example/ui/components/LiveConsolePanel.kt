package com.example.ui.components

import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.animateColorAsState
import androidx.compose.animation.core.LinearEasing
import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.tween
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.slideInVertically
import androidx.compose.animation.slideOutVertically
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.lazy.rememberLazyListState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.selection.SelectionContainer
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.ArrowDownward
import androidx.compose.material.icons.outlined.ContentCopy
import androidx.compose.material.icons.outlined.DeleteSweep
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.derivedStateOf
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.Role
import androidx.compose.ui.text.SpanStyle
import androidx.compose.ui.text.buildAnnotatedString
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.withStyle
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.example.R
import com.example.backend.BackendStatus
import com.example.backend.ConsoleLogEntry
import com.example.backend.LogLevel
import com.example.ui.theme.CyberPalette
import com.example.ui.theme.JetBrainsMonoFontFamily
import com.example.ui.theme.OrbitronFontFamily
import kotlinx.coroutines.launch

@Composable
fun LiveConsolePanel(
  logs: List<ConsoleLogEntry>,
  status: BackendStatus,
  autoScroll: Boolean,
  onCopyLogs: () -> Unit,
  onClearLogs: () -> Unit,
  onWidgetClick: () -> Unit,
  modifier: Modifier = Modifier,
) {
  val listState = rememberLazyListState()
  val coroutineScope = rememberCoroutineScope()
  val statusColor by
    animateColorAsState(
      targetValue = statusNeonColor(status),
      animationSpec = tween(350),
      label = "consoleStatusColor",
    )

  val showJumpToBottom by remember {
    derivedStateOf {
      logs.isNotEmpty() && listState.canScrollForward
    }
  }

  LaunchedEffect(logs.size, autoScroll) {
    if (autoScroll && logs.isNotEmpty()) {
      listState.animateScrollToItem(logs.lastIndex)
    }
  }

  val infinite = rememberInfiniteTransition(label = "consoleWatermark")
  val watermarkAngle by
    infinite.animateFloat(
      initialValue = 0f,
      targetValue = 360f,
      animationSpec = infiniteRepeatable(tween(24_000, easing = LinearEasing), RepeatMode.Restart),
      label = "wmRot",
    )
  val watermarkPulse by
    infinite.animateFloat(
      initialValue = 0.045f,
      targetValue = 0.09f,
      animationSpec = infiniteRepeatable(tween(2_800), RepeatMode.Reverse),
      label = "wmAlpha",
    )

  val borderBrush =
    Brush.linearGradient(
      listOf(
        statusColor.copy(alpha = 0.6f),
        CyberPalette.NeonPurple.copy(alpha = 0.45f),
        CyberPalette.NeonCyan.copy(alpha = 0.45f),
      )
    )

  Column(
    modifier =
      modifier
        .fillMaxWidth()
        .clip(RoundedCornerShape(20.dp))
        .background(CyberPalette.TerminalSurface)
        .border(1.2.dp, borderBrush, RoundedCornerShape(20.dp))
  ) {
    // Terminal title bar
    Row(
      modifier =
        Modifier
          .fillMaxWidth()
          .background(CyberPalette.CardBackground.copy(alpha = 0.88f))
          .padding(start = 14.dp, end = 6.dp, top = 5.dp, bottom = 5.dp),
      verticalAlignment = Alignment.CenterVertically,
      horizontalArrangement = Arrangement.SpaceBetween,
    ) {
      Row(
        verticalAlignment = Alignment.CenterVertically,
        modifier = Modifier.weight(1f),
      ) {
        TerminalDot(CyberPalette.ErrorRed)
        Spacer(modifier = Modifier.width(6.dp))
        TerminalDot(CyberPalette.WarningYellow)
        Spacer(modifier = Modifier.width(6.dp))
        TerminalDot(CyberPalette.NeonGreen)
        Spacer(modifier = Modifier.width(10.dp))
        Text(
          text = stringResource(R.string.live_console_title),
          style = MaterialTheme.typography.labelLarge.copy(
            fontFamily = JetBrainsMonoFontFamily,
            fontSize = 12.sp,
            letterSpacing = 0.8.sp,
          ),
          color = CyberPalette.PrimaryText,
        )
        Spacer(modifier = Modifier.width(8.dp))
        Box(
          modifier =
            Modifier
              .clip(RoundedCornerShape(6.dp))
              .background(statusColor.copy(alpha = 0.14f))
              .border(1.dp, statusColor.copy(alpha = 0.45f), RoundedCornerShape(6.dp))
              .padding(horizontal = 6.dp, vertical = 2.dp)
        ) {
          Text(
            text = status.label,
            style = MaterialTheme.typography.labelSmall.copy(fontSize = 10.sp),
            color = statusColor,
          )
        }
      }

      Row(verticalAlignment = Alignment.CenterVertically) {
        IconButton(
          onClick = onCopyLogs,
          modifier = Modifier.size(48.dp).testTag("copy_logs_button"),
        ) {
          Icon(
            imageVector = Icons.Outlined.ContentCopy,
            contentDescription = "Copy Logs",
            tint = CyberPalette.NeonCyan,
            modifier = Modifier.size(19.dp),
          )
        }
        IconButton(
          onClick = onClearLogs,
          modifier = Modifier.size(48.dp).testTag("clear_logs_button"),
        ) {
          Icon(
            imageVector = Icons.Outlined.DeleteSweep,
            contentDescription = "Clear Logs",
            tint = CyberPalette.NeonPurple,
            modifier = Modifier.size(20.dp),
          )
        }
      }
    }

    HorizontalDivider(color = statusColor.copy(alpha = 0.25f), thickness = 1.dp)

    // Console body with animated A9X watermark + Floating A9X widget + Jump-to-latest pill
    Box(
      modifier =
        Modifier
          .weight(1f)
          .fillMaxWidth()
    ) {
      // Animated A9X reticle watermark
      Box(
        modifier = Modifier.fillMaxSize().alpha(watermarkPulse),
        contentAlignment = Alignment.Center,
      ) {
        Canvas(
          modifier = Modifier.size(200.dp).graphicsLayer { rotationZ = watermarkAngle }
        ) {
          val center = Offset(size.width / 2f, size.height / 2f)
          drawCircle(
            color = CyberPalette.NeonCyan,
            radius = size.minDimension * 0.46f,
            center = center,
            style = Stroke(width = 2.5.dp.toPx()),
          )
          drawArc(
            color = CyberPalette.NeonPurple,
            startAngle = 0f,
            sweepAngle = 140f,
            useCenter = false,
            style = Stroke(width = 2.dp.toPx(), cap = StrokeCap.Round),
          )
          drawArc(
            color = CyberPalette.NeonGreen,
            startAngle = 180f,
            sweepAngle = 120f,
            useCenter = false,
            style = Stroke(width = 2.dp.toPx(), cap = StrokeCap.Round),
          )
        }
        Text(
          text = "A9X",
          style = MaterialTheme.typography.displaySmall.copy(
            fontFamily = OrbitronFontFamily,
            fontSize = 44.sp,
            letterSpacing = 6.sp,
          ),
          color = CyberPalette.NeonCyan,
        )
      }

      if (logs.isEmpty()) {
        Box(
          modifier = Modifier.fillMaxSize().padding(24.dp),
          contentAlignment = Alignment.Center,
        ) {
          Text(
            text = "Awaiting Python backend output...",
            style = MaterialTheme.typography.bodySmall,
            color = CyberPalette.SecondaryText,
          )
        }
      } else {
        SelectionContainer {
          LazyColumn(
            state = listState,
            contentPadding = PaddingValues(start = 10.dp, end = 12.dp, top = 10.dp, bottom = 84.dp),
            verticalArrangement = Arrangement.spacedBy(4.dp),
            modifier = Modifier.fillMaxSize().testTag("console_log_list"),
          ) {
            items(items = logs, key = { it.id }) { entry ->
              ConsoleLogLine(
                entry = entry,
                modifier = Modifier.animateItem(),
              )
            }
          }
        }
      }

      // Floating "LATEST" pill when scrolled up
      androidx.compose.animation.AnimatedVisibility(
        visible = showJumpToBottom,
        enter = fadeIn(tween(200)) + slideInVertically { it / 2 },
        exit = fadeOut(tween(150)) + slideOutVertically { it / 2 },
        modifier =
          Modifier
            .align(Alignment.BottomCenter)
            .padding(bottom = 16.dp),
      ) {
        Row(
          verticalAlignment = Alignment.CenterVertically,
          modifier =
            Modifier
              .clip(RoundedCornerShape(16.dp))
              .background(CyberPalette.CardBackground.copy(alpha = 0.94f))
              .border(1.dp, CyberPalette.NeonCyan.copy(alpha = 0.7f), RoundedCornerShape(16.dp))
              .clickable(role = Role.Button) {
                coroutineScope.launch {
                  if (logs.isNotEmpty()) {
                    listState.animateScrollToItem(logs.lastIndex)
                  }
                }
              }
              .padding(horizontal = 12.dp, vertical = 6.dp)
              .testTag("jump_to_latest_button"),
        ) {
          Icon(
            imageVector = Icons.Filled.ArrowDownward,
            contentDescription = "Jump to latest logs",
            tint = CyberPalette.NeonCyan,
            modifier = Modifier.size(14.dp),
          )
          Spacer(modifier = Modifier.width(5.dp))
          Text(
            text = "LATEST",
            style = MaterialTheme.typography.labelSmall.copy(
              fontFamily = OrbitronFontFamily,
              fontSize = 9.5.sp,
              fontWeight = FontWeight.Bold,
            ),
            color = CyberPalette.NeonCyan,
          )
        }
      }

      FloatingA9XWidget(
        status = status,
        onClick = {
          coroutineScope.launch {
            if (logs.isNotEmpty()) {
              listState.animateScrollToItem(logs.lastIndex)
            }
          }
          onWidgetClick()
        },
        modifier =
          Modifier
            .align(Alignment.BottomEnd)
            .padding(end = 8.dp, bottom = 8.dp),
      )
    }
  }
}

@Composable
private fun TerminalDot(color: Color) {
  Box(
    modifier =
      Modifier
        .size(9.dp)
        .clip(CircleShape)
        .background(color)
  )
}

@Composable
private fun ConsoleLogLine(
  entry: ConsoleLogEntry,
  modifier: Modifier = Modifier,
) {
  val msgColor =
    when (entry.level) {
      LogLevel.INFO -> CyberPalette.NeonCyan
      LogLevel.SUCCESS -> CyberPalette.NeonGreen
      LogLevel.WARNING -> CyberPalette.WarningYellow
      LogLevel.ERROR -> CyberPalette.ErrorRed
      LogLevel.SYSTEM -> CyberPalette.NeonPurple
    }

  Row(
    modifier = modifier.fillMaxWidth(),
    verticalAlignment = Alignment.Top,
  ) {
    Box(
      modifier =
        Modifier
          .padding(top = 3.dp, end = 7.dp)
          .width(2.5.dp)
          .height(12.dp)
          .clip(RoundedCornerShape(2.dp))
          .background(msgColor.copy(alpha = 0.7f))
    )
    Text(
      text =
        buildAnnotatedString {
          withStyle(
            SpanStyle(
              color = CyberPalette.SecondaryText.copy(alpha = 0.72f),
              fontSize = 11.sp,
            )
          ) {
            append("[${entry.timestamp}] ")
          }
          withStyle(
            SpanStyle(
              color = msgColor,
              fontWeight =
                if (entry.level == LogLevel.ERROR || entry.level == LogLevel.SUCCESS) {
                  FontWeight.Medium
                } else {
                  FontWeight.Normal
                },
            )
          ) {
            append(entry.message)
          }
        },
      style = MaterialTheme.typography.bodySmall.copy(
        fontFamily = JetBrainsMonoFontFamily,
        fontSize = 12.sp,
        lineHeight = 17.sp,
      ),
      modifier = Modifier.weight(1f),
    )
  }
}
