<div align="center">

<img src="docs/assets/difficultyex-header.webp" alt="Difficulty EX" width="100%">

[![License: BML 1.1](https://img.shields.io/badge/LICENSE-BML--1.1-FFFFFF?style=for-the-badge&labelColor=1A1A1A)](LICENSE)
[![Build](https://img.shields.io/github/actions/workflow/status/BareMinimumStudios/difficultyex/build.yml?branch=1.21.1&style=for-the-badge&label=BUILD&labelColor=1A1A1A)](https://github.com/BareMinimumStudios/difficultyex/actions/workflows/build.yml)
[![Issues](https://img.shields.io/github/issues/BareMinimumStudios/difficultyex?style=for-the-badge&labelColor=1A1A1A)](https://github.com/BareMinimumStudios/difficultyex/issues)

**Minecraft 1.21.1 · Fabric + NeoForge · Java 21**

[Modrinth](https://modrinth.com/mod/qdJ4GLvL) · [CurseForge](https://www.curseforge.com/minecraft/mc-mods/difficultyex) · [Documentation](docs/README.md) · [Community](https://discord.gg/pcRw79hwey)

</div>

DifficultyEx gives Minecraft mobs levels based on nearby players’ **PlayerEx progression**. Keep the starting plains easy, give the Nether a level range of 20–60, and make an ancient city dangerous even for experienced players.

## How a mob gets its level

When a new mob loads, DifficultyEx applies your formula to each nearby player’s PlayerEx level and averages the results. Spectators are excluded. By default, players within 100 blocks count and the result can vary by up to three levels in either direction.

For example, players at levels 10 and 20 give a starting average of 15. With the default variation, the mob rolls 12–18. A Nether minimum of 20 raises any of those rolls to 20. The mob keeps its level when players leave or the server restarts.

## What you can customize

- **Area difficulty.** Set floors and caps by dimension, biome, loaded structure, or mob ID. The highest floor and lowest cap apply. The cap wins if they conflict.
- **Mob exceptions.** Exclude a whole group with `mobBlacklist`, then use `forceScaling` to let selected mobs in that group scale normally.
- **Combat and rewards.** Adjust maximum health, armor, melee attack damage, and base XP independently. At the default health rate, a level 20 zombie with 20 base HP has 52 maximum HP.
- **Personal nameplates.** Choose level text, a ten-segment health bar, and numeric HP independently. Each player can limit the range, show only hostile mobs, or hide specific types.

## Example for a modpack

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
| [PlayerEx](https://modrinth.com/mod/4UKlJSdk), [Data Attributes](https://modrinth.com/mod/KCGxOJsE), [Fzzy Config](https://modrinth.com/mod/VSNURh3q), Remnant available through PlayerEx | [Fabric API](https://modrinth.com/mod/P7dR8mSH), [Fabric Language Kotlin](https://modrinth.com/mod/Ha28R6CL) | [Kotlin for Forge](https://modrinth.com/mod/kotlin-for-forge) |

See [installation and tested dependency versions](docs/INSTALLATION.md). The 1.21.1 port no longer requires owo-lib.

## Configure your world

Settings live in `config/difficultyex/config.json5`. Edit the file while the game or server is stopped, then restart. You can also use Fzzy Config's optional `/configure difficultyex` editor in-game. Choose **Changes > Apply Changes** to save edits.

For example, make the Nether start at level 20 and cap it at 60:

```json5
dimensionStartingLevels: { "minecraft:the_nether": 20 },
dimensionMaximumLevels: { "minecraft:the_nether": 60 },
```

Merge those entries into the existing maps. [Configuration reference and examples](docs/CONFIGURATION.md) explain all settings, rule priority and structure loading.

## Operator tools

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

Code and artwork use [The Bare Minimum License v1.1](LICENSE). The [inherited MIT notice](docs/ORIGINAL_MIT_LICENSE.txt) is retained for historical portions.
