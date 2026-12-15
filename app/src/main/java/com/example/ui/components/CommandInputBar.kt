package com.example.ui.components

import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.animateColorAsState
import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.Spring
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.spring
import androidx.compose.animation.core.tween
import androidx.compose.animation.expandVertically
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.shrinkVertically
import androidx.compose.foundation.background
import androidx.compose.foundation.border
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
import androidx.compose.foundation.text.BasicTextField
import androidx.compose.foundation.text.KeyboardActions
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.Send
import androidx.compose.material.icons.filled.KeyboardArrowDown
import androidx.compose.material.icons.filled.KeyboardArrowUp
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.SolidColor
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.input.key.Key
import androidx.compose.ui.input.key.KeyEventType
import androidx.compose.ui.input.key.isShiftPressed
import androidx.compose.ui.input.key.key
import androidx.compose.ui.input.key.onPreviewKeyEvent
import androidx.compose.ui.input.key.type
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.ImeAction
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.example.R
import com.example.backend.BackendStatus
import com.example.backend.PromptState
import com.example.ui.theme.CyberPalette
import com.example.ui.theme.JetBrainsMonoFontFamily
import com.example.ui.theme.OrbitronFontFamily

@Composable
fun CommandInputBar(
  value: String,
  onValueChange: (String) -> Unit,
  status: BackendStatus,
  promptState: PromptState,
  hasHistory: Boolean,
  onHistoryPrev: () -> Unit,
  onHistoryNext: () -> Unit,
  onSend: () -> Unit,
  modifier: Modifier = Modifier,
) {
  val sendEnabled =
    status == BackendStatus.RUNNING ||
      (status == BackendStatus.STARTING && promptState.awaitingInput)

  val targetBorderColor =
    when {
      promptState.awaitingInput && sendEnabled -> CyberPalette.NeonGreen
      sendEnabled -> CyberPalette.NeonCyan
      else -> CyberPalette.SecondaryText.copy(alpha = 0.25f)
    }

  val borderColor by
    animateColorAsState(
      targetValue = targetBorderColor,
      animationSpec = tween(280),
      label = "cmdBorder",
    )

  val promptPulse =
    if (promptState.awaitingInput && sendEnabled) {
      val infinite = rememberInfiniteTransition(label = "promptPulse")
      val anim by
        infinite.animateFloat(
          initialValue = 0.45f,
          targetValue = 1f,
          animationSpec = infiniteRepeatable(tween(750), RepeatMode.Reverse),
          label = "promptDot",
        )
      anim
    } else {
      1f
    }

  Column(modifier = modifier.fillMaxWidth()) {
    AnimatedVisibility(
      visible = promptState.awaitingInput && promptState.promptText.isNotBlank(),
      enter = expandVertically() + fadeIn(tween(220)),
      exit = shrinkVertically() + fadeOut(tween(150)),
    ) {
      Row(
        verticalAlignment = Alignment.CenterVertically,
        modifier =
          Modifier
            .padding(start = 8.dp, bottom = 5.dp)
            .clip(RoundedCornerShape(8.dp))
            .background(CyberPalette.NeonGreen.copy(alpha = 0.12f))
            .border(0.8.dp, CyberPalette.NeonGreen.copy(alpha = 0.45f), RoundedCornerShape(8.dp))
            .padding(horizontal = 8.dp, vertical = 3.dp),
      ) {
        Box(
          modifier =
            Modifier
              .size(6.dp)
              .alpha(promptPulse)
              .clip(CircleShape)
              .background(CyberPalette.NeonGreen)
        )
        Spacer(modifier = Modifier.width(6.dp))
        Text(
          text = "INPUT REQUIRED",
          style = MaterialTheme.typography.labelSmall.copy(
            fontFamily = OrbitronFontFamily,
            fontSize = 9.sp,
            fontWeight = FontWeight.Bold,
          ),
          color = CyberPalette.NeonGreen,
        )
        Spacer(modifier = Modifier.width(6.dp))
        Text(
          text = promptState.promptText.trim(),
          style = MaterialTheme.typography.labelSmall.copy(fontFamily = JetBrainsMonoFontFamily),
          color = CyberPalette.PrimaryText,
          maxLines = 1,
          overflow = TextOverflow.Ellipsis,
        )
      }
    }

    Row(
      modifier =
        Modifier
          .fillMaxWidth()
          .shadow(
            elevation = if (sendEnabled) 10.dp else 2.dp,
            shape = RoundedCornerShape(22.dp),
            ambientColor = borderColor.copy(alpha = 0.25f),
            spotColor = borderColor.copy(alpha = 0.25f),
          )
          .clip(RoundedCornerShape(22.dp))
          .background(CyberPalette.GlassSurface)
          .border(1.2.dp, borderColor.copy(alpha = 0.8f), RoundedCornerShape(22.dp))
          .padding(start = 14.dp, end = 6.dp, top = 6.dp, bottom = 6.dp),
      verticalAlignment = Alignment.CenterVertically,
    ) {
      if (hasHistory && sendEnabled) {
        Column(verticalArrangement = Arrangement.Center) {
          IconButton(
            onClick = onHistoryPrev,
            modifier = Modifier.size(28.dp),
          ) {
            Icon(
              imageVector = Icons.Filled.KeyboardArrowUp,
              contentDescription = "Previous Command",
              tint = CyberPalette.SecondaryText,
              modifier = Modifier.size(18.dp),
            )
          }
          IconButton(
            onClick = onHistoryNext,
            modifier = Modifier.size(28.dp),
          ) {
            Icon(
              imageVector = Icons.Filled.KeyboardArrowDown,
              contentDescription = "Next Command",
              tint = CyberPalette.SecondaryText,
              modifier = Modifier.size(18.dp),
            )
          }
        }
        Spacer(modifier = Modifier.width(4.dp))
      }

      Box(
        modifier =
          Modifier
            .weight(1f)
            .heightIn(min = 38.dp, max = 104.dp)
            .padding(vertical = 6.dp),
        contentAlignment = Alignment.CenterStart,
      ) {
        if (value.isEmpty()) {
          Text(
            text =
              if (sendEnabled) stringResource(R.string.command_placeholder)
              else "Start backend to send commands...",
            style = MaterialTheme.typography.bodySmall.copy(
              fontFamily = JetBrainsMonoFontFamily,
              fontSize = 13.sp,
            ),
            color = CyberPalette.SecondaryText.copy(alpha = 0.7f),
            maxLines = 1,
            overflow = TextOverflow.Ellipsis,
          )
        }

        BasicTextField(
          value = value,
          onValueChange = onValueChange,
          enabled = sendEnabled,
          textStyle =
            MaterialTheme.typography.bodySmall.copy(
              fontFamily = JetBrainsMonoFontFamily,
              fontSize = 13.sp,
              color = CyberPalette.PrimaryText,
            ),
          cursorBrush = SolidColor(CyberPalette.NeonCyan),
          maxLines = 4,
          keyboardOptions = KeyboardOptions(imeAction = ImeAction.Send),
          keyboardActions =
            KeyboardActions(
              onSend = {
                if (sendEnabled) onSend()
              }
            ),
          modifier =
            Modifier
              .fillMaxWidth()
              .onPreviewKeyEvent { event ->
                if (event.type == KeyEventType.KeyDown &&
                  (event.key == Key.Enter || event.key == Key.NumPadEnter) &&
                  !event.isShiftPressed
                ) {
                  if (sendEnabled) onSend()
                  true
                } else {
                  false
                }
              }
              .testTag("command_input"),
        )
      }

      Spacer(modifier = Modifier.width(8.dp))

      val canPressSend = sendEnabled && (value.isNotEmpty() || promptState.awaitingInput)
      val sendInteraction = remember { MutableInteractionSource() }
      val sendPressed by sendInteraction.collectIsPressedAsState()
      val sendScale by
        animateFloatAsState(
          targetValue =
            when {
              sendPressed && canPressSend -> 0.88f
              canPressSend -> 1.03f
              else -> 1f
            },
          animationSpec = spring(dampingRatio = Spring.DampingRatioMediumBouncy),
          label = "sendScale",
        )

      IconButton(
        onClick = onSend,
        enabled = canPressSend,
        interactionSource = sendInteraction,
        modifier =
          Modifier
            .size(48.dp)
            .graphicsLayer {
              scaleX = sendScale
              scaleY = sendScale
            }
            .clip(CircleShape)
            .background(
              if (canPressSend) {
                Brush.linearGradient(listOf(CyberPalette.NeonCyan, CyberPalette.NeonGreen))
              } else {
                Brush.linearGradient(
                  listOf(
                    CyberPalette.CardBackground,
                    CyberPalette.CardBackground,
                  )
                )
              }
            )
            .testTag("send_button"),
      ) {
        Icon(
          imageVector = Icons.AutoMirrored.Filled.Send,
          contentDescription = "Send Command",
          tint =
            if (canPressSend) CyberPalette.Background
            else CyberPalette.SecondaryText.copy(alpha = 0.4f),
          modifier = Modifier.size(20.dp),
        )
      }
    }
  }
}
