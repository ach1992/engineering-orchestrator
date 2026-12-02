#!/usr/bin/env python3
"""Regression checks for every generated portable Skill package."""

from __future__ import annotations

import hashlib
import os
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

    # One batch run exercises the actual CI entrypoint and all asset contracts.
    batch = root / "batch"
    subprocess.run([sys.executable, str(PACKAGER), str(skill), "--all", str(batch)], check=True, stdout=subprocess.DEVNULL)
    expected_archives = {"skill.zip", *(f"github-project-orchestrator-{p}.zip" for p in EXPECTED_PLATFORMS)}
    expected_assets = expected_archives | {f"{name}.sha256" for name in expected_archives}
    if {path.name for path in batch.iterdir()} != expected_assets:
        raise AssertionError("batch release asset contract drifted")
    for name in expected_archives:
        digest = hashlib.sha256((batch / name).read_bytes()).hexdigest()
        if (batch / f"{name}.sha256").read_text() != f"{digest}  {name}\n":
            raise AssertionError(f"batch checksum drifted: {name}")
    print("PASS batch-release-asset-contract")

    for platform in sorted(EXPECTED_PLATFORMS):
        output_a = batch / f"github-project-orchestrator-{platform}.zip"
        with zipfile.ZipFile(output_a) as archive:
            names = archive.namelist()
            prefix = "" if platform in {"gemini", "copilot"} else "github-project-orchestrator/"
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
                if platform in {"gemini", "copilot"}:
                    if any(name.startswith("github-project-orchestrator/") for name in names):
                        raise AssertionError(f"{platform} upload package retained a wrapper directory")
                elif not all(name.startswith("github-project-orchestrator/") for name in names):
                    raise AssertionError(f"{platform} directory package escaped its wrapper")

        print(f"PASS platform-package-{platform}")

    # The portable layouts share one writer and transform only the entrypoint
    # for Claude. Prove every member of an equivalent layout has identical
    # bytes, then exercise the individual builders (and portable CLI) after one mtime change.
    wrapped = EXPECTED_PLATFORMS - {"gemini", "copilot", "claude"}
    for platforms, representative in ((wrapped, "manus"), ({"gemini", "copilot"}, "gemini")):
        reference = (batch / f"github-project-orchestrator-{representative}.zip").read_bytes()
        for platform in platforms:
            if (batch / f"github-project-orchestrator-{platform}.zip").read_bytes() != reference:
                raise AssertionError(f"equivalent layout diverged: {platform}")

    now = time.time() + 3600
    for path in [*skill.rglob("*"), root / "LICENSE"]:
        if path.is_file():
            os.utime(path, (now, now))
    for platform in (None, "manus", "gemini", "claude"):
        name = "skill.zip" if platform is None else f"github-project-orchestrator-{platform}.zip"
        output = root / name
        checksum = root / f"{name}.sha256"
        if platform is None:
            digest = package_skill.build(skill, output)
            package_skill.validate_archive(skill, output)
            package_skill.write_checksum(output, checksum, digest)
        elif platform == "manus":
            subprocess.run([sys.executable, str(PACKAGER), str(skill), platform, str(output), str(checksum)], check=True, stdout=subprocess.DEVNULL)
        else:
            digest = package_platform_skills.build(skill, platform, output)
            package_platform_skills.validate_archive(skill, platform, output)
            package_skill.write_checksum(output, checksum, digest)
        if output.read_bytes() != (batch / name).read_bytes() or checksum.read_bytes() != (batch / checksum.name).read_bytes():
            raise AssertionError(f"single CLI or mtime determinism drifted: {name}")
    print("PASS individual builder/CLI and deterministic layout equivalence")

    try:
        package_platform_skills.package_entries(skill, "unknown")
    except ValueError as exc:
        if "Unsupported platform" not in str(exc):
            raise
        print("PASS platform-package-unknown-rejected")
    else:
        raise AssertionError("unknown platform unexpectedly accepted")
