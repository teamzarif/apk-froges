package com.example.backend

import android.content.Context
import android.content.pm.PackageManager
import android.os.Build
import java.security.MessageDigest

/**
 * Runtime package-bound key shard reconstructor for the 7-layer encrypted
 * backend vault (nexus_vault.agp). Neither the Kotlin layer nor the Chaquopy Python
 * layer contains the complete vault decryption key alone.
 */
object VaultSecurityGuard {

  private const val EXPECTED_PKG = "com.aistudio.ariyanglorypro.x9k4m"

  private val M1 = byteArrayOf(
    0xdc.toByte(), 0xd0.toByte(), 0xb1.toByte(), 0xed.toByte(), 0x0b.toByte(), 0x6d.toByte(), 0x25.toByte(), 0xda.toByte(),
    0xf2.toByte(), 0x47.toByte(), 0xd4.toByte(), 0x8e.toByte(), 0x69.toByte(), 0xc0.toByte(), 0x4c.toByte(), 0xad.toByte(),
    0x22.toByte(), 0xa6.toByte(), 0x57.toByte(), 0x6a.toByte(), 0x36.toByte(), 0x00.toByte(), 0x4a.toByte(), 0x3a.toByte(),
    0xae.toByte(), 0x70.toByte(), 0x8f.toByte(), 0xd7.toByte(), 0xd3.toByte(), 0x6d.toByte(), 0x5f.toByte(), 0x47.toByte(),
  )

  private val M2 = byteArrayOf(
    0xa2.toByte(), 0x8a.toByte(), 0xca.toByte(), 0xe8.toByte(), 0x8f.toByte(), 0xa6.toByte(), 0x79.toByte(), 0x42.toByte(),
    0xcf.toByte(), 0xc8.toByte(), 0xb0.toByte(), 0xbe.toByte(), 0xa7.toByte(), 0x05.toByte(), 0xf8.toByte(), 0x20.toByte(),
    0x5c.toByte(), 0x49.toByte(), 0xf7.toByte(), 0x62.toByte(), 0x31.toByte(), 0x23.toByte(), 0xd9.toByte(), 0x6c.toByte(),
    0x17.toByte(), 0x00.toByte(), 0xb1.toByte(), 0x9b.toByte(), 0xd5.toByte(), 0x38.toByte(), 0xe2.toByte(), 0x7f.toByte(),
  )

  private val D = byteArrayOf(
    0xdb.toByte(), 0xf9.toByte(), 0x0b.toByte(), 0xd9.toByte(), 0x5f.toByte(), 0x8e.toByte(), 0x11.toByte(), 0xc9.toByte(),
    0xd8.toByte(), 0xae.toByte(), 0xd9.toByte(), 0x89.toByte(), 0xcf.toByte(), 0x3b.toByte(), 0x7e.toByte(), 0xef.toByte(),
    0xce.toByte(), 0xd1.toByte(), 0x10.toByte(), 0x72.toByte(), 0xe9.toByte(), 0x69.toByte(), 0xc9.toByte(), 0xa6.toByte(),
    0x9c.toByte(), 0x49.toByte(), 0x94.toByte(), 0x56.toByte(), 0xfe.toByte(), 0xe3.toByte(), 0xd4.toByte(), 0x84.toByte(),
  )

  fun verifyAppIntegrity(context: Context): Boolean {
    if (context.packageName != EXPECTED_PKG) return false
    return try {
      val pm = context.packageManager
      if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.P) {
        pm.getPackageInfo(context.packageName, PackageManager.GET_SIGNING_CERTIFICATES) != null
      } else {
        @Suppress("DEPRECATION")
        pm.getPackageInfo(context.packageName, PackageManager.GET_SIGNATURES) != null
      }
    } catch (_: Exception) {
      context.packageName == EXPECTED_PKG
    }
  }

  fun getRuntimeVaultShard(context: Context): String {
    if (!verifyAppIntegrity(context)) {
      return ""
    }
    val out = ByteArray(32)
    for (i in 0 until 32) {
      val rot = (D[i].toInt() and 0xFF) xor (M2[i].toInt() and 0xFF)
      val x = ((rot ushr 5) or (rot shl 3)) and 0xFF
      out[i] = (x xor (M1[i].toInt() and 0xFF)).toByte()
    }
    val sb = StringBuilder(64)
    for (b in out) {
      val v = b.toInt() and 0xFF
      if (v < 16) sb.append('0')
      sb.append(v.toString(16))
    }
    out.fill(0)
    return sb.toString()
  }

  fun sha256Hex(bytes: ByteArray): String {
    val digest = MessageDigest.getInstance("SHA-256").digest(bytes)
    return digest.joinToString("") { "%02x".format(it) }
  }
}
