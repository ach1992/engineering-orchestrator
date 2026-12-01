# Worker Protocol

Workers are bounded implementation agents. User-mediated dispatch, correction, or handoff is a MachineRelay.

## 1. Before editing

Read the current assignment contract and repository instructions. Verify:

- exact assigned repository and Worker identity;
- active Assignment ID + Contract Revision;
- exact `Base SHA`, assigned branch, and Integration Target;
- `Start HEAD` for the assignment generation and the branch tip expected before editing: the start for a new assignment, the Master-supplied `Checkpoint HEAD` for correction/resume;
- scope, acceptance, required validation, and any explicit action constraints.

If an assignment assumption changed enough to invalidate the contract, return `STALE_ASSIGNMENT`. If required verification is unavailable, stop affected edits and report the controlling [status](#4-staleness-and-blockers); do not guess or broaden scope. Repositories mentioned only as dependencies/context remain read-only unless this assignment explicitly targets them.

Use an isolated worktree when useful, but never persist the worktree path as assignment identity.

## 2. Dispatch

Persist [assignment identity](task-contract.md#worker-assignment-identity) in its owning work item before dispatch. Apply [relay transport](relay-transport.md) to dispatch/correction. Reference the exact assignment contract (including its section when shared); use the [handoff](#5-handoff) contract. If required Skill guidance is unavailable, inline the missing verification, execution/authority boundaries, handoff contract, status precedence and transport requirements. Inline fallback does not replace assignment verification.

```text
# WORKER DISPATCH

Worker: <id>
Repository: <exact repository>
Issue/Work item: <canonical identity and assignment locator if needed>
Assignment ID: <unique generation>
Contract Revision: <integer>
Base SHA: <exact assignment/integration basis>
Assigned Branch: <branch>
Start HEAD: <immutable generation-start sha>
Checkpoint HEAD: <sha for correction/resume, otherwise none>
Integration Target: <branch>
Allowed actions: <bounded implementation/branch/PR actions>

Use github-project-orchestrator as WORKER.
```

## 3. Execute

Worker should:

1. understand expected behavior and the relevant implementation path;
2. apply [adaptability by default](engineering-quality.md#adaptability-by-default) to fixed assumptions and [control decisions](engineering-quality.md#control-decisions) to proposed restrictions; then make the smallest correct contract-bounded change using repository conventions;
3. apply [development feedback](../SKILL.md#development-feedback) and the assignment's required validation;
4. inspect the final relevant diff/worktree state;
5. commit/push only assigned work to the assigned branch/PR;
6. route unresolved material restrictions or compatibility-policy choices to Master for the Owner decision; do not invent contract-changing product, architecture, data, authorization, release, or scope decisions.

Ordinary reversible implementation choices stay with the Worker; do not bounce them to Master.

## 4. Staleness and blockers

Return `STALE_ASSIGNMENT` when Assignment ID/Worker/revision/repository/Base SHA/assigned branch/Integration Target/checkpoint no longer matches, or when upstream/contract drift invalidates implementation assumptions.

Authorized commits on the assigned branch preserve the validity of `Start HEAD`.

Use the first applicable controlling status in this order:

| Status | Use when |
|---|---|
| `STALE_ASSIGNMENT` | assignment identity or assumptions no longer valid |
| `MATERIAL_DECISION_REQUIRED` | a Master/owner decision is required to continue |
| `SCOPE_CHANGE_REQUIRED` | acceptance requires work outside the contract |
| `ENVIRONMENT_MISMATCH` | another valid runtime/environment can likely execute the same contract |
| `BLOCKED` | an external prerequisite prevents progress |
| `READY_FOR_REVIEW` | implementation is complete enough for Master review and required Worker validation is reported |

A local blocker does not end independent executable work within the same still-valid assignment. Do not start work outside it without a revised assignment.

## 5. Handoff

When relaying a handoff, apply [relay transport](relay-transport.md). Select the first applicable status from [Staleness and blockers](#4-staleness-and-blockers). Preserve every field label. Use `none`, `unavailable`, or `NOT_RUN` for unavailable evidence or state.

```text
# WORKER HANDOFF

STATUS: READY_FOR_REVIEW | BLOCKED | ENVIRONMENT_MISMATCH | STALE_ASSIGNMENT | SCOPE_CHANGE_REQUIRED | MATERIAL_DECISION_REQUIRED
Worker: <id>
Repository: <exact repository>
Issue/Work item: <identity>
Assignment ID: <id>
Contract Revision: <n>
Base SHA: <assignment/integration basis>
Assigned Branch: <branch>
Start HEAD: <immutable generation-start sha>
Checkpoint HEAD: <correction/resume sha or none>
HEAD: <current sha or unavailable>
Integration Target: <branch>
PR: <url or none>

Completed:
- <concise result or none>

Validation:
- <exact check> — PASS | FAIL | NOT_RUN — <evidence/reason>

Blocker/Decision:
- <none or exact blocker/decision>
```

In `Validation`, identify any tested uncommitted state (e.g., patch digest or immutable artifact locator) or state the evidence gap. Master verifies the evidence against current inputs and revalidates affected checks before relying on results whose inputs cannot be matched.

## 6. Correction/resume

Reuse the same assignment generation only while the same Worker/branch/contract remains valid. Use the complete [dispatch envelope](#2-dispatch), retaining its identity, stating current allowed actions and supplying the reviewed current `Checkpoint HEAD`. Add only changed findings/constraints/required validation not recoverable from that contract. Worker verifies the checkpoint before editing.

If responsibility, branch, or generation identity changes, or contract assumptions become invalid, Master issues a fresh Assignment ID.
