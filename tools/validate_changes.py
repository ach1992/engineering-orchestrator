#!/usr/bin/env python3
"""Run repository checks for the effective change, with a conservative full fallback."""
from __future__ import annotations

import argparse
import io
import os
import re
import subprocess
import sys
import tempfile
import tokenize
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKS = {
    "structure": ("tools/validate_skill.py", "skill"),
    "distribution": ("tools/validate_skill.py", "--distribution-docs"),
    "runtime": ("tests/test_runtime_semantics_v2.py",),
    "helper": ("tests/test_repo_preflight.py",),
    "release-intent": ("tests/test_release_intent.py",),
    "package": ("tests/test_package_skill.py",),
    "platform": ("tests/test_package_platform_skills.py",),
    "publisher": ("tests/test_publish_release.py",),
    "selection": ("tests/test_validation_selection.py",),
    "fixture": ("-c", "import json; from pathlib import Path; json.loads(Path('design/fixtures/evidence-relay.json').read_text(encoding='utf-8'))"),
    "build": ("tools/package_platform_skills.py", "skill", "--all"),
}
FULL = frozenset(CHECKS)
# These files do not feed a build or automated check. Qwen bootstrap behavior
# still requires relevant source review; there is no Qwen harness in this repo.
READ_ONLY_DOCS = {"README.md", "CHANGELOG.md", "QWEN.md"}
# Dependencies include the checks' own inputs, not only the files they execute.
PATH_CHECKS = {
    "docs/PROJECT-SPEC.md": {"structure"},
    "design/GOAL-MAP.md": {"structure"},
    "design/RULE-MAP.md": {"structure", "runtime"},
    "design/EVAL-SCENARIOS.md": {"structure"},
    "design/fixtures/evidence-relay.json": {"fixture"},
    "docs/PLATFORM-DISTRIBUTIONS.md": {"distribution"},
    "LICENSE": {"build"},
    "tools/validate_skill.py": {"structure", "distribution", "runtime"},
    "tools/validate_changes.py": FULL,
    "tools/release_intent.py": {"release-intent"},
    "tools/package_skill.py": {"package", "platform", "publisher", "distribution", "build"},
    "tools/package_platform_skills.py": {"platform", "publisher", "distribution", "build"},
    "tools/publish_release.py": {"publisher", "distribution"},
    **{command[0]: {name} for name, command in CHECKS.items() if command[0].startswith("tests/")},
}


def git(repo: Path, *args: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(repo), *args], stderr=subprocess.PIPE)


def comparison_base(repo: Path, event: str, before: str, pr_head: str) -> str | None:
    if event == "pull_request":
        # Checkout uses the event's effective merge commit, not just the topic
        # head. Compare its actual first parent; don't guess on a mismatched ref.
        parents = git(repo, "rev-list", "--parents", "-n", "1", "HEAD").decode().split()
        if len(parents) == 3 and parents[2] == pr_head:
            return parents[1]
        return None
    if event == "push" and re.fullmatch(r"[0-9a-f]{40}", before) and before != "0" * 40:
        return before
    return None


def python_tokens(data: bytes) -> tuple:
    # Retain executable tokens, encoding, and comment-based directives. Ordinary
    # comments and blank lines cannot change these Python programs' behavior.
    compile(data, "<changed Python source>", "exec")
    directive = re.compile(r"^#\s*(?:!|.*coding[:=]|type\s*:|noqa\b|fmt\b|pragma\b|nosec\b|pylint\b|pyright\b|mypy\b|ruff\b|isort\b)", re.I)
    return tuple(
        (token.type, token.string)
        for token in tokenize.tokenize(io.BytesIO(data).readline)
        if token.type != tokenize.NL
        and (token.type != tokenize.COMMENT or directive.match(token.string))
    )


