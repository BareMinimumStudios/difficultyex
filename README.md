<p align="center">
<img src="docs/assets/difficultyex-header.webp" alt="DifficultyEx" width="100%">
</p>

<p align="center">
<a href="https://modrinth.com/mod/qdJ4GLvL"><img src="docs/assets/modrinth.webp" width="126" height="30" alt="Modrinth"></a>
<a href="https://www.curseforge.com/minecraft/mc-mods/difficultyex"><img src="docs/assets/curseforge.webp" width="145" height="30" alt="CurseForge"></a>
<a href="docs/README.md"><img src="docs/assets/guide.webp" width="97" height="30" alt="Guide"></a>
<a href="https://github.com/BareMinimumStudios/difficultyex"><img src="docs/assets/source.webp" width="108" height="30" alt="Source"></a>
<a href="https://discord.com/invite/pcRw79hwey"><img src="docs/assets/community.webp" width="144" height="30" alt="Community"></a>
</p>

<p align="center"><strong>Minecraft 1.20.1, 1.21.1 &amp; 26.3 · Fabric, Forge &amp; NeoForge · Client &amp; Server</strong></p>

## Mob levels that follow your players

DifficultyEx uses **PlayerEx levels** to set the difficulty of newly spawned mobs. You can keep the starting plains easy, make the Nether dangerous from the first portal, or give a single boss its own level range.

By default, the server counts players within 100 blocks and skips spectators. It applies your formula to each player’s level, averages the results, then varies the result by up to three levels. Once assigned, a mob keeps its level when players leave or the server restarts.

## Give the Nether a level range

Two players at levels 10 and 20 give a nearby mob an average of 15. With the default variation, it rolls a level from 12 to 18. Set the Nether minimum to 20 and every one of those rolls becomes **level 20**.

To keep Nether mobs between levels 20 and 60, merge these entries into the existing maps in `config/difficultyex/config.json5`.

```json5
dimensionStartingLevels: { "minecraft:the_nether": 20 },
dimensionMaximumLevels: { "minecraft:the_nether": 60 },
```

You can also set limits by biome, loaded structure or mob ID. When several rules apply, the highest minimum and lowest maximum win. If the minimum exceeds the maximum, the maximum takes priority.

## Combat and XP

With the default rates, each level adds 8% of base health and armor, and 10% of base attack damage and XP. The bonuses add up against the base value. A mob with 20 HP and a reward of 5 XP looks like this before other mods or enchantments change the result.

| Mob level | Maximum HP | Base XP dropped |
| --- | --- | --- |
| 10 | 36 | 10 |
| 20 | 52 | 15 |
| 40 | 84 | 25 |

Want tougher fights without longer health bars? Set `healthPerLevel` to `0` and keep `damagePerLevel` at `0.1`. A mob with no base armor still has no armor after a percentage bonus.

## Personal nameplates

One player can show a level, a ten-segment bar and HP within 20 blocks. Another can show only the level of nearby hostile mobs. Open `/configure difficultyex`, turn on `nameplateHostileOnly`, and turn off `nameplateShowHealth` and `nameplateShowHealthText`. Select **Changes > Apply Changes**. Your choices leave everyone else’s display and the server’s combat rules alone.

## Scale a single boss

To scale Ignis while excluding other Cataclysm mobs, merge these entries into the existing settings. They apply to new level assignments.

```json5
mobBlacklist: ["cataclysm:.*"],
forceScaling: ["cataclysm:ignis"],
```

The exception still follows your level limits and stat rates. It works with Minecraft mob attributes. Custom boss bars and scripted attacks can use their own rules.

## Installation

| Minecraft | Choose one loader | Java |
| --- | --- | --- |
| 1.20.1 | Fabric or Forge | 17 |
| 1.21.1 | Fabric or NeoForge | 21 |
| 26.3 | Fabric or NeoForge | 25 |

Use the same game version and loader on the server and every client. Install [PlayerEx 5.3.0](https://modrinth.com/mod/4UKlJSdk), [Data Attributes 3.2.0](https://modrinth.com/mod/KCGxOJsE), and [Fzzy Config](https://modrinth.com/mod/hYykXjDp) for that version. PlayerEx bundles Remnant 3.1.1. Update PlayerEx on the server and every client together.

- **Fabric** also needs [Fabric API](https://modrinth.com/mod/P7dR8mSH) and [Fabric Language Kotlin](https://modrinth.com/mod/Ha28R6CL).
- **Forge and NeoForge** need the matching complete [Kotlin for Forge](https://modrinth.com/mod/kotlin-for-forge) distribution.

See [installation and tested dependency versions](docs/INSTALLATION.md).

## Configure and test your rules

Edit the file while the server or game is stopped, then restart. In game, open `/configure difficultyex` and choose **Changes > Apply Changes** before closing the editor. See the [configuration reference](docs/CONFIGURATION.md) for all settings and examples.

All administration commands require permission level 2.

| Command | Purpose |
| --- | --- |
| `/difficultyex validate` | Check active rules, entity patterns and formula syntax |
| `/difficultyex inspect <target>` | Read the mob ID, level, health modifier and combat stats |
| `/difficultyex set <target> <level>` | Change a mob's level while preserving its health percentage |

See [commands and selectors](docs/COMMANDS.md).

## Find your way around

- [Documentation hub](docs/README.md)
- [Installation](docs/INSTALLATION.md) · [Configuration](docs/CONFIGURATION.md) · [Commands](docs/COMMANDS.md)
- [Development](DEVELOPMENT.md) · [Changelog](CHANGELOG.md)
- [CurseForge and Modrinth description](docs/MOD_PAGE.md)
- [Report an issue](https://github.com/BareMinimumStudios/difficultyex/issues) · [Bare Minimum Studios](https://github.com/BareMinimumStudios) · [Discord](https://discord.gg/pcRw79hwey)

The book and navigation buttons come from [PlayerEx](https://github.com/BareMinimumStudios/playerex). DifficultyEx adds the skull emblem.

Code and artwork use [The Bare Minimum License v1.1](LICENSE). The [inherited MIT notice](docs/ORIGINAL_MIT_LICENSE.txt) is retained for historical portions.
