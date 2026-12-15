package com.example.ui.theme

import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Shapes
import androidx.compose.material3.darkColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.ui.unit.dp

private val CyberDarkColorScheme =
  darkColorScheme(
    primary = CyberPalette.NeonCyan,
    onPrimary = CyberPalette.Background,
    secondary = CyberPalette.NeonPurple,
    onSecondary = CyberPalette.PrimaryText,
    tertiary = CyberPalette.NeonGreen,
    onTertiary = CyberPalette.Background,
    background = CyberPalette.Background,
    onBackground = CyberPalette.PrimaryText,
    surface = CyberPalette.SecondaryBackground,
    onSurface = CyberPalette.PrimaryText,
    surfaceVariant = CyberPalette.CardBackground,
    onSurfaceVariant = CyberPalette.SecondaryText,
    error = CyberPalette.ErrorRed,
    onError = CyberPalette.PrimaryText,
    outline = CyberPalette.SubtleBorder,
  )

private val CyberShapes =
  Shapes(
    small = RoundedCornerShape(10.dp),
    medium = RoundedCornerShape(16.dp),
    large = RoundedCornerShape(22.dp),
  )

@Composable
fun AriyanGloryProTheme(content: @Composable () -> Unit) {
  MaterialTheme(
    colorScheme = CyberDarkColorScheme,
    typography = Typography,
    shapes = CyberShapes,
    content = content,
  )
}
