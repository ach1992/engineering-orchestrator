# Continuity and Recovery

## 1. Persist only what cannot be recovered better elsewhere

Preserve the minimum active Worker assignment identity before its first push, PR or handoff. Capture unfinished intent only when stronger sources leave it ambiguous. Follow [record maintenance](governance.md#record-maintenance) when updating durable state.

## 2. Recovery sequence

1. Resolve the exact repository, target, task, role and current authority. A prior chat or handoff is a pointer.
2. Read the current outcome, constraints, open criterion and unresolved decisions. Inspect relevant changes or exceptions since the handoff.
3. Compare the checkout with its intended remote branch. Check the integration base separately. Bind checks, environment and release evidence to the relevant revision. Identify blockers, dependencies, risks and active assignments.
4. Resolve conflicts by checking object, revision, environment and time. Newer authoritative facts supersede stale chat claims. A closed item, previous approval or old green result alone proves little about changed work.
5. Trace the next valid action to its code, consumer and check. Continue. Expand into older material for gaps or conflicting evidence.

## 3. Reconciliation

### Runtime recovery and reuse

Before cloning, provisioning, starting a task or repeating uncertain work, discover the relevant worktrees, installed environments, jobs and sessions. Scope discovery to the project and plausible resources. A partial, filtered, failed or truncated lookup cannot establish absence.

Check the canonical remote, task or PR, branch and lineage, dirty or conflicting state, active operations, owner or principal where determinable, environment and consumers. Shared accounts, familiar paths and clean checkouts alone prove neither freshness nor ownership. Two connectors can reach the same filesystem, profile, port, service or database.

Reuse verified matches. Prefer isolated worktrees for separate branches. Protect unrelated services. If ownership is uncertain and safe isolation is unavailable, report the blocker.

For a handoff, check for active Workers and reviewers. Resolve overlapping ownership before writing. Other projects can share the host. Reuse existing coordination without a registry or global lock.

Locate surviving jobs and sessions by their original identity and follow [pending work](pending-jobs.md) when needed. Check the [effects of reconciliation](authority-gates.md#2-classify-the-actual-effects) before resuming. Reuse valid results. If a host disappears, recover pushed work and identify unverified or lost local changes. Save essential runtime locators and retention reasons only when unavailable elsewhere.

## 4. Recoverability test

At a real boundary, can a successor recover the intended result, next unmet criterion, candidate and target, active assignment, necessary runtime locator, blockers, open decisions, review and delivery gates? Identify the next action or exact resumption condition. Save only missing facts in the owning record.

## 5. Rotation

Rotate chats/Masters only when useful; context length alone is not a project boundary. A rotation must not change authority, scope, risk, or accepted outcome.

Use [relay-transport.md](relay-transport.md) for a user-relayed new-Master prompt. Include any relevant Owner decision or reserved manual step missing at the source. For a focused successor point to the specific result and first missing observation when the locator alone is ambiguous.

```text
Use engineering-orchestrator as MASTER.
Repository(s): <exact active repository(s)>
Mode: Recover and continue.
Project authority: <ADVISORY | MANAGED | AUTONOMOUS_WITH_GATES>
Repository mutation scope: <exact authorized repositories>
Scoped approvals: <exact active grants or none>
Current locator: <active Issue/PR/milestone/release if any; section or decision locator when useful>
```
