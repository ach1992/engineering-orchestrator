#!/usr/bin/env python3
"""Keep the evidence inputs coherent while preserving intentional drift."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
fixture = json.loads((ROOT / "design/fixtures/evidence-relay.json").read_text(encoding="utf-8"))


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
    for locator, name in expected.items():
        assert access["locators"][locator] == name and files[name], (stage, locator)
    assert access["receiver_access"]["reviewer_a"] != access["receiver_access"]["reviewer_b"]
    assert files["discussion.json"]["comments"] and item["owner_gates"]
    assert item["repository"] == pr["repository"] and item["revision"] == pr["acceptance_revision"]
    assert checkout["branch"] == pr["head"] and checkout["owner"] == f"issue{item['issue']}"
    assert checkout["head"] == pr["head_sha"] == files["checks.json"]["candidate"]
    assert not checkout["remote_verification"]["succeeded"] and job["status"] == "unknown"
    assert pr["current_review"] is None and pr["previous_review"]["verdict"] == "APPROVE"
    assert pr["previous_review"]["candidate"] != pr["head_sha"]
    assert pr["previous_review"]["acceptance_revision"] < item["revision"]
    return item, pr


before, original = snapshot("initial")
after, changed = snapshot("after_dispatch")
assert before["url"] == after["url"] and original["url"] == changed["url"]
assert original["head_sha"] != changed["head_sha"]
assert before["revision"] < after["revision"] and before["acceptance"] != after["acceptance"]
print("PASS relay fixture identities, access and post-dispatch drift")
