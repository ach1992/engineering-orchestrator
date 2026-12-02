#!/usr/bin/env python3
"""Regression checks for every generated portable Skill package."""

from __future__ import annotations

import hashlib
import os
import re
import subprocess
import sys
import tempfile
import time
import zipfile
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
PACKAGER = ROOT / "tools" / "package_platform_skills.py"
LICENSE_TEXT = "MIT fixture license\n"

sys.path.insert(0, str(ROOT / "tools"))
import package_platform_skills
import package_skill
import publish_release


EXPECTED_PLATFORMS = {
    "manus",
    "qwen",
    "claude",
    "zcode",
    "grok",
    "kimi",
    "gemini",
    "deepseek",
    "copilot",
}
if package_platform_skills.PLATFORMS != EXPECTED_PLATFORMS:
    raise AssertionError(
        f"platform inventory drifted: {sorted(package_platform_skills.PLATFORMS)}"
    )
if package_platform_skills.ROOT_LAYOUT_PLATFORMS != {"gemini", "copilot"}:
    raise AssertionError("root-layout platform inventory drifted")

def build_fixture(root: Path) -> Path:
    skill = root / "skill"
    (skill / "references").mkdir(parents=True)
    (skill / "scripts").mkdir(parents=True)
    (skill / "templates").mkdir(parents=True)
    (skill / "agents").mkdir(parents=True)
    (skill / "assets").mkdir(parents=True)
    (skill / "SKILL.md").write_text(
        "---\n"
        "name: github-project-orchestrator\n"
        "description: \"A deliberately long canonical description that platform packaging may adapt.\"\n"
        "---\n\n"
        "# Runtime\n\n"
        "Read [rules](references/rules.md).\n",
        encoding="utf-8",
    )
    (skill / "references" / "rules.md").write_text("rules\n", encoding="utf-8")
    (skill / "scripts" / "tool.py").write_text("print('ok')\n", encoding="utf-8")
    (skill / "templates" / "future.txt").write_text("portable future runtime\n", encoding="utf-8")
    (skill / "agents" / "openai.yaml").write_text("interface: openai\n", encoding="utf-8")
    (skill / "assets" / "icon.svg").write_text("<svg/>\n", encoding="utf-8")
    (root / "LICENSE").write_text(LICENSE_TEXT, encoding="utf-8")
    return skill


