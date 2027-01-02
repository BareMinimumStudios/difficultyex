plugins {
    kotlin("jvm") version libs.versions.kotlin
    alias(libs.plugins.cloche)
}

val mc = providers.gradleProperty("minecraftTarget").get()
val modern = mc == "26.3"
val jdk = if (modern) 25 else 17
val suffix = mc.replace(".", "")
val other = if (modern) "neoforge" else "forge"
val fapi = if (modern) "0.168.0+26.3" else "0.92.12+1.20.1"
val flk = if (modern) "1.14.4+kotlin.2.5.0" else "1.13.7+kotlin.2.2.21"
val kff = if (modern) "6.5.0" else "4.13.0"
val remFab = "maven.modrinth:oLPaySSb:" + if (modern) "kwqkzJC3" else "n90Y4hEQ"
val remOther = "maven.modrinth:oLPaySSb:" + if (modern) "AIFfhX53" else "A4Oqf0R3"
group = providers.gradleProperty("maven_group").get()
version = providers.gradleProperty("mod_version").get()
layout.buildDirectory.set(layout.projectDirectory.dir("build/$mc"))

repositories {
    if (!modern) {
        // Forge Maven has intermittently missed this 1.20.1 mapping dependency on CI.
        maven("https://maven.neoforged.net/releases") {
            content { includeVersion("net.minecraftforge", "srgutils", "0.5.1") }
        }
    }
    cloche.librariesMinecraft()
    mavenCentral()
    cloche { main(); mavenFabric(); if (modern) { mavenNeoforgedMeta(); mavenNeoforged() } else mavenForge() }
    maven("https://thedarkcolour.github.io/KotlinForForge/") { content { includeGroup("thedarkcolour") } }
    maven("https://maven.fzzyhmstrs.me/")
    maven("https://redempt.dev")
    exclusiveContent { forRepository { maven("https://api.modrinth.com/maven") }; filter { includeGroup("maven.modrinth") } }
}
// Fzzy publishes optional integrations in its runtime POM. The mod uses KFF.
configurations.configureEach {
    exclude(group = "com.terraformersmc", module = "modmenu")
    exclude(group = "dev.nyon", module = "KotlinLangForge")
}

