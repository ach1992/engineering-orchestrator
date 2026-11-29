# Machine Relay Transport

Load only for a **MachineRelay** intended for another agent/chat. Domain references own payload semantics; this file owns transport.

Render one complete fenced copy block using the domain template. Before sending, verify:

1. the complete domain payload and required identities are present; the receiver needs no surrounding prose;
2. prompts carry exact task identity and authority. Link precise, receiver-accessible current guidance, contracts and evidence instead of repeating their contents or conclusions the receiver must establish independently. Inline necessary decisions, constraints, risks, access gaps or other context missing/ambiguous at those sources; otherwise include brief facts only when clearly cheaper to convey than retrieve;
3. relay prose is English unless the user explicitly requests another language for the relay itself; keep current-user-only explanation and conversation-level preferences outside; preserve exact repository/object/SHA/decision literals unless safety requires redaction;
4. the outer fence safely contains embedded fences.

Do not send until all checks pass. Transport never weakens domain authority, safety, evidence, review, integration, or release rules.
