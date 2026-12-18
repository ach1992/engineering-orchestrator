# Engineering Orchestrator

An Agent Skill for end-to-end software engineering and delivery, using GitHub as the project source of truth. It combines an engineering project manager and senior developer workflow: recover current project state from Git/GitHub, choose the highest-value next action, implement or delegate bounded work, review and integrate safely, and drive release work to verified completion without unnecessary process or manual `continue` nudges.

## Why use it

Engineering Orchestrator is intended for developers and technical owners who want an AI agent to take sustained ownership of a software outcome rather than answer one isolated coding question at a time.

Typical uses include:

- continuing an existing repository from its current Issues, PRs, branches, CI, and release state;
- delivering a feature, bug fix, maintenance release, or multi-step engineering milestone end-to-end;
- coordinating bounded Worker tasks while keeping review and integration ownership with the Master;
- recovering cleanly in a fresh chat without depending on the previous conversation;
- preserving human approval for genuinely consequential gates while automating ordinary reversible engineering work.

## Install or update

Download `skill.zip` from [Releases](https://github.com/ach1992/engineering-orchestrator/releases) and upload it as a custom Skill in ChatGPT. Each release includes the ZIP and its SHA-256 checksum. From v3.0.0, use the new Skill ID `engineering-orchestrator` instead of the former ID. Other agents may use the canonical source directly; no separate platform packages are published. See [release and installation](docs/RELEASE.md) for details.

## Start using it

For an existing repository, a compact Master prompt is usually enough:

```text
Use engineering-orchestrator as MASTER for:
https://github.com/OWNER/REPOSITORY

Mode: RECOVER, then continue end-to-end.
Project Authority: AUTONOMOUS_WITH_GATES

Recover current truth from the repository and GitHub, then continue the next valid project action until a genuine external boundary or project completion.
```

For a new project whose target repository does not yet exist, provide the project-defining prompt/specification plus the exact intended `OWNER/REPOSITORY`. When creation is authorized and material creation settings are resolved, the Master may create and verify that repository through the same normal gates before continuing.

For a short continuation, name the outcome and the authority explicitly. `MODE: FOCUSED` uses the same Master and the same review gates. It does not limit the number of steps.

```text
MODE: FOCUSED
Repository: OWNER/REPOSITORY
Work item: Issue #123
Outcome: Verify how the chart distinguishes missing data from zero.
Authority: READ_ONLY
Resume from the first unverified case and cite the code and tests.
```

You can also point the Master at a specific Issue, PR, milestone, release, or project outcome. Durable repository/GitHub evidence remains authoritative when chat history is absent or stale.

## Operating expectations

- The Skill favors the smallest safe process that still protects correctness, review freshness, authorization, and recovery.
- Engineering favors actual capabilities and justified, operator-adjustable policy over arbitrary hardcoded limits while preserving real protocol and safety constraints.
- Ordinary reversible implementation can proceed autonomously within scope; material Owner decisions, production and destructive gates remain explicit. You can request a preview or reserve a step to perform yourself.
- A pending CI/check/deployment remains part of the active task: continue useful independent work, then use paced observation or a real runtime-supported resume. Continue from the current applicable result, or identify the concrete blocker and resume condition.
- Self-review is not relabeled independent review. When independent review is required, use a genuinely separate reviewer context/person/tool unless repository policy requires a native GitHub reviewer identity.
- Worker, reviewer, and Master-rotation relays are English by default and use one copyable block when human-relayed; structured Worker/reviewer results preserve exact identity, evidence, completeness, and limitations for the receiving Master.
- Security-sensitive relays preserve the agreed defensive scope, exclusions and material evidence limitations without exposing secrets.
- The Skill does not create background-work promises, artificial busywork, or parallel manager-state archives just to appear active.

## Version and license

Published versions and packages: [Releases](https://github.com/ach1992/engineering-orchestrator/releases).

Licensed under the [MIT License](LICENSE). The released Skill includes the canonical `LICENSE` notice at its package root.

Copyright (c) 2026 [ACh](https://github.com/ach1992).

## Development and evidence

The public README is intentionally not a second runtime specification. Deeper authoritative sources are:

- project mission, goals, constraints, and definition of done: [`docs/PROJECT-SPEC.md`](docs/PROJECT-SPEC.md);
- Goal/rule/evaluation traceability: [`design/GOAL-MAP.md`](design/GOAL-MAP.md), [`design/RULE-MAP.md`](design/RULE-MAP.md), and [`design/EVAL-SCENARIOS.md`](design/EVAL-SCENARIOS.md);
- runtime entrypoint and progressively loaded references: [`skill/SKILL.md`](skill/SKILL.md) and [`skill/references/`](skill/references/);
- release and installation: [`docs/RELEASE.md`](docs/RELEASE.md);
- release history: [`CHANGELOG.md`](CHANGELOG.md).

For maintainers, run `python3 tools/validate_changes.py` for full local validation, without publishing. Use `--event push --before "$BASE_SHA" --plan` to inspect the checks for a committed change range. The [CI workflow](.github/workflows/release.yml) skips README, CHANGELOG and Qwen-bootstrap-only events; bootstrap behavior remains a source-review concern, not an automated Qwen harness check. Runtime instructions are functional inputs. Machine-read design and release docs receive their relevant structural checks.

The [executable dependency map](tools/validate_changes.py) selects checks against the effective PR merge tree or exact push-before revision. Register new checks and their inputs there. Unknown changes or unavailable comparisons select full validation; manual validation/release uses the full suite. See [release discipline](docs/RELEASE.md#release-discipline) for publication. If a required status check is configured in future, reconcile path filters with that gate first so skipped documentation events do not leave required checks pending.
