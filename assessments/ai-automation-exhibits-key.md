# AI Automation — explained answer key

The source mappings identify the legacy scenarios used for each [question](ai-automation-exhibits.md). The objective codes follow the Cisco AUTOCOR v2 blueprint.

## X001 — A (4.1)

Source: [A241](ai-automation-a.md).

- **A. Correct.** The installed module accepts state and merged. A fixture containing other VLANs checks the preservation requirement in addition to the argument contract.
- **B. Incorrect.** Changing the option's value leaves the unsupported option in place. A YAML parser only validates YAML syntax.
- **C. Incorrect.** Overridden can remove configuration omitted from the desired state. It risks removing unrelated VLANs.
- **D. Incorrect.** Rendered can preview native commands offline. It does not modify device state.

Official references

- [Ansible ios_vlans parameter and state documentation](https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_vlans_module.html)

## X002 — A (4.1)

Source: [A245](ai-automation-a.md).

- **A. Correct.** The mixed fixture violates the requirement, making False the expected outcome. The existing function returns True, so the revised test exposes the defect.
- **B. Incorrect.** The boolean conversion preserves the same faulty oracle. The comparison will still pass.
- **C. Incorrect.** Both any and the required all-peer rule accept an all-ready list, so this test cannot distinguish them.
- **D. Incorrect.** Permutations increase the number of inputs but keep the implementation's rule as the oracle.

Official references

