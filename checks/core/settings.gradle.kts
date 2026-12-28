rootProject.name = "DifficultyExCoreChecks"

dependencyResolutionManagement {
    versionCatalogs.create("libs") {
        from(files("../../libraries.toml"))
    }
}
