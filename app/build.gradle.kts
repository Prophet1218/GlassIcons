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
        versionCode = 12
        versionName = "1.11.0"
    }

    // Eight icon packs from one project:
    //   style: white symbols / symbols in each app's colour
    //   glass: plain glass tile / tile with a soft top veil and a glow around the symbol /
    //          iOS Liquid Glass (coloured tile, glass symbol) / iOS 26 (layered glass illustrations) /
    //          iOS 26 Dark (graphite tile, smoky glass) / iOS 26 Dark Clear (same, tile 85 % opaque) — colour only
    flavorDimensions += listOf("style", "glass")
    productFlavors {
        create("mono") { dimension = "style" }
        create("color") { dimension = "style"; applicationIdSuffix = ".color" }
        create("clear") { dimension = "glass" }
        create("glow") { dimension = "glass"; applicationIdSuffix = ".glow" }
        create("ios") { dimension = "glass"; applicationIdSuffix = ".ios" }
        create("ios26") { dimension = "glass"; applicationIdSuffix = ".ios26" }
        create("ios26dark") { dimension = "glass"; applicationIdSuffix = ".ios26dark" }
        create("ios26darkclear") { dimension = "glass"; applicationIdSuffix = ".ios26darkclear" }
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

// The iOS styles only exist in colour.
androidComponents {
    beforeVariants { variant ->
        val flavors = variant.productFlavors.toMap()
        if (flavors["style"] == "mono" && flavors["glass"]?.startsWith("ios") == true) variant.enable = false
    }
}
