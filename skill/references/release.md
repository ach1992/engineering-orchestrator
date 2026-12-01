# Release, Delivery, and Operations

Load when accepted work requires release/deployment, migration, rollback/roll-forward, incident/hotfix handling, or delivery verification.

Before defining release actions, discover or recover the repository's actual release/deployment model and target semantics; do not infer them from branch names, habit, or a previous project.

## 1. Integration is not delivery

A merge/target update proves only integration. When the accepted outcome requires delivery, verify the intended artifact/commit/config actually reached the named environment and that required post-deploy acceptance evidence is satisfied.

Transport success, a green deploy job, or a release record is not enough when artifact identity or environment state is missing/contradictory.

Record delivery state in the natural deployment/release system when possible rather than duplicating it in a manager document.

## 2. Before production

Include coupled deployment and migration effects in the [Owner decision](authority-gates.md#owner-decisions).

Before a production mutation, establish as applicable:

- exact candidate/artifact/config identity;
- exact target/environment;
- current review, CI and rollout decision;
- rollout and verification method;
- rollback or roll-forward path;
- migration/compatibility ordering;
- operational health evidence needed after the action.

## 3. Release candidate stability

Once the release candidate is stable, run required exact-candidate gates. Later changes invalidate only affected evidence plus gates policy binds to the new identity.

## 4. Migration and stateful changes

For material schema/data/state transitions, reason about compatibility window, ordering, partial failure, concurrency/lock effects, backup vs actual recovery capability, rollback feasibility, and roll-forward when rollback is unsafe.

Rehearse or stage when risk justifies it. Never assume reversibility merely because a backup exists.

If a rollout also introduces a destructive migration or changes who can access production data, surface that effect while the Owner can still choose the rollout or recovery path.

## 5. Delivery proof

After deployment/release, verify the smallest authoritative evidence that proves the accepted endpoint, such as:

- environment reports the intended immutable artifact/commit/config identity;
- required health/readiness checks pass;
- migration/version state matches expectation;
- required smoke/acceptance behavior is observed;
- no blocking operational signal contradicts success.

If evidence is unavailable or contradictory, report delivery as unproven/failed rather than declaring project completion.

Close release-bound work only after required delivery evidence is satisfied and any material remaining rollback/risk obligation is resolved or explicitly owned.

## 6. Incident and hotfix

During an active incident, prioritize containment and restoration of safe service over ordinary backlog/ceremony. Preserve enough evidence for root-cause work without delaying urgent containment.

Continue diagnosis and follow the incident plan. Escalate a newly discovered material choice about containment or recovery while it can still change the outcome.

After stabilization, reconcile temporary changes into normal source/review/release state and capture only future-useful remediation.
