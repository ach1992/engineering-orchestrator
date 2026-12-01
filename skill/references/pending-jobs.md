# Pending Jobs

Follow jobs within your assignment. Master owns delivery continuation; a read-only Reviewer may inspect/await relevant evidence, not repair or advance delivery. Pending evidence is not a pass.

Pending checks, deployments, and external jobs block only dependent work. Do useful independent work first. Reuse the run identity while it progresses. On drift, a stall, or before relying on a terminal result, confirm the target's current revision, required checks, and run attempt. Reuse an observation that already proves this binding.

| Observation | Next action |
|---|---|
| Pending | Keep the task active with a supported watch, confirmed event-based resume, or spaced authoritative reads. If an interval expires or a read still shows pending, wait and check again while progress is plausible. Pace reads by expected duration, provider hints, and runtime limits. |
| Superseded or finished | Follow the replacement run when superseded. On current success take the next authorized action. On current failure [diagnose or repair within scope](review-integration.md#3-validation-and-ci). Respect applicable review, integration, and release approvals. |
| Stalled, missing, or gated | Diagnose the missing trigger, stall, or approval. Hand back only when human action is necessary or [available alternatives](execution-evidence.md#capability-selection) leave no reasonable continuation. Give the job identity, last state, blocker, and exact resume condition. Claim background follow-up only after runtime confirmation. |
