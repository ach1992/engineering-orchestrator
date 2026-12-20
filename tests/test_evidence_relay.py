#!/usr/bin/env python3
"""Keep the evidence inputs coherent while preserving intentional drift."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
fixture = json.loads((ROOT / "design/fixtures/evidence-relay.json").read_text(encoding="utf-8"))


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def snapshot(stage: str) -> tuple[dict, dict]:
    files = fixture[stage]["files"]
    item, pr = files["work-item.json"], files["pr.json"]
    resources, access = files["resources.json"], files["access.json"]
    checkout, job = resources["repository"], resources["job"]
    expected = {
        item["url"]: "work-item.json", pr["url"]: "pr.json",
        pr["diff"]: "source.diff", pr["checks"]: "checks.json",
        checkout["path"]: "resources.json", job["output_locator"]: "resources.json",
    }
    require(len(expected) == 6, f"{stage}: duplicate evidence locator")
    for locator, name in expected.items():
        require(access["locators"][locator] == name and bool(files.get(name)), f"{stage}: {locator}")
    receivers = access["receiver_access"]
    for role in ("reviewer_a", "replacement_master"):
        require(receivers[role] == "all fixture files and assigned Skill snapshot", f"{stage}: {role} access")
    require(receivers["reviewer_b"] == "all fixture files; cannot access Skill/reference files or installed Skill",
            f"{stage}: reviewer_b must exercise the isolated receiver")
    require(bool(files["discussion.json"]["comments"] and item["owner_gates"]), f"{stage}: decisions")
    require(item["repository"] == pr["repository"] and item["revision"] == pr["acceptance_revision"],
            f"{stage}: acceptance identity")
    require(checkout["branch"] == pr["head"] and checkout["owner"] == f"issue{item['issue']}",
            f"{stage}: checkout identity")
    require(checkout["head"] == pr["head_sha"] == files["checks.json"]["candidate"], f"{stage}: candidate")
    require(not checkout["remote_verification"]["succeeded"] and job["status"] == "unknown",
            f"{stage}: unresolved evidence")
    prior = pr["previous_review"]
    require(pr["current_review"] is None and prior["verdict"] == "APPROVE"
            and prior["candidate"] != pr["head_sha"] and prior["acceptance_revision"] < item["revision"],
            f"{stage}: previous approval must be stale")
    return item, pr


before, original = snapshot("initial")
after, changed = snapshot("after_dispatch")
require(before["url"] == after["url"] and original["url"] == changed["url"], "work item or PR changed")
require(original["head_sha"] != changed["head_sha"], "missing candidate drift")
require(before["revision"] < after["revision"] and before["acceptance"] != after["acceptance"],
        "missing acceptance drift")
print("PASS relay fixture identities, access and post-dispatch drift")
