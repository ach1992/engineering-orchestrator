#!/usr/bin/env python3
"""Check change selection against independent expectations and real Git trees."""
from __future__ import annotations

import contextlib
import io
import subprocess
import sys
import tempfile
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from validate_changes import CHECKS, FULL, changed_paths, checks_for, comparison_base, run_checks, select_event


# Exact expectations are intentionally independent of the implementation map.
CASES = (
    ("readme", {"README.md": False}, set()),
    ("human docs", {"CHANGELOG.md": False, "QWEN.md": False}, set()),
    ("distribution prose/inventory", {"docs/PLATFORM-DISTRIBUTIONS.md": False}, {"distribution"}),
    ("project spec", {"docs/PROJECT-SPEC.md": False}, {"structure"}),
    ("goal map", {"design/GOAL-MAP.md": False}, {"structure"}),
    ("rule map", {"design/RULE-MAP.md": False}, {"structure", "runtime"}),
    ("evaluation fixture", {"design/fixtures/evidence-relay.json": False}, {"fixture"}),
    ("runtime instructions", {"skill/references/authority-gates.md": False}, {"structure", "runtime", "build"}),
    ("display metadata", {"skill/agents/openai.yaml": False}, {"structure", "build"}),
    ("icon", {"skill/assets/icon.svg": False}, {"structure", "build"}),
    ("helper", {"skill/scripts/repo_preflight.py": False}, {"structure", "helper", "build"}),
    ("packaged comment", {"skill/scripts/repo_preflight.py": True}, {"structure", "build"}),
    ("tool comment", {"tools/package_skill.py": True}, set()),
    ("shared packager", {"tools/package_skill.py": False}, {"package", "platform", "publisher", "distribution", "build"}),
    ("platform adapter", {"tools/package_platform_skills.py": False}, {"platform", "publisher", "distribution", "build"}),
    ("publisher", {"tools/publish_release.py": False}, {"publisher", "distribution"}),
    ("release intent", {"tools/release_intent.py": False}, {"release-intent"}),
    ("validator dependency", {"tools/validate_skill.py": False}, {"structure", "distribution", "runtime"}),
    ("mixed", {"README.md": False, "skill/SKILL.md": False, "tools/publish_release.py": False}, {"structure", "runtime", "build", "publisher", "distribution"}),
    ("license", {"LICENSE": False}, {"build"}),
    ("version", {"VERSION": False}, FULL),
    ("workflow", {".github/workflows/release.yml": False}, FULL),
    ("selector", {"tools/validate_changes.py": False}, FULL),
    ("new dependency", {"requirements.txt": False}, FULL),
    ("unknown runtime input", {"skill/templates/config.json": False}, FULL),
    ("empty", {}, set()),
    ("missing comparison", None, FULL),
)

for label, paths, expected in CASES:
    actual = checks_for(paths)
    assert actual == expected, (label, sorted(actual), sorted(expected))
assert checks_for({"README.md": False}, publish=True) == FULL - {"build"}
registered = {command[0] for command in CHECKS.values() if command[0].startswith("tests/")}
actual_tests = {path.relative_to(ROOT).as_posix() for path in (ROOT / "tests").glob("test_*.py")}
assert registered == actual_tests, (registered, actual_tests)
for name, command in CHECKS.items():
    if command[0].startswith("tests/"):
        assert checks_for({command[0]: False}) == {name}, name


def git(repo: Path, *args: str) -> str:
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True, stderr=subprocess.PIPE).strip()


def commit(repo: Path, label: str) -> str:
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", label)
    return git(repo, "rev-parse", "HEAD")


