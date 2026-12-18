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
