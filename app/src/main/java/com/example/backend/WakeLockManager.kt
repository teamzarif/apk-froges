package com.example.backend

import android.annotation.SuppressLint
import android.content.Context
import android.net.wifi.WifiManager
import android.os.Build
import android.os.PowerManager
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow

class WakeLockManager(context: Context) {

  private val appContext = context.applicationContext
  private val lock = Any()
  private var wakeLock: PowerManager.WakeLock? = null
  private var wifiLock: WifiManager.WifiLock? = null

  private val _isHeld = MutableStateFlow(false)
  val isHeld: StateFlow<Boolean> = _isHeld.asStateFlow()

  @SuppressLint("WakelockTimeout")
  fun acquire(): Boolean {
    synchronized(lock) {
      if (_isHeld.value && wakeLock?.isHeld == true) {
        return true
      }
      return try {
        val pm = appContext.getSystemService(Context.POWER_SERVICE) as? PowerManager ?: return false
        val wl =
          wakeLock
            ?: pm.newWakeLock(PowerManager.PARTIAL_WAKE_LOCK, WAKELOCK_TAG).apply {
              setReferenceCounted(false)
            }
        wakeLock = wl
        wl.acquire()

        try {
          val wm = appContext.getSystemService(Context.WIFI_SERVICE) as? WifiManager
          if (wm != null) {
            val mode =
              if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {
                WifiManager.WIFI_MODE_FULL_LOW_LATENCY
              } else {
                @Suppress("DEPRECATION")
                WifiManager.WIFI_MODE_FULL_HIGH_PERF
              }
            val wfl =
              wifiLock
                ?: wm.createWifiLock(mode, WIFILOCK_TAG).apply {
                  setReferenceCounted(false)
                }
            wifiLock = wfl
            if (!wfl.isHeld) wfl.acquire()
          }
        } catch (_: Exception) {
          // WifiLock is best-effort; CPU WakeLock remains active
        }

        _isHeld.value = true
        true
      } catch (_: Exception) {
        _isHeld.value = false
        false
      }
    }
  }

  fun release() {
    synchronized(lock) {
      try {
        if (wakeLock?.isHeld == true) {
          wakeLock?.release()
        }
      } catch (_: Exception) {
      } finally {
        try {
          if (wifiLock?.isHeld == true) {
            wifiLock?.release()
          }
        } catch (_: Exception) {}
        _isHeld.value = false
      }
    }
  }

  fun toggle(): Boolean {
    return synchronized(lock) {
      if (_isHeld.value) {
        release()
        false
      } else {
        acquire()
      }
    }
  }

  companion object {
    private const val WAKELOCK_TAG = "DzGuildBot::BackendWakeLock"
    private const val WIFILOCK_TAG = "DzGuildBot::BackendWifiLock"
  }
}
