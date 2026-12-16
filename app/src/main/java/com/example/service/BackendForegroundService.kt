package com.example.service

import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.app.Service
import android.content.Intent
import android.content.pm.ServiceInfo
import android.os.Build
import android.os.IBinder
import androidx.core.app.NotificationCompat
import androidx.core.app.ServiceCompat
import com.example.DzGuildApplication
import com.example.MainActivity
import com.example.R
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.cancel
import kotlinx.coroutines.launch

class BackendForegroundService : Service() {

  private val serviceScope = CoroutineScope(SupervisorJob() + Dispatchers.Main.immediate)
  private var lastStatusText: String = ""

  override fun onCreate() {
    super.onCreate()
    lastStatusText = getString(R.string.notification_text)
    ensureNotificationChannel()
  }

  override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {
    val app = application as? DzGuildApplication
    val controller = app?.container?.backendController

    when (intent?.action) {
      ACTION_STOP_BACKEND -> {
        serviceScope.launch {
          controller?.stopBackend()
          stopForegroundCompat()
        }
        return START_NOT_STICKY
      }
      ACTION_TOGGLE_WAKELOCK -> {
        val held = controller?.toggleWakeLock() ?: false
        val baseStatus = lastStatusText.ifBlank { getString(R.string.notification_text) }
        postForeground(baseStatus, held)
        return START_STICKY
      }
      ACTION_STOP_SERVICE_ONLY -> {
        controller?.releaseWakeLock()
        stopForegroundCompat()
        return START_NOT_STICKY
      }
      else -> {
        val statusText =
          intent?.getStringExtra(EXTRA_STATUS_TEXT) ?: getString(R.string.notification_text)
        lastStatusText = statusText
        val held =
          if (intent?.hasExtra(EXTRA_WAKELOCK_HELD) == true) {
            intent.getBooleanExtra(EXTRA_WAKELOCK_HELD, false)
          } else {
            controller?.isWakeLockHeld?.value ?: false
          }
        postForeground(statusText, held)
        return START_STICKY
      }
    }
  }

  override fun onTaskRemoved(rootIntent: Intent?) {
    val app = application as? DzGuildApplication
    val controller = app?.container?.backendController
    val status = controller?.status?.value
    val wakeHeld = controller?.isWakeLockHeld?.value == true
    val isActive =
      status == com.example.backend.BackendStatus.RUNNING ||
        status == com.example.backend.BackendStatus.STARTING ||
        wakeHeld
    if (isActive) {
      val statusText = lastStatusText.ifBlank { getString(R.string.notification_text) }
      postForeground(statusText, wakeHeld)
    }
    super.onTaskRemoved(rootIntent)
  }

  private fun postForeground(statusText: String, wakeLockHeld: Boolean) {
    val notification = buildNotification(statusText, wakeLockHeld)
    if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
      ServiceCompat.startForeground(
        this,
        NOTIFICATION_ID,
        notification,
        ServiceInfo.FOREGROUND_SERVICE_TYPE_DATA_SYNC,
      )
    } else {
      startForeground(NOTIFICATION_ID, notification)
    }
  }

  private fun stopForegroundCompat() {
    ServiceCompat.stopForeground(this, ServiceCompat.STOP_FOREGROUND_REMOVE)
    stopSelf()
  }

  private fun buildNotification(contentText: String, wakeLockHeld: Boolean): Notification {
    val openAppIntent =
      Intent(this, MainActivity::class.java).apply {
        flags = Intent.FLAG_ACTIVITY_SINGLE_TOP or Intent.FLAG_ACTIVITY_CLEAR_TOP
      }
    val contentPendingIntent =
      PendingIntent.getActivity(
        this,
        0,
        openAppIntent,
        PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE,
      )

    val wakeIntent =
      Intent(this, BackendForegroundService::class.java).apply {
        action = ACTION_TOGGLE_WAKELOCK
      }
    val wakePendingIntent =
      PendingIntent.getService(
        this,
        2,
        wakeIntent,
        PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE,
      )

    val stopIntent =
      Intent(this, BackendForegroundService::class.java).apply {
        action = ACTION_STOP_BACKEND
      }
    val stopPendingIntent =
      PendingIntent.getService(
        this,
        1,
        stopIntent,
        PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE,
      )

    val displayBody =
      if (wakeLockHeld) "$contentText • WakeLock ACTIVE" else "$contentText • WakeLock OFF"
    val wakeActionLabel = if (wakeLockHeld) "RELEASE WAKE" else "ACQUIRE WAKE"
    val wakeActionIcon =
      if (wakeLockHeld) android.R.drawable.ic_lock_lock else android.R.drawable.ic_lock_idle_lock

    return NotificationCompat.Builder(this, CHANNEL_ID)
      .setContentTitle(getString(R.string.notification_title))
      .setContentText(displayBody)
      .setStyle(NotificationCompat.BigTextStyle().bigText(displayBody))
      .setSmallIcon(R.mipmap.ic_launcher)
      .setOngoing(true)
      .setOnlyAlertOnce(true)
      .setCategory(NotificationCompat.CATEGORY_SERVICE)
      .setPriority(NotificationCompat.PRIORITY_HIGH)
      .setContentIntent(contentPendingIntent)
      .addAction(wakeActionIcon, wakeActionLabel, wakePendingIntent)
      .addAction(android.R.drawable.ic_media_pause, getString(R.string.action_stop), stopPendingIntent)
      .setForegroundServiceBehavior(NotificationCompat.FOREGROUND_SERVICE_IMMEDIATE)
      .build()
  }

  private fun ensureNotificationChannel() {
    if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
      val manager = getSystemService(NotificationManager::class.java) ?: return
      val existing = manager.getNotificationChannel(CHANNEL_ID)
      if (existing == null) {
        val channel =
          NotificationChannel(
            CHANNEL_ID,
            getString(R.string.notification_channel_name),
            NotificationManager.IMPORTANCE_LOW,
          ).apply {
            description = "Persistent runtime status, WakeLock toggle, and STOP control"
            setShowBadge(false)
          }
        manager.createNotificationChannel(channel)
      }
    }
  }

  override fun onDestroy() {
    val app = application as? DzGuildApplication
    app?.container?.wakeLockManager?.release()
    serviceScope.cancel()
    super.onDestroy()
  }

  override fun onBind(intent: Intent?): IBinder? = null

  companion object {
    const val CHANNEL_ID = "dz_guild_runtime"
    const val NOTIFICATION_ID = 9001
    const val ACTION_START_OR_UPDATE = "com.example.action.START_OR_UPDATE"
    const val ACTION_STOP_BACKEND = "com.example.action.STOP_BACKEND"
    const val ACTION_TOGGLE_WAKELOCK = "com.example.action.TOGGLE_WAKELOCK"
    const val ACTION_STOP_SERVICE_ONLY = "com.example.action.STOP_SERVICE_ONLY"
    const val EXTRA_STATUS_TEXT = "extra_status_text"
    const val EXTRA_WAKELOCK_HELD = "extra_wakelock_held"
  }
}