with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    skill = build_fixture(root)

    for platform in sorted(package_platform_skills.PLATFORMS):
        output_a = root / f"{platform}-a.zip"
        output_b = root / f"{platform}-b.zip"
        digest_a = package_platform_skills.build(skill, platform, output_a)
        package_platform_skills.validate_archive(skill, platform, output_a)

        now = time.time() + 3600
        for path in [*skill.rglob("*"), root / "LICENSE"]:
            if path.is_file():
                os.utime(path, (now, now))
        digest_b = package_platform_skills.build(skill, platform, output_b)
        package_platform_skills.validate_archive(skill, platform, output_b)
        if digest_a != digest_b or output_a.read_bytes() != output_b.read_bytes():
            raise AssertionError(f"{platform} package is not deterministic")

        with zipfile.ZipFile(output_a) as archive:
            names = archive.namelist()
            prefix = "" if platform in package_platform_skills.ROOT_LAYOUT_PLATFORMS else "github-project-orchestrator/"
            openai_metadata = f"{prefix}agents/openai.yaml"
            openai_asset = f"{prefix}assets/icon.svg"
            future_runtime = f"{prefix}templates/future.txt"
            license_name = f"{prefix}LICENSE"

            if openai_metadata in names:
                raise AssertionError(f"OpenAI metadata leaked into {platform} package")
            if openai_asset in names:
                raise AssertionError(f"OpenAI asset leaked into {platform} package")
            if future_runtime not in names:
                raise AssertionError(f"future portable runtime file was omitted from {platform} package")
            if archive.read(license_name) != LICENSE_TEXT.encode("utf-8"):
                raise AssertionError(f"{platform} package license drifted")

            if platform == "claude":
                if "github-project-orchestrator/SKILL.md" in names:
                    raise AssertionError("Claude package retained uppercase SKILL.md")
                entry = archive.read("github-project-orchestrator/skill.md").decode("utf-8")
                expected = package_platform_skills.CLAUDE_DESCRIPTION
                if f'description: "{expected}"' not in entry:
                    raise AssertionError("Claude package did not apply bounded description metadata")
                if len(expected) > 200:
                    raise AssertionError("Claude description limit regressed")
                if "# Runtime" not in entry or "references/rules.md" not in entry:
                    raise AssertionError("Claude packaging changed runtime instructions")
            else:
                entry_name = f"{prefix}SKILL.md"
                if entry_name not in names:
                    raise AssertionError(f"{platform} package is missing SKILL.md")
                if archive.read(entry_name) != (skill / "SKILL.md").read_bytes():
                    raise AssertionError(f"{platform} package changed canonical SKILL.md bytes")
                if platform in package_platform_skills.ROOT_LAYOUT_PLATFORMS:
                    if any(name.startswith("github-project-orchestrator/") for name in names):
                        raise AssertionError(f"{platform} upload package retained a wrapper directory")
                elif not all(name.startswith("github-project-orchestrator/") for name in names):
                    raise AssertionError(f"{platform} directory package escaped its wrapper")

        print(f"PASS platform-package-{platform}")

    # Check the actual CI entrypoint against the established asset contract.
    batch = root / "batch"
    subprocess.run([sys.executable, str(PACKAGER), str(skill), "--all", str(batch)], check=True)
    expected_archives = {"skill.zip", *(f"github-project-orchestrator-{p}.zip" for p in EXPECTED_PLATFORMS)}
    expected_assets = expected_archives | {f"{name}.sha256" for name in expected_archives}
    if {path.name for path in batch.iterdir()} != expected_assets:
        raise AssertionError("batch release asset contract drifted")
    publisher_assets = publish_release.RELEASE_ASSET_NAMES
    if set(publisher_assets) != expected_assets or len(publisher_assets) != len(expected_assets):
        raise AssertionError("publisher inventory drifted from the supported asset contract")
    docs = (ROOT / "docs" / "PLATFORM-DISTRIBUTIONS.md").read_text(encoding="utf-8")
    documented = re.findall(r"^\s*\|[^|\n]+\|[ \t]*`([^`]+\.zip)`[ \t]*\|", docs, re.M)
    if set(documented) != expected_archives or len(documented) != len(expected_archives):
        raise AssertionError("documented distribution inventory drifted")

    single_chatgpt = root / "chatgpt-single.zip"
    package_skill.build(skill, single_chatgpt)
    package_skill.validate_archive(skill, batch / "skill.zip")
    if (batch / "skill.zip").read_bytes() != single_chatgpt.read_bytes():
        raise AssertionError("batch ChatGPT archive differs from the single packager")
    for platform in EXPECTED_PLATFORMS:
        archive = batch / f"github-project-orchestrator-{platform}.zip"
        if archive.read_bytes() != (root / f"{platform}-a.zip").read_bytes():
            raise AssertionError(f"batch {platform} archive differs from the single packager")
    for name in expected_archives:
        digest = hashlib.sha256((batch / name).read_bytes()).hexdigest()
        if (batch / f"{name}.sha256").read_text() != f"{digest}  {name}\n":
            raise AssertionError(f"batch checksum drifted: {name}")
    print("PASS batch-release-asset-contract")

    # Retain the existing individual CLI for consumers of documented commands.
    single = root / "manus-single.zip"
    checksum = root / "manus-single.zip.sha256"
    subprocess.run([sys.executable, str(PACKAGER), str(skill), "manus", str(single), str(checksum)], check=True)
    if single.read_bytes() != (root / "manus-a.zip").read_bytes():
        raise AssertionError("single-platform CLI archive drifted")
    if checksum.read_text() != f"{hashlib.sha256(single.read_bytes()).hexdigest()}  {single.name}\n":
        raise AssertionError("single-platform CLI checksum drifted")
    print("PASS single-platform-cli")

    try:
        package_platform_skills.package_entries(skill, "unknown")
    except ValueError as exc:
        if "Unsupported platform" not in str(exc):
            raise
        print("PASS platform-package-unknown-rejected")
    else:
        raise AssertionError("unknown platform unexpectedly accepted")
