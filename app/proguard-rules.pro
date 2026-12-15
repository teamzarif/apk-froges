# Keep Chaquopy JNI callback interfaces intact in release builds
-keep interface com.example.backend.PythonLogCallback { *; }
-keep interface com.example.backend.PythonStateCallback { *; }
-keep interface com.example.backend.PythonPromptCallback { *; }
-keep interface com.example.backend.PythonInstallProgressCallback { *; }
-keepclassmembers class * implements com.example.backend.PythonLogCallback { *; }
-keepclassmembers class * implements com.example.backend.PythonStateCallback { *; }
-keepclassmembers class * implements com.example.backend.PythonPromptCallback { *; }
-keepclassmembers class * implements com.example.backend.PythonInstallProgressCallback { *; }
