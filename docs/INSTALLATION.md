# Installation

[Documentation](README.md) · [Configuration](CONFIGURATION.md)

| Minecraft | Choose one loader | Java |
| --- | --- | --- |
| 1.20.1 | Fabric or Forge | 17 |
| 1.21.1 | Fabric or NeoForge | 21 |
| 26.3 | Fabric or NeoForge | 25 |

Use the same game version and loader on the server and every client. Install [PlayerEx 5.3.0](https://modrinth.com/mod/4UKlJSdk), [Data Attributes 3.2.0](https://modrinth.com/mod/KCGxOJsE), and [Fzzy Config](https://modrinth.com/mod/hYykXjDp) for that version. PlayerEx bundles Remnant 3.1.1. Update PlayerEx on the server and every client together.

- **Fabric** also needs [Fabric API](https://modrinth.com/mod/P7dR8mSH) and [Fabric Language Kotlin](https://modrinth.com/mod/Ha28R6CL).
- **Forge and NeoForge** need the matching complete [Kotlin for Forge](https://modrinth.com/mod/kotlin-for-forge) distribution.

## Build versions

| Minecraft | Fabric Loader | Fabric API | Fabric Language Kotlin | Other loader | Kotlin for Forge | Bundled Remnant |
| --- | --- | --- | --- | --- | --- | --- |
| 1.20.1 | 0.20.1 | 0.92.12 | 1.13.7 | Forge 47.4.20 | 4.13.0 | 3.1.1 |
| 1.21.1 | 0.20.1 | 0.116.15 | 1.13.7 | NeoForge 21.1.26 | 5.11.0 | 3.1.1 |
| 26.3 | 0.20.1 | 0.168.0 | 1.14.4 | NeoForge 26.3.0.119 | 6.5.0 | 3.1.1 |

Choose the 0.7.7 build of Fzzy Config for your game and loader. On 1.21.1, NeoForge 21.1.256 has also been tested. Crunch is bundled.

## Set up

1. Stop the game or server and back up your world and configuration.
2. Put one DifficultyEx JAR for your loader in `mods`. Remove older DifficultyEx JARs.
3. Install the matching dependencies above. Use the complete Kotlin for Forge distribution for Forge or NeoForge.
4. Start once to generate `config/difficultyex/config.json5`.
5. Configure the server and run `/difficultyex validate` as an operator.

[Modrinth downloads](https://modrinth.com/mod/qdJ4GLvL/versions) · [CurseForge files](https://www.curseforge.com/minecraft/mc-mods/difficultyex/files/all)

Choose the file for your Minecraft version and loader.

This release uses vanilla nameplate rendering, including custom renderers that delegate to Minecraft's entity name check. Renderers that draw entirely separate labels or boss bars control their own display.
