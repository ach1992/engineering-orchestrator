# Qwen Bootstrap

This repository contains the canonical Engineering Orchestrator runtime under [`skill/`](skill/).

When this repository is provided to a Qwen environment as the instruction source, use this file only as a bootstrap. Do not treat `QWEN.md`, `README.md`, or platform documentation as a second runtime specification.

Canonical control kernel: @skill/SKILL.md

## Activate the orchestrator

1. Use the canonical kernel already loaded by the `@skill/SKILL.md` context reference. If the environment did not resolve that import, read `skill/SKILL.md` directly.
2. Use the canonical entrypoint to resolve the role and task from the user's request and current repository/GitHub evidence.
3. Follow the one-step router in `skill/SKILL.md` and load only the referenced files that the current event requires.
4. Treat the portable runtime under `skill/` as canonical. Do not invent Qwen-specific orchestration rules or persistent manager-state files.
5. Keep platform/tool capability separate from project authority. If a required capability is unavailable, follow the canonical unavailable-capability and human-relay rules from the runtime.

## Qwen Code

Use the canonical runtime directly if the environment supports local Skill sources. The project no longer publishes a separate Qwen ZIP.

## Repository-link environments

If the Qwen environment can inspect this GitHub repository but cannot install a Skill package, provide the repository URL and instruct it to read `QWEN.md` first. This bootstrap then routes it to the canonical runtime without maintaining a separate Qwen fork.
