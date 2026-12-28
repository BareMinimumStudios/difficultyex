import argparse
from datetime import date
import hashlib
import json
from pathlib import Path
import re

MINECRAFT = "1.21.1"
TARGETS = {"1.20.1": (17, "forge"), "1.21.1": (21, "neoforge"), "26.3": (25, "neoforge")}
NOTES_PATH = Path("build/release/notes.md")
CATEGORIES = {"Added", "Changed", "Deprecated", "Removed", "Fixed", "Security"}


def resolve(minecraft: str, loader: str = "all"):
    if minecraft not in TARGETS:
        raise ValueError(f"Unsupported Minecraft version: {minecraft}")
    java, second = TARGETS[minecraft]
    pair = ("fabric", second)
    if loader == "all":
        return java, pair
    if loader not in pair:
        raise ValueError(f"Minecraft {minecraft} requires fabric or {second}, got {loader}")
    return java, (loader,)


def build_dir(minecraft: str) -> Path:
    return Path("build") if minecraft == MINECRAFT else Path("build", minecraft)


def release_notes(root: Path, version: str, minecraft: str = MINECRAFT) -> bytes:
    changelog = (root / "CHANGELOG.md").read_text(encoding="utf-8")
    headings = list(re.finditer(r"^## (.+)$", changelog, re.MULTILINE))
    if len(headings) < 2 or headings[0][1] != "[Unreleased]":
        raise ValueError("CHANGELOG.md must begin with an Unreleased section followed by a versioned entry")
    heading = re.fullmatch(rf"\[{re.escape(version)}\] - (\d{{4}}-\d{{2}}-\d{{2}})", headings[1][1])
    if not heading:
        raise ValueError(f"Latest changelog entry must be [{version}] with a YYYY-MM-DD date")
    date.fromisoformat(heading[1])
    end = headings[2].start() if len(headings) > 2 else len(changelog)
    body = changelog[headings[1].end():end]
    body = re.split(r"^\[[^\n]+\]: ", body, maxsplit=1, flags=re.MULTILINE)[0].strip()
    categories = set(re.findall(r"^### (.+)$", body, re.MULTILINE))
    if not categories or categories - CATEGORIES or not re.search(r"^- \S", body, re.MULTILINE):
        raise ValueError("Latest changelog entry must contain categorized changes")
    return f"# DifficultyEx {version} for Minecraft {minecraft}\n\n{body}\n".encode("utf-8")


def prepare(root: Path, release_type: str, minecraft: str = MINECRAFT) -> dict:
    java, loaders = resolve(minecraft)
    build = build_dir(minecraft)
    if release_type not in ("alpha", "beta", "release"):
        raise ValueError("Release type must be alpha, beta or release")
    versions = re.findall(r"^mod_version=([^\r\n]*)$", (root / "gradle.properties").read_text(), re.MULTILINE)
    if len(versions) != 1 or not re.fullmatch(r"\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?", versions[0]):
        raise ValueError("Expected exactly one valid mod_version in gradle.properties")
    version = versions[0]
    notes = release_notes(root, version, minecraft)
    artifacts = []
    for loader in loaders:
        matches = list((root / build / "libs").glob(f"*-{loader}-{minecraft}.jar"))
        expected = f"DifficultyEx-{version}-{loader}-{minecraft}.jar"
        if len(matches) != 1 or matches[0].name != expected:
            raise ValueError(f"Expected exactly one release artifact named {expected}")
        artifact = matches[0]
        if not artifact.is_file() or artifact.stat().st_size == 0:
            raise ValueError(f"Release artifact is empty or not a file: {expected}")
        with artifact.open("rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        artifacts.append({
            "loader": loader,
            "path": artifact.relative_to(root).as_posix(),
            "bytes": artifact.stat().st_size,
            "sha256": digest,
        })
    destination = root / build / "release/notes.md"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(notes)
    return {
        "version": f"{version}+{minecraft}",
        "releaseType": release_type,
        "minecraft": minecraft,
        "java": java,
        "notes": destination.relative_to(root).as_posix(),
        "notesSha256": hashlib.sha256(notes).hexdigest(),
        "artifacts": artifacts,
    }


