# Changelog

All notable changes to DifficultyEx are documented here. This project follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.1.4] - 2027-01-02

### Changed

- Require PlayerEx 5.3.0 and its bundled Remnant 3.1.1 on all six builds. Data Attributes 3.2.0 remains the minimum.
- Use the same dependency versions across all three Minecraft targets.

### Fixed

- Stop requesting a separate Remnant download from Modrinth and CurseForge. PlayerEx supplies it.

## [1.1.3] - 2026-12-28

### Added

- Build DifficultyEx for Minecraft 1.20.1 on Fabric and Forge, and 26.3 on Fabric and NeoForge.
- Adapt mob persistence, XP rewards and client nameplates to each game version.

### Changed

- Build against PlayerEx 5.2.0, Data Attributes 3.2.0 and Remnant 3.1.0. PlayerEx includes the required Remnant 3.0.1.
- Skip biome lookups when no biome level limits are configured.
- Give DifficultyEx a skull-marked version of the PlayerEx book icon.

### Fixed

- Correct the Modrinth dependency and installation links for Fzzy Config. The previous links pointed to C2ME.

## [1.1.2] - 2026-12-17

### Added

- Use `forceScaling` to make exceptions to the mob blacklist.
- Inspect a mob’s registry ID and active DifficultyEx health modifier with `/difficultyex inspect`.

### Fixed

- Extended nameplate visibility to renderers that use Minecraft’s entity name check without inheriting MobRenderer.

### Changed

- Updated the project license to The Bare Minimum License v1.1.

## [1.1.1] - 2026-11-27

### Added

- GitHub Releases now include both loader JARs under one version.

### Changed

- Mob level assignment avoids temporary player lists when evaluating nearby PlayerEx levels.
- Nameplate rendering skips mob ID lookups when the nameplate blacklist is empty.
- Build and publish workflows generate release notes from this changelog.

## [1.1.0] - 2026-11-03

### Added

- Added Fabric and NeoForge builds for Minecraft 1.21.1 with Java 21.
- Added persistent, synchronized mob levels and configurable stat and XP scaling. Set level bounds by entity, dimension, biome, or loaded structure.
- Added operator commands to validate settings, inspect mobs, and change their levels.
- Restored level and health nameplates with team visibility, invisibility checks, and client preferences.
- Added support for importing prior settings and saved mob levels without overwriting the originals.
- Added cross-loader tests, manual publishing, and release bundle verification.

### Changed

- Replaced owo-lib with Fzzy Config for JSON5 settings and optional in-game editing.
- Refreshed branding and release documentation.
- Adopted BML 1.0 and retained the inherited MIT notice in both JARs.

### Fixed

- Fixed health clamping, level changes for injured or dead mobs, passive mob XP hooks, and numeric overflow.
- Fixed Fabric development launches and IDE resolution for shared mixins.

## Earlier changes

### Fixed

- Fixed Crunch missing from the packaged mod.

[Unreleased]: https://github.com/BareMinimumStudios/difficultyex/compare/v1.1.4%2B1.21.1...main
[1.1.4]: https://github.com/BareMinimumStudios/difficultyex/releases/tag/v1.1.4%2B1.21.1
[1.1.3]: https://github.com/BareMinimumStudios/difficultyex/releases/tag/v1.1.3%2B1.21.1
[1.1.2]: https://github.com/BareMinimumStudios/difficultyex/releases/tag/1.1.2%2B1.21.1
[1.1.1]: https://github.com/BareMinimumStudios/difficultyex/releases/tag/1.1.1%2B1.21.1
[1.1.0]: https://www.curseforge.com/minecraft/mc-mods/difficultyex/files/all
