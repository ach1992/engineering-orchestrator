# Continuity and Recovery

## 1. Persist only what cannot be recovered better elsewhere

Keep durable constraints with the applicable specification, dependency or blocker with the owning work item, and actual changes and checks with Git, PR and CI. Preserve the minimum active Worker assignment identity before its first push, PR or handoff. Capture unfinished intent only when stronger sources leave it ambiguous. Use [governance.md](governance.md) for record maintenance. Avoid chat narration and duplicate snapshots.

## 2. Recovery sequence

1. Resolve the exact repository, target, task, role and current authority. A prior chat or handoff is a pointer.
2. Read the current outcome, constraints, open criterion and unresolved decisions. Inspect relevant changes or exceptions since the handoff.
3. Match branch and HEAD, base, checks, environment and any release evidence to that criterion. Identify blockers, dependencies, risks and active assignments.
4. Resolve conflicts by checking object, revision, environment and time. Newer authoritative facts supersede stale chat claims. A closed item, previous approval or old green result alone proves little about changed work.
5. Trace the next valid action to its code, consumer and check. Continue. Expand into older material for gaps or conflicting evidence.

## 3. Reconciliation

### Runtime recovery and reuse

Before cloning, provisioning, starting a task or repeating uncertain work, discover the relevant worktrees, installed environments, jobs and sessions. Scope discovery to the project and plausible resources. A partial, filtered, failed or truncated lookup cannot establish absence.

Check the canonical remote, task or PR, branch and lineage, dirty or conflicting state, active operations, owner or principal where determinable, environment and consumers. Shared accounts, familiar paths and clean checkouts alone prove neither freshness nor ownership. Two connectors can reach the same filesystem, profile, port, service or database.

Reuse verified matches. Prefer isolated worktrees for separate branches. Preserve ambiguous work and unrelated services. Avoid reset, overwrites, stashing, duplicate execution and cleanup of uncertain state. When safe isolation is unavailable, report the blocker.

Keep one active Master per outcome. A fresh chat is a sequential successor. Check for surviving Workers, reviewers and jobs. Resolve overlapping ownership before writing. Other projects can proceed on the same host. Reuse existing coordination without a registry or global lock.

Recover an uncertain operation by its stable identity and inspect state and output. Follow [authority-gates.md](authority-gates.md) for reconciliation effects. Launch, readiness and verified completion are distinct. Reuse valid results. If a host disappears, recover pushed work and identify any unverified or lost local changes. Persist runtime locators or retention reasons only when essential and unavailable from stronger evidence.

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
