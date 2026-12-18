# Release and installation

The canonical runtime is under `skill/`. Each new release publishes one installable package, without separate platform-specific builds.

## Release assets

| Asset | Purpose |
|---|---|
| `skill.zip` | Canonical ChatGPT Skill package with the `engineering-orchestrator/` root, runtime, OpenAI metadata, icon, and repository license. |
| `skill.zip.sha256` | SHA-256 checksum for the exact ZIP. |

Download the ZIP from [Releases](https://github.com/ach1992/engineering-orchestrator/releases) and upload it as a custom Skill in ChatGPT. The new Skill ID is `engineering-orchestrator`. Replace the previously installed Skill and update prompts to the new ID. Other agents can use the canonical source directly when their environment supports it; separate platform-specific archives are no longer published.

Verify the checksum after downloading both files:

```bash
sha256sum -c skill.zip.sha256
```

## Build and validate

Run the full local checks without publishing:

```bash
python3 tools/validate_changes.py
```

Build the deterministic canonical package and checksum:

```bash
python3 tools/package_skill.py skill skill.zip skill.zip.sha256
```

The build verifies archive membership and file contents against the canonical runtime and license. Do not commit generated packages.

## Release discipline

Propose changes in the canonical GitHub repository. Require final Owner approval before publication or installation, including a merge that triggers publication. In ChatGPT, install only the verified release package. Check the installed instructions and references against that package. Keep any platform-specific presentation differences separate from source changes.

Automatic publication on `main` requires an observed `VERSION` change or introduction, or initial branch creation. An unreadable previous revision fails release-intent detection; it does not authorize publication. `workflow_dispatch` on `main` explicitly requests a release. The separate publication job builds and validates the exact package once before publishing.

Publication requires the exact immutable tag/commit, the correct draft/prerelease state, exactly the two canonical release assets and matching bytes. An existing release is a successful no-op only if these checks pass. Historical releases and their original assets remain unchanged.
