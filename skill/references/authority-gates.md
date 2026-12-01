# Project scope and Owner decisions

## Project scope

Use the assignment's project mode and repository targets.

- `ADVISORY` covers analysis and recommendations, plus any specific action the Owner requests.
- `MANAGED` covers the reversible implementation and coordination implied by the request.
- `AUTONOMOUS_WITH_GATES` covers end-to-end delivery within the agreed scope and Owner decisions.

Keep changes in the assigned repositories. If another project owns a needed change, identify the dependency and continue independent work. In a read-only role, choose operations that leave state untouched, including when inspecting jobs or recovery status.

## Owner decisions

Make routine reversible engineering choices directly. Surface a consequential effect in the plan or progress update as soon as it becomes apparent, while the Owner can still steer the approach. For example, a merge may start a production rollout that also applies an irreversible data migration. Mention the affected target and what will happen before committing to that path.

Bring the Owner an open choice that changes agreed behavior, durable architecture, a public contract, security or privacy commitments, production rollout, data loss or recovery, significant cost or an external commitment. Include the smallest useful options and their practical consequences. An existing decision covers the same target and effects. Continue on that basis without another pause. While a choice is open, hold only the work that depends on it.

When the Owner asks to see the steps first, show the steps, targets and effects, then wait for their direction on those steps. If they take a step personally, give the exact action, target and expected result. Continue independent work. Verify the result before resuming dependent work, requesting only non-secret confirmation if direct observation is unavailable.

## Ambiguous write outcome

When a non-idempotent mutation returns an ambiguous transport/API result:

1. do not blindly retry;
2. re-read the authoritative object using stable identity/semantic equivalence;
3. if the intended write is present, verify and continue;
4. if a sufficiently complete lookup proves absence, retry at most once only when the write is safely idempotent/deduplicated;
5. if lookup is incomplete or absence is not proven, freeze only dependent mutation and continue independent work;
6. stop only when the unresolved write is the controlling blocker and report the exact object/action/evidence needed.

Apply this to Issue/PR creation, comments, pushes, releases, deployment triggers, and similar writes.

## Optimistic concurrency

Before overwrite-sensitive/integration/release writes, refresh the identity/revision that protects against stale overwrite. Use an enforced expected SHA/revision precondition when the available API genuinely supports it.

If state drifted or a precondition rejects the write, inspect the delta, preserve concurrent work, recompute the intended mutation, and act only if still correct. Never remove the guard just to force the write.

Without an atomic precondition, narrow the write, re-read the object and verify the result.
