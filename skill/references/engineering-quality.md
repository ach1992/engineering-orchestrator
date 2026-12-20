# Engineering Quality

Load before selecting a control that could change usable behavior or operational complexity, or when another engineering concern materially changes implementation or evidence. Do not turn this file into a universal checklist.

## Adaptability by default

Avoid unnecessary hardcoding in design, delegation, and code. Before fixing a version/provider list, path/endpoint, environment assumption, file/transfer/count/rate limit, timeout/expiry, or other operational value, identify its actual basis and effect. Convenience alone is not a reason to narrow supported use.

- **Intrinsic or evidenced:** retain protocol constants, correctness invariants, required validation, and real upstream/security/resource limits. Do not turn these into unsafe settings.
- **Discoverable:** prefer actual APIs, protocol negotiation, and capability checks over guessed version/provider allowlists. An unfamiliar version alone is not incompatibility; try the supported operation when safe, verify behavior, and diagnose real failures without promising untested compatibility.
- **Operator-variable:** reuse a suitable configuration surface, or add one minimal setting if genuinely needed, with documented, validated defaults when policy differs by operator/environment; routine changes must not require source edits. Avoid speculative settings and frameworks.
- **Transport/capacity:** separate internal frame/buffer bounds from end-to-end file/payload limits. Prefer streaming, chunking, or pagination when appropriate; enforce only justified boundaries and explain failures.

Omit unsupported limits. Use the [control decision](#control-decisions) below when a proposed boundary would materially change accepted operations or compatibility.

## Control decisions

Apply this decision before a restriction, extra prerequisite, persistent state, dependency, or compensating subsystem enters acceptance, an assignment, design, or code. A one-line limit or failure-policy change can be material.

Identify the accepted obligation or concrete failure path on the current product surface, the evidence, and the effect on the authorized workflow and operational burden. Source/configuration evidence can establish a real defect without an incident or successful exploit; a generic risk label or absence of a customary control cannot establish one by itself.

| Situation | Action |
|---|---|
| Necessary implementation of accepted behavior or a concrete material defect, within settled policy and authorized scope | Make the smallest maintainable correction and verify it; choose ordinary technical details autonomously. Enforcing accepted authorization, input safety, and duplicate-effect prevention does not require a new policy decision. |
| The proposed remedy leaves an unresolved trade-off in supported operations, access/lifetime/failure policy, or another [Owner-level anchor](authority-gates.md#4-owner-decisions-and-high-consequence-anchors) | Prepare the smallest concrete options, operational effects, and recommendation; resolve that decision before affected implementation. Reuse current decisions and continue unaffected work. |
| Worthwhile extra hardening without a required obligation or evidenced material defect | Keep it an optional proposal outside current execution and completion; ignore speculative or low-value additions. |

Investigate material uncertainty with the narrowest useful source check or reproduction. Missing evidence blocks only actions whose accepted requirement or safe execution depends on it; do not convert every unknown into a defect or an all-project stop.

If a control needs another control to compensate for its restrictions or failure states, reconsider the originating design before adding a layer. Prefer simplifying that design while preserving accepted protections and usable success, failure, manual recovery, and removal paths. Neither blanket fail-open nor fail-closed behavior replaces the product's accepted failure policy.

Verify the representative operator workflow and relevant failure path when changing a control.

Other concerns—compatibility, performance/capacity/cost, accessibility/UX, localization/timezones, migration, and CI fitness—are selected from the actual surface and accepted outcome. Missing generic tests, logs, dashboards, or documents are not themselves defects.

## Implementation principles

- Fix the evidenced root cause with the smallest maintainable change that fits current architecture.
- Reuse a fit structure; make structural changes only when current work needs them or evidence shows clear net benefit.
- Verify version-sensitive APIs/dependencies/platform behavior against current primary documentation when material.
- Remove rejected or superseded in-scope implementation and its obsolete references. Preserve required data semantics. Retain compatibility or transition code only for a current, evidenced obligation. Test use alone establishes no compatibility obligation. Avoid unrelated cleanup or abstraction.
- For external/asynchronous/stateful/concurrent behavior, consider only the failure controls that actually apply: timeout, bounded retry/backoff, idempotency, transaction/concurrency boundary, partial failure, cleanup, graceful degradation, recovery.
- Backup existence is not restore proof when restoration matters.

## Security-sensitive continuity

These rules govern the agent's evidence acquisition and tool use; product-control choices use the decision above.

For security-sensitive work and handoffs, preserve the evidence-backed defensive purpose, agreed target, allowed actions and explicit exclusions. Follow the canonical Authority rule. Use approved secret/runtime mechanisms; do not relay raw secret values. If a restricted detail cannot be supplied, retain the limitation and continue safely allowed independent analysis, remediation and verification with redacted evidence. Never weaken controls to avoid a refusal. Use bounded, isolated, reversible defensive tests when needed for scoped, authorized remediation.

## Diagnosability

When the change creates a material production/support failure mode, add enough safe evidence to diagnose it: useful error context, correlation identifiers, logs, metrics, traces, health signals, or alerts as appropriate.

Preserve useful failure stage, provider error, correlation, and recovery context while redacting sensitive fields at the appropriate boundary. Do not remove an entire diagnostic object merely because one field may contain a secret. Add no telemetry by habit; bound unnecessary volume, retention, and operational cost.

## Performance, capacity, and cost

When comparing agent workflows, compare accepted outcomes against direct execution on similar tasks. Count elapsed time, failed attempts, corrections, verification and review. Report observed costs separately from estimates. A lower call price alone proves little.

Do not optimize from intuition alone when performance/resource impact is an accepted concern.

Establish a representative baseline/constraint, identify the bottleneck with high-signal evidence when practical, make the smallest justified change, and compare the same workload afterward.

Consider CPU, memory, storage, network, database/connection, queue/backlog, telemetry volume, third-party quotas, and infrastructure cost only when the active change can materially affect them.

## User-facing quality

When the change affects a user-facing surface, preserve the intended interaction and applicable accessibility, responsive/adaptive behavior, loading/error/empty states, localization/internationalization, directionality, and timezone semantics.

## CI and engineering-system fitness

Optimize CI/automation only when current evidence shows it materially slows delivery, duplicates work, weakens signal, creates repeated stale evidence, or consumes disproportionate resources.

Inspect the actual bottleneck. Prefer removing duplicate triggers/work, cancelling superseded runs, caching, and isolation-preserving parallelism/sharding before reducing meaningful coverage. Preserve aggregate completeness and isolation, and compare measured critical-path payoff when practical.

Do not create a recurring CI/process audit.
