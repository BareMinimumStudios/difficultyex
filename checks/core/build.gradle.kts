plugins {
    kotlin("jvm") version libs.versions.kotlin
}

val mc = providers.gradleProperty("minecraftTarget").getOrElse("1.21.1")
val jdkLevel = when (mc) {
    "1.20.1" -> 17
    "1.21.1" -> 21
    "26.3" -> 25
    else -> error("Unsupported Minecraft target $mc")
}
layout.buildDirectory.set(file("../../build/core-checks/$mc"))

repositories {
    mavenCentral()
    maven("https://redempt.dev")
}

// Compile the real rules without loading Minecraft or either loader.
kotlin {
    jvmToolchain(jdkLevel)
    sourceSets.main {
        kotlin.srcDir("../../src/main/kotlin")
        kotlin.exclude("**/DifficultyEX.kt", "**/DifficultyStructureRules.kt", "**/DifficultyExCommands.kt")
    }
    sourceSets.test {
        kotlin.srcDir("../../src/test/kotlin")
        kotlin.exclude("**/*MetadataTest.kt", "**/*LanguageTest.kt")
    }
}

dependencies {
    implementation(libs.crunch)
    implementation("com.google.code.gson:gson:2.11.0")
    implementation("blue.endless:jankson:1.2.3")
    implementation("org.slf4j:slf4j-api:2.0.16")
    testImplementation(kotlin("test-junit5", "2.2.20"))
    testRuntimeOnly("org.junit.platform:junit-platform-launcher:1.11.4")
}

tasks.test { useJUnitPlatform() }
tasks.jar { enabled = false }
