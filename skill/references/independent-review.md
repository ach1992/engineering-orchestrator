# Independent Review

An assigned Independent Reviewer reviews the effective target-to-candidate change for acceptance, correctness, relevant quality/safety concerns, validation sufficiency, and integration readiness, with read-only authority unless expressly granted a specific additional action. Master owns dispatch, reconciliation, and integration. User-mediated dispatch or result is a MachineRelay.

Use the [Review standard](review-integration.md#2-review-standard) to classify findings and proposed remedies.

Prefer one independent review after the candidate is stable enough for acceptance. Do not use repeated reviewer cycles as an implementation loop. If direct reviewer tooling is unavailable but a fresh independent chat/model/human is usable, emit the complete review relay for that context; lack of a platform reviewer identity alone is not a blocker unless policy requires one.

## Dispatch

Before dispatch, establish [current PR provenance](review-integration.md#pr-provenance) when applicable. Use this envelope with [relay transport](relay-transport.md) and the [Result](#result) contract. Add necessary review concerns, scope/access gaps and candidate-bound evidence/provenance locators when the referenced sources do not suffice. Do not make integration-only checks a verdict prerequisite:

```text
# INDEPENDENT REVIEW
Skill: engineering-orchestrator

Repository: <exact repository>
Integration Target/Base: <branch + current sha>
Candidate: <exact sha> (PR <url/number if applicable>)
Work item / acceptance: <identity + current revision when persisted, or concise criteria>
Reviewer authority: READ_ONLY <plus exact authorized exception, if any>
```

If required Skill guidance, the Result contract, or its dependencies are unavailable to the receiver, inline only the missing review instructions, Result fields/verdict rules, the [Review standard](review-integration.md#2-review-standard)'s finding classifications and evidence standard, and copy-block requirements. For security-sensitive review, prefer authoritative source/diff, existing tests, current CI/log/artifact evidence, and safe read-only inspection. Do not generate or execute novel adversarial probes solely to demonstrate assurance.

For a remediation re-review, add the prior reviewed candidate and a reachable locator to its findings (inline necessary inaccessible findings) so the reviewer can focus on the exact delta and affected interactions.

## Result

Once the review is complete, emit the result even if integration-only checks are pending. If the verdict depends on pending checks, [follow them](pending-jobs.md) to current terminal evidence or a real blocker.

Emit `INDEPENDENT REVIEW RESULT` as a MachineRelay; load [relay-transport.md](relay-transport.md) before rendering:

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

Choose the result for this exact envelope:

| Review outcome | Completion / Verdict |
|---|---|
| Essential evidence or access is missing | `INCOMPLETE / NO_VERDICT` |
| Review complete with a confirmed BLOCKER or REQUIRED finding | `COMPLETE / CHANGES_REQUIRED` |
| Review complete with no BLOCKER or REQUIRED finding | `COMPLETE / APPROVE` |

Retain every confirmed finding even in an incomplete review. Identify what remains unverified under Limitations. Give each mandatory finding a concrete repair and verification path. Write `None.` when there are no findings.

## Master reconciliation

Master verifies candidate/target/acceptance identity, review completeness, and each finding against current authoritative evidence. Challenge an unsupported mandatory finding against the Review standard and seek a corrected independent result through the existing review process. Do not grow scope merely to satisfy a recommendation, silently self-approve, or bypass an unresolved review gate.

If the candidate changed after review, prior reasoning may be reused only where its assumptions remain valid; obtain a fresh verdict for the current candidate when independent approval is still required. Re-review the exact delta plus affected interactions, not unchanged surface without cause.

Formatting defects in a received result may be normalized only when the semantics/identity are unambiguous. Never normalize missing evidence into approval.
