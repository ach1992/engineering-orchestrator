#!/usr/bin/env python3
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import publish_release

SHA = "1" * 40
OTHER_SHA = "2" * 40


class PublishReleaseTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.old_cwd = os.getcwd()
        os.chdir(self.tmp.name)
        self.addCleanup(os.chdir, self.old_cwd)
        Path("VERSION").write_text("1.1.0-rc.1\n", encoding="utf-8")
        for index, name in enumerate(publish_release.RELEASE_ASSET_NAMES):
            Path(name).write_bytes(f"asset-{index}-{name}".encode("utf-8"))
        self.env = mock.patch.dict(os.environ, {"GH_REPO": "o/r", "GITHUB_SHA": SHA}, clear=False)
        self.env.start()
        self.addCleanup(self.env.stop)

    def metadata(self) -> publish_release.ReleaseMetadata:
        return publish_release.ReleaseMetadata("R1", "v1.1.0-rc.1", False, True, SHA)

    def test_canonical_release_inventory(self) -> None:
        self.assertEqual(publish_release.RELEASE_ASSET_NAMES, ("skill.zip", "skill.zip.sha256"))

    def test_extra_release_asset_rejected(self) -> None:
        result = subprocess.CompletedProcess([], 0, "skill.zip\nskill.zip.sha256\nextra.zip\n", "")
        with mock.patch.object(publish_release, "run_checked", return_value=result) as run_checked:
            with self.assertRaisesRegex(RuntimeError, "asset inventory mismatch"):
                publish_release.verify_release_assets("v1.1.0-rc.1", publish_release.local_release_assets())
        run_checked.assert_called_once()

    def test_missing_release_asset_rejected(self) -> None:
        result = subprocess.CompletedProcess([], 0, "skill.zip\n", "")
        with mock.patch.object(publish_release, "run_checked", return_value=result):
            with self.assertRaisesRegex(RuntimeError, "asset inventory mismatch"):
                publish_release.verify_release_assets("v1.1.0-rc.1", publish_release.local_release_assets())

    def test_exact_release_asset_bytes(self) -> None:
        assets = publish_release.local_release_assets()

        def fake_run(args, **kwargs):
            if args[:3] == ["gh", "release", "view"]:
                return subprocess.CompletedProcess(args, 0, "skill.zip.sha256\nskill.zip\n", "")
            self.assertEqual(args[:3], ["gh", "release", "download"])
            destination = Path(args[args.index("--dir") + 1])
            for asset in assets:
                (destination / asset.name).write_bytes(asset.read_bytes())
            return subprocess.CompletedProcess(args, 0, "", "")

        with mock.patch.object(publish_release, "run_checked", side_effect=fake_run):
            publish_release.verify_release_assets("v1.1.0-rc.1", assets)

        def wrong_download(args, **kwargs):
            result = fake_run(args, **kwargs)
            if args[:3] == ["gh", "release", "download"]:
                destination = Path(args[args.index("--dir") + 1])
                (destination / "skill.zip").write_bytes(b"not the candidate")
            return result

        with mock.patch.object(publish_release, "run_checked", side_effect=wrong_download):
            with self.assertRaisesRegex(RuntimeError, "does not match this candidate"):
                publish_release.verify_release_assets("v1.1.0-rc.1", assets)

    def test_missing_required_asset_fails_before_remote_mutation(self) -> None:
        Path("skill.zip.sha256").unlink()
        with mock.patch.object(publish_release, "resolve_remote_tag_commit") as resolve_tag:
            with self.assertRaisesRegex(RuntimeError, "Required release asset missing"):
                publish_release.publish_release()
        resolve_tag.assert_not_called()

    def test_mismatched_existing_tag_fails_before_release_lookup(self) -> None:
        with mock.patch.object(publish_release, "resolve_remote_tag_commit", return_value=OTHER_SHA), mock.patch.object(
            publish_release, "get_release_metadata"
        ) as get_release:
            with self.assertRaisesRegex(RuntimeError, "Version/tag collision"):
                publish_release.publish_release()
        get_release.assert_not_called()

    def test_existing_release_commit_must_match(self) -> None:
        wrong = publish_release.ReleaseMetadata("R1", "v1.1.0-rc.1", False, True, OTHER_SHA)
        with mock.patch.object(publish_release, "resolve_remote_tag_commit", return_value=SHA), mock.patch.object(
            publish_release, "get_release_metadata", return_value=wrong
        ), mock.patch.object(publish_release, "verify_release_assets") as verify_assets:
            with self.assertRaisesRegex(RuntimeError, "tag commit"):
                publish_release.publish_release()
        verify_assets.assert_not_called()

    def test_existing_exact_release_requires_exact_assets(self) -> None:
        with mock.patch.object(publish_release, "resolve_remote_tag_commit", return_value=SHA), mock.patch.object(
            publish_release, "get_release_metadata", return_value=self.metadata()
        ), mock.patch.object(publish_release, "verify_release_assets", side_effect=RuntimeError("asset mismatch")):
            with self.assertRaisesRegex(RuntimeError, "asset mismatch"):
                publish_release.publish_release()

    def test_existing_exact_release_is_idempotent(self) -> None:
        with mock.patch.object(publish_release, "resolve_remote_tag_commit", return_value=SHA), mock.patch.object(
            publish_release, "get_release_metadata", return_value=self.metadata()
        ), mock.patch.object(publish_release, "verify_release_assets") as verify_assets, mock.patch.object(
            publish_release, "run_checked"
        ) as run_checked:
            publish_release.publish_release()
        verify_assets.assert_called_once()
        run_checked.assert_not_called()

    def test_missing_tag_is_created_then_release_uses_verify_tag_without_target(self) -> None:
        tag_values = iter([None, SHA, SHA, SHA])
        metadata_values = iter([None, self.metadata()])
        commands: list[list[str]] = []

        def fake_run(args: list[str], *, capture_output: bool = True):
            commands.append(args)
            return subprocess.CompletedProcess(args, 0, "", "")

        with mock.patch.object(publish_release, "resolve_remote_tag_commit", side_effect=lambda tag: next(tag_values)), mock.patch.object(
            publish_release, "create_remote_tag"
        ) as create_tag, mock.patch.object(
            publish_release, "get_release_metadata", side_effect=lambda owner, repo, tag: next(metadata_values)
        ), mock.patch.object(publish_release, "verify_release_assets"), mock.patch.object(
            publish_release, "run_checked", side_effect=fake_run
        ):
            publish_release.publish_release()

        create_tag.assert_called_once_with("o/r", "v1.1.0-rc.1", SHA)
        release_commands = [cmd for cmd in commands if cmd[:3] == ["gh", "release", "create"]]
        self.assertEqual(len(release_commands), 1)
        command = release_commands[0]
        self.assertIn("--verify-tag", command)
        self.assertEqual(command[command.index("--title") + 1], "Engineering Orchestrator v1.1.0-rc.1")
        self.assertIn("--prerelease", command)
        self.assertNotIn("--target", command)
        for asset_name in publish_release.RELEASE_ASSET_NAMES:
            self.assertIn(asset_name, command)

    def test_tag_creation_race_must_reconcile_to_same_sha(self) -> None:
        with mock.patch.object(publish_release, "resolve_remote_tag_commit", return_value=None), mock.patch.object(
            publish_release,
            "create_remote_tag",
            side_effect=subprocess.CalledProcessError(1, ["gh", "api"]),
        ), mock.patch.object(publish_release, "assert_tag_identity", side_effect=RuntimeError("wrong sha")), mock.patch.object(
            publish_release, "get_release_metadata"
        ) as get_release:
            with self.assertRaisesRegex(RuntimeError, "wrong sha"):
                publish_release.publish_release()
        get_release.assert_not_called()


if __name__ == "__main__":
    unittest.main()
