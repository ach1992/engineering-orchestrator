# Independent Review

Review the effective target-to-candidate change against current acceptance, correctness, risk, validation and integration readiness. Apply the [Review standard](review-integration.md#2-review-standard). Stay read-only except for specifically authorized actions. Return findings to the Master for reconciliation and author fixes.

Use a fresh independent context without the author's conversation or conclusions. Anyone who helped implement the change cannot independently review it. Switching agents or models inside the author's session does not create independence.

For a material rule change, trace a small supported case when it helps resolve uncertainty. Include any discrepancy in the finding's evidence.

## Dispatch

Master checks [current PR provenance](review-integration.md#pr-provenance) when applicable. Prefer one independent review of a stable candidate. Keep development feedback in the implementation loop. Explicitly request an independent reviewer through an authorized native or connected route. If unavailable, use a separate chat or human via [manual transfer](relay-transport.md) when possible. If none is available, report the unmet gate.

If tests miss a material rule or a finding conflicts with the verdict, the Master includes this question in the assignment or reassessment. Let the reviewer choose the case independently.

> Choose an input that could expose a mistake. What does acceptance require, and what does the candidate actually produce? Show that comparison before giving your verdict.

Send this envelope and the [Result](#result) contract via the [available route](../SKILL.md#sending-work-and-results). Include material concerns, gaps and accessible evidence locators. Integration-only checks need not block a verdict.

```text
# INDEPENDENT REVIEW
Skill: engineering-orchestrator

Repository: <exact repository>
Integration Target/Base: <branch + current sha>
Candidate: <exact sha> (PR <url/number if applicable>)
Work item / acceptance: <identity + current revision when persisted, or concise criteria>
Reviewer authority: READ_ONLY <plus exact authorized exception, if any>
```

If required Skill guidance, the Result contract, or its dependencies are unavailable to the receiver, inline only the missing review instructions, Result fields/verdict rules, the [Review standard](review-integration.md#2-review-standard)'s finding classifications and evidence standard, and any manual copy requirements. For security-sensitive review, prefer authoritative source/diff, existing tests, current CI/log/artifact evidence, and safe read-only inspection. Do not generate or execute novel adversarial probes solely to demonstrate assurance.

For remediation, the same independent reviewer may reassess the new candidate. Add the prior reviewed candidate and a reachable locator to its findings (inline necessary inaccessible findings) so the reviewer can focus on the exact delta and affected interactions.

## Result

Once the review is complete, emit the result even if integration-only checks are pending. If the verdict depends on pending checks, [follow them](pending-jobs.md) to current terminal evidence or a real blocker.

Return the result directly to the sender when connected. Use [relay transport](relay-transport.md) only for a manual result. Preserve this information on either route.

```text
# INDEPENDENT REVIEW RESULT

Completion: COMPLETE | INCOMPLETE
Verdict: APPROVE | CHANGES_REQUIRED | NO_VERDICT

Envelope:
- Repository:
- Integration Target/Base:
- Candidate:
- Pull Request: <url/number or none>
- Work item/acceptance: <identity + current revision when persisted, or concise criteria>

Findings:
- BLOCKER | REQUIRED | OPTIONAL — <evidence-backed finding>
  Evidence: <file/diff/check/current source>
  Impact: <why it matters>
  Action: <smallest required fix, or optional recommendation>
  Verification: <how resolution can be proved>

Residual risk:
- <none or material residual risk not already represented by a finding>

Limitations:
- <none or exact missing evidence/access>
```

Treat unexamined essential evidence as missing. Classify a proven acceptance violation as `REQUIRED` or `BLOCKER` even when tests pass, coverage is missing or a finding calls it optional.

| Essential evidence complete | Any unmet criterion or mandatory finding | Completion / Verdict |
|---|---|---|
| No | Either | `INCOMPLETE / NO_VERDICT` |
| Yes | Yes | `COMPLETE / CHANGES_REQUIRED` |
| Yes | No | `COMPLETE / APPROVE` |

Retain every confirmed finding even in an incomplete review. Identify what remains unverified under Limitations. Give each mandatory finding a concrete repair and verification path. Write `None.` when there are no findings.

## Master reconciliation

Verify reviewer identity and independence, candidate, target and current acceptance. Check each finding against current authoritative evidence. Compare the verdict with the [decision table](#result) using actual review coverage and the behavior described in the findings.

If the verdict conflicts with the evidence or a mandatory finding lacks support, hold acceptance and request independent reassessment of that discrepancy. Do not expand scope for a recommendation or bypass an unresolved review gate.

On candidate, target or acceptance changes, [check review freshness](review-integration.md#1-review-the-exact-candidate). A changed candidate needs a new verdict whenever independent approval is still required.

Formatting defects in a received result may be normalized only when the semantics/identity are unambiguous. Never normalize missing evidence into approval.
