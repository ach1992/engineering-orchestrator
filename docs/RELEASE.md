# Release and installation

The canonical runtime is under `skill/`. Each new release publishes one installable package, without separate platform-specific builds.

## Release assets

| Asset | Purpose |
|---|---|
| `skill.zip` | Canonical ChatGPT Skill package with the `engineering-orchestrator/` root, runtime, OpenAI metadata, icon, and repository license. |
| `skill.zip.sha256` | SHA-256 checksum for the exact ZIP. |

Download both files from the same [release](https://github.com/ach1992/engineering-orchestrator/releases) and verify the checksum before installation.

```bash
sha256sum -c skill.zip.sha256
```

For an approved update, first compare the current installation with its original release and preserve any unrecorded work. In ChatGPT, install the verified ZIP as `engineering-orchestrator`. Replace the previous copy and update any prompts that still refer to the former ID. Compare installed instructions and references with the package. Report platform-specific presentation changes separately. Other environments may consume the canonical source directly when supported.

## OpenCode

Use the same verified ZIP. For a project-local install, extract it under `.opencode/skills/` so the entry is `.opencode/skills/engineering-orchestrator/SKILL.md`. Preserve that directory name. Check the effective [skill source](https://opencode.ai/docs/skills/) for a same-name project override of a global copy. The OpenAI display files do not configure OpenCode agents.

Check [agents](https://opencode.ai/docs/agents/) and [permissions](https://opencode.ai/docs/permissions/) for the installed version. The examples below target OpenCode v2.6.5.

- A CLI entry needs a primary-capable profile. A child can use `mode: subagent`. Use `mode: all` when the same profile needs both. The assignment determines the engineering role.
- Verify effective skill and evidence access. For a read-only reviewer, restrict writes including shell, MCP tools and further delegation. Use a fresh session. Changing profiles in the author's session keeps its history. A separate directory alone offers no permission boundary.
- For a connected client, use an approved runner with a retrievable result. A persistent AI Server Agent job can capture `opencode run --format json`. Track the job and session separately. In a noninteractive run, return unresolved decisions to the caller. Do not enable blanket approval to answer a prompt.
- To resume, confirm the intended project, parent and session. Use an explicit `--session` and verify the returned identity and history. Avoid relying on the last active session. A new parent may not control an existing child. Recover the original run or its result before starting another.

A chat acting as Master can use an approved connection to invoke a read-only profile directly. For example, with an approved provider, an `inspector` profile and a non-sensitive assignment in `$review_request`, use the following in the intended working directory.

```bash
opencode run --standalone --format json --agent inspector "$review_request" </dev/null
```

This keeps unrelated shell input out of the prompt. For private inputs, use an approved protected channel. Check for the actual final result and any outstanding child work before acting. Intermediate text can disagree with the reviewer's final verdict.

Smoke-test in an isolated workspace with synthetic input. Verify the effective Skill and reference reads, a bounded assignment and a separate reviewer's returned finding on a known defect. Confirm the parent received that result and the reviewer left the input unchanged. Check updated clients against their installed behavior.

## Build and validate

Run the full local checks without publishing.

```bash
python3 tools/validate_changes.py
```

Build the deterministic canonical package and checksum.

```bash
python3 tools/package_skill.py skill skill.zip skill.zip.sha256
```

The build verifies archive membership and file contents against the canonical runtime and license. Do not commit generated packages.

## Release discipline

Propose changes in GitHub. Obtain final Owner approval before merge, publication or installation. Account for publication triggered by a merge when confirming the approved effects.

Automatic publication on `main` requires an observed `VERSION` change or introduction, or initial branch creation. An unreadable previous revision fails release-intent detection; it does not authorize publication. `workflow_dispatch` on `main` explicitly requests a release. The separate publication job builds and validates the exact package once before publishing.

Publication requires the exact immutable tag/commit, the correct draft/prerelease state, exactly the two canonical release assets and matching bytes. An existing release is a successful no-op only if these checks pass. Historical releases and their original assets remain unchanged.
