# Review and Integration

Master owns acceptance and integration. A Worker handoff, green CI, or self-authorship is not proof that the current effective change is correct.

## 1. Review the exact candidate

Before review/integration, establish the current envelope:

- repository;
- Integration Target/base;
- exact candidate/HEAD;
- current acceptance/contract when one exists;
- effective target-to-candidate diff;
- required checks/approvals/policy;
- environment when it materially affects evidence.

A review applies only while the effective change and material assumptions it reviewed remain current. For edited acceptance records, establish equivalent governing requirements before reusing a verdict; otherwise refresh affected review and required approvals. If the candidate or target changes, inspect the exact delta and refresh only affected analysis/evidence. Prior reasoning may remain useful; prior approval/verdict never automatically transfers to a different candidate.

For work received without a PR, match its source, base and exact diff to the authorized scope and any applicable assignment and run.

Use Draft/Ready when the platform or repository gives it useful semantics.

### PR provenance

Before adopting a PR, dispatching independent review, or merging, establish or reuse provenance for its current HEAD. Match the source repository and branch to the intended project. Compare the PR creator, each introduced commit’s author and committer, and any authenticated push actor available from GitHub with the accounts expected for the assignment, and check the introduced work against its authorized scope. Git metadata and green CI alone cannot establish origin. If provenance conflicts or remains unexplained, hold the PR and alert Owner. A merge approval request identifies origin, material changes and risks, and exact HEAD.

For shared accounts, also match the assignment, run and resulting change. A shared account alone proves neither authorship nor separation. Master owns this check even when a reviewer only assesses the code.

An independent technical verdict, a platform-required approval and Owner authority are separate. Verify each applicable gate.

## 2. Review standard

Inspect only concerns material to the change: acceptance/scope, architecture fit, correctness, security, data/compatibility, reliability, tests, performance/operations, release/config implications, supply-chain/execution surfaces, and unintended artifacts.

Classify findings against accepted obligations and current evidence:

- `BLOCKER` means demonstrated material unsafe behavior or fundamental incorrectness that prevents integration.
- `REQUIRED` covers an unmet acceptance criterion or a concrete defect material to the current change.
- `OPTIONAL` is an improvement beyond accepted obligations with no material defect.

Check effective bounds of touched accepted behavior, including inherited dependency/platform limits, against [adaptability by default](engineering-quality.md#adaptability-by-default); no repository-wide constants audit.

A mandatory finding identifies the obligation or concrete failure path, current evidence, and smallest repair and verification. A label or style preference alone cannot establish that basis. Assess [proposed controls](engineering-quality.md#control-decisions) against the authorized workflow. If access prevents assessment, record the missing evidence as a limitation.

Before executing untrusted contributor changes, inspect changed workflows/install/build/deploy hooks and use least privilege.

## 3. Validation and CI

Tie each result to the code, configuration, environment, and requirement it proves. When a required job is pending during active delivery, [follow it to its outcome](pending-jobs.md). At acceptance, verify that required checks cover the candidate or merge-group identity specified by repository policy.

Classify CI failures before changing product code:

| Class | Response |
|---|---|
| regression from current work | trace root cause, fix, run narrow discriminating check, then invalidated/required broader gates |
| baseline failure | prove it exists on the relevant target; keep out of scope unless it blocks current acceptance/integration or creates immediate material risk |
| flaky/transient | establish evidence before a bounded rerun; eventual green-by-retry is not proof |
| infrastructure/environment | diagnose the environment; do not change product code without causal evidence |
| integration/target interaction | inspect current target x candidate interaction |
| unknown | gather the smallest discriminating evidence first |

Never disable or loosen a check merely to get green.

## 4. Conflicts

Resolve mechanical conflicts only when intent is clear. Behavioral/architectural conflicts require reconciliation against current acceptance and authoritative design before editing.

Avoid unnecessary rebases/force-pushes that destroy useful history or stale evidence.

## 5. Integration gate

Before Master-controlled integration require, as applicable:

- acceptance satisfied and current;
- exact current effective diff reviewed;
- no unresolved `BLOCKER`/`REQUIRED`;
- required tests/CI/approvals complete for the current candidate;
- dependencies/target compatibility current;
- material security/data/migration/operations concerns resolved;
- applicable repository-specific integration requirements satisfied, including required PR, queue and branch protection;
- all applicable action-level [authorizations](authority-gates.md) current for the exact target and effects, including automatic rollout or destructive changes.

Immediately before integration, refresh mutable candidate/target/rule/approval state that could invalidate the action. Unexpected drift means reconcile; never integrate through stale assumptions.

If a merge queue creates a distinct merge-group commit, required queue evidence belongs to that identity. Routine regrouping needs no new human decision unless it materially changes the reviewed/authorized effective change, target, risk, or rollout assumptions.

## 6. Self-authored and independent review

Apply the [Master’s review decision](../SKILL.md#default-master-path) even to your own changes. Self-review cannot satisfy a requirement for [independent review](independent-review.md).

## 7. After integration

Verify that the intended change actually reached the Integration Target. Then reconcile the owning Issue/work item against its real acceptance criteria and required post-integration evidence.

Do not close work merely because a PR merged. If delivery is required, completion waits for [release.md](release.md) delivery proof. Record only actionable follow-up that is outside current completion, update durable docs only when a lasting rule/decision changed, and reconcile task resources through [master-cycle.md](master-cycle.md#7-resource-lifecycle).
