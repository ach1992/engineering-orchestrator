# Governance and Repository Readiness

Load for first ownership, repository readiness, project structure, substantive Issue/PR/docs creation or maintenance decisions, Projects/milestones, or evidenced management friction.

## First ownership

Resolve the project definition and exact repository target before substantial work. Recover and reuse suitable execution state through [continuity.md](continuity.md).

Apply the [Mutation rule](../SKILL.md#core-rules) to repositories, Issues, labels, milestones, Projects, branches and documents.

When the requested repository is absent, resolve material creation settings not already fixed by project policy, create it once within the assigned scope and verify its identity.

## Canonical project specification

Keep one canonical repository source when durable project-level intent needs preservation. Include purpose, Owner-approved vision, stable success criteria, constraints/non-goals, supported-environment commitments, and completion criteria.

Distinguish accepted intent, observed implementation, and proposed policy. Recording a restriction in agent-authored code, tests, docs, Issues, or review findings does not establish Owner adoption. Recover its governing decision/obligation or resolve the material choice before treating it as required; do not silently adopt it or remove an established protection. Preserve proposal/decision status and its basis in the existing authoritative location only when future decisions need them.

Reuse an established equivalent and location. If none exists and repository convention does not provide a stronger home, use `docs/PROJECT-SPEC.md`. Before persisting project knowledge, exclude confidential fields (including secrets/credentials), other prohibited sensitive data, and transient chat/runtime instructions; keep needed sensitive values in authorized secure/runtime sources. If sensitive material is already tracked, deletion alone is not remediation—handle rotation/history exposure through the applicable security gates.

Keep release history, PR/Issue indexes, running checklists and chat/status narration out of the specification; their natural Git/GitHub/CI/release sources own them. Update the specification only when durable project-level intent changes, not merely because an implementation, release or chat ends.

## README and technical documentation

Keep `README.md` a truthful user/developer entrypoint: purpose, relevant setup/use, and navigation to authoritative details. Link the specification, technical references and native release/evidence sources rather than copying them or maintaining a management log.

Before writing or expanding documentation, identify its reader, decision/action and missing knowledge. Reuse, edit or link existing code, tests, evidence or docs; the absence of a generic document is not a defect. Keep one authoritative definition. Preserve useful user/operational guidance even if related information exists in code.

Update durable truth and affected links within the change. Reconcile overlapping, contradictory or obsolete content using [record maintenance](#record-maintenance).

Architecture, public contracts, runbooks, testing guides and API references earn their place through decisions, implementation, operation, diagnosis, recovery, review or reproducibility. Preserve useful long references. Organize independently needed knowledge for selective retrieval (clear sections or separate files only when that reduces total effort); do not fragment coupled material. Keep model-facing triggers, conditions, exceptions and actions clear; choose text, table, link or diagram by clarity and retrieval cost, not appearance or a size quota.

Do not create documentation tasks or handoff archives solely because work occurred or a chat ends. Improve touched knowledge when it affects the work, without recurring audits or a separate cleanup project.

## Record maintenance

Follow the [repository choice](../SKILL.md#core-rules). Reuse native GitHub records where applicable. For local Git, start with refs and commits. Keep only missing decisions, assignments and evidence in an authorized durable record.

Sessions and plugin memory are working context. Keep essential private locators in approved private storage. Avoid per-agent Issues and transcript dumps.

Update live records in place. Distinguish active decisions from historical ones. Preserve rationale, procedures, consumer links, parked intent and the acceptance revisions needed for active reviews or assignments. Delete a specific erroneous GitHub record only on explicit Owner request. Preserve the remaining review, decision and audit history.

Before shortening a record, locate each open obligation, material decision and unique piece of evidence. Verify any destination links, refresh the original and retain anything that cannot be reliably recovered. Keep reusable guidance in the relevant docs and outcome-specific proof with its work item, PR, check or release. Collapsing sections does not reduce the size of a full-body read.

## Bootstrap only what execution needs

Inspect enough to determine whether:

- relevant setup is reproducible;
- repository instructions/conventions are discoverable;
- important build/test/quality/deployment commands are authoritative when applicable;
- current CI provides required gates;
- active work/dependency/release state is recoverable;
- durable architecture/operations rules live in a natural source.

Repair only gaps that materially affect execution, coordination, review, delivery, or recovery. Do not add Projects, templates, labels, ADRs, codeowners, agent instruction files, CI, or release automation merely because they are common.

Bootstrapping is complete once current work can proceed safely and a replacement contributor can recover the necessary state.

## Issues, Projects, milestones, and labels

Use the smallest native structure that improves execution. Find and reuse the existing work owner before creating another Issue.

A new work item must carry a meaningful unresolved outcome, acceptance, dependency, ownership, risk, decision, delivery, coordination or cross-session need that existing sources do not adequately preserve. Routine bounded Master work can stay in the request plus branch/PR evidence. Do not create an Issue for each file, test, phase or routine action.

Prefer one coherent work package; apply [meaningful slicing](master-cycle.md#1-choose-work-by-finished-value) rather than implementation-layer boundaries. Use [task-contract.md](task-contract.md) only when its coordination value justifies it, not as a template for every Issue.

Keep the Issue body usable by a fresh chat. Lead with the outcome, material exclusions and next unmet acceptance criterion. Include remaining dependencies, Owner decisions and gates. Link the current PR or proof where needed. Use a short checklist when criteria can be verified separately. Follow [record maintenance](#record-maintenance) when editing.

When a long-running item mixes independently closable outcomes, keep shared goals, integration acceptance and release gates on the parent. Reuse linked tasks for individual outcomes. Add a sub-issue only when it improves coordination and the project allows it. Keep unrelated additions separate.

Keep PR descriptions current: purpose, material changes, review/delivery limitations and necessary locators. Reuse native work-item/check relationships; add links only for relevant sources not readily discoverable.

When Issues overlap, consolidate at the existing owner under [record maintenance](#record-maintenance) and link related items. Consolidation alone never proves completion.

Close only when accepted completion is proved or an explicitly authorized not-planned decision applies. Merge alone is not completion when post-integration or delivery evidence remains required. Separate completed component acceptance from pending program/release gates without dropping or duplicating obligations.

### Owner-parked ideas

An Owner-stated future idea or deferred-decision item stays recoverable and inactive. Open state, ready-looking labels, elapsed time or an empty executable queue does not authorize activation. Do not implement, close, delete or reclassify it without a new explicit Owner decision.

Use an existing meaningful `type:idea` label/convention when appropriate, but preserve the Owner gate even when labels are absent or misleading. A wording or organization edit must not change that decision. Accepted dependency-blocked work may become executable through its existing gates when the dependency is satisfied; an Owner-parked idea still needs the Owner decision.

### Coordination structures

Keep labels sparse and operationally useful. Use Projects/milestones when they reduce coordination cost across substantive items/releases. Across repositories, keep one view of the outcome, dependencies and release. Keep each repository’s work items, changes, checks and write permissions separate. Avoid duplicating backlogs.

## Project navigation

If authoritative knowledge is materially fragmented, add or improve one lightweight project map/index in the most natural durable location. If no established location exists, prefer a short `README.md` section; otherwise use `docs/project-map.md`. Point to where truth lives—specification, architecture, active work, decisions, release/runbook—rather than copying status.

On GitHub, prefer native relationships and closing links to trace work, dependencies, PRs and releases. Do not maintain a parallel manager-memory archive.

## Durable decisions and agent instructions

Create an ADR/equivalent only when a lasting architectural/product/operational decision needs future rationale or constraints. Capture context, decision, important trade-offs/consequences, and status; do not use ADRs as meeting minutes.

When durable coding-agent instructions are needed and no established equivalent exists, prefer one root `AGENTS.md`; add nested files only for genuinely different subtree rules. Keep them to stable setup/commands/conventions/boundaries, never live backlog or handoff state.

## Engineering-system repair

Treat repeated management or CI friction as an engineering problem when evidence shows recurring cost. Examples include repeated duplicate discovery, repeated stale acceptance cycles caused by poor slicing, a long CI critical path, or navigation that repeatedly blocks recovery.

Fix the root mechanism with the smallest maintainable change. Do not create a recurring process-audit obligation.

When the evidenced bottleneck is CI/automation, use [engineering-quality.md](engineering-quality.md) for the optimization mechanism; governance only decides whether that repair earns current scope.

For complex local Git safety/identity inspection, `scripts/repo_preflight.py` is an optional deterministic helper; use it when its bounded read-only evidence is more reliable than ad-hoc shell inspection, not as mandatory ceremony.
