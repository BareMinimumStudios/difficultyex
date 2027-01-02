from pathlib import Path
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest

from prepare_release import NOTES_PATH, build_dir, prepare, resolve, stage, verify


class ReleasePreflightTest(unittest.TestCase):
    def test_fzzy_config_on_both_loaders(self):
        workflow = Path(__file__).resolve().parents[1] / "workflows" / "publish.yml"
        lines = workflow.read_text(encoding="utf-8").splitlines()
        expected = "fzzy-config(required){modrinth:hYykXjDp}{curseforge:1005914}"
        dependencies = [line.strip() for line in lines if "fzzy-config(" in line]
        self.assertEqual(dependencies, [expected])
        self.assertIn("        loader: ${{ fromJSON(needs.build.outputs.loaders) }}", lines)

    def test_storefront_uses_remnant_bundled_by_playerex(self):
        workflow = Path(__file__).resolve().parents[1] / "workflows" / "publish.yml"
        text = workflow.read_text(encoding="utf-8")
        self.assertIn("playerex(required){modrinth:4UKlJSdk}{curseforge:958325}", text)
        self.assertIn("data-attributes(required){modrinth:KCGxOJsE}{curseforge:955929}", text)
        self.assertNotIn("remnant(required)", text)

    def test_loader_selection(self):
        for mc, java, other in (("1.20.1", 17, "forge"), ("1.21.1", 21, "neoforge"), ("26.3", 25, "neoforge")):
            self.assertEqual(resolve(mc), (java, ("fabric", other)))
            for loader in ("fabric", other):
                self.assertEqual(resolve(mc, loader), (java, (loader,)))
            for invalid in {"forge", "neoforge", "invalid"} - {other}:
                with self.assertRaises(ValueError):
                    resolve(mc, invalid)
        with self.assertRaises(ValueError):
            resolve("1.20.2")

    def test_prepare_and_stage_every_target(self):
        for mc in ("1.20.1", "1.21.1", "26.3"):
            java, loaders = resolve(mc)
            output = self.root / build_dir(mc)
            (output / "libs").mkdir(parents=True, exist_ok=True)
            for loader in loaders:
                (output / "libs" / f"DifficultyEx-1.1.0-{loader}-{mc}.jar").write_bytes(loader.encode())
            manifest = prepare(self.root, "beta", mc)
            self.assertEqual(java, manifest["java"])
            self.assertEqual(f"1.1.0+{mc}", manifest["version"])
            (output / "release/manifest.json").write_text(json.dumps(manifest))
            folder = stage(self.root, mc)
            self.assertEqual(2, len(list(folder.glob("*.jar"))))
            self.assertIn(f"for Minecraft {mc}", (folder / "CHANGELOG.md").read_text())
            sums = (folder / "SHA256SUMS.txt").read_text().splitlines()
            self.assertEqual(3, len(sums))
            for line in sums:
                digest, name = line.split("  ")
                self.assertEqual(digest, hashlib.sha256((folder / name).read_bytes()).hexdigest())
            (folder / "unexpected.jar").touch()
            with self.assertRaises(ValueError):
                stage(self.root, mc)

    def test_stage_rejects_modified_input(self):
        manifest = prepare(self.root, "release")
        (self.root / "build/release/manifest.json").write_text(json.dumps(manifest))
        (self.root / manifest["artifacts"][0]["path"]).write_bytes(b"edited")
        with self.assertRaises(ValueError):
            stage(self.root, "1.21.1")

    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        (self.root / "gradle.properties").write_bytes(b"mod_version=1.1.0\r\n")
        self.changelog = self.root / "CHANGELOG.md"
        self.changelog.write_text(
            "# Changelog\n\n## [Unreleased]\n\n### Added\n\n- Future notes.\n\n"
            "## [1.1.0] - 2026-11-03\n\n### Changed\n\n- Port notes.\n\n"
            "## [1.0.0] - 2025-01-01\n\n### Added\n\n- Old notes.\n"
        )
        self.libs = self.root / "build/libs"
        self.libs.mkdir(parents=True)
        for loader in ("fabric", "neoforge"):
            (self.libs / f"DifficultyEx-1.1.0-{loader}-1.21.1.jar").write_bytes(loader.encode())

    def test_manifest_has_exact_versions_sizes_and_hashes(self):
        for channel in ("alpha", "beta", "release"):
            result = prepare(self.root, channel)
            self.assertEqual("1.1.0+1.21.1", result["version"])
            self.assertEqual(channel, result["releaseType"])
            self.assertEqual(2, len(result["artifacts"]))
            for artifact in result["artifacts"]:
                data = artifact["loader"].encode()
                self.assertEqual(len(data), artifact["bytes"])
                self.assertEqual(hashlib.sha256(data).hexdigest(), artifact["sha256"])

    def test_missing_artifact(self):
        (self.libs / "DifficultyEx-1.1.0-fabric-1.21.1.jar").unlink()
        with self.assertRaises(ValueError):
            prepare(self.root, "alpha")

    def test_empty_artifact(self):
        (self.libs / "DifficultyEx-1.1.0-neoforge-1.21.1.jar").write_bytes(b"")
        with self.assertRaises(ValueError):
            prepare(self.root, "alpha")

    def test_duplicate_artifact(self):
        (self.libs / "stale-fabric-1.21.1.jar").write_bytes(b"stale")
        with self.assertRaises(ValueError):
            prepare(self.root, "alpha")

    def test_wrong_artifact_version(self):
        artifact = self.libs / "DifficultyEx-1.1.0-fabric-1.21.1.jar"
        artifact.unlink()
        (self.libs / "DifficultyEx-0.9.0-fabric-1.21.1.jar").write_bytes(b"wrong version")
        with self.assertRaises(ValueError):
            prepare(self.root, "alpha")

    def test_artifact_directory_is_not_a_jar(self):
        artifact = self.libs / "DifficultyEx-1.1.0-fabric-1.21.1.jar"
        artifact.unlink()
        artifact.mkdir()
        with self.assertRaises(ValueError):
            prepare(self.root, "alpha")

    def test_notes_only_include_the_current_version_entry(self):
        manifest = prepare(self.root, "release")
        self.assertEqual(NOTES_PATH.as_posix(), manifest["notes"])
        self.assertEqual(
            "# DifficultyEx 1.1.0 for Minecraft 1.21.1\n\n### Changed\n\n- Port notes.\n",
            (self.root / NOTES_PATH).read_text(encoding="utf-8"),
        )

    def test_rejects_stale_or_invalid_current_entry(self):
        valid = self.changelog.read_text()
        for entry in ("[1.2.0] - 2026-11-03", "[1.1.0]", "[1.1.0] - 2026-02-30"):
            with self.subTest(entry=entry):
                self.changelog.write_text(valid.replace("[1.1.0] - 2026-11-03", entry))
                with self.assertRaises(ValueError):
                    prepare(self.root, "release")

    def test_invalid_or_duplicate_versions(self):
        for text in ("", "mod_version=\n", "mod_version=1.1.0\nmod_version=2.0.0\n", "mod_version=1.1.0 bad\n"):
            with self.subTest(text=text):
                (self.root / "gradle.properties").write_text(text)
                with self.assertRaises(ValueError):
                    prepare(self.root, "alpha")

    def test_command_writes_manifest_and_github_output(self):
        output = self.root / "github-output"
        result = subprocess.run(
            [sys.executable, str(Path(__file__).with_name("prepare_release.py")),
             "--root", str(self.root), "--release-type", "beta", "--github-output", str(output)],
            capture_output=True, text=True,
        )
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertEqual("number=1.1.0+1.21.1\n", output.read_text())
        manifest = json.loads((self.root / "build/release/manifest.json").read_text())
        self.assertEqual("beta", manifest["releaseType"])

    def write_manifest(self):
        manifest = prepare(self.root, "beta")
        destination = self.root / "build/release/manifest.json"
        destination.write_text(json.dumps(manifest))
        return destination, manifest

    def test_verify_downloaded_bundle_without_gradle_properties(self):
        _, expected = self.write_manifest()
        (self.root / "gradle.properties").unlink()
        self.changelog.unlink()
        self.assertEqual(expected, verify(self.root))

    def test_verify_accepts_legacy_notes_location(self):
        destination, manifest = self.write_manifest()
        legacy_notes = self.root / "RELEASE_NOTES.md"
        (self.root / NOTES_PATH).rename(legacy_notes)
        manifest["notes"] = legacy_notes.name
        destination.write_text(json.dumps(manifest))
        self.assertEqual(manifest, verify(self.root))

    def test_verify_rejects_same_size_jar_changes(self):
        self.write_manifest()
        (self.libs / "DifficultyEx-1.1.0-fabric-1.21.1.jar").write_bytes(b"FABRIC")
        with self.assertRaises(ValueError):
            verify(self.root)

    def test_verify_rejects_note_changes(self):
        self.write_manifest()
        with (self.root / NOTES_PATH).open("a") as notes:
            notes.write("Changed after preparation.\n")
        with self.assertRaises(ValueError):
            verify(self.root)

    def test_verify_rejects_missing_jar(self):
        self.write_manifest()
        (self.libs / "DifficultyEx-1.1.0-neoforge-1.21.1.jar").unlink()
        with self.assertRaises((OSError, ValueError)):
            verify(self.root)

    def test_verify_rejects_invalid_manifest(self):
        destination, _ = self.write_manifest()
        for data in ("{", "[]", "{}"):
            with self.subTest(data=data):
                destination.write_text(data)
                with self.assertRaises(ValueError):
                    verify(self.root)

    def test_verify_rejects_unsafe_paths(self):
        destination, manifest = self.write_manifest()
        manifest["artifacts"][0]["path"] = "../outside.jar"
        destination.write_text(json.dumps(manifest))
        with self.assertRaises(ValueError):
            verify(self.root)

    def test_verify_rejects_duplicate_loader(self):
        destination, manifest = self.write_manifest()
        manifest["artifacts"][1] = manifest["artifacts"][0]
        destination.write_text(json.dumps(manifest))
        with self.assertRaises(ValueError):
            verify(self.root)

    def test_verify_cli_detects_tampering_without_rewriting_manifest(self):
        destination, _ = self.write_manifest()
        before = destination.read_bytes()
        arguments = [sys.executable, str(Path(__file__).with_name("prepare_release.py")),
                     "--root", str(self.root), "--verify"]
        self.assertEqual(0, subprocess.run(arguments, capture_output=True).returncode)
        (self.libs / "DifficultyEx-1.1.0-fabric-1.21.1.jar").write_bytes(b"changed")
        self.assertNotEqual(0, subprocess.run(arguments, capture_output=True).returncode)
        self.assertEqual(before, destination.read_bytes())

    def test_verify_rejects_invalid_loader_and_sizes(self):
        destination, manifest = self.write_manifest()
        for field, invalid in (("loader", []), ("bytes", 0), ("bytes", True), ("bytes", "6")):
            with self.subTest(field=field, invalid=invalid):
                changed = json.loads(json.dumps(manifest))
                changed["artifacts"][0][field] = invalid
                destination.write_text(json.dumps(changed))
                with self.assertRaises(ValueError):
                    verify(self.root)

    def test_verify_rejects_artifact_added_after_preparation(self):
        self.write_manifest()
        (self.libs / "stale-fabric-1.21.1.jar").write_bytes(b"unexpected upload candidate")
        with self.assertRaises(ValueError):
            verify(self.root)

    def test_invalid_channel(self):
        with self.assertRaises(ValueError):
            prepare(self.root, "stable")


if __name__ == "__main__":
    unittest.main()
