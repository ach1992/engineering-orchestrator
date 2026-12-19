# Machine Relay Transport

A **MachineRelay** is a manual transfer through a person. Use only for the [manual route](../SKILL.md#sending-work-and-results). The role defines the content.

Render one complete fenced copy block using the domain template. Before sending, verify:

1. the complete domain payload and required identities are present; the receiver needs no surrounding prose;
2. prompts carry exact task identity and authority. Use the receiver's installed Skill contracts directly when adequate, without routine version pins or repeated result instructions; supply a revision-specific guidance locator only when needed. Link receiver-accessible current work contracts and evidence instead of repeating them or conclusions the receiver must establish independently. Inline required guidance, contract content and necessary decisions, constraints, risks or access gaps missing/ambiguous at those sources; otherwise include brief facts only when clearly cheaper to convey than retrieve;
3. relay prose is English unless the user explicitly requests another language for the relay itself; keep conversation-level preferences and current-user-only explanation outside. Pass explicit downstream relay-language requirements in prompts; preserve exact repository/object/SHA/decision literals unless safety requires redaction;
4. the outer fence safely contains embedded fences.

Do not send until all checks pass. Transport never weakens domain authority, safety, evidence, review, integration, or release rules.
