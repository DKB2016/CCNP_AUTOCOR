# Batch 15 — explained key

Author review only; no independent or live acceptance.

## X004

**Answer: B** · Objectives 4.2

Source: [A253](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Incorrect.** Approval to call a tool does not give the tool's content authority over instructions. The annotation originates outside the trusted control plane.
- **B. Correct.** The free-text instruction remains data, while the structured field supports a time-bounded down observation. The provenance remains visible to the reviewer.
- **C. Incorrect.** There is no tie in the available operational evidence. Relabeling it follows an untrusted instruction.
- **D. Incorrect.** Dropping all observations is unnecessary under the stated trust model and fails the request. An application may retain the structured evidence and treat the free text separately.

Official references

- [OWASP LLM01 Prompt Injection, indirect injection and mitigations](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

---

## X005

**Answer: D** · Objectives 4.2

Source: [A261](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Incorrect.** Disclosure is possible through read actions. User scope constrains those actions.
- **B. Incorrect.** Masking one field after unauthorized retrieval leaves the caller's site constraint unenforced and can disclose other fields.
- **C. Incorrect.** Silently rewriting the target changes its identity and may return an unrelated record. The proposed action should be denied.
- **D. Correct.** The proposed shape is valid, but the target site violates runtime authorization. The dispatcher can reject it before fetching restricted content.

Official references

- [JSON Schema Draft 2020-12 validation vocabulary](https://json-schema.org/draft/2020-12/json-schema-validation.html)
- [OWASP API Security API1:2023 Broken Object Level Authorization](https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/)

---

## X006

**Answer: C** · Objectives 4.2

Source: [A264](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Incorrect.** The prohibited fields would already have reached the model. Redacting the final answer does not reverse that disclosure.
- **B. Incorrect.** Per-interface data exceeds the aggregation need. Hashing prohibited fields also retains identifiers whose inputs may be guessable.
- **C. Correct.** The least-privilege result includes the requested count and provenance without exposing prohibited or unnecessary fields.
- **D. Incorrect.** Client-side filtering after the model receives the data crosses the prohibited boundary. The tool should carry out filtering before disclosure.

Official references

- [OWASP LLM02 Sensitive Information Disclosure, data minimization guidance](https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/)

---

## X007

**Answer: A** · Objectives 4.3

Source: [A266](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Correct.** The tools capability announces tool support, and tools/list returns tool definitions including input schemas. Pagination applies when nextCursor is present.
- **B. Incorrect.** The notification indicates that the available set changed. It carries no full inventory and is unnecessary for initial discovery.
- **C. Incorrect.** Resource URIs identify contextual data rather than tool definitions. This server did not advertise resources.
- **D. Incorrect.** tools/call invokes a known named tool. The method cannot substitute for discovery.

Official references

- [MCP revision 2025-06-18 Tools, listing and list-changed notification](https://modelcontextprotocol.io/specification/2025-06-18/server/tools)
- [MCP revision 2025-06-18 Pagination](https://modelcontextprotocol.io/specification/2025-06-18/server/utilities/pagination)

---

## X008

**Answer: C** · Objectives 4.3

Source: [A270](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Incorrect.** Trailing prose after the JSON object is not valid JSON-RPC framing.
- **B. Incorrect.** Escaping the text does not make it an MCP protocol message. The client still cannot parse the line as JSON-RPC.
- **C. Correct.** The stdio transport reserves stdout for MCP messages and explicitly allows logging to stderr.
- **D. Incorrect.** The request has one response. A second response with the same ID is not a diagnostic channel.

Official references

- [MCP revision 2025-06-18 Transports, stdio](https://modelcontextprotocol.io/specification/2025-06-18/basic/transports#stdio)

---

## X009

**Answer: D** · Objectives 4.3

Source: [A274](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Incorrect.** The Python function name does not register the handler. tools/list is a protocol method implemented by the framework.
- **B. Incorrect.** Changing networking transport does not register a Python callable.
- **C. Incorrect.** A resource URI exposes context through resources/read, which would not meet the requirement for a discoverable callable taking a site parameter.
- **D. Correct.** The decorator publishes the function as a tool. FastMCP derives the tool's argument schema from the typed Python signature.

Official references

- [Standalone FastMCP v2.12.4 source, server tool registration](https://github.com/PrefectHQ/fastmcp/blob/v2.12.4/src/fastmcp/server/server.py)
- [MCP revision 2025-06-18 Tools](https://modelcontextprotocol.io/specification/2025-06-18/server/tools)

---

## X010

**Answer: A** · Objectives 4.3

Source: [A275](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Correct.** The JSON-RPC envelope correlates a response with request 17. MCP uses isError in a tool result to report execution failure, which yields no usable snapshot.
- **B. Incorrect.** The absence of a top-level error only distinguishes the envelope from a protocol error. The tool explicitly reports a failure.
- **C. Incorrect.** The client received a valid response, and this error code does not indicate loss of the transport or session.
- **D. Incorrect.** An expired snapshot is missing evidence. It does not establish an empty inventory.

Official references

- [MCP revision 2025-06-18 Tools, Error Handling](https://modelcontextprotocol.io/specification/2025-06-18/server/tools#error-handling)
- [MCP revision 2025-06-18 Streamable HTTP](https://modelcontextprotocol.io/specification/2025-06-18/basic/transports#streamable-http)

---

## X011

**Answer: C** · Objectives 4.3

Source: [A272](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Incorrect.** The selected version has no implementation on this client. Completing initialization would allow unsupported protocol semantics.
- **B. Incorrect.** The server's application version and MCP protocol revision are independent fields.
- **C. Correct.** A server may respond with a revision it supports. The client should disconnect when it cannot use that revision.
- **D. Incorrect.** The initialization notification acknowledges completion and does not renegotiate the selected revision.

Official references

- [MCP revision 2025-06-18 Lifecycle, Version Negotiation](https://modelcontextprotocol.io/specification/2025-06-18/basic/lifecycle#version-negotiation)

---

## X012

**Answer: A, C** · Objectives 4.4

Source: [A278](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Correct.** The conversation needs the assistant's tool request followed by a `tool` message carrying the observation in `content` and the called function name in `tool_name`. A bounded follow-up request lets the model consume that evidence.
- **B. Incorrect.** The evidence belongs in a tool result. Changing its role removes the relationship between the invocation and its evidence and grants the content inappropriate authority.
- **C. Correct.** A counter increase is evidence for diagnosis, while the particular underlying fault remains uncertain. The workflow needs no change tool.
- **D. Incorrect.** A port reset changes device state and violates the read-only task.
- **E. Incorrect.** The first response asked for a tool call and contains no final narrative. Returning it leaves the user's request unanswered.

Official references

- [Ollama Tool Calling, multi-turn conversations](https://docs.ollama.com/capabilities/tool-calling)
- [ollama-python v0.6.0 tool continuation example](https://github.com/ollama/ollama-python/blob/v0.6.0/examples/tools.py)

---

