package com.example.backend

import android.app.ActivityManager
import android.content.Context
import android.os.StatFs
import java.io.File
import java.io.OutputStream
import java.util.zip.ZipEntry
import java.util.zip.ZipOutputStream

class BackendRepository(private val context: Context) {

  val backendDir: File
    get() = File(context.filesDir, "backend").apply { mkdirs() }

  val sitePackagesDir: File
    get() = File(backendDir, "site_packages").apply { mkdirs() }

  val logsFile: File
    get() = File(File(backendDir, "logs"), "runtime.log")

  private val preservedConfigFiles = setOf(
    "cli_settings.json",
    "accounts.json",
    "token_cache.json",
    "devices.json",
    "clan_state.json",
    "glory.json",
  )

  fun syncBundledBackendFiles(forceOverwriteScripts: Boolean): SyncResult {
    val copied = mutableListOf<String>()
    val skippedPreserved = mutableListOf<String>()
    return try {
      val assetFiles = context.assets.list("backend")?.toList().orEmpty()
      if (assetFiles.isEmpty()) {
        return SyncResult(
          ok = false,
          copiedFiles = emptyList(),
          error = "No bundled Python backend assets found in assets/backend",
        )
      }
      for (name in assetFiles) {
        if (name in preservedConfigFiles || name.endsWith(".py")) {
          skippedPreserved.add(name)
          continue
        }
        val dest = File(backendDir, name)
        val assetBytes = context.assets.open("backend/$name").use { it.readBytes() }
        val shouldWrite =
          forceOverwriteScripts ||
            !dest.exists() ||
            dest.length() != assetBytes.size.toLong() ||
            !dest.readBytes().contentEquals(assetBytes)
        if (shouldWrite) {
          dest.writeBytes(assetBytes)
          copied.add(name)
        }
      }
      // Remove any legacy plaintext Python files from app-private storage so source never lives on disk
      backendDir.listFiles { f ->
        f.isFile && (f.name.endsWith(".py") || f.name.endsWith(".pyc"))
      }?.forEach { it.delete() }
      File(backendDir, "teams").mkdirs()
      File(backendDir, "logs").mkdirs()
      SyncResult(ok = true, copiedFiles = copied, error = "")
    } catch (e: Exception) {
      SyncResult(ok = false, copiedFiles = copied, error = e.message ?: "Failed syncing backend assets")
    }
  }

  fun readDataSummary(): BackendDataSummary {
    val teamsDir = File(backendDir, "teams")
    val teamsCount =
      teamsDir.listFiles { f -> f.isFile && f.name.startsWith("group_") && f.name.endsWith(".json") }?.size ?: 0
    val hasAccounts = File(backendDir, "accounts.json").let { it.exists() && it.length() > 2L }
    val hasSettings = File(backendDir, "cli_settings.json").let { it.exists() && it.length() > 2L }
    return BackendDataSummary(
      savedTeamsCount = teamsCount,
      hasAccountsFile = hasAccounts,
      hasSettingsFile = hasSettings,
      freeStorageMb = getFreeStorageMb(),
      availableRamMb = getAvailableRamMb(),
    )
  }

  fun getFreeStorageMb(): Long {
    return try {
      val stat = StatFs(backendDir.absolutePath)
      (stat.availableBlocksLong * stat.blockSizeLong) / (1024L * 1024L)
    } catch (_: Exception) {
      0L
    }
  }

  fun getAvailableRamMb(): Long {
    return try {
      val am = context.getSystemService(Context.ACTIVITY_SERVICE) as? ActivityManager ?: return 0L
      val info = ActivityManager.MemoryInfo()
      am.getMemoryInfo(info)
      info.availMem / (1024L * 1024L)
    } catch (_: Exception) {
      0L
    }
  }

  fun isLowMemory(): Boolean {
    return try {
      val am = context.getSystemService(Context.ACTIVITY_SERVICE) as? ActivityManager ?: return false
      val info = ActivityManager.MemoryInfo()
      am.getMemoryInfo(info)
      info.lowMemory
    } catch (_: Exception) {
      false
    }
  }

  fun exportBackupZip(outputStream: OutputStream): Int {
    var count = 0
    val basePath = backendDir.canonicalPath
    ZipOutputStream(outputStream).use { zos ->
      backendDir.walkTopDown()
        .filter { it.isFile }
        .filter { file ->
          val name = file.name
          name.endsWith(".json") || name.endsWith(".log") || name == "requirements.txt"
        }
        .forEach { file ->
          val rel = file.canonicalPath.removePrefix(basePath).trimStart(File.separatorChar)
          zos.putNextEntry(ZipEntry(rel))
          file.inputStream().use { it.copyTo(zos) }
          zos.closeEntry()
          count++
        }
    }
    return count
  }

  fun removeExistingAccounts(): Int {
    var deleted = 0
    val teamsDir = File(backendDir, "teams")
    teamsDir.listFiles()?.forEach { file ->
      if (file.delete()) deleted++
    }
    val accountsDir = File(backendDir, "accounts")
    accountsDir.listFiles()?.forEach { file ->
      if (file.delete()) deleted++
    }
    val filesToRemove = listOf(
      "accounts.json",
      "glory_setup.json",
      "cli_settings.json",
      "token_cache.json",
      "devices.json",
      "clan_state.json",
      "glory.json",
    )
    filesToRemove.forEach { name ->
      val f = File(backendDir, name)
      if (f.exists() && f.delete()) deleted++
    }
    return deleted
  }

  data class SyncResult(
    val ok: Boolean,
    val copiedFiles: List<String>,
    val error: String,
  )
}
