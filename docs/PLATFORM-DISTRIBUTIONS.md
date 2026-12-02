# Platform Distributions

`skill/` is the single canonical runtime source for GitHub Project Orchestrator. Platform packages are generated from that source during validation/release; platform-specific runtime forks are not maintained.

## Supported distributions

Download the ZIP for your platform from [Releases](https://github.com/ach1992/github-project-orchestrator/releases). Each ZIP has a matching `.sha256` checksum asset.

| Platform | Release asset | Installation and package layout |
|---|---|---|
| ChatGPT | `skill.zip` | Upload as a custom Skill. Wrapped canonical `SKILL.md` package includes OpenAI interface metadata/assets. |
| Manus | `github-project-orchestrator-manus.zip` | Upload from the Manus Skills interface. Manus also supports `.skill` packages and GitHub import; the release ZIP uses the portable wrapped layout. |
| Qwen Code | `github-project-orchestrator-qwen.zip` | Extract `github-project-orchestrator/` into a configured Skill root, e.g. `~/.qwen/skills/` or `.qwen/skills/`. For repository-link environments use [QWEN.md](../QWEN.md). |
| Claude.ai | `github-project-orchestrator-claude.zip` | Enable code execution, then upload from **Customize -> Skills**. Wrapped `skill.md` with Claude-specific discovery metadata; runtime body remains unchanged. |
| Z.ai ZCode | `github-project-orchestrator-zcode.zip` | Extract the wrapped directory into `~/.zcode/skills/` or `.zcode/skills/`. Targets ZCode, not a consumer `chat.z.ai` ZIP-import surface. |
| Grok Build | `github-project-orchestrator-grok.zip` | Extract into `~/.grok/skills/` or `.grok/skills/`. Grok on grok.com also exposes first-party Skills; this ZIP targets the documented Grok Build directory layout, not an unverified web import. |
| Kimi Code | `github-project-orchestrator-kimi.zip` | Extract into a Skill root such as `~/.kimi-code/skills/` or `~/.agents/skills/`. Kimi Agent also supports custom Skills; this ZIP targets Kimi Code's documented file-based layout. |
| Google Gemini (Gemini Apps Skills) | `github-project-orchestrator-gemini.zip` | Upload from Gemini Apps Skills, which supports direct `SKILL.md` or ZIP upload. Archive places `SKILL.md` at its root. |
| DeepSeek Harness | `github-project-orchestrator-deepseek.zip` | Extract the wrapped directory into a configured Harness Skill root (`<name>/SKILL.md`). Targets DeepSeek Harness, not an undocumented consumer DeepSeek Chat ZIP import. |
| Microsoft Copilot Studio | `github-project-orchestrator-copilot.zip` | In an agent powered by the GitHub Copilot harness, use **Build -> Skills** to upload a Skill file or ZIP. Archive places `SKILL.md` at its root; this does not claim consumer `copilot.microsoft.com` ZIP import. |

## Source-of-truth rule

Core orchestration behavior is developed only under `skill/`. Portable distributions copy canonical runtime files by default and exclude the OpenAI-specific top-level `agents/` and `assets/` interface surfaces. This default-inclusion rule ensures that a future canonical runtime directory such as `templates/` or another supporting resource is not silently omitted from non-OpenAI packages.

Generated platform packages must not introduce platform-specific project-management, engineering, authority, recovery, review, integration, or release behavior. A platform adaptation is allowed only when required for discovery, packaging, installation, or tool-capability compatibility.

The packager uses three portable layout classes (wrapped, root-upload, and Claude discovery adapter); the table above documents how each platform installs the generated package.

## Packaging

`tools/package_skill.py` owns the deterministic ZIP writer and builds the canonical ChatGPT artifact. `tools/package_platform_skills.py` owns the executable platform inventory, layout adaptations, and complete release-asset names used by the builder and publisher. All packages are generated from `skill/` and checked against canonical source.

Build and validate all release archives and checksums:

```bash
python3 tools/package_platform_skills.py skill --all build
```

For individual packages, the existing commands remain available:

```bash
python3 tools/package_skill.py skill skill.zip skill.zip.sha256
python3 tools/package_platform_skills.py skill manus github-project-orchestrator-manus.zip github-project-orchestrator-manus.zip.sha256
```

Do not commit generated package copies as alternate runtime sources.

## Official platform references

- ChatGPT Skills: https://help.openai.com/en/articles/20001066-skills-in-chatgpt
- Manus Skills: https://help.manus.im/en/articles/14753565-how-to-share-and-use-skills-in-manus
- Qwen Code Agent Skills: https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/
- Claude custom Skills: https://support.claude.com/en/articles/12512180-use-skills-in-claude
- Z.ai ZCode Skills: https://zcode.z.ai/en/docs/skill
- Grok Skills: https://x.ai/news/grok-skills
- Grok Build Skills: https://github.com/xai-org/grok-build/blob/main/crates/codegen/xai-grok-pager/docs/user-guide/08-skills.md
- Kimi Code Agent Skills: https://www.kimi.com/code/docs/en/kimi-code-cli/customization/skills.html
- Kimi Agent Skills: https://www.kimi.com/en/help/plugins-and-skills/use-skills-in-agent
- Gemini Apps Skills: https://support.google.com/gemini/answer/17094296
- DeepSeek Harness Skills: https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/subsystems/skills.md
- Microsoft Copilot Studio Skills: https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/skills-overview

## Release discipline

Automatic publication on `main` requires an observed `VERSION` change or introduction, or initial branch creation. An unreadable previous revision fails release-intent detection; it does not authorize publication. `workflow_dispatch` on `main` explicitly requests a release. The separate publication job builds and validates the exact release packages once, before publishing.

A release is valid only when the canonical ChatGPT artifact and every supported platform artifact are generated from the same commit and the publisher verifies the exact release asset bytes for that tag. The publisher fails closed when any required ZIP or checksum is missing or differs from the candidate.
