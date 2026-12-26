# Keep flutter_local_notifications receivers and Gson models from R8 shrinking
-keep class com.dexterous.** { *; }
-keep class com.google.gson.** { *; }
-keepclassmembers class * {
    @com.google.gson.annotations.SerializedName <fields>;
}

# Keep Flutter plugin entrypoints and speech/TTS callbacks
-keep class io.flutter.plugins.** { *; }
-keep class com.csdcorp.speech_to_text.** { *; }
-keep class com.tundralabs.fluttertts.** { *; }
