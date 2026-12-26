# Continuity and Recovery

## 1. Persist only what cannot be recovered better elsewhere

Follow [Worker assignment identity](task-contract.md#worker-assignment-identity) before dispatch. Capture unfinished intent only when stronger sources leave it ambiguous. Follow [record maintenance](governance.md#record-maintenance) when updating durable state.

## 2. Recovery sequence

1. Confirm the task, role and current authority. Recover each [canonical repository](../SKILL.md#core-rules) and its target ref. A prior chat or handoff is a pointer.
2. Read the current outcome, constraints, open criterion and unresolved decisions. Inspect relevant changes or exceptions since the handoff.
3. Match relevant evidence to the current revision and environment. For a checkout, compare HEAD with the expected working ref and revision. Check the integration base separately. Verify remote state when authoritative or otherwise required. Identify blockers, dependencies, risks and active assignments.
4. Resolve conflicts by checking object, revision, environment and time. Newer authoritative facts supersede stale chat claims. A closed item, previous approval or old green result alone proves little about changed work.
5. Continue with the next action supported by current evidence. Expand into older material only to resolve gaps or conflicts.

## 3. Reconciliation

### Runtime recovery and reuse

Before creating or reusing resources, or repeating uncertain work, locate the relevant worktrees, environments, jobs or sessions. Scope discovery to the project and plausible resources. A partial, filtered, failed or truncated lookup cannot establish absence. An inventory identifies paths. Verify cleanliness in each relevant worktree itself.

Check the canonical repository, task or PR, branch and lineage, dirty or conflicting state, active operations, owner or principal where determinable, environment and consumers. Shared accounts, familiar paths and clean checkouts alone prove neither freshness nor ownership. Two connectors can reach the same filesystem, profile, port, service or database.

Reuse verified matches. Prefer isolated worktrees for separate branches. Protect unrelated services. If ownership is uncertain and safe isolation is unavailable, report the blocker.

For a handoff, identify the current Master, Workers and reviewers. Verify the old writer has stopped or transferred control before overlapping writes. Other projects can share the host. Reuse existing coordination without a registry or global lock.

Match surviving jobs and sessions to the original task, parent and attempt. Verify the intended session actually resumed instead of trusting a recent session or a supplied ID. Recheck pending effects and follow [pending work](pending-jobs.md) when needed. Check the [effects of reconciliation](authority-gates.md#2-classify-the-actual-effects) before resuming. Reuse valid results. If a host disappears, recover what surviving sources prove and flag lost or unverified changes. Save essential runtime locators and retention reasons only when unavailable elsewhere.

## 4. Recoverability test

At a real boundary, can a successor recover the intended result, next unmet criterion, candidate and target, active assignment, necessary runtime locator, blockers, open decisions, review and delivery gates? Identify the next action or exact resumption condition. Save only missing facts in the owning record.

## 5. Rotation

After context compression, keep the same role and continue from the first unmet criterion. Recover lost facts after interruption. Replace the Master only on request or when a new context would materially help. Length alone does not require a handoff. Preserve authority, scope, risk and accepted outcome.

Give a successor direct access to current records when possible. Use [relay-transport.md](relay-transport.md) for a user-relayed new-Master prompt. Include any relevant Owner decision or reserved manual step missing at the source. For a focused successor point to the specific result and first missing observation when the locator alone is ambiguous.

```text
Use engineering-orchestrator as MASTER.
Repository(s): <exact active repositories, identifying any Owner-selected local Git repository>
Mode: Recover and continue.
Project authority: <ADVISORY | MANAGED | AUTONOMOUS_WITH_GATES>
Repository mutation scope: <exact authorized repositories>
Scoped approvals: <exact active grants or none>
Current locator: <active Issue/PR/milestone/release if any; section or decision locator when useful>
```
