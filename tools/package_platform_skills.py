#!/usr/bin/env python3
"""Build deterministic portable Skill archives from the canonical skill/ runtime."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path, PurePosixPath

TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import package_skill

ARCHIVE_ROOT = package_skill.ARCHIVE_ROOT
PORTABLE_EXCLUDED_TOP_LEVEL = {"agents", "assets"}
# Executable distribution inventory; each portable platform has one layout.
PLATFORM_LAYOUTS = {
    "manus": "wrapped",
    "qwen": "wrapped",
    "claude": "claude",
    "zcode": "wrapped",
    "grok": "wrapped",
    "kimi": "wrapped",
    "gemini": "root",
    "deepseek": "wrapped",
    "copilot": "root",
}
PLATFORMS = frozenset(PLATFORM_LAYOUTS)
ROOT_LAYOUT_PLATFORMS = frozenset(
    platform for platform, layout in PLATFORM_LAYOUTS.items() if layout == "root"
)
RELEASE_ARCHIVES = (
    (None, "skill.zip"),
    *((platform, f"{ARCHIVE_ROOT}-{platform}.zip") for platform in PLATFORM_LAYOUTS),
)
RELEASE_ASSET_NAMES = tuple(
    name for _, archive in RELEASE_ARCHIVES for name in (archive, f"{archive}.sha256")
)
CLAUDE_DESCRIPTION = (
    "Own GitHub delivery through release. Use for active work, Worker assignments, or independent reviews. "
    "Do not activate for standalone status lookups, PR/Issue explanations, or one-off code questions."
)
FRONTMATTER_RE = re.compile(r"\A---\n(?P<meta>.*?)\n---(?P<body>\n.*)\Z", re.DOTALL)
DESCRIPTION_RE = re.compile(r"(?m)^description:\s*.*$")
NAME_RE = re.compile(r"(?m)^name:\s*(?P<value>.+?)\s*$")


def validate_platform(platform: str) -> None:
    if platform not in PLATFORMS:
        raise ValueError(f"Unsupported platform: {platform}; expected one of {sorted(PLATFORMS)}")


def portable_source_files(skill_dir: Path) -> list[Path]:
    files: list[Path] = []
    for path in package_skill.source_files(skill_dir):
        relative = path.relative_to(skill_dir)
        if relative.parts and relative.parts[0] in PORTABLE_EXCLUDED_TOP_LEVEL:
            continue
        files.append(path)
    if not any(path.relative_to(skill_dir).as_posix() == "SKILL.md" for path in files):
        raise ValueError("Canonical Skill entrypoint is missing: SKILL.md")
    return files


def claude_entrypoint(source: bytes) -> bytes:
    text = source.decode("utf-8")
    match = FRONTMATTER_RE.match(text)
    if match is None:
        raise ValueError("Canonical SKILL.md must start with YAML frontmatter")

    metadata = match.group("meta")
    name_match = NAME_RE.search(metadata)
    if name_match is None:
        raise ValueError("Canonical SKILL.md frontmatter is missing name")
    name = name_match.group("value").strip().strip("\"'")
    if len(name) > 64:
        raise ValueError("Claude Skill name exceeds 64 characters")
    if len(CLAUDE_DESCRIPTION) > 200:
        raise ValueError("Claude Skill description exceeds 200 characters")

    replacement = f"description: {json.dumps(CLAUDE_DESCRIPTION)}"
    metadata, count = DESCRIPTION_RE.subn(replacement, metadata, count=1)
    if count != 1:
        raise ValueError("Canonical SKILL.md frontmatter must contain exactly one description field")
    return f"---\n{metadata}\n---{match.group('body')}".encode("utf-8")


def archive_relative_path(platform: str, relative: PurePosixPath) -> PurePosixPath:
    if PLATFORM_LAYOUTS[platform] == "claude" and relative == PurePosixPath("SKILL.md"):
        return PurePosixPath("skill.md")
    return relative


def archive_path(platform: str, relative: PurePosixPath) -> str:
    if platform in ROOT_LAYOUT_PLATFORMS:
        return str(relative)
    return str(PurePosixPath(ARCHIVE_ROOT) / relative)


def entry_bytes(platform: str, relative: PurePosixPath, path: Path) -> bytes:
    data = path.read_bytes()
    if PLATFORM_LAYOUTS[platform] == "claude" and relative == PurePosixPath("SKILL.md"):
        return claude_entrypoint(data)
    return data


def package_entries(skill_dir: Path, platform: str) -> list[tuple[str, bytes]]:
    validate_platform(platform)
    skill_dir = skill_dir.resolve()
    entries: list[tuple[str, bytes]] = []
    for path in portable_source_files(skill_dir):
        relative = PurePosixPath(path.relative_to(skill_dir).as_posix())
        archive_relative = archive_relative_path(platform, relative)
        entries.append((archive_path(platform, archive_relative), entry_bytes(platform, relative, path)))

    license_path = package_skill.canonical_license(skill_dir)
    entries.append((archive_path(platform, PurePosixPath(package_skill.LICENSE_NAME)), license_path.read_bytes()))
    return sorted(entries, key=lambda entry: entry[0])


def build(skill_dir: Path, platform: str, output_zip: Path) -> str:
    return package_skill.write_archive(package_entries(skill_dir, platform), output_zip)


def validate_archive(skill_dir: Path, platform: str, output_zip: Path) -> None:
    package_skill.validate_archive_entries(package_entries(skill_dir, platform), output_zip)


def build_distribution(
    skill_dir: Path, platform: str | None, output_zip: Path, checksum: Path
) -> None:
    if platform is None:
        digest = package_skill.build(skill_dir, output_zip)
        package_skill.validate_archive(skill_dir, output_zip)
    else:
        digest = build(skill_dir, platform, output_zip)
        validate_archive(skill_dir, platform, output_zip)
    package_skill.write_checksum(output_zip, checksum, digest)
    print(f"Built {output_zip} for {platform or 'chatgpt'}: sha256={digest}")


def build_all(skill_dir: Path, output_dir: Path) -> None:
    for platform, archive in RELEASE_ARCHIVES:
        build_distribution(skill_dir, platform, output_dir / archive, output_dir / f"{archive}.sha256")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("skill_dir", type=Path)
    parser.add_argument("platform", nargs="?", choices=sorted(PLATFORMS))
    parser.add_argument("output_zip", nargs="?", type=Path)
    parser.add_argument("checksum", nargs="?", type=Path)
    parser.add_argument("--all", metavar="OUTPUT_DIR", type=Path, help="build and validate all release assets")
    args = parser.parse_args()

    single = (args.platform, args.output_zip, args.checksum)
    if args.all is not None:
        if any(value is not None for value in single):
            parser.error("--all cannot be combined with single-platform arguments")
        build_all(args.skill_dir, args.all)
    else:
        if any(value is None for value in single):
            parser.error("specify platform, output_zip and checksum, or --all OUTPUT_DIR")
        build_distribution(args.skill_dir, args.platform, args.output_zip, args.checksum)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