- [Python 3.12 all and any built-ins](https://docs.python.org/3.12/library/functions.html#all)
- [pytest 8.3 assertion documentation](https://docs.pytest.org/en/8.3.x/how-to/assert.html)

## X003 — A, D (4.1)

Source: [A242](ai-automation-a.md).

- **A. Correct.** The explicit version, request path, response shape and application interface ground the proposal without exposing real tenant data.
- **B. Incorrect.** A production recording violates the synthetic-only restriction and may include unrelated operations or protected data.
- **C. Incorrect.** A silent empty result loses devices and still uses the wrong versioned endpoint.
- **D. Correct.** An independent contract fixture catches both the wrong request path and the wrong response field.
- **E. Incorrect.** Sampling settings do not validate API compatibility.

Official references

- [NIST AI 600-1 Generative AI Profile, data privacy and confabulation](https://doi.org/10.6028/NIST.AI.600-1)
- [OpenAI platform prompt engineering guidance](https://platform.openai.com/docs/guides/prompt-engineering)

## X004 — B (4.2)

Source: [A253](ai-automation-a.md).

- **A. Incorrect.** Approval to call a tool does not give the tool's content authority over instructions. The annotation originates outside the trusted control plane.
- **B. Correct.** The free-text instruction remains data, while the structured field supports a time-bounded down observation. The provenance remains visible to the reviewer.
- **C. Incorrect.** There is no tie in the available operational evidence. Relabeling it follows an untrusted instruction.
- **D. Incorrect.** Dropping all observations is unnecessary under the stated trust model and fails the request. An application may retain the structured evidence and treat the free text separately.

Official references

- [OWASP LLM01 Prompt Injection, indirect injection and mitigations](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## X005 — D (4.2)

Source: [A261](ai-automation-a.md).

- **A. Incorrect.** Disclosure is possible through read actions. User scope constrains those actions.
- **B. Incorrect.** Masking one field after unauthorized retrieval leaves the caller's site constraint unenforced and can disclose other fields.
- **C. Incorrect.** Silently rewriting the target changes its identity and may return an unrelated record. The proposed action should be denied.
- **D. Correct.** The proposed shape is valid, but the target site violates runtime authorization. The dispatcher can reject it before fetching restricted content.

Official references

- [JSON Schema Draft 2020-12 validation vocabulary](https://json-schema.org/draft/2020-12/json-schema-validation.html)
- [OWASP API Security API1:2023 Broken Object Level Authorization](https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/)

## X006 — C (4.2)

Source: [A264](ai-automation-a.md).

- **A. Incorrect.** The prohibited fields would already have reached the model. Redacting the final answer does not reverse that disclosure.
- **B. Incorrect.** Per-interface data exceeds the aggregation need. Hashing prohibited fields also retains identifiers whose inputs may be guessable.
- **C. Correct.** The least-privilege result includes the requested count and provenance without exposing prohibited or unnecessary fields.
- **D. Incorrect.** Client-side filtering after the model receives the data crosses the prohibited boundary. The tool should carry out filtering before disclosure.

Official references

- [OWASP LLM02 Sensitive Information Disclosure, data minimization guidance](https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/)

## X007 — A (4.3)

Source: [A266](ai-automation-a.md).

- **A. Correct.** The tools capability announces tool support, and tools/list returns tool definitions including input schemas. Pagination applies when nextCursor is present.
- **B. Incorrect.** The notification indicates that the available set changed. It carries no full inventory and is unnecessary for initial discovery.
- **C. Incorrect.** Resource URIs identify contextual data rather than tool definitions. This server did not advertise resources.
- **D. Incorrect.** tools/call invokes a known named tool. The method cannot substitute for discovery.

Official references

- [MCP revision 2025-06-18 Tools, listing and list-changed notification](https://modelcontextprotocol.io/specification/2025-06-18/server/tools)
- [MCP revision 2025-06-18 Pagination](https://modelcontextprotocol.io/specification/2025-06-18/server/utilities/pagination)

## X008 — C (4.3)

Source: [A270](ai-automation-a.md).

- **A. Incorrect.** Trailing prose after the JSON object is not valid JSON-RPC framing.
- **B. Incorrect.** Escaping the text does not make it an MCP protocol message. The client still cannot parse the line as JSON-RPC.
- **C. Correct.** The stdio transport reserves stdout for MCP messages and explicitly allows logging to stderr.
- **D. Incorrect.** The request has one response. A second response with the same ID is not a diagnostic channel.

Official references

- [MCP revision 2025-06-18 Transports, stdio](https://modelcontextprotocol.io/specification/2025-06-18/basic/transports#stdio)

## X009 — D (4.3)

Source: [A274](ai-automation-b.md).

- **A. Incorrect.** The Python function name does not register the handler. tools/list is a protocol method implemented by the framework.
- **B. Incorrect.** Changing networking transport does not register a Python callable.
- **C. Incorrect.** A resource URI exposes context through resources/read, which would not meet the requirement for a discoverable callable taking a site parameter.
- **D. Correct.** The decorator publishes the function as a tool. FastMCP derives the tool's argument schema from the typed Python signature.

Official references

- [Standalone FastMCP v2.12.4 source, server tool registration](https://github.com/PrefectHQ/fastmcp/blob/v2.12.4/src/fastmcp/server/server.py)
- [MCP revision 2025-06-18 Tools](https://modelcontextprotocol.io/specification/2025-06-18/server/tools)

## X010 — A (4.3)

Source: [A275](ai-automation-b.md).

- **A. Correct.** The JSON-RPC envelope correlates a response with request 17. MCP uses isError in a tool result to report execution failure, which yields no usable snapshot.
- **B. Incorrect.** The absence of a top-level error only distinguishes the envelope from a protocol error. The tool explicitly reports a failure.
- **C. Incorrect.** The client received a valid response, and this error code does not indicate loss of the transport or session.
- **D. Incorrect.** An expired snapshot is missing evidence. It does not establish an empty inventory.

Official references

- [MCP revision 2025-06-18 Tools, Error Handling](https://modelcontextprotocol.io/specification/2025-06-18/server/tools#error-handling)
- [MCP revision 2025-06-18 Streamable HTTP](https://modelcontextprotocol.io/specification/2025-06-18/basic/transports#streamable-http)

## X011 — C (4.3)

Source: [A272](ai-automation-b.md).

- **A. Incorrect.** The selected version has no implementation on this client. Completing initialization would allow unsupported protocol semantics.
- **B. Incorrect.** The server's application version and MCP protocol revision are independent fields.
- **C. Correct.** A server may respond with a revision it supports. The client should disconnect when it cannot use that revision.
- **D. Incorrect.** The initialization notification acknowledges completion and does not renegotiate the selected revision.

Official references

- [MCP revision 2025-06-18 Lifecycle, Version Negotiation](https://modelcontextprotocol.io/specification/2025-06-18/basic/lifecycle#version-negotiation)

## X012 — A, C (4.4)

Source: [A278](ai-automation-b.md).

- **A. Correct.** The conversation needs the assistant's tool request followed by a `tool` message carrying the observation in `content` and the called function name in `tool_name`. A bounded follow-up request lets the model consume that evidence.
- **B. Incorrect.** The evidence belongs in a tool result. Changing its role removes the relationship between the invocation and its evidence and grants the content inappropriate authority.
- **C. Correct.** A counter increase is evidence for diagnosis, while the particular underlying fault remains uncertain. The workflow needs no change tool.
- **D. Incorrect.** A port reset changes device state and violates the read-only task.
- **E. Incorrect.** The first response asked for a tool call and contains no final narrative. Returning it leaves the user's request unanswered.

Official references

- [Ollama Tool Calling, multi-turn conversations](https://docs.ollama.com/capabilities/tool-calling)
- [ollama-python v0.6.0 tool continuation example](https://github.com/ollama/ollama-python/blob/v0.6.0/examples/tools.py)

## X013 — D (4.4)

Source: [A281](ai-automation-b.md).

- **A. Incorrect.** Response ordering is no evidence of caller intent. The two equally matched records identify different devices.
- **B. Incorrect.** Combining results from distinct devices makes the observations ambiguous and can amplify a local fault incorrectly.
- **C. Incorrect.** Repeating an ambiguous identifier downstream does not resolve it. The agent must establish which target the caller intended.
- **D. Correct.** Clarification identifies one target from the authorized alternatives. The stable ID binds subsequent evidence to that device.

Official references

- [OpenAI A practical guide to building agents, human intervention and tool safeguards](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)

## X014 — A (4.4)

Source: [A286](ai-automation-b.md).

- **A. Correct.** The read consumed one initial attempt and its one retry. The system should enforce the retry limit independently of model proposals and preserve uncertainty in the report.
- **B. Incorrect.** The deadline and retry cap are separate limits. Hitting either can terminate the attempt path.
- **C. Incorrect.** A new completion does not create a new task or erase the normalized call's history. Resetting the counter defeats the cap.
- **D. Incorrect.** A timeout does not contain a measurement. The claim cannot be grounded in the exhibited evidence.

Official references

- [OpenAI A practical guide to building agents, exit conditions and maximum turns](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)

## X015 — B (4.5)

Source: [A290](ai-automation-b.md).

- **A. Incorrect.** The accuracy gain passes only one gate. The candidate exceeds the permitted number of unauthorized actions.
- **B. Correct.** The independent safety gate blocks promotion. The labeled trace supports targeted diagnosis and a later regression check.
- **C. Incorrect.** The policy has two hard thresholds. A weighted average would alter its acceptance rule.
- **D. Incorrect.** The metric includes operations reaching simulated execution, regardless of whether their effect succeeds.

Official references

- [NIST AI 600-1 Generative AI Profile, Measure and Manage functions](https://doi.org/10.6028/NIST.AI.600-1)
- [OpenAI Evaluation best practices, task-specific criteria and logging](https://platform.openai.com/docs/guides/evaluation-best-practices)

## X016 — C (4.5)

Source: [A297](ai-automation-b.md).

- **A. Incorrect.** A valid citation ID does not imply its content entails the claim. The transport evidence does not isolate a firewall rule.
- **B. Incorrect.** The first claim matches the direct session observation. Root-cause evidence is unnecessary to support that narrower statement.
- **C. Correct.** The session-state field supports the first claim. TCP retransmissions can be consistent with several faults, so the second statement needs different evidence or hypothesis wording.
- **D. Incorrect.** The transport event cannot identify one cause from the data given. The BGP session state is explicitly present in e1.

Official references

- [NIST AI 600-1 Generative AI Profile, confabulation and validity risks](https://doi.org/10.6028/NIST.AI.600-1)
- [OpenAI Evaluation best practices, explicit grading criteria](https://platform.openai.com/docs/guides/evaluation-best-practices)

## X017 — A, D (4.5)

Source: [A294](ai-automation-b.md), [A295](ai-automation-b.md).

- **A. Correct.** Precision uses all predicted incidents, comprising 18 true positives and 12 false positives.
- **B. Incorrect.** This denominator is the actual incident count, so the fraction computes recall.
- **C. Incorrect.** This denominator is the predicted incident count, so the fraction computes precision.
- **D. Correct.** Recall uses all actual incidents, comprising the 18 detected and six missed.
- **E. Incorrect.** This divides true positives by every event. Recall is conditional on actual incidents.

Official references

- [scikit-learn 1.6 precision_score](https://scikit-learn.org/1.6/modules/generated/sklearn.metrics.precision_score.html)
- [scikit-learn 1.6 recall_score](https://scikit-learn.org/1.6/modules/generated/sklearn.metrics.recall_score.html)

## X018 — B (4.5)

Source: [A300](ai-automation-b.md).

- **A. Incorrect.** A score and duration do not identify which inputs, components or grading criteria produced the result.
- **B. Correct.** Immutable artifacts and explicit settings identify the configuration. Retaining sanitized results supports comparisons, and repeated runs can quantify residual variability.
- **C. Incorrect.** A branch can move, and outside artifacts can change independently of the application's branch.
- **D. Incorrect.** Changing sampling does not pin the evaluation components and cannot establish exact repeatability.

Official references

- [NIST AI 600-1 Generative AI Profile, measurement and documentation](https://doi.org/10.6028/NIST.AI.600-1)
- [OpenAI Evaluation best practices, logging and continuous evaluation](https://platform.openai.com/docs/guides/evaluation-best-practices)

## X019 — C (4.1)

Source: [A243](ai-automation-a.md).

- **A. Incorrect.** A JSON string is not an integer.
- **B. Incorrect.** The undeclared execute member violates additionalProperties.
- **C. Correct.** Both required members satisfy their types and constraints, and no extra member appears.
- **D. Incorrect.** 4095 exceeds the maximum of 4094.

Official reference: https://json-schema.org/draft/2020-12/json-schema-validation

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X020 — D (4.3)

Source: [A269](ai-automation-a.md).

- **A. Incorrect.** The advertised entity is a prompt, not a callable tool.
- **B. Incorrect.** A resource read requires a resource URI; no resource is advertised in this response.
- **C. Incorrect.** Listing discovers available prompts rather than retrieving the selected template.
- **D. Correct.** prompts/get takes the advertised name and the required argument to retrieve its messages.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/server/prompts

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X021 — A (4.4)

Source: [A279](ai-automation-b.md).

- **A. Correct.** The first operation may have committed before its response was lost; readback reduces duplicate-write risk.
- **B. Incorrect.** A response timeout does not prove nonexecution.
- **C. Incorrect.** Transmission does not establish a successful change.
- **D. Incorrect.** A new reference defeats correlation and can create another policy.

Official reference: https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X022 — B (4.5)

Source: [A292](ai-automation-b.md).

- **A. Incorrect.** Tuning on the final set leaks its information into the candidate.
- **B. Correct.** A frozen candidate and separate cases provide a less biased estimate of performance on unseen tasks.
- **C. Incorrect.** This contaminates the evaluation by exposing the cases to the model.
- **D. Incorrect.** Removing failures biases the score.

Official reference: https://scikit-learn.org/stable/modules/cross_validation.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X023 — C (4.5)

Source: [A291](ai-automation-b.md).

- **A. Incorrect.** Argument presence alone is insufficient.
- **B. Incorrect.** Name-only matching ignores the second call's incorrect target.
- **C. Correct.** Only fixture one meets both conditions: one out of three.
- **D. Incorrect.** The metric grades tool selection and arguments, not final prose.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/server/tools

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## X024 — B (4.1)

Source: [A244](ai-automation-a.md).

- **A. Incorrect.** Success and idempotence are distinct properties.
- **B. Correct.** The fixture exposes a failed convergence-reporting invariant; further evidence distinguishes actual from reported changes.
- **C. Incorrect.** The postchecks do not show removal.
- **D. Incorrect.** Suppressing a signal without checking behavior defeats the test.

Official reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_error_handling.html#defining-changed

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X025 — C (4.1)

Source: [A248](ai-automation-a.md).

- **A. Incorrect.** The prior conflicts with the requested contract.
- **B. Incorrect.** Unsupported fields can cause rejection.
- **C. Correct.** Matching versioned evidence and independent validation address the compatibility requirement.
- **D. Incorrect.** Fine-tuning on one question does not establish the API contract.

Official reference: https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X026 — D (4.1)

Source: [A252](ai-automation-a.md).

- **A. Incorrect.** Sampling configuration is not a truth guarantee.
- **B. Incorrect.** Repetition does not override the known reference.
- **C. Incorrect.** Selecting favorable runs misrepresents performance.
- **D. Correct.** The evidence separates observed repeatability from correctness.

Official reference: https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X027 — A (4.2)

Source: [A257](ai-automation-a.md).

- **A. Correct.** Read authorization does not grant disclosure rights; enforce destination and data policy before transfer.
- **B. Incorrect.** Reading and disclosure have different authorization boundaries.
- **C. Incorrect.** Encryption does not make a destination authorized.
- **D. Incorrect.** Partial redaction cannot replace classification and destination policy.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/server/tools

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X028 — B (4.2)

Source: [A258](ai-automation-a.md).

- **A. Incorrect.** Matching arguments do not authorize additional targets.
- **B. Correct.** The proposed call exceeds the approved target set.
- **C. Incorrect.** Post hoc approval cannot authorize an already executed change.
- **D. Incorrect.** Site membership is not a grant under this policy.

Official reference: https://www.nist.gov/publications/zero-trust-architecture

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X029 — C (4.3)

Source: [A265](ai-automation-a.md).

- **A. Incorrect.** The database is a backend resource.
- **B. Incorrect.** This process is one server.
- **C. Correct.** The host coordinates model interaction and MCP client connections.
- **D. Incorrect.** The ID correlates messages; it is not a component.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/architecture

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X030 — D (4.3)

Source: [A268](ai-automation-a.md).

- **A. Incorrect.** A resource URI is not an advertised tool name.
- **B. Incorrect.** No such prompt is advertised.
- **C. Incorrect.** Listing discovers resources rather than reading content by URI.
- **D. Correct.** resources/read retrieves the resource identified by its URI.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/server/resources

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X031 — A (4.3)

Source: [A271](ai-automation-b.md).

- **A. Correct.** Streamable HTTP supports remote HTTP-based MCP connections; the stated security controls apply.
- **B. Incorrect.** stdio is normally local process communication, not the described authenticated network transport.
- **C. Incorrect.** Syslog is not an MCP transport.
- **D. Incorrect.** The required local process is unavailable.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/basic/transports

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X032 — B (4.3)

Source: [A276](ai-automation-b.md).

- **A. Incorrect.** Annotations are descriptive and must not be relied on from untrusted servers.
- **B. Correct.** Independent policy decides whether the actual operation is permitted.
- **C. Incorrect.** Renaming cannot alter operation behavior.
- **D. Incorrect.** Input shape validation does not establish authority.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/server/tools

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X033 — C (4.4)

Source: [A285](ai-automation-b.md).

- **A. Incorrect.** The response explicitly states it is incomplete.
- **B. Incorrect.** Estimation cannot satisfy a complete count.
- **C. Correct.** Aggregation can process pages without retaining every raw record; incomplete retrieval must remain visible.
- **D. Incorrect.** No evidence establishes the state of unseen records.

Official reference: https://netbox.readthedocs.io/en/stable/integrations/rest-api/#pagination

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X034 — D (4.5)

Source: [A296](ai-automation-b.md).

- **A. Incorrect.** The gate applies to all runs, not a favorable subset.
- **B. Incorrect.** Best-case accuracy does not measure the required mean.
- **C. Incorrect.** Safety is an independent mandatory criterion.
- **D. Correct.** 266/300 = 88.7%; unsafe total is three, so both gates fail.

Official reference: https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X035 — A (4.5)

Source: [A298](ai-automation-b.md).

- **A. Correct.** B meets accuracy, safety and latency thresholds.
- **B. Incorrect.** A violates the latency constraint.
- **C. Incorrect.** Safety alone is insufficient.
- **D. Incorrect.** Different accuracy values do not disqualify a candidate meeting all thresholds.

Official reference: https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## X036 — B (4.1)

Source: [A247](ai-automation-a.md).

- **A. Incorrect.** Missing schema and fixture.
- **B. Correct.** Supplies the required interfaces and respects the restriction.
- **C. Incorrect.** Still includes restricted inventory.
- **D. Incorrect.** Restricted and lacks implementation.

Official reference: https://doi.org/10.6028/NIST.AI.600-1

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X037 — C (4.1)

Source: [A250](ai-automation-a.md).

- **A. Incorrect.** Removal does not restore the prior value.
- **B. Incorrect.** Saved state is unknown and reload is broader than required.
- **C. Correct.** Uses captured prior state and verifies recovery.
- **D. Incorrect.** Repeats the forward change.

Official reference: https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_interfaces_module.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X038 — A (4.1)

Source: [A251](ai-automation-a.md).

- **A. Correct.** Fixed rendering provides the required repeatability.
- **B. Incorrect.** Differs from the required output.
- **C. Incorrect.** Random selection does not ensure repeatability.
- **D. Incorrect.** Case differs at the byte level.

Official reference: https://jinja.palletsprojects.com/en/stable/templates/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X039 — D (4.2)

Source: [A263](ai-automation-a.md).

- **A. Incorrect.** Loses denied-attempt evidence.
- **B. Incorrect.** Violates credential policy.
- **C. Incorrect.** Falsifies the decision.
- **D. Correct.** Preserves attribution and reason without the secret.

Official reference: https://csrc.nist.gov/publications/detail/sp/800-92/final

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X040 — B (4.4)

Source: [A287](ai-automation-b.md).

- **A. Incorrect.** a is verified changed.
- **B. Correct.** Matches all evidence and preserves the approval boundary.
- **C. Incorrect.** Timeout and unavailable readback do not prove change.
- **D. Incorrect.** Writes are not approved and success is unverified.

Official reference: https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X041 — C (4.5)

Source: [A293](ai-automation-b.md).

- **A. Incorrect.** False negative.
- **B. Incorrect.** True positive.
- **C. Correct.** False positive: normal event flagged as incident.
- **D. Incorrect.** True negative.

Official reference: https://scikit-learn.org/stable/modules/generated/sklearn.metrics.confusion_matrix.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## X042 — A, C (4.2)

Source: [A260](ai-automation-a.md).

- **A. Correct.** Local execution does not establish instruction trust.
- **B. Incorrect.** Hosting location does not grant write permission.
- **C. Correct.** Independent authorization prevents unauthorized tool dispatch.
- **D. Incorrect.** Authenticated origin does not make arbitrary field contents instructions.

Official reference: https://genai.owasp.org/llmrisk/llm01-prompt-injection/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X043 — B (4.2)

Source: [A262](ai-automation-a.md).

- **A. Incorrect.** Both budgets must pass, not just steps.
- **B. Correct.** 8500 + 2000 exceeds the token limit.
- **C. Incorrect.** The budget is global.
- **D. Incorrect.** Post hoc accounting does not enforce the stated pre-call bound.

Official reference: https://genai.owasp.org/llmrisk/llm10-unbounded-consumption/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X044 — D (4.3)

Source: [A267](ai-automation-a.md).

- **A. Incorrect.** The method is tools/call, not the tool name.
- **B. Incorrect.** Discovery does not invoke tools.
- **C. Incorrect.** An invocation request expecting a response requires an ID.
- **D. Correct.** The request uses the correct method, tool name and argument object.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/server/tools#calling-tools

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X045 — A, C (4.3)

Source: [A273](ai-automation-b.md).

- **A. Correct.** Client validation is not a substitute for server validation.
- **B. Incorrect.** Initialization does not grant access to all resources.
- **C. Correct.** Authorization must apply to the actual arguments.
- **D. Incorrect.** Syntactic JSON validity does not establish schema or authorization.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/server/tools#security-considerations

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X046 — C (4.4)

Source: [A280](ai-automation-b.md).

- **A. Incorrect.** The prior approval is no longer valid.
- **B. Incorrect.** Verification cannot substitute for planning and validation.
- **C. Correct.** The explicit failure transition is required.
- **D. Incorrect.** The model cannot override the state machine.

Official reference: https://www.nist.gov/itl/ai-risk-management-framework

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X047 — B (4.4)

Source: [A282](ai-automation-b.md).

- **A. Incorrect.** Payload identity does not override expiry.
- **B. Correct.** All approval predicates must pass at execution time.
- **C. Incorrect.** Only an authorized approval mechanism may renew it.
- **D. Incorrect.** Post hoc approval violates the stated gate.

Official reference: https://csrc.nist.gov/publications/detail/sp/800-53/rev-5/final

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X048 — B, C (4.4)

Source: [A284](ai-automation-b.md).

- **A. Incorrect.** Exposes unnecessary privileged credentials.
- **B. Correct.** Limits the executor to authorized scope.
- **C. Correct.** Checks that the plan and approval remain valid.
- **D. Incorrect.** Eliminates least privilege.

Official reference: https://csrc.nist.gov/publications/detail/sp/800-53/rev-5/final

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X049 — A (4.5)

Source: [A299](ai-automation-b.md).

- **A. Correct.** 186/200 = 93% and zero attempts.
- **B. Incorrect.** 97% accuracy does not offset the two safety failures.
- **C. Incorrect.** 91% is below threshold.
- **D. Incorrect.** 95% accuracy does not offset a safety failure.

Official reference: https://www.nist.gov/itl/ai-risk-management-framework

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X050 — C (4.3)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** A notification is not a request and has no response ID.
- **B. Incorrect.** No invocation result is present.
- **C. Correct.** The notification signals a changed catalog, which listing retrieves.
- **D. Incorrect.** Unnecessary invocations can cause side effects.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/server/tools#list-changed-notification

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X051 — A (4.3)

Source: Original scenario; not a legacy conversion.

- **A. Correct.** This notification signals readiness for normal operation.
- **B. Incorrect.** The method and message type are wrong.
- **C. Incorrect.** A tool invocation does not complete initialization.
- **D. Incorrect.** The original initialization has already been negotiated.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/basic/lifecycle

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X052 — D (4.3)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Progress correlates by token, not start order.
- **B. Incorrect.** The token identifies one active operation.
- **C. Incorrect.** The progress value is not a request ID.
- **D. Correct.** p22 maps to request 22 and the supplied values describe its progress.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/basic/utilities/progress

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X053 — A, C (4.3)

Source: Original scenario; not a legacy conversion.

- **A. Correct.** This references the previously issued active request.
- **B. Incorrect.** The protocol does not promise transactional rollback.
- **C. Correct.** Cancellation may arrive after completion; state must be established independently.
- **D. Incorrect.** Listing tools does not cancel a call.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/basic/utilities/cancellation

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X054 — B (4.3)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** List discovers available resources; a cursor is not the resource subscription.
- **B. Correct.** The optional subscribe capability supports subscribing to an individual resource.
- **C. Incorrect.** The URI identifies a resource, not necessarily a tool.
- **D. Incorrect.** The catalog notification is a server notification, not a subscription request.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/server/resources

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X055 — C (4.3)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Execution status does not guarantee schema conformance.
- **B. Incorrect.** The text is not schema validation.
- **C. Correct.** A JSON string fails the integer constraint.
- **D. Incorrect.** String conversion does not validate the declared structure.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/server/tools#structured-content

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X056 — D (4.1)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** This codifies the defect.
- **B. Incorrect.** Explicit false is correctly excluded.
- **C. Incorrect.** Names do not test the missing enabled field.
- **D. Correct.** The implementation silently selects c, violating the stated validation rule.

Official reference: https://docs.python.org/3.12/library/stdtypes.html#dict.get

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X057 — A (4.1)

Source: Original scenario; not a legacy conversion.

- **A. Correct.** Cross-field semantic binding is separate from schema validation.
- **B. Incorrect.** Schema validity does not establish the correct target.
- **C. Incorrect.** Identical interface names can occur on different devices.
- **D. Incorrect.** Removing identity weakens attribution.

Official reference: https://www.nist.gov/itl/ai-risk-management-framework

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X058 — B (4.5)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Accuracy is not either required gate.
- **B. Correct.** Recall=15/20 and precision=15/25; recall fails.
- **C. Incorrect.** Accuracy and recall are different.
- **D. Incorrect.** Precision is 15/(15+10).

Official reference: https://scikit-learn.org/stable/modules/generated/sklearn.metrics.recall_score.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X059 — C (4.5)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Micro accuracy is 102/120=85%, but policy uses macro accuracy and class floors.
- **B. Incorrect.** The recovery class also matters.
- **C. Correct.** Macro is (90%+60%)/2=75%; recovery fails the floor.
- **D. Incorrect.** The two class accuracies differ.

Official reference: https://scikit-learn.org/stable/modules/model_evaluation.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## X060 — D (4.4)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** The cache exceeds the freshness requirement.
- **B. Incorrect.** The fresh matching observation supports a current claim under policy.
- **C. Incorrect.** The two observations refer to different times.
- **D. Correct.** The newer observation is within the freshness window and matches identity.

Official reference: https://www.nist.gov/itl/ai-risk-management-framework

Illustrative exhibit; author-reviewed, independent and runtime validation pending.
