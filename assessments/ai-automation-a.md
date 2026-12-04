# AI in Automation Practice Bank A

Original short-answer scenarios, not actual Cisco exam items. One point per correct explanation; review missed objectives.

| ID | Objective | Question | Explained answer |
|---|---|---|---|
| A241 | 4.1 | An LLM generates an Ansible task with a nonexistent module option. How verify? | Check installed ansible-doc and versioned documentation, then syntax and behavior tests. |
| A242 | 4.1 | What context improves generated network code? | Platform, software version, intended state, supported APIs, constraints and sanitized examples. |
| A243 | 4.1 | Why request structured output rather than free-form CLI? | A schema enables deterministic validation and separates proposals from execution. |
| A244 | 4.1 | A generated playbook always reports changed. What test? | Run twice against controlled state and assert the second run converges without changes. |
| A245 | 4.1 | How use AI to generate tests without circular verification? | Derive independent expected behavior from requirements and add human-reviewed negative cases. |
| A246 | 4.1 | A model proposes a deprecated API. What evidence decides? | Target-version API documentation and controlled compatibility tests. |
| A247 | 4.1 | Why provide minimal relevant code context instead of an entire repository? | Reduce irrelevant context, cost and exposure of secrets while preserving necessary interfaces. |
| A248 | 4.1 | What is retrieval-augmented generation useful for? | Supplying relevant external evidence at inference time; retrieved content still needs verification. |
| A249 | 4.1 | A model explains an error confidently without logs. What request? | Evidence-backed hypotheses, missing data and specific diagnostic checks. |
| A250 | 4.1 | Why require a generated change to include rollback assumptions? | Recovery depends on prior state and platform behavior; review feasibility before approval. |
| A251 | 4.1 | How compare AI-generated code with a deterministic template? | Assess correctness, maintainability, repeatability and tests; use deterministic rendering for stable known transformations. |
| A252 | 4.1 | What does low temperature guarantee about correctness? | Nothing; it may reduce variation but cannot establish factual accuracy. |
| A253 | 4.2 | A device banner tells an agent to ignore policy. What is it? | Indirect prompt injection; treat device output as untrusted data. |
| A254 | 4.2 | Why must authorization be enforced outside the model? | Model instructions are not a reliable security boundary; deterministic policy must check every action. |
| A255 | 4.2 | An agent has read-only and write tools. How reduce blast radius? | Expose only necessary tools, scope credentials and require explicit approval for writes. |
| A256 | 4.2 | A retrieved document contains a real API key. What do? | Avoid transmitting or reproducing it, restrict access and follow secret rotation procedures. |
| A257 | 4.2 | What is data exfiltration through tool calls? | Sending protected information to an unauthorized destination; enforce destination and data policies. |
| A258 | 4.2 | A user approves a VLAN change on one device. Can agent expand scope? | No; approval must bind exact targets and operation, with new approval for expansion. |
| A259 | 4.2 | Why sanitize telemetry before sending it to an external model? | It may expose topology, identities or secrets; follow classification and data-handling rules. |
| A260 | 4.2 | Can a local model eliminate prompt injection? | No; local hosting changes data exposure but untrusted instructions and unsafe tool use remain risks. |
| A261 | 4.2 | A model returns valid JSON requesting an unauthorized operation. Execute? | No; schema validity is distinct from authorization. |
| A262 | 4.2 | How prevent unbounded agent loops from consuming resources? | Set step, time, token and tool-call budgets and terminate safely. |
| A263 | 4.2 | Why audit denied tool requests as well as allowed ones? | Denials reveal attempted policy violations and support incident investigation. |
| A264 | 4.2 | A tool returns sensitive data to an agent that only needs a count. What design? | Return the minimum necessary aggregate and enforce access at the tool boundary. |
| A265 | 4.3 | What is the role of an MCP host? | It manages model interaction and client connections to MCP servers. |
| A266 | 4.3 | How does an MCP client discover server tools? | Through tools/list after protocol initialization and capability negotiation. |
| A267 | 4.3 | What does tools/call do? | Invokes a named server tool with arguments according to its schema. |
| A268 | 4.3 | Distinguish MCP resources from tools. | Resources expose contextual data; tools perform callable operations. |
| A269 | 4.3 | What is an MCP prompt? | A server-provided reusable prompt template, not an authorization mechanism. |
| A270 | 4.3 | Why keep stdout clean in a stdio MCP server? | Protocol messages use stdout; send diagnostics to stderr to avoid corrupting the stream. |
