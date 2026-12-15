# Keep Chaquopy JNI callback interfaces intact in release builds
-keep interface com.example.backend.PythonLogCallback { *; }
-keep interface com.example.backend.PythonStateCallback { *; }
-keep interface com.example.backend.PythonPromptCallback { *; }
-keep interface com.example.backend.PythonInstallProgressCallback { *; }
-keepclassmembers class * implements com.example.backend.PythonLogCallback { *; }
-keepclassmembers class * implements com.example.backend.PythonStateCallback { *; }
-keepclassmembers class * implements com.example.backend.PythonPromptCallback { *; }
-keepclassmembers class * implements com.example.backend.PythonInstallProgressCallback { *; }

# Keep Chaquopy runtime classes
-keep class com.chaquo.python.** { *; }
-dontwarn com.chaquo.python.**

# Aggressive obfuscation & log stripping for release protection
-repackageclasses 'o'
-allowaccessmodification
-assumenosideeffects class android.util.Log {
    public static boolean isLoggable(java.lang.String, int);
    public static int v(...);
    public static int i(...);
    public static int w(...);
    public static int d(...);
    public static int e(...);
}
