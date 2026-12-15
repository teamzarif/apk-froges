package com.example.backend

import android.annotation.SuppressLint
import android.content.Context
import android.os.PowerManager
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow

class WakeLockManager(context: Context) {

  private val appContext = context.applicationContext
  private val lock = Any()
  private var wakeLock: PowerManager.WakeLock? = null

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
    private const val WAKELOCK_TAG = "AriyanGloryPro::BackendWakeLock"
  }
}