cloche {
    metadata {
        modId = "difficultyex"
        name = "DifficultyEx"
        description = "Scales mob levels and combat stats with PlayerEx progression and world rules."
        license = "BML-1.1"
        author("pokesmells")
        url = "https://github.com/BareMinimumStudios/difficultyex"
        sources = "https://github.com/BareMinimumStudios/difficultyex"
        issues = "https://github.com/BareMinimumStudios/difficultyex/issues"
        icon = "assets/difficultyex/icon.png"
        dependencies {
            dependency { modId = "minecraft"; version { start = mc; end = if (modern) "26.3.1" else "1.20.2"; endExclusive = true } }
            dependency { modId = "playerex"; version(libs.versions.playerex.get()) }
            dependency { modId = "data_attributes"; version(libs.versions.data.attributes.get()) }
            dependency { modId = "remnant"; version(libs.versions.remnant.get()) }
            dependency { modId = "fzzy_config"; version("0.7.7") }
        }
    }
    common {
        if (!modern) mappings { official() }
        mixins.from("src/$mc/difficultyex.mixins.json")
        sourceSet.resources.exclude("difficultyex.mixins.json")
    }
    fabric("fabric:$mc") {
        minecraftVersion = mc
        loaderVersion = if (modern) "0.20.1" else libs.versions.fabric.loader.get()
        includedClient()
        runs { server(); client() }
        dependencies {
            fabricApi(fapi.substringBefore('+'))
            modImplementation("net.fabricmc:fabric-language-kotlin:$flk")
            modImplementation(if (modern) "me.fzzyhmstrs:fzzy_config:0.7.7+fix3+26.3" else "maven.modrinth:fzzy-config:JHYH0fYB")
            modImplementation("maven.modrinth:KCGxOJsE:" + if (modern) "Pe65JV0N" else "nbma3txX")
            modImplementation(remFab)
            modImplementation("maven.modrinth:4UKlJSdk:" + if (modern) "eWUiUpI6" else "vZ9QO7xw")
            implementation("blue.endless:jankson:1.2.3")
            runtimeOnly("net.peanuuutz.tomlkt:tomlkt-jvm:0.3.7")
            implementation(libs.crunch); include(libs.crunch); compileOnly(libs.mixinextras)
        }
        metadata {
            dependencies {
                dependency { modId = "java"; version(jdk.toString()) }
                dependency { modId = "fabric-api"; version(fapi) }
                dependency { modId = "fabric-language-kotlin"; version(flk) }
            }
            entrypoint("main") { adapter.set("kotlin"); value.set("dev.pokesmells.difficultyex.DifficultyExFabricEntrypoint") }
        }
    }
    if (modern) neoforge("neoforge:$mc") {
        minecraftVersion = mc
        loaderVersion = "26.3.0.119"
        runs { server(); client() }
        dependencies {
            modImplementation("thedarkcolour:kotlinforforge-neoforge:$kff")
            modImplementation("me.fzzyhmstrs:fzzy_config:0.7.7+fix3+26.3+neoforge")
            modImplementation("maven.modrinth:KCGxOJsE:1K0h5dWT")
            modImplementation(remOther)
            modImplementation("maven.modrinth:4UKlJSdk:" + if (modern) "VP3Cv8ul" else "YS4YLioR")
            implementation("blue.endless:jankson:1.2.3")
            runtimeOnly("net.peanuuutz.tomlkt:tomlkt-jvm:0.3.7")
            implementation(libs.crunch); include(libs.crunch); compileOnly(libs.mixinextras)
        }
        metadata {
            withToml { val t = asString(); val i = t.indexOf("logoFile ="); if (i >= 0) t.replace(i,i+8,"iconFile") }
            modLoader = "kotlinforforge"
            loaderVersion { start = kff }
            dependencies { dependency { modId = "kotlinforforge"; version(kff) } }
        }
    } else forge("forge:$mc") {
        minecraftVersion = mc
        loaderVersion = "47.4.20"
        runs { server(); client() }
        dependencies {
            modImplementation("thedarkcolour:kotlinforforge:$kff")
            modImplementation("io.github.llamalad7:mixinextras-forge:0.5.3")
            include("io.github.llamalad7:mixinextras-forge:0.5.3")
            modImplementation("maven.modrinth:fzzy-config:53kg5uoF")
            modImplementation("maven.modrinth:KCGxOJsE:5ntNG904")
            modImplementation(remOther)
            modImplementation("maven.modrinth:4UKlJSdk:" + if (modern) "VP3Cv8ul" else "YS4YLioR")
            implementation("blue.endless:jankson:1.2.3")
            runtimeOnly("net.peanuuutz.tomlkt:tomlkt-jvm:0.3.7")
            implementation(libs.crunch); include(libs.crunch); compileOnly(libs.mixinextras)
        }
        metadata {
            modLoader = "kotlinforforge"
            loaderVersion { start = kff }
            dependencies {
                dependency { modId = "forge"; version("47.4.20") }
                dependency { modId = "kotlinforforge"; version(kff) }
            }
        }
    }
}
tasks.matching { it.name.startsWith("accessWidenFabric1201") }.configureEach { dependsOn("generateFabric1201MappingsArtifact") }
val generated = layout.buildDirectory.dir("port")
val generatePort = tasks.register<Exec>("generatePort") {
    inputs.dir("src")
    inputs.file("scripts/port.py")
    outputs.dir(generated)
    commandLine(if (System.getProperty("os.name").startsWith("Windows")) "python" else "python3", "scripts/port.py", mc)
}
sourceSets.main {
    java.setSrcDirs(emptyList<String>())
    resources.setSrcDirs(listOf("src/main/resources"))
}
kotlin {
    jvmToolchain(jdk)
    sourceSets.named("main") { kotlin.setSrcDirs(emptyList<String>()) }
    for (loader in listOf("fabric", other)) {
        val dirs = listOf("common", loader).map { part -> generated.map { it.dir(part) } }
        sourceSets.named("$loader$suffix") { kotlin.setSrcDirs(dirs) }
        project.sourceSets.named("$loader$suffix") { java.setSrcDirs(dirs) }
    }
}
tasks.withType<org.jetbrains.kotlin.gradle.tasks.KotlinCompile>().configureEach { dependsOn(generatePort) }
tasks.withType<JavaCompile>().configureEach { dependsOn(generatePort) }


