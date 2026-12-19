# Pending Jobs

Follow jobs within your assignment. Master owns delivery continuation; a read-only Reviewer may inspect/await relevant evidence, not repair or advance delivery. Pending evidence is not a pass.

For delegated work, match the result to the active task, session, attempt and candidate. Use the returned session ID. Never invent one or send a new task as a status check. A launch receipt, idle session, successful process exit or cancellation request alone cannot prove completion, acceptance or a stop. Check the actual result and any surviving work. A late report from an earlier assignment cannot replace current evidence.

Pending checks, deployments, and external jobs block only dependent work. Do useful independent work first. Reuse the run identity while it progresses. On drift, a stall, or before relying on a terminal result, confirm the target's current revision, required checks, and run attempt. Reuse an observation that already proves this binding.

Keep the exact job ID, including leading zeros. A successful status read or the end of available logs can coexist with running or failed work. Check the underlying run, required stages and exit evidence. For missing output, follow the returned continuation for the same attempt, stage and stream. Identify gaps caused by truncation or expiry.

| Observation | Next action |
|---|---|
| Pending | Prefer supported wait or confirmed event-based resume. Use spaced authoritative reads when needed and allowed. If an interval expires or a read still shows pending, wait and check again while progress is plausible. Pace reads by expected duration, provider hints, and runtime limits. |
| Superseded or finished | Follow the replacement run when superseded. On current success take the next authorized action. On current failure [diagnose or repair within scope](review-integration.md#3-validation-and-ci). Respect applicable review, integration, and release approvals. |
| Stalled, missing, or gated | Diagnose the missing trigger, stall, or approval. Hand back only when human action is necessary or [available alternatives](execution-evidence.md#capability-selection) leave no reasonable continuation. Give the job identity, last state, blocker, and exact resume condition. Claim background follow-up only after runtime confirmation. |
