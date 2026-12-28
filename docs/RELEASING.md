# Publishing DifficultyEx

[Documentation](README.md) · [Changelog](../CHANGELOG.md) · [Prepare or publish](https://github.com/BareMinimumStudios/difficultyex/actions/workflows/publish.yml)

Run **Prepare or publish** manually on the **1.21.1** branch. Choose one Minecraft version per run. A normal push builds the mod without publishing it.

| Minecraft | Storefront loaders | Java |
| --- | --- | --- |
| 1.20.1 | Fabric, Forge | 17 |
| 1.21.1 | Fabric, NeoForge | 21 |
| 26.3 | Fabric, NeoForge | 25 |

## Prepare a release

1. Set `mod_version` in `gradle.properties`. Add the matching dated section below Unreleased in `CHANGELOG.md`, with changes grouped by category.
2. Choose **prepare** to test and stage both loaders without credentials. Download the `difficultyex-release-<minecraft>` artifact and inspect both JARs, the current release notes and `SHA256SUMS.txt`.
3. Run the workflow again on the same revision with the intended destination. Each run builds a fresh pair and checks the downloaded files before uploading.

| Destination | What gets published |
| --- | --- |
| prepare | Nothing. The files stay in Actions artifacts. |
| github | One GitHub release with both JARs |
| modrinth | Selected loader or both loaders on Modrinth |
| curseforge | Selected loader or both loaders on CurseForge |
| all | Both JARs on GitHub and the selected loaders on both storefronts |

The loader filter applies only to storefronts. Use it to retry a failed upload without resending the successful one. The destinations run independently, so check each job before retrying. Modrinth needs `MODRINTH_TOKEN` and CurseForge needs `CURSEFORGE_TOKEN`. GitHub uses the workflow token.

The default channel is **release**. **Alpha** and **beta** mark GitHub releases as prereleases. Storefront versions look like `1.1.3+1.20.1-forge`. The corresponding GitHub tag is `v1.1.3+1.20.1`.

## Local dry run

With Python 3.11 or newer and the [build toolchains](../DEVELOPMENT.md) installed, run these commands from the repository root. Change the first line to select a different Minecraft version.

```powershell
$mc = "26.3"
.\gradlew.bat "-PminecraftTarget=$mc" clean build
python .github/scripts/test_prepare_release.py
python .github/scripts/prepare_release.py --minecraft $mc --release-type release
python .github/scripts/prepare_release.py --minecraft $mc --stage
```

The staging step verifies the manifest, then writes the pair, notes and checksums to `build/release/<minecraft>/`. Use `--verify` instead of `--stage` to check the manifest without copying files. The default target remains 1.21.1.