dependencies {
    // Gson is supplied by Minecraft at runtime; unit tests need it explicitly.
    testImplementation("com.google.code.gson:gson:2.11.0")
    testImplementation(libs.crunch)
    testImplementation("blue.endless:jankson:1.2.3")
    // Inspect compiled loader bytecode for the Fzzy Config field sync contract.
    testImplementation("org.ow2.asm:asm:9.9")
    testImplementation("org.apache.maven:maven-artifact:3.9.9")
    testImplementation("org.slf4j:slf4j-api:2.0.16")
    testRuntimeOnly("org.slf4j:slf4j-simple:2.0.16")
    testImplementation(kotlin("test-junit5", "2.2.20"))
    testRuntimeOnly("org.junit.platform:junit-platform-launcher:1.11.4")
}

tasks.withType<Test>().configureEach {
    // The sync metadata tests inspect real compiled Fabric and NeoForge fields.
    dependsOn("assemble")
    inputs.dir(layout.buildDirectory.dir("classes/kotlin"))
    inputs.dir(layout.buildDirectory.dir("generated/metadata"))
    systemProperty("difficultyex.target", mc)
    useJUnitPlatform()
}

// Ship the studio license and inherited MIT notice in each loader's distributable JAR.
tasks.withType<Jar>().matching { it.name == "fabric${suffix}Jar" || it.name == "$other${suffix}Jar" }.configureEach {
    from(rootProject.file("LICENSE")) {
        into("META-INF/licenses")
        rename { "difficultyex-LICENSE" }
    }
    from(rootProject.file("docs/ORIGINAL_MIT_LICENSE.txt")) {
        into("META-INF/licenses")
        rename { "difficultyex-ORIGINAL-MIT-LICENSE" }
    }
}

tasks.named<org.jetbrains.kotlin.gradle.tasks.KotlinCompile>("compileTestKotlin") {
    source(fileTree("src/main/kotlin") {
        exclude("**/DifficultyEX.kt", "**/DifficultyStructureRules.kt", "**/DifficultyExCommands.kt")
    })
}

// Cloche otherwise selects Java 21 for Fabric 26.3 development launches.
tasks.withType<JavaExec>().matching { it.name.startsWith("run") }.configureEach {
    javaLauncher.set(javaToolchains.launcherFor { languageVersion.set(JavaLanguageVersion.of(jdk)) })
}

// Forge userdev discovers the first forge-* JAR as the game and compares
// service providers by path. Use the same transformed FML loader as Cloche.
if (!modern) {
    tasks.withType<JavaExec>().matching { it.name.startsWith("runForge1201") }.configureEach {
        val side = name.removePrefix("runForge1201").lowercase()
        val argsFile = layout.buildDirectory.file("run-configs/forge-$mc-$side-args.txt")
        val legacyFile = layout.buildDirectory.file("tmp/writeForge1201LegacyClasspath/classpath.txt")
        doFirst {
            val paths = argsFile.get().asFile.readLines().drop(1).first().split(File.pathSeparator)
            val loader = paths.single { File(it).name.startsWith("fmlloader-") }
            val legacy = legacyFile.get().asFile
            val entries = legacy.readLines().map {
                if (File(it).name.startsWith("fmlloader-")) loader else it
            }.sortedBy { File(it).name.contains("client-extra") }
            legacy.writeText(entries.joinToString("\n"))
        }
    }
}