def verify(root: Path, minecraft: str = MINECRAFT) -> dict:
    java, loaders = resolve(minecraft)
    build = build_dir(minecraft)
    manifest = json.loads((root / build / "release/manifest.json").read_text(encoding="utf-8"))
    if not isinstance(manifest, dict):
        raise ValueError("Release manifest must be an object")
    version = manifest.get("version")
    match = re.fullmatch(r"(\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?)\+" + re.escape(minecraft), version) if isinstance(version, str) else None
    if not match or manifest.get("minecraft") != minecraft or manifest.get("java") != java:
        raise ValueError("Invalid manifest version or runtime target")
    if manifest.get("releaseType") not in ("alpha", "beta", "release"):
        raise ValueError("Invalid manifest release type")
    notes_path = manifest.get("notes")
    if notes_path not in ((build / "release/notes.md").as_posix(), "RELEASE_NOTES.md"):
        raise ValueError("Invalid manifest notes path")
    notes = root / notes_path
    if hashlib.sha256(notes.read_bytes()).hexdigest() != manifest.get("notesSha256"):
        raise ValueError("Release notes hash does not match the manifest")
    if not notes.read_text(encoding="utf-8").startswith(f"# DifficultyEx {match[1]} for Minecraft {minecraft}\n"):
        raise ValueError("Release notes version does not match the manifest")
    artifacts = manifest.get("artifacts")
    if not isinstance(artifacts, list) or len(artifacts) != len(loaders):
        raise ValueError("Manifest must contain exactly two loader artifacts")
    remaining = set(loaders)
    for artifact in artifacts:
        if not isinstance(artifact, dict) or not isinstance(artifact.get("loader"), str) or artifact.get("loader") not in remaining:
            raise ValueError("Unknown or duplicate loader in manifest")
        loader = artifact["loader"]
        remaining.remove(loader)
        expected = f"{build.as_posix()}/libs/DifficultyEx-{match[1]}-{loader}-{minecraft}.jar"
        if artifact.get("path") != expected:
            raise ValueError(f"Invalid manifest artifact path for {loader}")
        if type(artifact.get("bytes")) is not int or artifact["bytes"] <= 0:
            raise ValueError(f"Invalid manifest artifact size for {loader}")
        matches = list((root / build / "libs").glob(f"*-{loader}-{minecraft}.jar"))
        if len(matches) != 1 or matches[0].name != Path(expected).name:
            raise ValueError(f"Unexpected release artifact selection for {loader}")
        path = root / expected
        with path.open("rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        if path.stat().st_size != artifact.get("bytes") or digest != artifact.get("sha256"):
            raise ValueError(f"Release artifact size/hash does not match for {loader}")
    return manifest


def stage(root: Path, minecraft: str) -> Path:
    manifest = verify(root, minecraft)
    destination = root / "build/release" / minecraft
    destination.mkdir(parents=True, exist_ok=True)
    files = [(root / manifest["notes"], "CHANGELOG.md", manifest["notesSha256"])]
    for artifact in manifest["artifacts"]:
        source = root / artifact["path"]
        files.append((source, source.name, artifact["sha256"]))
    names = {name for _, name, _ in files} | {"SHA256SUMS.txt"}
    if any(path.name not in names for path in destination.iterdir()):
        raise ValueError("Unexpected staged files. Clean the release directory before preparing again.")
    for source, name, digest in files:
        data = source.read_bytes()
        if hashlib.sha256(data).hexdigest() != digest:
            raise ValueError(f"Changed while staging: {name}")
        (destination / name).write_bytes(data)
    checksums = "".join(f"{digest}  {name}\n" for _, name, digest in files)
    (destination / "SHA256SUMS.txt").write_bytes(checksums.encode("utf-8"))
    return destination


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--minecraft", choices=TARGETS, default=MINECRAFT)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--release-type", choices=("alpha", "beta", "release"), default="release")
    mode.add_argument("--verify", action="store_true")
    mode.add_argument("--stage", action="store_true")
    parser.add_argument("--github-output", type=Path)
    args = parser.parse_args()
    if (args.verify or args.stage) and args.github_output:
        parser.error("Verification and staging do not write GitHub output")
    try:
        if args.stage:
            print(f"Staged release in {stage(args.root, args.minecraft)}")
            return
        if args.verify:
            manifest = verify(args.root, args.minecraft)
            print(f"Release bundle verified: {manifest['version']}")
            return
        manifest = prepare(args.root, args.release_type, args.minecraft)
    except (ValueError, OSError) as error:
        parser.exit(1, f"Release preflight failed: {error}\n")
    destination = args.root / build_dir(args.minecraft) / "release/manifest.json"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    if args.github_output:
        with args.github_output.open("a", encoding="utf-8") as output:
            output.write(f"number={manifest['version']}\n")
    print(f"Release preflight passed: {manifest['version']} ({manifest['releaseType']}); {destination}")


if __name__ == "__main__":
    main()
