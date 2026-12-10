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
        versionCode = 5
        versionName = "1.4.0"
    }

    // Two icon packs from one project: white symbols, and symbols in each app's colour.
    flavorDimensions += "style"
    productFlavors {
        create("mono") {
            dimension = "style"
            resValue("string", "app_name", "GlassIcons")
        }
        create("color") {
            dimension = "style"
            applicationIdSuffix = ".color"
            resValue("string", "app_name", "GlassIcons Color")
        }
    }
    buildFeatures { resValues = true }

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
