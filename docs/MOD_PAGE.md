<p align="center">
<img src="https://raw.githubusercontent.com/BareMinimumStudios/difficultyex/1.21.1/docs/assets/difficultyex-header.webp" alt="Difficulty EX" width="100%">
</p>

<p align="center">
<a href="https://modrinth.com/mod/qdJ4GLvL"><img src="https://raw.githubusercontent.com/BareMinimumStudios/difficultyex/1.21.1/docs/assets/modrinth.webp" width="126" height="30" alt="Modrinth"></a>
<a href="https://www.curseforge.com/minecraft/mc-mods/difficultyex"><img src="https://raw.githubusercontent.com/BareMinimumStudios/difficultyex/1.21.1/docs/assets/curseforge.webp" width="145" height="30" alt="CurseForge"></a>
<a href="https://github.com/BareMinimumStudios/difficultyex/blob/1.21.1/docs/README.md"><img src="https://raw.githubusercontent.com/BareMinimumStudios/difficultyex/1.21.1/docs/assets/guide.webp" width="97" height="30" alt="Guide"></a>
<a href="https://github.com/BareMinimumStudios/difficultyex"><img src="https://raw.githubusercontent.com/BareMinimumStudios/difficultyex/1.21.1/docs/assets/source.webp" width="108" height="30" alt="Source"></a>
<a href="https://discord.com/invite/pcRw79hwey"><img src="https://raw.githubusercontent.com/BareMinimumStudios/difficultyex/1.21.1/docs/assets/community.webp" width="144" height="30" alt="Community"></a>
</p>

<p align="center"><strong>Minecraft 1.20.1 · 1.21.1 · 26.3 | Fabric · Forge · NeoForge</strong></p>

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
- **Combat and rewards.** Adjust maximum health, armor, melee attack damage, and base XP independently.
- **Personal nameplates.** Choose level text, a ten-segment health bar, and numeric HP independently. Each player can limit the range, show only hostile mobs, or hide specific types.

## What does a level change in a fight?

With the default rates, each level adds 8% of base health and armor, and 10% of base attack damage and XP. The bonuses add up against the base value. A mob with 20 HP and a reward of 5 XP looks like this before other mods or enchantments change the result.

| Mob level | Maximum HP | Base XP dropped |
| --- | --- | --- |
| 10 | 36 | 10 |
| 20 | 52 | 15 |
| 40 | 84 | 25 |

Want tougher fights without longer health bars? Set `healthPerLevel` to `0` and keep `damagePerLevel` at `0.1`. A mob with no base armor still has no armor after a percentage bonus.

## Can two players use different nameplates?

Yes. One player can show a level, a ten-segment bar and HP within 20 blocks. Another can show only the level of nearby hostile mobs. Open `/configure difficultyex`, turn on `nameplateHostileOnly`, and turn off `nameplateShowHealth` and `nameplateShowHealthText`. Select **Changes > Apply Changes**. Your choices leave everyone else’s display and the server’s combat rules alone.

## Can I scale just one boss?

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

Use the same game version and loader on the server and every client. Install [PlayerEx 5.2.0](https://modrinth.com/mod/4UKlJSdk), [Data Attributes 3.2.0](https://modrinth.com/mod/KCGxOJsE), and [Fzzy Config](https://modrinth.com/mod/hYykXjDp) for that version. PlayerEx includes Remnant.

- **Fabric** also needs [Fabric API](https://modrinth.com/mod/P7dR8mSH) and [Fabric Language Kotlin](https://modrinth.com/mod/Ha28R6CL).
- **Forge and NeoForge** need the matching complete [Kotlin for Forge](https://modrinth.com/mod/kotlin-for-forge) distribution.

[Installation guide and tested versions](https://github.com/BareMinimumStudios/difficultyex/blob/1.21.1/docs/INSTALLATION.md)

## Configuration and commands

Edit `config/difficultyex/config.json5` while the game or server is stopped, then restart. In game, use `/configure difficultyex` and select **Changes > Apply Changes**. The server controls scaling, and each client controls its nameplates.

Operators with permission level 2 can use `/difficultyex validate` to check settings, `/difficultyex inspect <target>` to see its ID, level, stats, and active health modifier, and `/difficultyex set <target> <level>` to change its level while preserving its health percentage.

[Configuration and examples](https://github.com/BareMinimumStudios/difficultyex/blob/1.21.1/docs/CONFIGURATION.md) · [Operator commands](https://github.com/BareMinimumStudios/difficultyex/blob/1.21.1/docs/COMMANDS.md) · [Changelog](https://github.com/BareMinimumStudios/difficultyex/blob/1.21.1/CHANGELOG.md) · [Discord](https://discord.gg/pcRw79hwey) · [License](https://github.com/BareMinimumStudios/difficultyex/blob/1.21.1/LICENSE)

## Sponsor

<p align="center" style="text-align: center;">
<a href="https://bisecthosting.com/bareminimum"><img src="https://raw.githubusercontent.com/BareMinimumStudios/difficultyex/1.21.1/docs/assets/sponsor.webp" alt="BisectHosting sponsor banner" width="837"></a>
</p>

Use code **`bareminimum`** to get **25% off your first month**!
