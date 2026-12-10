plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

android {
    namespace = "hu.prophet.glassicons"
    compileSdk = 35

    defaultConfig {
        applicationId = "hu.prophet.glassicons"
        minSdk = 26
        targetSdk = 35
        versionCode = 7
        versionName = "1.6.0"
    }

    // Four icon packs from one project:
    //   style: white symbols / symbols in each app's colour
    //   glass: plain glass tile / tile with a soft top veil and a glow around the symbol
    flavorDimensions += listOf("style", "glass")
    productFlavors {
        create("mono") { dimension = "style" }
        create("color") { dimension = "style"; applicationIdSuffix = ".color" }
        create("clear") { dimension = "glass" }
        create("glow") { dimension = "glass"; applicationIdSuffix = ".glow" }
    }

    buildTypes {
        release {
            isMinifyEnabled = false
            // Signed with the debug key so the APK installs directly.
            signingConfig = signingConfigs.getByName("debug")
        }
    }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions { jvmTarget = "17" }
}