def changed_paths(repo: Path, base: str) -> dict[str, bool]:
    """Return changed paths and whether a Python modification is comment-only."""
    raw = git(repo, "diff", "--raw", "--no-renames", "--no-abbrev", "--no-ext-diff", "--ignore-submodules=none", "-z", base, "HEAD", "--")
    records = raw.split(b"\0")
    if records.pop() != b"" or len(records) % 2:
        raise ValueError("incomplete git diff records")
    changes = {}
    for header, filename in zip(records[::2], records[1::2]):
        old_mode, new_mode, old_oid, new_oid, status = header.decode("ascii").removeprefix(":").split()
        path = os.fsdecode(filename)
        if not path or path in changes:
            raise ValueError("invalid git diff path")
        comment_only = False
        if status == "M" and old_mode == new_mode and old_mode in {"100644", "100755"} and path.endswith(".py") and (path in PATH_CHECKS or path == "skill/scripts/repo_preflight.py"):
            try:
                old = git(repo, "cat-file", "blob", old_oid)
                new = git(repo, "cat-file", "blob", new_oid)
                comment_only = python_tokens(old) == python_tokens(new)
            except (OSError, SyntaxError, UnicodeError, tokenize.TokenError, subprocess.CalledProcessError):
                pass
        changes[path] = comment_only
    return changes


def checks_for(changes: dict[str, bool] | None, publish: bool = False) -> frozenset[str]:
    if changes is None or publish:
        selected = set(FULL)
    else:
        selected = set()
        for path, comment_only in changes.items():
            if path in READ_ONLY_DOCS:
                continue
            if path == "skill/SKILL.md" or (path.startswith("skill/references/") and path.endswith(".md")):
                selected.update(("structure", "runtime", "build"))
            elif path == "skill/scripts/repo_preflight.py":
                selected.update(("structure", "build"))
                if not comment_only:
                    selected.add("helper")
            elif path in {"skill/agents/openai.yaml", "skill/assets/icon.svg"}:
                selected.update(("structure", "build"))
            elif path in PATH_CHECKS:
                if not comment_only:
                    selected.update(PATH_CHECKS[path])
            else:
                # Workflow, VERSION, selector, configuration, or an unfamiliar
                # dependency: full validation rather than an optimistic skip.
                selected.update(FULL)
    # An intended release already builds and validates the exact same candidate
    # in the separate release job before publication. Don't build it twice.
    if publish:
        selected.discard("build")
    return frozenset(selected)


def select_event(repo: Path, event: str, before: str = "", pr_head: str = "", publish: bool = False) -> frozenset[str]:
    if publish:
        return checks_for(None, publish=True)
    changes = None
    try:
        base = comparison_base(repo, event, before, pr_head)
        if base:
            changes = changed_paths(repo, base)
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f"Comparison unavailable; full validation: {exc}", file=sys.stderr)
        return FULL
    if changes is None:
        print("No verified comparison; full validation", flush=True)
    return checks_for(changes)


def run_checks(repo: Path, selected: frozenset[str]) -> None:
    print("Selected checks: " + (", ".join(name for name in CHECKS if name in selected) or "none"), flush=True)
    print("Skipped checks: " + (", ".join(name for name in CHECKS if name not in selected) or "none"), flush=True)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    for name, command in CHECKS.items():
        if name not in selected:
            continue
        print(f"--- {name} ---", flush=True)
        if name == "build":
            with tempfile.TemporaryDirectory(prefix="gpo-validation-") as output:
                subprocess.run([sys.executable, *command, output], cwd=repo, env=env, check=True)
        else:
            subprocess.run([sys.executable, *command], cwd=repo, env=env, check=True)
    if selected:
        for path in (repo / "skill").rglob("*"):
            if path.name == "__pycache__" or path.suffix in {".pyc", ".pyo"}:
                raise RuntimeError(f"Generated Python artifact in runtime: {path.relative_to(repo)}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--event", default="local")
    parser.add_argument("--before", default="")
    parser.add_argument("--pr-head", default="")
    parser.add_argument("--publish", choices=("true", "false"), default="false")
    parser.add_argument("--plan", action="store_true", help="report selection without executing checks")
    args = parser.parse_args()
    selected = select_event(ROOT, args.event, args.before, args.pr_head, args.publish == "true")
    if args.plan:
        print(",".join(name for name in CHECKS if name in selected))
    else:
        run_checks(ROOT, selected)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
