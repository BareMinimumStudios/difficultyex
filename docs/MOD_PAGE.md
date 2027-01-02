<p align="center" style="text-align: center;">
<img src="https://raw.githubusercontent.com/BareMinimumStudios/difficultyex/main/docs/assets/difficultyex-header.webp" alt="DifficultyEx" width="100%">
</p>

<div align="center" style="display: block; width: 100%; text-align: center;">
<a style="display: inline-block; float: none;" href="https://modrinth.com/mod/qdJ4GLvL"><img src="https://raw.githubusercontent.com/BareMinimumStudios/difficultyex/main/docs/assets/modrinth.webp" width="126" height="30" alt="Modrinth"></a>
<a style="display: inline-block; float: none;" href="https://www.curseforge.com/minecraft/mc-mods/difficultyex"><img src="https://raw.githubusercontent.com/BareMinimumStudios/difficultyex/main/docs/assets/curseforge.webp" width="145" height="30" alt="CurseForge"></a>
<a style="display: inline-block; float: none;" href="https://github.com/BareMinimumStudios/difficultyex/blob/main/docs/README.md"><img src="https://raw.githubusercontent.com/BareMinimumStudios/difficultyex/main/docs/assets/guide.webp" width="97" height="30" alt="Guide"></a>
<a style="display: inline-block; float: none;" href="https://github.com/BareMinimumStudios/difficultyex"><img src="https://raw.githubusercontent.com/BareMinimumStudios/difficultyex/main/docs/assets/source.webp" width="108" height="30" alt="Source"></a>
<a style="display: inline-block; float: none;" href="https://discord.com/invite/pcRw79hwey"><img src="https://raw.githubusercontent.com/BareMinimumStudios/difficultyex/main/docs/assets/community.webp" width="144" height="30" alt="Community"></a>
</div>

<p align="center" style="text-align: center;"><strong>Minecraft 1.20.1, 1.21.1 &amp; 26.3 · Fabric, Forge &amp; NeoForge · Client &amp; Server</strong></p>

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

[Installation guide and tested versions](https://github.com/BareMinimumStudios/difficultyex/blob/main/docs/INSTALLATION.md)

## Configuration and commands

Edit `config/difficultyex/config.json5` while the game or server is stopped, then restart. In game, use `/configure difficultyex` and select **Changes > Apply Changes**. The server controls scaling, and each client controls its nameplates.

Operators with permission level 2 can check a mob in game.

- `/difficultyex validate` checks the active rules and formula.
- `/difficultyex inspect <target>` shows the mob’s ID, level, stats and health modifier.
- `/difficultyex set <target> <level>` changes its level while keeping the same percentage of health.

[Report an issue](https://github.com/BareMinimumStudios/difficultyex/issues) · [Configuration and examples](https://github.com/BareMinimumStudios/difficultyex/blob/main/docs/CONFIGURATION.md) · [Operator commands](https://github.com/BareMinimumStudios/difficultyex/blob/main/docs/COMMANDS.md) · [Changelog](https://github.com/BareMinimumStudios/difficultyex/blob/main/CHANGELOG.md) · [Discord](https://discord.gg/pcRw79hwey) · [License](https://github.com/BareMinimumStudios/difficultyex/blob/main/LICENSE)

## Sponsor

<p align="center" style="text-align: center;">
<a href="https://bisecthosting.com/bareminimum"><img src="https://raw.githubusercontent.com/BareMinimumStudios/difficultyex/main/docs/assets/sponsor.webp" alt="BisectHosting sponsor banner" width="837"></a>
</p>

Use code **`bareminimum`** to get **25% off your first month**!
