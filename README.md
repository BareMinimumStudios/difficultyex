<p align="center">
<img src="docs/assets/difficultyex-header.webp" alt="Difficulty EX" width="100%">
</p>

<p align="center">
<a href="https://modrinth.com/mod/qdJ4GLvL"><img src="docs/assets/modrinth.webp" width="126" height="30" alt="Modrinth"></a>
<a href="https://www.curseforge.com/minecraft/mc-mods/difficultyex"><img src="docs/assets/curseforge.webp" width="145" height="30" alt="CurseForge"></a>
<a href="docs/README.md"><img src="docs/assets/guide.webp" width="97" height="30" alt="Guide"></a>
<a href="https://github.com/BareMinimumStudios/difficultyex"><img src="docs/assets/source.webp" width="108" height="30" alt="Source"></a>
<a href="https://discord.com/invite/pcRw79hwey"><img src="docs/assets/community.webp" width="144" height="30" alt="Community"></a>
</p>

<p align="center"><strong>Minecraft 1.21.1 · Fabric or NeoForge · Java 21</strong></p>

<p align="center">
<a href="https://github.com/BareMinimumStudios/difficultyex/issues"><img src="https://img.shields.io/github/issues/BareMinimumStudios/difficultyex?style=for-the-badge&amp;labelColor=191815&amp;color=9B3526" alt="Report an issue" height="28"></a>
<a href="https://github.com/BareMinimumStudios/difficultyex/forks"><img src="https://img.shields.io/github/forks/BareMinimumStudios/difficultyex?style=for-the-badge&amp;labelColor=191815&amp;color=1D714B" alt="Forks" height="28"></a>
<a href="https://github.com/BareMinimumStudios/difficultyex/stargazers"><img src="https://img.shields.io/github/stars/BareMinimumStudios/difficultyex?style=for-the-badge&amp;labelColor=191815&amp;color=795006" alt="Stars" height="28"></a>
</p>

**How dangerous should the trip through the portal be?** With DifficultyEx, a zombie near spawn can grow with nearby players while a zombie in the Nether starts at level 20. Your server sets the rules. Each player chooses how much of the mob’s level and health to see.

## Where does level 20 come from?

When a new mob loads, DifficultyEx applies your formula to each nearby player’s PlayerEx level and averages the results. Spectators are excluded. By default, players within 100 blocks count and the result can vary by up to three levels in either direction.

For example, players at levels 10 and 20 give a starting average of 15. With the default variation, the mob rolls 12–18. A Nether minimum of 20 raises any of those rolls to 20. The mob keeps its level when players leave or the server restarts.

## What changes when a mob levels up?

- **Area difficulty.** Set floors and caps by dimension, biome, loaded structure, or mob ID. The highest floor and lowest cap apply. The cap wins if they conflict.
- **Mob exceptions.** Exclude a whole group with `mobBlacklist`, then use `forceScaling` to let selected mobs in that group scale normally.
- **Combat and rewards.** Adjust maximum health, armor, melee attack damage, and base XP independently. At the default health rate, a level 20 zombie with 20 base HP has 52 maximum HP.
- **Personal nameplates.** Choose level text, a ten-segment health bar, and numeric HP independently. Each player can limit the range, show only hostile mobs, or hide specific types.

## Can I scale just one boss?

To scale Ignis while excluding other Cataclysm mobs, merge these entries into the existing settings. They apply to new level assignments.

```json5
mobBlacklist: ["cataclysm:.*"],
forceScaling: ["cataclysm:ignis"],
```

The exception still follows your level limits and stat rates. It works with Minecraft mob attributes. Custom boss bars and scripted attacks can use their own rules.

## Install

Use **Minecraft 1.21.1 and Java 21**, with **Fabric Loader 0.20+** for Fabric. Install the matching DifficultyEx build and dependencies on the server and clients.

| Both loaders | Fabric also needs | NeoForge also needs |
| --- | --- | --- |
| [PlayerEx](https://modrinth.com/mod/4UKlJSdk), [Data Attributes](https://modrinth.com/mod/KCGxOJsE), [Fzzy Config](https://modrinth.com/mod/hYykXjDp), Remnant available through PlayerEx | [Fabric API](https://modrinth.com/mod/P7dR8mSH), [Fabric Language Kotlin](https://modrinth.com/mod/Ha28R6CL) | [Kotlin for Forge](https://modrinth.com/mod/kotlin-for-forge) |

See [installation and tested dependency versions](docs/INSTALLATION.md). The 1.21.1 port no longer requires owo-lib.

## Give the Nether a level range

Settings live in `config/difficultyex/config.json5`. Edit the file while the game or server is stopped, then restart. You can also use Fzzy Config's optional `/configure difficultyex` editor in-game. Choose **Changes > Apply Changes** to save edits.

For example, make the Nether start at level 20 and cap it at 60:

```json5
dimensionStartingLevels: { "minecraft:the_nether": 20 },
dimensionMaximumLevels: { "minecraft:the_nether": 60 },
```

Merge those entries into the existing maps. [Configuration reference and examples](docs/CONFIGURATION.md) explain all settings, rule priority and structure loading.

## Check a mob in game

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
