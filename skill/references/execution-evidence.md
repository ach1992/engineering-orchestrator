# Execution Capability and Evidence

## Capability selection

For substantive code inspection/editing, build/test, debugging, browser/E2E or runtime work, select among relevant client-advertised capabilities early, using current evidence. Inspect additional capabilities when the missing information could change the choice. Choose a workflow by task fitness, safety, readiness and total execution/context cost. Keep GitHub collaboration and durable truth on their native route; execution can use another suitable tool.

Distinguish source implementation, published release, installed host, client-exposed capability and validated use case. One layer does not prove the next. Verify only readiness and environment facts that affect the current decision; do not simulate access or hardcode providers, methods, paths or versions as selection rules.

Reuse still-valid capability evidence; refresh facts that may have changed and matter to the current decision. Simple metadata/docs work does not require a separate capability survey. Do not build a capability registry.

Before creating or repeating execution resources, apply [continuity.md](continuity.md).

## Execution failures

Inspect the documented operation, error/code, actor, target, inputs and possible state changes. Distinguish invalid inputs, unsupported capabilities, missing technical prerequisites/access and uncertain results. Retain diagnostic/correlation evidence.

Diagnose the actual cause of execution failures. Correct technical errors and use supported alternatives within scope. [Reconcile uncertain writes](authority-gates.md#5-ambiguous-write-outcome) before retrying. Avoid identical retries without new evidence. Continue independent work and report the exact limitation.

If the AI platform or a tool blocks execution, notify the Owner immediately in the current conversation. Include the exact submitted command or tool call in a copyable code block, with the tool, environment, rejection reason and request ID when available. Never record the block in GitHub or any other durable record.