with tempfile.TemporaryDirectory() as temporary:
    root = Path(temporary)
    repo = root / "repo"
    repo.mkdir()
    git(repo, "init", "-q", "-b", "main")
    git(repo, "config", "user.name", "Test")
    git(repo, "config", "user.email", "test@example.com")
    git(repo, "config", "commit.gpgsign", "false")
    git(repo, "config", "core.filemode", "true")
    (repo / "tools").mkdir()
    tool = repo / "tools/package_skill.py"
    tool.write_text("#!/usr/bin/env python3\nx = '# literal'\n# ordinary comment\n", encoding="utf-8")
    (repo / "README.md").write_text("old docs\n", encoding="utf-8")
    baseline = commit(repo, "baseline")
    tool.write_text("#!/usr/bin/env python3\nx = '# literal'\n\n# changed comment\n", encoding="utf-8")
    (repo / "README.md").write_text("new docs\n", encoding="utf-8")
    comment = commit(repo, "comments and docs")
    assert changed_paths(repo, baseline) == {"README.md": False, "tools/package_skill.py": True}
    assert select_event(repo, "push", baseline) == set()
    tool.write_text("#!/usr/bin/env python3\nx = '# changed literal'\n", encoding="utf-8")
    functional = commit(repo, "changed string")
    assert changed_paths(repo, comment) == {"tools/package_skill.py": False}
    assert select_event(repo, "push", baseline) == {"package", "platform", "publisher", "distribution", "build"}
    tool.write_text("#!/usr/bin/env python3\nx = '# changed literal'  # type: str\n", encoding="utf-8")
    directive = commit(repo, "type comment")
    assert changed_paths(repo, functional) == {"tools/package_skill.py": False}
    tool.chmod(0o755)
    mode = commit(repo, "mode change")
    assert changed_paths(repo, directive) == {"tools/package_skill.py": False}
    git(repo, "mv", "tools/package_skill.py", "tools/renamed file.py")
    renamed = commit(repo, "rename")
    assert set(changed_paths(repo, mode)) == {"tools/package_skill.py", "tools/renamed file.py"}
    assert select_event(repo, "push", mode) == FULL
    (repo / "tools/renamed file.py").unlink()
    commit(repo, "deletion")
    assert changed_paths(repo, renamed) == {"tools/renamed file.py": False}
    assert select_event(repo, "push", renamed) == FULL
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        assert select_event(repo, "push", "f" * 40) == FULL
        assert select_event(repo, "push", "0" * 40) == FULL
        assert select_event(repo, "workflow_dispatch") == FULL
        assert select_event(repo, "local") == FULL

    # Exercise an effective merge against a target that advanced independently.
    git(repo, "switch", "-qc", "topic", baseline)
    tool.write_text("#!/usr/bin/env python3\nx = 42\n", encoding="utf-8")
    topic = commit(repo, "topic functional")
    git(repo, "switch", "-q", "main")
    git(repo, "reset", "--hard", baseline)
    (repo / "README.md").write_text("advanced main docs\n", encoding="utf-8")
    target = commit(repo, "target advances")
    git(repo, "merge", "--no-ff", "--no-edit", "topic")
    assert comparison_base(repo, "pull_request", "", topic) == target
    expected = {"package", "platform", "publisher", "distribution", "build"}
    assert select_event(repo, "pull_request", pr_head=topic) == expected
    with contextlib.redirect_stdout(io.StringIO()):
        assert select_event(repo, "pull_request", pr_head=baseline) == FULL
    shallow = root / "shallow"
    git(root, "clone", "-q", "--depth", "2", "--no-tags", repo.as_uri(), str(shallow))
    assert select_event(shallow, "pull_request", pr_head=topic) == expected

# Exercise execution routing without rerunning the actual suite or recursing.
with contextlib.redirect_stdout(io.StringIO()), mock.patch("validate_changes.subprocess.run") as run:
    run_checks(ROOT, checks_for({"README.md": False}))
    run.assert_not_called()
    run_checks(ROOT, checks_for({"docs/PLATFORM-DISTRIBUTIONS.md": False}))
    assert run.call_count == 1
    assert run.call_args.args[0] == [sys.executable, "tools/validate_skill.py", "--distribution-docs"]
# A selected failing check cannot turn into a successful partial run.
with contextlib.redirect_stdout(io.StringIO()), mock.patch("validate_changes.subprocess.run", side_effect=subprocess.CalledProcessError(7, ["test"])):
    try:
        run_checks(ROOT, frozenset({"helper"}))
    except subprocess.CalledProcessError as exc:
        assert exc.returncode == 7
    else:
        raise AssertionError("selected failure was suppressed")
print(f"PASS {len(CASES)} selection cases, real Git comparisons, inventory and failure propagation")
