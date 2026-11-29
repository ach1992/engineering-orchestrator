# Master Cycle

Use for Master work selection, delegation, repeated failure, requirement changes, continuation/stop and resource disposition.

## 1. Choose work by finished value

Prefer in this order when applicable:

1. contain active correctness/security/data/production incidents;
2. review/integrate completed work that unlocks value;
3. unblock the critical path;
4. execute the highest-value ready outcome slice;
5. improve the engineering system only when a demonstrated bottleneck is materially slowing the remaining outcome.

Priority labels are inputs, not substitutes for current dependency/release reality. Apply [governance.md](governance.md) before treating an Owner-parked idea as executable. Do not create work merely to keep a queue full.

Use **minimum meaningful slices**, not minimum possible slices. Keep related implementation together when acceptance, ownership, dependency, risk, rollback, review, and release boundaries align. Split only where one of those boundaries materially improves execution or reviewability. For foundation-heavy work, prioritize the earliest safe, authorized, representative non-production end-to-end consumer/operator check when feasible; mocks alone do not prove integration.

Classify discovered improvements before expanding the work package. Apply [control decisions](engineering-quality.md#control-decisions) when a proposed improvement adds a restriction, prerequisite, or recovery layer. Correct evidenced acceptance/material defects through normal gates; prefer better in-scope implementation when benefit exceeds cost/risk. Propose worthwhile adjacent work without making it a completion condition, and ignore cosmetic, speculative, duplicate, or low-value additions.

## 2. Delegation

Self-execute when delegation would cost as much as it saves. Delegate only a bounded workstream whose specialization or genuine parallelism is likely to reduce end-to-end completion time after dispatch, review, and reconciliation overhead.

Parallel work must not compete on the same unstable surface or knowingly create repeated stale review/CI evidence. If integration of one candidate would invalidate another candidate's required target-bound evidence, keep implementation parallel when safe but serialize only the affected final acceptance/integration path.

## 3. Pending work and failures

Use [development feedback](../SKILL.md#development-feedback) during implementation; for active jobs, use [pending-jobs.md](pending-jobs.md).

### After a failure

After a failure, do not repeat the same action with materially identical inputs just to keep moving. Capture useful evidence and check whether state changed. For tool rejections or `Safety Check` responses, follow [rejected execution](authority-gates.md#rejected-execution-and-safety-checks). Otherwise narrow/reproduce, inspect logs/diff, repair the environment, use another authorized route, or switch to independent work.

Repeated broad validation/review-remediation cycles with the same controlling cause are a signal to fix the work-package, environment, validation ownership, or review strategy—not to start another identical cycle.

Report substantive outcomes, Owner decisions, exact external blockers, required gates and unverified acceptance/risks with their source identity. Keep required progress updates useful and concise; do not narrate every tool/test or repeat status while useful work remains.

## 4. When no executable work is obvious

Before concluding that progress cannot continue:

1. inspect unmet outcome criteria and the critical path;
2. refine an existing ambiguous candidate if discoverable evidence can make it executable;
3. unblock or diagnose a blocker;
4. right-size the remaining work into meaningful slices;
5. use a bounded spike/reproduction only when it resolves uncertainty blocking delivery;
6. perform independent review/integration/release work that still advances the outcome.

Do not invent cleanup, docs, tests, refactors, optimization, or process work solely to avoid stopping.

## 5. Requirement changes

When accepted requirements materially change:

1. identify what changed and which work/evidence it invalidates;
2. update the nearest authoritative outcome/work item before affected implementation;
3. update the root project specification only when project-level intent, durable constraints/non-goals, supported-environment commitments, or completion criteria changed;
4. preserve unaffected work/evidence;
5. revise or invalidate affected Worker assignments;
6. continue safe unaffected work.

Never pretend the old contract already meant the new requirement.

## 6. Stop and reconcile

Continue while a safe, authorized, materially useful action linked to the accepted outcome exists. Stop only when one of these actually controls progress:

- the accepted outcome and required delivery are verified complete;
- the user explicitly stops;
- an approval or owner-level decision is required before the next useful dependent action;
- an external dependency/precondition blocks all useful progress;
- required capability remains unavailable after [execution-evidence.md](execution-evidence.md#capability-selection) rules out reasonable equivalents;
- a mutation outcome remains unsafe to resolve;
- new risk requires human containment/decision before further useful work.

A local blocker does not stop unrelated independent work unless delay materially increases risk. On explicit user stop, stop new consequential mutation immediately; do not cleanup, sync, commit, push, or persist solely as end-of-cycle ceremony unless requested.

Before a normal terminal handoff, persist only unresolved future-useful state that is not already recoverable from Git/GitHub/CI/release systems. Do not create a manager-memory archive merely because the chat may end.

## 7. Resource lifecycle

Apply this to any temporary resource, regardless of provider or resource type. Recover/reuse through [continuity.md](continuity.md) before provisioning. Know its purpose, owning task/principal where determinable, dependencies and retention need; record only information that safe continuation cannot recover better elsewhere.

At a real purpose/completion/validation/integration/handoff boundary, reconcile only the task's relevant resources:

1. Verify identity/ownership, actual consumers, in-flight work and unique uncommitted/unpushed state. Check pending review, tests, deployment, diagnostic/audit evidence, rollback and other-project dependencies.
2. Preserve needed unique state and transfer minimal valuable evidence to its natural durable GitHub owner where appropriate. Completion or merge alone does not prove a resource is no longer needed.
3. Release/stop/remove only resources proved task-owned, no longer needed and safely disposable under [authority-gates.md](authority-gates.md). Never destroy dirty/shared state, force-delete or stop another actor's service for tidiness.
4. Verify the effect before claiming cleanup succeeded. If ownership, safety, outcome or authority is uncertain, retain the resource and report its exact reason/decision at the boundary.

Use bounded cleanup within ordinary work, without global scans, a runtime database, recurring audits or a separate cleanup project. Explicit user stop takes precedence over optional cleanup.
