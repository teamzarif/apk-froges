package com.example.data

import android.content.Context
import androidx.datastore.core.DataStore
import androidx.datastore.preferences.core.Preferences
import androidx.datastore.preferences.core.booleanPreferencesKey
import androidx.datastore.preferences.core.edit
import androidx.datastore.preferences.core.intPreferencesKey
import androidx.datastore.preferences.core.stringPreferencesKey
import androidx.datastore.preferences.preferencesDataStore
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.flow.map
import org.json.JSONArray

private val Context.dataStore: DataStore<Preferences> by
  preferencesDataStore(name = "ariyan_glory_settings")

data class AppSettings(
  val setupCompleted: Boolean = false,
  val setupVersion: Int = 0,
  val autoScrollConsole: Boolean = true,
  val persistRuntimeLogs: Boolean = false,
  val commandHistory: List<String> = emptyList(),
  val lastError: String = "",
)

class SettingsRepository(
  private val context: Context,
  private val customDataStore: DataStore<Preferences>? = null,
) {
  private val activeDataStore: DataStore<Preferences>
    get() = customDataStore ?: context.dataStore

  private object Keys {
    val SETUP_COMPLETED = booleanPreferencesKey("setup_completed")
    val SETUP_VERSION = intPreferencesKey("setup_version")
    val AUTO_SCROLL = booleanPreferencesKey("auto_scroll_console")
    val PERSIST_LOGS = booleanPreferencesKey("persist_runtime_logs")
    val COMMAND_HISTORY = stringPreferencesKey("command_history_json")
    val LAST_ERROR = stringPreferencesKey("last_error")
  }

  val settingsFlow: Flow<AppSettings> =
    activeDataStore.data.map { prefs ->
      AppSettings(
        setupCompleted = prefs[Keys.SETUP_COMPLETED] ?: false,
        setupVersion = prefs[Keys.SETUP_VERSION] ?: 0,
        autoScrollConsole = prefs[Keys.AUTO_SCROLL] ?: true,
        persistRuntimeLogs = prefs[Keys.PERSIST_LOGS] ?: false,
        commandHistory = decodeHistory(prefs[Keys.COMMAND_HISTORY]),
        lastError = prefs[Keys.LAST_ERROR] ?: "",
      )
    }

  suspend fun getSnapshot(): AppSettings = settingsFlow.first()

  suspend fun setSetupCompleted(completed: Boolean, version: Int = CURRENT_SETUP_VERSION) {
    activeDataStore.edit { prefs ->
      prefs[Keys.SETUP_COMPLETED] = completed
      prefs[Keys.SETUP_VERSION] = if (completed) version else 0
    }
  }

  suspend fun setAutoScrollConsole(enabled: Boolean) {
    activeDataStore.edit { prefs -> prefs[Keys.AUTO_SCROLL] = enabled }
  }

  suspend fun setPersistRuntimeLogs(enabled: Boolean) {
    activeDataStore.edit { prefs -> prefs[Keys.PERSIST_LOGS] = enabled }
  }

  suspend fun recordCommand(command: String) {
    if (command.isEmpty()) return
    activeDataStore.edit { prefs ->
      val current = decodeHistory(prefs[Keys.COMMAND_HISTORY]).toMutableList()
      current.remove(command)
      current.add(0, command)
      if (current.size > MAX_HISTORY_SIZE) {
        current.subList(MAX_HISTORY_SIZE, current.size).clear()
      }
      prefs[Keys.COMMAND_HISTORY] = JSONArray(current).toString()
    }
  }

  suspend fun setLastError(error: String) {
    activeDataStore.edit { prefs -> prefs[Keys.LAST_ERROR] = error.take(1500) }
  }

  suspend fun resetConfiguration() {
    activeDataStore.edit { prefs ->
      prefs.clear()
    }
  }

  private fun decodeHistory(raw: String?): List<String> {
    if (raw.isNullOrBlank()) return emptyList()
    return try {
      val arr = JSONArray(raw)
      buildList {
        for (i in 0 until arr.length()) {
          add(arr.getString(i))
        }
      }
    } catch (_: Exception) {
      emptyList()
    }
  }

  companion object {
    const val CURRENT_SETUP_VERSION = 3
    private const val MAX_HISTORY_SIZE = 40
  }
}
