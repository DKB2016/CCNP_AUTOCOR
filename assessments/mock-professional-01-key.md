# AUTOCOR v2 professional practice mock 01 — explained key

**100 items | 120-minute simulation | maximum score 100**

## Scoring

One point for an exact match to the keyed set of letters (order does not matter); no partial credit. Missing, extra, invalid or unanswered selections earn zero. Overall percentage = correct / 100 × 100. Domain percentage = correct in domain / domain total × 100. Domain is the first objective code in each item heading.

| Domain | Available points | Your points | Your percentage |
|---|---:|---:|---:|
| 1 Network Automation | 30 | | |
| 2 Infrastructure as Code | 30 | | |
| 3 Operations | 20 | | |
| 4 AI Automation | 20 | | |
| Overall | 100 | | |

Review every incorrect item against the option-level explanations and references. This score is for practice only, not a Cisco scaled score or a guarantee of exam readiness. Original bank scenarios and their version assumptions are preserved. Answer order is independently permuted and remapped with its rationale; author-level source review is inherited, not independent/live certification. Source links permit further study after scoring.

## M01-001 — D (2.4)

Bank source: [Z105](study-infrastructure-as-code.md#z105) · [original rationale](study-infrastructure-as-code.md#z105)

Source: [A136](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Renaming does not reset state.
- **B. Incorrect.** Stop does not wipe persistent state.
- **C. Incorrect.** Restart can retain state.
- **D. Correct.** Wipe resets node state; the scenario authorizes destructive reset.

Official reference: https://developer.cisco.com/docs/modeling-labs/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-002 — D (1.2)

Bank source: [Z082](study-network-automation.md#z082) · [original rationale](study-network-automation.md#z082)

Source: Original scenario based on the documented provider schema and OSPF packet checks.

- **A. Incorrect.** IOS XE process numbers identify local processes. The area mismatch would persist even with identical local process numbers.
- **B. Incorrect.** Terraform convergence confirms the configured value, which is the wrong area for this link. Adjacency is separate operational evidence.
- **C. Incorrect.** Cost influences routing calculations. It does not correct the area ID in the OSPF packet header.
- **D. Correct.** OSPF packets include an area ID, and both ends of this normal transit link must use the same area. The local resource can select area 0 without changing process 40 or editing the peer.

Official references

- [Cisco IOS XE provider v1.2.0 interface OSPF resource](https://github.com/CiscoDevNet/terraform-provider-iosxe/blob/v1.2.0/docs/resources/interface_ospf.md)
- [RFC 2328 §8.2, OSPF area checks on received packets](https://www.rfc-editor.org/rfc/rfc2328.html#section-8.2)

## M01-003 — A, E (1.2)

Bank source: [Z081](study-network-automation.md#z081) · [original rationale](study-network-automation.md#z081)

Source: [A037](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Correct.** The digest binds approval to immutable plan bytes, and restricting access limits who can inspect the plan artifact.
- **B. Incorrect.** Apply without a filename creates a new plan. The working tree alone cannot establish that the resulting actions equal the reviewed plan.
- **C. Incorrect.** A saved plan can contain sensitive values that Terraform obscures when displaying them. Its storage needs access controls.
- **D. Incorrect.** The new plan may differ because of state changes or refreshed values. Verifying the original digest only authorizes the original bytes.
- **E. Correct.** The saved-plan apply mode applies that artifact's actions. A stale-plan rejection requires new evidence and a new approval under the stated policy.

Official references

- [Terraform saved plans and sensitive contents](https://developer.hashicorp.com/terraform/cli/commands/plan#out-filename)
- [Terraform saved-plan apply mode](https://developer.hashicorp.com/terraform/cli/commands/apply#saved-plan-mode)
- [Cisco IOS XE provider v1.2.0 VLAN resource](https://github.com/CiscoDevNet/terraform-provider-iosxe/blob/v1.2.0/docs/resources/vlan.md)

## M01-004 — A (2.7)

Bank source: [Z106](study-infrastructure-as-code.md#z106) · [original rationale](study-infrastructure-as-code.md#z106)

Source: [A178](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Correct.** Description is writable configuration.
- **B. Incorrect.** Includes a config false leaf.
- **C. Incorrect.** Operational state is not configuration.
- **D. Incorrect.** Description inherits config true.

Official reference: https://www.rfc-editor.org/rfc/rfc7950.html#section-7.21.1

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-005 — C (3.5)

Bank source: [O014](study-operations.md#o014) · [original rationale](study-operations.md#o014)

Source: [A224](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** That setting asks for a certificate without requiring a certificate signed by a trusted CA. It is unsuitable for this mandatory verification contract.
- **B. Incorrect.** Optional client authentication allows sessions without a client certificate. Session lifetime does not impose client authentication.
- **C. Correct.** This requests and verifies a client certificate. NGINX rejects API requests when the required certificate is missing or unacceptable. The client's server verification remains separate.
- **D. Incorrect.** `ssl_certificate` supplies the server's own identity chain. The client trust store is configured separately.

Official references

- [NGINX SSL module, ssl_verify_client](https://nginx.org/en/docs/http/ngx_http_ssl_module.html#ssl_verify_client)
- [RFC 8446 §4.3.2, CertificateRequest](https://www.rfc-editor.org/rfc/rfc8446.html#section-4.3.2)

## M01-006 — D (3.6)

Bank source: [Z039](study-operations.md#z039) · [original rationale](study-operations.md#z039)

Source: [A238](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** The option skips dependency discovery. `certifi` is explicitly requested and still needs its own hash.
- **B. Incorrect.** A per-requirement hash activates hash-checking mode even without the flag. The missing hash remains a failure.
- **C. Incorrect.** An open-ended requirement and a logged version do not provide a pinned, verified distribution.
- **D. Correct.** Hash-checking mode requires pinned requirements and approved hashes for the artifacts to be installed. The `certifi` version pin supplies a version constraint but does not verify artifact bytes.

Official references

- [pip 24.3.1 secure installs, hash-checking mode](https://pip.pypa.io/en/24.3.1/topics/secure-installs/#hash-checking-mode)

## M01-007 — B (4.5)

Bank source: [X016](study-ai-automation.md#x016) · [original rationale](study-ai-automation.md#x016)

Source: [A297](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Incorrect.** The first claim matches the direct session observation. Root-cause evidence is unnecessary to support that narrower statement.
- **B. Correct.** The session-state field supports the first claim. TCP retransmissions can be consistent with several faults, so the second statement needs different evidence or hypothesis wording.
- **C. Incorrect.** A valid citation ID does not imply its content entails the claim. The transport evidence does not isolate a firewall rule.
- **D. Incorrect.** The transport event cannot identify one cause from the data given. The BGP session state is explicitly present in e1.

Official references

- [NIST AI 600-1 Generative AI Profile, confabulation and validity risks](https://doi.org/10.6028/NIST.AI.600-1)
- [OpenAI Evaluation best practices, explicit grading criteria](https://platform.openai.com/docs/guides/evaluation-best-practices)

## M01-008 — C (2.1.e)

Bank source: [I004](study-infrastructure-as-code.md#i004) · [original rationale](study-infrastructure-as-code.md#i004)

Source: [A126](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** A merge has more than one parent; Git requires a mainline selection for this revert.
- **B. Incorrect.** The second parent is the feature tip. Using it treats that tree as the mainline, so the inversion is relative to the wrong baseline.
- **C. Correct.** Parent 1 is the pre-merge mainline. Reverting relative to it generates an inverse of what the merge introduced on that branch. Later unrelated inventory edits stay in place.
- **D. Incorrect.** This reverses the inventory change the release needs to retain.

Official references

- [Git revert 2.43, mainline selection](https://git-scm.com/docs/git-revert/2.43.0)

## M01-009 — C (4.2)

Bank source: [X006](study-ai-automation.md#x006) · [original rationale](study-ai-automation.md#x006)

Source: [A264](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Incorrect.** The prohibited fields would already have reached the model. Redacting the final answer does not reverse that disclosure.
- **B. Incorrect.** Client-side filtering after the model receives the data crosses the prohibited boundary. The tool should carry out filtering before disclosure.
- **C. Correct.** The least-privilege result includes the requested count and provenance without exposing prohibited or unnecessary fields.
- **D. Incorrect.** Per-interface data exceeds the aggregation need. Hashing prohibited fields also retains identifiers whose inputs may be guessable.

Official references

- [OWASP LLM02 Sensitive Information Disclosure, data minimization guidance](https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/)

## M01-010 — D (1.4)

Bank source: [Z137](study-network-automation.md#z137) · [original rationale](study-network-automation.md#z137)

Source: [A048](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Incorrect.** Mocking print does not remove I/O.
- **B. Incorrect.** Global transport remains a dependency.
- **C. Incorrect.** Global caching introduces hidden state.
- **D. Correct.** The pure calculation is independently testable using fixtures.

Official reference: https://docs.python.org/3.12/library/unittest.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-011 — C (2.2)

Bank source: [I005](study-infrastructure-as-code.md#i005) · [original rationale](study-infrastructure-as-code.md#i005)

Source: [A127](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** This retrieves the file but permits prevalidation to start without the linter's result.
- **B. Incorrect.** A job's artifact paths publish files from its own workspace. That setting cannot retrieve a file from the renderer.
- **C. Correct.** Both jobs become scheduling dependencies. Only the renderer supplies the file, and the `needs` entry requests its download.
- **D. Incorrect.** The scheduling is correct but the only needed file is on the renderer. Disabling the renderer's artifact download leaves the file absent.

Official references

- [GitLab CI/CD YAML, needs:artifacts](https://docs.gitlab.com/ci/yaml/#needsartifacts)

## M01-012 — D (3.4)

Bank source: [O032](study-operations.md#o032) · [original rationale](study-operations.md#o032)

Source: [A212](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** connect establishes the device session.
- **B. Incorrect.** Converting CLI text to a string does not parse it.
- **C. Incorrect.** The device names are inventory, not operational interface data.
- **D. Correct.** The Genie parse method invokes a supported parser and returns structured data.

Official reference: https://developer.cisco.com/docs/pyats/parsing-device-output/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-013 — A (1.1, 3.3)

Bank source: [Z011](study-network-automation.md#z011) · [original rationale](study-network-automation.md#z011)

- **A. Correct.** Only documented codes 0 and 1 are accepted, and code 3 fails regardless of diagnostic text.
- **B. Incorrect.** Tests empty diagnostics rather than the exit-code contract.
- **C. Incorrect.** Explicitly accepts code 3 and rejects code 1.
- **D. Incorrect.** Rejects the documented existing-reservation code while accepting code 3. The original substring condition accidentally accepts the supplied error; changed_when does not control failure.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_error_handling.html#defining-failure

## M01-014 — C (3.2)

Bank source: [O004](study-operations.md#o004) · [original rationale](study-operations.md#o004)

Source: [A191](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** PRI combines facility and severity. Comparing the complete value misclassifies errors from facilities with nonzero codes.
- **B. Incorrect.** This decodes the severity but selects values in the wrong direction. It includes Information at severity 6.
- **C. Correct.** Subtracting the facility multiple of eight leaves the severity. The remainders are 3 (Error) and 6 (Informational), and lower codes are more urgent.
- **D. Incorrect.** Division by eight extracts the facility code. It does not determine urgency.

Official references

- [RFC 5424 §6.2.1, PRI](https://www.rfc-editor.org/rfc/rfc5424.html#section-6.2.1)

## M01-015 — A (2.4)

Bank source: [Z115](study-infrastructure-as-code.md#z115) · [original rationale](study-infrastructure-as-code.md#z115)

Source: [A166](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Correct.** The topology and device evidence agree on the actual test interface.
- **B. Incorrect.** This exceeds scope and introduces address collisions.
- **C. Incorrect.** Interface numbering differs by platform and is not guaranteed by OS family.
- **D. Incorrect.** The first interface is not the approved virtual link and already has an address.

Official reference: https://developer.cisco.com/docs/modeling-labs/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-016 — A, B (1.1, 3.3)

Bank source: [Z012](study-network-automation.md#z012) · [original rationale](study-network-automation.md#z012)

- **A. Correct.** A single expression with explicit OR fails on either signal.
- **B. Correct.** The nonzero condition is true but the marker condition is false, so the conjunction is false.
- **C. Incorrect.** List entries are implicitly ANDed.
- **D. Incorrect.** ignore_errors permits continuation after failure; it does not repair detection or enforce a deployment gate.
- **E. Incorrect.** changed_when controls change reporting independently.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_error_handling.html#defining-failure

## M01-017 — A, B (2.3.a)

Bank source: [I020](study-infrastructure-as-code.md#i020) · [original rationale](study-infrastructure-as-code.md#i020)

Source: [A131](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Correct.** A trusted manifest binds the expected bytes.
- **B. Correct.** Signature verification authenticates the manifest under the stated trust model.
- **C. Incorrect.** An attacker can replace both artifact and unsigned digest.
- **D. Incorrect.** A short commit identifier is not authentication.

Official reference: https://slsa.dev/spec/v1.0/provenance

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-018 — B (4.3)

Bank source: [X044](study-ai-automation.md#x044) · [original rationale](study-ai-automation.md#x044)

Source: [A267](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Incorrect.** An invocation request expecting a response requires an ID.
- **B. Correct.** The request uses the correct method, tool name and argument object.
- **C. Incorrect.** Discovery does not invoke tools.
- **D. Incorrect.** The method is tools/call, not the tool name.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/server/tools#calling-tools

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-019 — C (1.6)

Bank source: [Z058](study-network-automation.md#z058) · [original rationale](study-network-automation.md#z058)

Source: [A056](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Incorrect.** Accept expresses a representation preference, but it does not turn a 204 into a response with a body.
- **B. Incorrect.** The server already reported success. Another DELETE is unnecessary and may find the message absent.
- **C. Correct.** 204 signals successful fulfillment and has no response content. The message ID is already available from the requested operation.
- **D. Incorrect.** An empty byte sequence is not JSON. Even an empty object would contain no ID.

Official references

- [Webex API v1, Delete a Message](https://developer.webex.com/docs/api/v1/messages/delete-a-message)
- [Requests 2.32.3 Quickstart, JSON response content](https://requests.readthedocs.io/en/v2.32.3/user/quickstart/#json-response-content)
- [RFC 9110 §15.3.5, 204 No Content](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.5)

## M01-020 — A (4.5)

Bank source: [X018](study-ai-automation.md#x018) · [original rationale](study-ai-automation.md#x018)

Source: [A300](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Correct.** Immutable artifacts and explicit settings identify the configuration. Retaining sanitized results supports comparisons, and repeated runs can quantify residual variability.
- **B. Incorrect.** A branch can move, and outside artifacts can change independently of the application's branch.
- **C. Incorrect.** Changing sampling does not pin the evaluation components and cannot establish exact repeatability.
- **D. Incorrect.** A score and duration do not identify which inputs, components or grading criteria produced the result.

Official references

- [NIST AI 600-1 Generative AI Profile, measurement and documentation](https://doi.org/10.6028/NIST.AI.600-1)
- [OpenAI Evaluation best practices, logging and continuous evaluation](https://platform.openai.com/docs/guides/evaluation-best-practices)

## M01-021 — A, B (3.2)

Bank source: [O042](study-operations.md#o042) · [original rationale](study-operations.md#o042)

Source: [A192](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Correct.** local7 matches independently of severity.
- **B. Correct.** local7 matches the audit rule.
- **C. Incorrect.** This event meets the alert rule but not the local7 audit rule.
- **D. Incorrect.** Neither condition for the audit index is met.

Official references: https://www.rfc-editor.org/rfc/rfc5424.html#section-6.2.1

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-022 — C (1.5)

Bank source: [Z076](study-network-automation.md#z076) · [original rationale](study-network-automation.md#z076)

Source: [A051](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Incorrect.** Per-switch jobs add operating and collection overhead and replace the available authoritative organization inventory with distributed outputs.
- **B. Incorrect.** Managed resources introduce unnecessary lifecycle handling for a read-only report, plus a new provider to build and maintain.
- **C. Correct.** The existing connector meets scheduling, managed credentials, pagination, failure, audit and portability requirements. Exercising those behaviors before publishing tests the assumptions on which that selection depends.
- **D. Incorrect.** Publishing individual pages violates the completeness check. Automatic failure handling must happen before release of the report.

Official references

- [Cisco Meraki Dashboard API v1, organization device inventory](https://developer.cisco.com/meraki/api-v1/get-organization-devices/)
- [Cisco Meraki Dashboard API v1, pagination](https://developer.cisco.com/meraki/api-v1/pagination/)

## M01-023 — B (4.1)

Bank source: [X037](study-ai-automation.md#x037) · [original rationale](study-ai-automation.md#x037)

Source: [A250](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Incorrect.** Repeats the forward change.
- **B. Correct.** Uses captured prior state and verifies recovery.
- **C. Incorrect.** Removal does not restore the prior value.
- **D. Incorrect.** Saved state is unknown and reload is broader than required.

Official reference: https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_interfaces_module.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-024 — A (2.5)

Bank source: [Z087](study-infrastructure-as-code.md#z087) · [original rationale](study-infrastructure-as-code.md#z087)

Source: [A142](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Correct.** Both projects reference the existing external network; explicit membership limits shared connectivity to the selected services while retaining their default-network access.
- **B. Incorrect.** Host port publication does not join the selected services to the shared bridge.
- **C. Incorrect.** Host networking bypasses the requested bridge isolation.
- **D. Incorrect.** Project-scoped networks are separate by default and attaching every service violates isolation.

Official reference: https://docs.docker.com/compose/how-tos/networking/#use-an-existing-network

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

## M01-025 — B (2.4)

Bank source: [Z126](study-infrastructure-as-code.md#z126) · [original rationale](study-infrastructure-as-code.md#z126)

Source: [A135](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Concurrent resets would contaminate both jobs.
- **B. Correct.** Unique owned IDs separate state and scope cleanup.
- **C. Incorrect.** The other pipeline's lab is outside the job's ownership.
- **D. Incorrect.** Display labels are not unique in this fixture.

Official references: https://developer.cisco.com/docs/modeling-labs/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-026 — C (1.6)

Bank source: [Z064](study-network-automation.md#z064) · [original rationale](study-network-automation.md#z064)

Source: [A085](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** The cookie identifies the authenticated session. It is not the separate token value.
- **B. Incorrect.** The session establishes the context for obtaining and later using the token. An unauthenticated token request cannot supply the matching value.
- **C. Correct.** The Manager token endpoint supplies the anti-CSRF value associated with the authenticated session. The protected request carries both the session cookie and the token header.
- **D. Incorrect.** The Manager’s documented sequence here uses the session and token. Sending the login form credentials as Basic auth does not complete that sequence.

Official references

- [Cisco Catalyst SD-WAN REST API, Authentication](https://developer.cisco.com/docs/sdwan/authentication/)

## M01-027 — C (4.2)

Bank source: [X005](study-ai-automation.md#x005) · [original rationale](study-ai-automation.md#x005)

Source: [A261](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Incorrect.** Disclosure is possible through read actions. User scope constrains those actions.
- **B. Incorrect.** Masking one field after unauthorized retrieval leaves the caller's site constraint unenforced and can disclose other fields.
- **C. Correct.** The proposed shape is valid, but the target site violates runtime authorization. The dispatcher can reject it before fetching restricted content.
- **D. Incorrect.** Silently rewriting the target changes its identity and may return an unrelated record. The proposed action should be denied.

Official references

- [JSON Schema Draft 2020-12 validation vocabulary](https://json-schema.org/draft/2020-12/json-schema-validation.html)
- [OWASP API Security API1:2023 Broken Object Level Authorization](https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/)

## M01-028 — B (3.3)

Bank source: [O029](study-operations.md#o029) · [original rationale](study-operations.md#o029)

Source: [A204](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** The connection was established.
- **B. Correct.** The trace isolates the observed failure to certificate verification; application status is still unknown.
- **C. Incorrect.** The failure occurred before an HTTP response.
- **D. Incorrect.** The ping succeeded.

Official reference: https://curl.se/docs/sslcerts.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-029 — D (1.2)

Bank source: [Z071](study-network-automation.md#z071) · [original rationale](study-network-automation.md#z071)

Source: [A069](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** `ignore_changes` affects which differences drive updates. It cannot make a computed-only argument writable.
- **B. Incorrect.** Removing the description forfeits the requested intent and leaves the invalid argument in place.
- **C. Incorrect.** A computed-only argument remains invalid even if the assigned number comes from a local expression.
- **D. Correct.** The optional description remains configurable. The rate is computed-only, so Terraform reads a value provided at runtime and can expose that value through an output.

Official references

- [Terraform provider schema JSON representation](https://developer.hashicorp.com/terraform/cli/commands/providers/schema)
- [Terraform Plugin Framework, computed attributes](https://developer.hashicorp.com/terraform/plugin/framework/handling-data/attributes#computed)
- [Terraform output values](https://developer.hashicorp.com/terraform/language/values/outputs)

## M01-030 — B (2.1.a)

Bank source: [Z117](study-infrastructure-as-code.md#z117) · [original rationale](study-infrastructure-as-code.md#z117)

Source: [A152](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** S is an ordinary single-parent commit.
- **B. Correct.** The histories diverge from B; an ordinary merge compares changes since their common ancestor, so earlier edits can be revisited.
- **C. Incorrect.** Squashing does not rewrite the source branch's ancestry.
- **D. Incorrect.** The merge base is a common ancestor, not necessarily either tip.

Official reference: https://git-scm.com/docs/git-merge/2.43.0

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-031 — B (4.4)

Bank source: [X060](study-ai-automation.md#x060) · [original rationale](study-ai-automation.md#x060)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** The fresh matching observation supports a current claim under policy.
- **B. Correct.** The newer observation is within the freshness window and matches identity.
- **C. Incorrect.** The two observations refer to different times.
- **D. Incorrect.** The cache exceeds the freshness requirement.

Official reference: https://www.nist.gov/itl/ai-risk-management-framework

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-032 — C (4.5)

Bank source: [X023](study-ai-automation.md#x023) · [original rationale](study-ai-automation.md#x023)

Source: [A291](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Incorrect.** Name-only matching ignores the second call's incorrect target.
- **B. Incorrect.** The metric grades tool selection and arguments, not final prose.
- **C. Correct.** Only fixture one meets both conditions: one out of three.
- **D. Incorrect.** Argument presence alone is insufficient.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/server/tools

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-033 — B (2.5)

Bank source: [Z085](study-infrastructure-as-code.md#z085) · [original rationale](study-infrastructure-as-code.md#z085)

Source: [A140](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** The same bind mount still obscures the rebuilt directory.
- **B. Correct.** Moving the mount preserves the image directory and exposes the separate host override directory.
- **C. Incorrect.** Startup ordering cannot change mount visibility.
- **D. Incorrect.** Read-only controls writes, not whether the mount obscures image files.

Official reference: https://docs.docker.com/engine/storage/bind-mounts/#bind-mounting-over-existing-data

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

## M01-034 — B (3.1)

Bank source: [O051](study-operations.md#o051) · [original rationale](study-operations.md#o051)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** An initial update becomes stale under the stated policy.
- **B. Correct.** The heartbeat interval requests refreshed values even when unchanged.
- **C. Incorrect.** A heartbeat is not merely reconnect behavior.
- **D. Incorrect.** The gNMI subscription supports heartbeat intervals for ON_CHANGE.

Official references: https://www.openconfig.net/docs/gnmi/gnmi-specification/#subscriptions

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-035 — B (3.1)

Bank source: [O001](study-operations.md#o001) · [original rationale](study-operations.md#o001)

Source: [A184](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** The encoding establishes a representation the device supports. Sample-interval and path support are separate requirements.
- **B. Correct.** A real update identifies the tested interface and counter and shows the requested subscription was accepted. Separately measure timing if the application also has a delivery-cadence requirement.
- **C. Incorrect.** Capabilities list models, encodings, and the service version. They do not establish implementation of every model path.
- **D. Incorrect.** A read of `state/name` verifies a different path and operation. It does not exercise this subscription or sample interval.

Official references

- [OpenConfig gNMI, capability discovery](https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md#32-capability-discovery)
- [OpenConfig gNMI, SubscribeResponse behavior](https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md#3524-subscriberesponse-behavior-table)

## M01-036 — D, E (1.6)

Bank source: [Z066](study-network-automation.md#z066) · [original rationale](study-network-automation.md#z066)

Source: [A087](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** The caller’s deadline bounds observation time. Work can continue after it expires and must be reconciled before any retry.
- **B. Incorrect.** The HTTP response does not report completed processing. The exhibit explicitly reports a queued task.
- **C. Incorrect.** A queued task is an expected intermediate state. Reposting risks duplicate processing.
- **D. Correct.** The change window also requires evidence of applied state at the approved target, separately from the controller’s processing result.
- **E. Correct.** 202 confirms acceptance for processing. The task contract provides the final controller outcome.

Official references

- [RFC 9110 §15.3.3, 202 Accepted](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.3)
- [Cisco Catalyst Center 2.3.7.9 SDK task API as a controller task-monitoring example](https://github.com/cisco-en-programmability/dnacentersdk/blob/master/dnacentersdk/api/v2_3_7_9/task.py)

## M01-037 — D (2.1.d)

Bank source: [Z100](study-infrastructure-as-code.md#z100) · [original rationale](study-infrastructure-as-code.md#z100)

Source: [A098](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** Path reset changes the index, not the working tree.
- **B. Incorrect.** Explicit HEAD restores both index and working tree to the committed version.
- **C. Incorrect.** The ours selector is for unmerged index entries; this path is not unmerged.
- **D. Correct.** With no tree argument checkout restores the working tree from the index.

Official reference: https://git-scm.com/docs/git-checkout

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

## M01-038 — A (1.4)

Bank source: [Z120](study-network-automation.md#z120) · [original rationale](study-network-automation.md#z120)

Source: [A049](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Correct.** The sort compares numeric values but returns the original string keys: 5, 20, 100.
- **B. Incorrect.** Sorting rule text loses the sequence keys.
- **C. Incorrect.** Descending lexical order is not ascending numeric order.
- **D. Incorrect.** The loop would use integers against string keys and raise KeyError.

Official reference: https://docs.python.org/3.12/howto/sorting.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-039 — B, C (1.4, 3.3)

Bank source: [Z019](study-network-automation.md#z019) · [original rationale](study-network-automation.md#z019)

- **A. Incorrect.** The global observed union contains both IDs.
- **B. Correct.** The global aggregation discards router identity.
- **C. Correct.** For each router r, compute expected[r] - observed[r]; edge-a then reports 10.0.0.1 and edge-b reports no missing neighbors.
- **D. Incorrect.** Sorting cannot recover information discarded by union.
- **E. Incorrect.** Both unions are identical, so symmetric difference is also empty.

Reference: https://docs.python.org/3.12/library/stdtypes.html#set-types-set-frozenset (retrieved 2026-12-10). Exhibit is synthetic; no device output is claimed.

## M01-040 — B (2.7)

Bank source: [Z096](study-infrastructure-as-code.md#z096) · [original rationale](study-infrastructure-as-code.md#z096)

Source: [A150](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Changes the data model without authorization.
- **B. Correct.** YAML mapping keys must be unique; reject ambiguity before conversion.
- **C. Incorrect.** Silently loses the second request.
- **D. Incorrect.** Silently loses the first request.

Official references: https://yaml.org/spec/1.2.2/#mapping

## M01-041 — D (4.4)

Bank source: [X040](study-ai-automation.md#x040) · [original rationale](study-ai-automation.md#x040)

Source: [A287](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Incorrect.** Timeout and unavailable readback do not prove change.
- **B. Incorrect.** Writes are not approved and success is unverified.
- **C. Incorrect.** a is verified changed.
- **D. Correct.** Matches all evidence and preserves the approval boundary.

Official reference: https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-042 — D (1.6)

Bank source: [Z014](study-network-automation.md#z014) · [original rationale](study-network-automation.md#z014)

- **A. Incorrect.** discards URL validation and mishandles null.
- **B. Incorrect.** contradicts the permitted empty intermediate page.
- **C. Incorrect.** risks repeated requests without advancing.
- **D. Correct.** the documented continuation pointer, not item count, defines completion.

Reference: https://requests.readthedocs.io/en/latest/user/quickstart/#json-response-content ; https://docs.python.org/3.12/library/urllib.parse.html#urllib.parse.urljoin . Pagination contract is fictional, not a Requests default.

## M01-043 — A (1.2)

Bank source: [Z070](study-network-automation.md#z070) · [original rationale](study-network-automation.md#z070)

Source: [A068](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Correct.** Compare the resource bindings and live controller state on both devices. If a remote attachment exists without a binding, adopt it only by the documented provider procedure. Review a fresh plan for the remaining work, then verify each interface after applying.
- **B. Incorrect.** br01's outcome supplies no evidence about br02. A timeout can leave the second outcome uncertain.
- **C. Incorrect.** Removing br01's state binding would leave the confirmed remote attachment unmanaged. A new plan could attempt duplicate creation or replacement.
- **D. Incorrect.** Terraform retains recorded progress from a partially failed apply. The old saved plan was calculated against the pre-rollout state and may be stale.

Official references

- [Terraform apply behavior and saved plan mode](https://developer.hashicorp.com/terraform/cli/commands/apply)
- [HashiCorp tutorial on recovering from Terraform apply errors](https://developer.hashicorp.com/terraform/tutorials/cli/apply)
- [Terraform import into state with a provider-defined identity](https://developer.hashicorp.com/terraform/cli/commands/import)

## M01-044 — D (3.2)

Bank source: [O043](study-operations.md#o043) · [original rationale](study-operations.md#o043)

Source: [A193](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Includes the successful deployment.
- **B. Incorrect.** Includes device 18 and relies on message wording.
- **C. Incorrect.** Includes the failed discovery.
- **D. Correct.** Matches all three required structured fields.

Official references: https://docs.python.org/3.12/tutorial/datastructures.html#list-comprehensions

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-045 — D (2.1.c)

Bank source: [Z051](study-infrastructure-as-code.md#z051) · [original rationale](study-infrastructure-as-code.md#z051)

Source: [A096](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** Hard reset discards the tracked differences from index and working tree.
- **B. Incorrect.** Mixed reset also resets the index, leaving the changes unstaged.
- **C. Incorrect.** Revert adds an inverse commit rather than moving HEAD to its parent.
- **D. Correct.** Soft reset moves the branch pointer without changing index or working tree.

Official references: https://git-scm.com/docs/git-reset/2.43.0

Exhibit is illustrative; runtime validation pending.

## M01-046 — C (1.4)

Bank source: [Z075](study-network-automation.md#z075) · [original rationale](study-network-automation.md#z075)

Source: [A077](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** `int(1500.9)` truncates the float to 1500. Converting before validation falsely marks edge03 compliant.
- **B. Incorrect.** The string comparison handles the first pair but treats the malformed numeric type as drift instead of rejecting it.
- **C. Correct.** Use an exact integer type check or a string predicate such as `value.isascii() and value.isdecimal()` after checking for `str`. This rejects float truncation and Python's integer subclass `bool`. Convert the permitted string before comparing values.
- **D. Incorrect.** An integer and its decimal string representation compare unequal. The method also treats invalid observations as drift.

Official references

- [Python 3.12 int conversion](https://docs.python.org/3.12/library/functions.html#int)
- [Python 3.12 numeric types and bool behavior](https://docs.python.org/3.12/library/stdtypes.html#numeric-types-int-float-complex)
- [Python 3.12 ASCII and decimal string predicates](https://docs.python.org/3.12/library/stdtypes.html#str.isascii)

## M01-047 — D (3.4)

Bank source: [Z037](study-operations.md#z037) · [original rationale](study-operations.md#z037)

Source: [A220](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** Both sides contain two entries after the allowed withdrawal is accounted for. Equal cardinality masks the substitution of one route for another.
- **B. Incorrect.** The symmetric difference contains both additions and removals. Comparing it to the withdrawal list rejects permitted new prefixes and treats listed withdrawals as mandatory.
- **C. Incorrect.** The subset test is reversed. It disallows additions and can still pass when required routes are missing.
- **D. Correct.** The difference computes required pre-change prefixes and the subset test checks that each still exists. `10.20.0.0/24` is missing, so this fails. An added route does not affect the gate.

Official references

- [Python 3.12 set operations](https://docs.python.org/3.12/library/stdtypes.html#set-types-set-frozenset)

## M01-048 — A, D (2.5)

Bank source: [I031](study-infrastructure-as-code.md#i031) · [original rationale](study-infrastructure-as-code.md#i031)

Source: Original scenario; not a legacy conversion.

- **A. Correct.** Service DNS and the container port address the peer.
- **B. Incorrect.** Remote loopback addresses that remote host itself.
- **C. Incorrect.** Container loopback is not host loopback.
- **D. Correct.** The publication binds host loopback port 9000.

Official reference: https://docs.docker.com/compose/how-tos/networking/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-049 — D (4.3)

Bank source: [X032](study-ai-automation.md#x032) · [original rationale](study-ai-automation.md#x032)

Source: [A276](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Incorrect.** Input shape validation does not establish authority.
- **B. Incorrect.** Renaming cannot alter operation behavior.
- **C. Incorrect.** Annotations are descriptive and must not be relied on from untrusted servers.
- **D. Correct.** Independent policy decides whether the actual operation is permitted.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/server/tools

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-050 — A (2.6)

Bank source: [I016](study-infrastructure-as-code.md#i016) · [original rationale](study-infrastructure-as-code.md#i016)

Source: [A116](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Correct.** This preserves both inputs for a reviewer to determine what happened and choose the appropriate remediation.
- **B. Incorrect.** NetBox supplies the intended value, but changing the device requires separate review. The discovery job has read-only authority.
- **C. Incorrect.** The working configuration is an observation. Updating NetBox based on the latest read would erase approved intent without review.
- **D. Incorrect.** The collection succeeded. Repeating it cannot reconcile a real difference and suppressing it would lose evidence.

Official references

- [NetBox documentation, intended state and network source of truth](https://netbox.readthedocs.io/en/stable/introduction/)
- [NetBox VLAN model](https://netbox.readthedocs.io/en/stable/models/ipam/vlan/)

## M01-051 — D (1.3)

Bank source: [Z148](study-network-automation.md#z148) · [original rationale](study-network-automation.md#z148)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Depth is not pagination.
- **B. Incorrect.** Content controls config versus state.
- **C. Incorrect.** It is not a value-length parameter.
- **D. Correct.** The target is depth 1 and immediate children depth 2.

Official reference: https://www.rfc-editor.org/rfc/rfc8040.html#section-4.8.2

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-052 — D (4.3)

Bank source: [X052](study-ai-automation.md#x052) · [original rationale](study-ai-automation.md#x052)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** The progress value is not a request ID.
- **B. Incorrect.** The token identifies one active operation.
- **C. Incorrect.** Progress correlates by token, not start order.
- **D. Correct.** p22 maps to request 22 and the supplied values describe its progress.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/basic/utilities/progress

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-053 — C (1.3)

Bank source: [Z135](study-network-automation.md#z135) · [original rationale](study-network-automation.md#z135)

Source: [A045](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Incorrect.** A list entry representation must include its key.
- **B. Incorrect.** A different media type does not repair the mismatch.
- **C. Correct.** The key in the body must match the key in the target URI.
- **D. Incorrect.** PUT does not change an existing resource's key.

Official reference: https://www.rfc-editor.org/rfc/rfc8040.html#section-4.5

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-054 — C (3.3)

Bank source: [O009](study-operations.md#o009) · [original rationale](study-operations.md#o009)

Source: [A207](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** The trace shows the parser never began. The failure is in CLI collection.
- **B. Incorrect.** The session is paused for input at the pager. Waiting longer does not collect the rest of the command output.
- **C. Correct.** The session-local terminal setting disables paginated pauses. Waiting for the final prompt after the command distinguishes completion from a read timeout.
- **D. Incorrect.** The pager is a continuation prompt. Treating it as end-of-command silently makes the snapshot incomplete.

Official references

- [Cisco IOS XE command reference, terminal length](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/fundamentals/command/Cisco_IOS_Configuration_Fundamentals_Command_Reference/T_through_Z.html)

## M01-055 — B (2.6)

Bank source: [Z116](study-infrastructure-as-code.md#z116) · [original rationale](study-infrastructure-as-code.md#z116)

Source: [A174](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** Source-of-truth authority is not equivalent to deployment approval.
- **B. Correct.** The digest mismatch shows the relevant intent changed; reapproval restores the required link between intent and authorization.
- **C. Incorrect.** Stable identity does not establish that the approved intent remains current.
- **D. Incorrect.** Editing the approval record bypasses review.

Official reference: https://netbox.readthedocs.io/en/stable/integrations/rest-api/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-056 — A (2.2)

Bank source: [I029](study-infrastructure-as-code.md#i029) · [original rationale](study-infrastructure-as-code.md#i029)

Source: Original scenario; not a legacy conversion.

- **A. Correct.** An optional need can be absent; when present it remains a dependency.
- **B. Incorrect.** Always can bypass a failed required gate.
- **C. Incorrect.** Artifact selection does not allow a missing dependency.
- **D. Incorrect.** That changes failure behavior of deploy itself.

Official reference: https://docs.gitlab.com/ci/yaml/#needsoptional

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-057 — A (4.3)

Bank source: [X009](study-ai-automation.md#x009) · [original rationale](study-ai-automation.md#x009)

Source: [A274](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Correct.** The decorator publishes the function as a tool. FastMCP derives the tool's argument schema from the typed Python signature.
- **B. Incorrect.** A resource URI exposes context through resources/read, which would not meet the requirement for a discoverable callable taking a site parameter.
- **C. Incorrect.** The Python function name does not register the handler. tools/list is a protocol method implemented by the framework.
- **D. Incorrect.** Changing networking transport does not register a Python callable.

Official references

- [Standalone FastMCP v2.12.4 source, server tool registration](https://github.com/PrefectHQ/fastmcp/blob/v2.12.4/src/fastmcp/server/server.py)
- [MCP revision 2025-06-18 Tools](https://modelcontextprotocol.io/specification/2025-06-18/server/tools)

## M01-058 — D (3.6)

Bank source: [O017](study-operations.md#o017) · [original rationale](study-operations.md#o017)

Source: [A234](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** A shorter token lifetime limits the time available for use. It does not restrict the permitted operations while the token is valid.
- **B. Incorrect.** Changing scope names does not remove write authority if the API still accepts the scope on PATCH.
- **C. Incorrect.** The authority granted to the credential would remain. Code paths do not constrain what the credential holder could request from the authorization server.
- **D. Correct.** The account can receive the scope required for GET while writes remain outside its authorized scope. This constrains the credential rather than relying on callers to limit themselves.

Official references

- [RFC 6749 §§3.3 and 4.4, scope and client credentials](https://www.rfc-editor.org/rfc/rfc6749.html#section-3.3)
- [OpenAPI 3.1.0, Security Requirement Object](https://spec.openapis.org/oas/v3.1.0#security-requirement-object)

## M01-059 — C (2.7)

Bank source: [Z092](study-infrastructure-as-code.md#z092) · [original rationale](study-infrastructure-as-code.md#z092)

Source: [A179](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** Neither case is selected, violating the mandatory choice.
- **B. Incorrect.** The fixed case is valid but does not satisfy DHCP intent.
- **C. Correct.** The dynamic case alone is selected; the empty leaf uses the RFC 7951 encoding.
- **D. Incorrect.** The two leaves belong to mutually exclusive cases.

Official reference: https://www.rfc-editor.org/rfc/rfc7950.html#section-7.9

JSON encoding: https://www.rfc-editor.org/rfc/rfc7951.html#section-6.9

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

## M01-060 — C (1.5)

Bank source: [Z144](study-network-automation.md#z144) · [original rationale](study-network-automation.md#z144)

Source: [A081](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** Read-only detection is already permitted.
- **B. Incorrect.** Untrusted event data cannot grant authorization.
- **C. Correct.** Separates detection, approval and execution.
- **D. Incorrect.** Violates separation and unattended-write policy.

Official reference: https://csrc.nist.gov/publications/detail/sp/800-53/rev-5/final

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-061 — A, D (1.4, 3.3)

Bank source: [Z022](study-network-automation.md#z022) · [original rationale](study-network-automation.md#z022)

- **A. Correct.** The outer copy retains references to the same rule dictionaries; editing the first dictionary changes the baseline's first rule.
- **B. Incorrect.** Sorting changes order, not object identity. The illustrative defect compromises rollback evidence even before any device call.
- **C. Incorrect.** list(baseline) also makes a shallow outer copy.
- **D. Correct.** Copying each rule dictionary creates independent dictionaries, sufficient because the stated field values are immutable integers and strings. A nested mutable schema would require a deeper copy or explicit reconstruction.
- **E. Incorrect.** The outer list is copied, so appending to candidate does not extend baseline.

Reference: https://docs.python.org/3.12/library/stdtypes.html#mutable-sequence-types and https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict (retrieved 2026-12-10).

## M01-062 — B (2.2)

Bank source: [I006](study-infrastructure-as-code.md#i006) · [original rationale](study-infrastructure-as-code.md#i006)

Source: [A128](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Runner tags select eligible executors for jobs that already exist. They do not select Git refs.
- **B. Correct.** `CI_COMMIT_BRANCH` is present in branch pipelines, while `CI_COMMIT_TAG` is present for the tag pipeline. The two workflow rules admit both.
- **C. Incorrect.** The workflow would now admit tag pipelines but lose the intended branch pipelines.
- **D. Incorrect.** GitLab evaluates workflow rules to decide whether it creates a pipeline. Job rules cannot admit a pipeline that workflow excluded.

Official references

- [GitLab workflow rules](https://docs.gitlab.com/ci/yaml/workflow/)
- [GitLab predefined CI/CD variables](https://docs.gitlab.com/ci/variables/predefined_variables/)

## M01-063 — D (4.3)

Bank source: [X051](study-ai-automation.md#x051) · [original rationale](study-ai-automation.md#x051)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** A tool invocation does not complete initialization.
- **B. Incorrect.** The original initialization has already been negotiated.
- **C. Incorrect.** The method and message type are wrong.
- **D. Correct.** This notification signals readiness for normal operation.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/basic/lifecycle

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-064 — C (3.2)

Bank source: [O005](study-operations.md#o005) · [original rationale](study-operations.md#o005)

Source: [A198](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** The overlap makes device identity insufficient to disambiguate the changes.
- **B. Incorrect.** An HTTP status is the outcome of a request and is reusable across changes. It has no deployment identity.
- **C. Correct.** The rollout and verifier have the same trace ID. The controller response shown belongs to another trace, even though the target matches.
- **D. Incorrect.** Each service operation can have its own span ID within the shared trace. Requiring equal span IDs misses cross-operation relationships.

Official references

- [W3C Trace Context, trace-id and parent-id](https://www.w3.org/TR/trace-context/#traceparent-header)
- [OpenTelemetry logs data model, trace context fields](https://opentelemetry.io/docs/specs/otel/logs/data-model/#trace-context-fields)

## M01-065 — B (1.3)

Bank source: [Z027](study-network-automation.md#z027) · [original rationale](study-network-automation.md#z027)

Source: [A072](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** There is no conditional request header in this exchange. The existing key triggers a creation conflict.
- **B. Correct.** POST on the parent creates a child. A collision with an existing data resource yields 409 and `data-exists`; the client can retrieve that entry and decide whether a separate update is needed.
- **C. Incorrect.** The list key `name` identifies a single instance. A duplicate entry cannot be created under the same parent.
- **D. Incorrect.** Creation via POST does not merge into an existing child. A scoped update uses a separate request.

Official references

- [RFC 8040 §4.4.1, create data resources](https://www.rfc-editor.org/rfc/rfc8040.html#section-4.4.1)
- [RFC 8343 §5, interface data model](https://www.rfc-editor.org/rfc/rfc8343.html#section-5)

## M01-066 — C, D (2.6)

Bank source: [Z125](study-infrastructure-as-code.md#z125) · [original rationale](study-infrastructure-as-code.md#z125)

Source: [A117](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** Count describes the matching collection, not this page's contents.
- **B. Incorrect.** Null previous indicates no preceding page.
- **C. Correct.** A non-null next link and count of three show an incomplete first page.
- **D. Correct.** The results array has two entries.
- **E. Incorrect.** The unseen record has not been retrieved.

Official references: https://netbox.readthedocs.io/en/stable/integrations/rest-api/#pagination

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-067 — D (2.1.b)

Bank source: [I028](study-infrastructure-as-code.md#i028) · [original rationale](study-infrastructure-as-code.md#i028)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Quit clears sequencer state without continuing the sequence.
- **B. Incorrect.** Reset changes HEAD and does not express skipping the conflict.
- **C. Incorrect.** Abort returns to the pre-sequence state.
- **D. Correct.** Skip omits the current commit and resumes the sequence.

Official reference: https://git-scm.com/docs/git-cherry-pick

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-068 — D (4.2)

Bank source: [X027](study-ai-automation.md#x027) · [original rationale](study-ai-automation.md#x027)

Source: [A257](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Incorrect.** Partial redaction cannot replace classification and destination policy.
- **B. Incorrect.** Reading and disclosure have different authorization boundaries.
- **C. Incorrect.** Encryption does not make a destination authorized.
- **D. Correct.** Read authorization does not grant disclosure rights; enforce destination and data policy before transfer.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/server/tools

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-069 — A, E (1.1, 3.3)

Bank source: [Z021](study-network-automation.md#z021) · [original rationale](study-network-automation.md#z021)

- **A. Correct.** A successful rescue recovers the failed block for play execution; the following success task can run even though the postcheck failed.
- **B. Incorrect.** changed_when affects change reporting, not failure propagation. This scenario assumes ordinary task failure, not an unreachable host or invalid task definition; those do not trigger rescue in the same way.
- **C. Incorrect.** Ignoring the assertion failure prevents normal rescue triggering for that ignored failure.
- **D. Incorrect.** always executes regardless of the block outcome; moving rollback there also restores successful changes and does not itself establish a failure gate.
- **E. Correct.** After successful restoration, explicitly fail with a message such as "Postcheck failed; baseline restored". The always section still runs, but the subsequent ordinary success task does not execute for the failed host; the single-host playbook exits nonzero.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_blocks.html and https://docs.ansible.com/ansible/core/2.19/collections/ansible/builtin/fail_module.html . Author reasoning only; source retrieval unavailable this run and no Ansible execution claimed.

## M01-070 — D (3.1)

Bank source: [O024](study-operations.md#o024) · [original rationale](study-operations.md#o024)

Source: [A186](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** The previous interval does not establish the new rate.
- **B. Incorrect.** Using arrival 3 as the baseline would revisit a finalized interval and actually yield about 133.3 octets/s.
- **C. Incorrect.** Reordering does not prove a reset.
- **D. Correct.** (3500-2000)/10 = 150; source time 15 is stale under the stated policy.

Official reference: https://www.openconfig.net/docs/gnmi/gnmi-specification/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-071 — A (1.6)

Bank source: [Z054](study-network-automation.md#z054) · [original rationale](study-network-automation.md#z054)

Source: [A026](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Correct.** The earliest retry time is 27 + 12 = 39. One retry fits the attempt limit and must finish by t=45.
- **B. Incorrect.** The wait honors the server’s delay. An unbounded final attempt breaches the caller’s deadline.
- **C. Incorrect.** Five seconds is less than the 12-second retry delay.
- **D. Incorrect.** A read timeout limits waiting for response bytes. It does not delay the start of the request.

Official references

- [Meraki Dashboard API rate limits](https://developer.cisco.com/meraki/api-v1/rate-limit/)
- [RFC 9110 §10.2.3, Retry-After](https://www.rfc-editor.org/rfc/rfc9110.html#section-10.2.3)

## M01-072 — C (2.7)

Bank source: [I034](study-infrastructure-as-code.md#i034) · [original rationale](study-infrastructure-as-code.md#i034)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Each entry still requires its key.
- **B. Incorrect.** RFC 7951 encodes lists as arrays.
- **C. Correct.** Preserving sequence and unique keys respects both model constraints.
- **D. Incorrect.** User ordering need not follow key order.

Official reference: https://www.rfc-editor.org/rfc/rfc7951.html#section-5.4

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-073 — A, D (2.3.d)

Bank source: [I010](study-infrastructure-as-code.md#i010) · [original rationale](study-infrastructure-as-code.md#i010)

Source: [A108](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Correct.** The artifact upload runs for successful and failing exits under this setting. The failed neighbor evidence remains available for recovery.
- **B. Incorrect.** This makes promotion eligible after failed earlier stages, which violates the canary rule.
- **C. Incorrect.** Expiration on a different job does not change whether the postcheck uploads evidence on failure.
- **D. Correct.** A normal failing postcheck blocks later on-success stages. This makes actual neighbor recovery part of the success condition.
- **E. Incorrect.** A manual promotion would still be eligible despite a failed optional job. It does not enforce the gate.

Official references

- [GitLab CI/CD YAML, allow_failure](https://docs.gitlab.com/ci/yaml/#allow_failure)
- [GitLab CI/CD YAML, artifacts:when](https://docs.gitlab.com/ci/yaml/#artifactswhen)

## M01-074 — B (4.3)

Bank source: [X050](study-ai-automation.md#x050) · [original rationale](study-ai-automation.md#x050)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** A notification is not a request and has no response ID.
- **B. Correct.** The notification signals a changed catalog, which listing retrieves.
- **C. Incorrect.** Unnecessary invocations can cause side effects.
- **D. Incorrect.** No invocation result is present.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/server/tools#list-changed-notification

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-075 — A (3.3)

Bank source: [O008](study-operations.md#o008) · [original rationale](study-operations.md#o008)

Source: [A202](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Correct.** The high-water mark and tail drops support egress queue pressure. Finer-grained per-class evidence tests burst timing and separates possible causes without changing policy.
- **B. Incorrect.** A five-minute mean hides bursts. Slower polling would further obscure their timing.
- **C. Incorrect.** The queue reached its limit within the window. That observation does not establish a memory leak or the effect of a larger buffer.
- **D. Incorrect.** IF-MIB distinguishes discarded outbound packets from transmissions that fail with errors. The explicit queue tail drops are stronger evidence for queue pressure.

Official references

- [RFC 2863, definitions for `ifOutDiscards`, `ifOutErrors`, and high-capacity counters](https://www.rfc-editor.org/rfc/rfc2863.html#section-6)

## M01-076 — D (4.1)

Bank source: [X038](study-ai-automation.md#x038) · [original rationale](study-ai-automation.md#x038)

Source: [A251](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Incorrect.** Case differs at the byte level.
- **B. Incorrect.** Differs from the required output.
- **C. Incorrect.** Random selection does not ensure repeatability.
- **D. Correct.** Fixed rendering provides the required repeatability.

Official reference: https://jinja.palletsprojects.com/en/stable/templates/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-077 — C (1.2)

Bank source: [Z025](study-network-automation.md#z025) · [original rationale](study-network-automation.md#z025)

- **A. Incorrect.** Creation ordering does not eliminate the destruction and creation caused by changed instance addresses.
- **B. Incorrect.** Ignoring an input attribute does not preserve an instance whose for_each key has disappeared. The built-in resource demonstrates address identity without contacting network equipment; provider-specific replacement behavior is outside this exhibit.
- **C. Correct.** The moved block maps the old state address to the new configuration address before planning; unchanged input means no replacement is needed, and access-b retains its address. Expected plan: a move annotation and 0 to add, 0 to change, 0 to destroy.
- **D. Incorrect.** The direction is reversed; the existing object is at access-a, not access-east.

Reference: https://developer.hashicorp.com/terraform/language/modules/develop/refactoring and https://developer.hashicorp.com/terraform/language/meta-arguments/for_each . Author reasoning; illustrative plan, not captured execution.

## M01-078 — D (3.4)

Bank source: [O046](study-operations.md#o046) · [original rationale](study-operations.md#o046)

Source: [A216](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** A result call terminates the current section; it does not guarantee cleanup.
- **B. Incorrect.** A failed testcase can bypass the successful final path.
- **C. Incorrect.** An exception exits the loop and skips later devices.
- **D. Correct.** Each owned session gets an attempt, and failures remain visible.

Official references: https://devnet-pubhub-site.s3.amazonaws.com/media/pyats/docs/aetest/objects.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-079 — B (1.1)

Bank source: [Z003](study-network-automation.md#z003) · [original rationale](study-network-automation.md#z003)

- **A. Incorrect.** The candidate line changes the description. The postcheck still shows `shutdown`.
- **B. Correct.** The configured description matches the task. The independent check shows the interface is administratively down, so the intended forwarding outcome remains unmet.
- **C. Incorrect.** A second run with zero changes reports configuration convergence within the task's scope. The interface check is separate evidence.
- **D. Incorrect.** The second run matched the candidate in running configuration, and the configured description persisted.

Official reference

- [Cisco IOS configuration module comparison and return values](https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_config_module.html)

## M01-080 — C (2.1.c)

Bank source: [I027](study-infrastructure-as-code.md#i027) · [original rationale](study-infrastructure-as-code.md#i027)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Only the index is restored.
- **B. Incorrect.** The staged change is removed from the index.
- **C. Correct.** With --staged the default source is HEAD and the working tree is unchanged.
- **D. Incorrect.** No --worktree flag was supplied.

Official reference: https://git-scm.com/docs/git-restore

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-081 — A, E (2.3.c)

Bank source: [Z034](study-infrastructure-as-code.md#z034) · [original rationale](study-infrastructure-as-code.md#z034)

Source: [A133](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Correct.** GitLab queues jobs with the same resource-group key across pipelines in the project. The expanded device ID allows different devices to use separate groups.
- **B. Incorrect.** Another deployment can change the pre-state between an earlier check and the deploy job acquiring the group.
- **C. Incorrect.** Interruptibility controls cancellation behavior. It does not serialize jobs.
- **D. Incorrect.** One shared group serializes different devices as well, violating the parallelism requirement.
- **E. Correct.** The check runs while the per-device lock is held. An earlier job could have updated the device while this job waited, so the script must compare against the newly observed pre-state.

Official references

- [GitLab 17.11 resource groups](https://archives.docs.gitlab.com/17.11/ci/resource_groups/)
- [GitLab 17.11 CI/CD YAML, resource_group](https://archives.docs.gitlab.com/17.11/ci/yaml/#resource_group)

## M01-082 — C (1.6)

Bank source: [Z059](study-network-automation.md#z059) · [original rationale](study-network-automation.md#z059)

Source: [A057](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Incorrect.** The decoder’s expected audience must come from local policy. Reading it from the token makes the audience check meaningless.
- **B. Incorrect.** Merely requiring `aud` establishes presence. Disabling audience verification allows a token intended for weekly reporting.
- **C. Correct.** PyJWT with signature verification enabled checks the configured audience and the expiry value. Requiring `exp` also rejects a token with no expiry claim. The fixture is unexpired but fails its audience check.
- **D. Incorrect.** The audience is checked, but an expired token can pass because expiry verification is disabled.

Official references

- [PyJWT 2.10.1 API reference, decode](https://pyjwt.readthedocs.io/en/2.10.1/api.html#jwt.decode)
- [RFC 7519 §4.1.3–4.1.4, audience and expiration time](https://www.rfc-editor.org/rfc/rfc7519.html#section-4.1.3)

## M01-083 — C (2.1.b)

Bank source: [Z089](study-infrastructure-as-code.md#z089) · [original rationale](study-infrastructure-as-code.md#z089)

Source: [A153](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** This applies changes without creating the required commit.
- **B. Incorrect.** This integrates branch history, potentially including unrelated changes.
- **C. Correct.** The -x option appends the original commit reference to the new commit message for a conflict-free pick.
- **D. Incorrect.** Signoff adds a Signed-off-by trailer, not the original commit reference.

Official reference: https://git-scm.com/docs/git-cherry-pick/2.43.0

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

## M01-084 — B (2.2)

Bank source: [Z132](study-infrastructure-as-code.md#z132) · [original rationale](study-infrastructure-as-code.md#z132)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Always can run despite a failed approval.
- **B. Correct.** False makes this manual job blocking and its successful completion required before the later default stage.
- **C. Incorrect.** Outside rules, manual jobs default to optional; true preserves that behavior.
- **D. Incorrect.** Interruptibility controls cancellation, not blocking behavior.

Official references: https://docs.gitlab.com/ci/jobs/job_control/#types-of-manual-jobs

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-085 — A, C (3.6)

Bank source: [O016](study-operations.md#o016) · [original rationale](study-operations.md#o016)

Source: [A233](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Correct.** Requests distinguishes the connect timeout from the wait for response bytes. The bounded read loop must complete before parsing. A read timeout bounds inactivity rather than aggregate transfer duration.
- **B. Incorrect.** Compression can change byte size substantially. A small wire payload can exceed the decoded budget.
- **C. Correct.** `iter_content` decodes gzip for the caller. Counting those bytes before extending a buffer gates the payload size that would reach the parser.
- **D. Incorrect.** Fetching `content` loads the entire decoded payload. Checking afterward permits the memory use the gate is meant to prevent.
- **E. Incorrect.** Chunked responses can omit Content-Length. Compressed length would also be the wrong quantity for the decoded limit.

Official references

- [Requests, raw and decoded response content](https://requests.readthedocs.io/en/latest/user/quickstart/#raw-response-content)
- [Requests, timeout behavior](https://requests.readthedocs.io/en/latest/user/advanced/#timeouts)

## M01-086 — B (1.6)

Bank source: [Z145](study-network-automation.md#z145) · [original rationale](study-network-automation.md#z145)

Source: [A088](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** Matching hostname does not provide TLS.
- **B. Correct.** The scheme is part of the security boundary.
- **C. Incorrect.** Method preservation does not authorize a downgrade.
- **D. Incorrect.** Plain HTTP lacks the required authenticated transport.

Official reference: https://www.rfc-editor.org/rfc/rfc9110.html#section-4.2.2

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-087 — D (4.1)

Bank source: [X036](study-ai-automation.md#x036) · [original rationale](study-ai-automation.md#x036)

Source: [A247](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Incorrect.** Missing schema and fixture.
- **B. Incorrect.** Restricted and lacks implementation.
- **C. Incorrect.** Still includes restricted inventory.
- **D. Correct.** Supplies the required interfaces and respects the restriction.

Official reference: https://doi.org/10.6028/NIST.AI.600-1

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-088 — A, D (3.1)

Bank source: [O002](study-operations.md#o002) · [original rationale](study-operations.md#o002)

Source: [A182](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Correct.** The known restart makes the cross-lifetime difference invalid. Retaining poll 3 gives the new lifetime a valid first sample.
- **B. Incorrect.** The readings in a single new lifetime may be differenced without waiting for the cumulative total to exceed the old value.
- **C. Incorrect.** Zero would be an invented measurement. The interval is unknown because it spans a discontinuity.
- **D. Correct.** The increase after reboot is 10 million octets in 10 seconds, or 8 million bits per second.
- **E. Incorrect.** Width describes the representation and possible wrap. The independently observed reboot identifies this decrease as a discontinuity.

Official references

- [RFC 2863, IF-MIB counter discontinuity and `ifHCInOctets`](https://www.rfc-editor.org/rfc/rfc2863.html#section-6)

## M01-089 — A (4.4)

Bank source: [X021](study-ai-automation.md#x021) · [original rationale](study-ai-automation.md#x021)

Source: [A279](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Correct.** The first operation may have committed before its response was lost; readback reduces duplicate-write risk.
- **B. Incorrect.** Transmission does not establish a successful change.
- **C. Incorrect.** A response timeout does not prove nonexecution.
- **D. Incorrect.** A new reference defeats correlation and can create another policy.

Official reference: https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-090 — A (1.4)

Bank source: [Z142](study-network-automation.md#z142) · [original rationale](study-network-automation.md#z142)

Source: [A078](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Correct.** The worker exception is re-raised by result(); cancellation is checked separately.
- **B. Incorrect.** The identities are not exchanged.
- **C. Incorrect.** Both paths explicitly record a status.
- **D. Incorrect.** Completion does not mean success.

Official reference: https://docs.python.org/3.12/library/concurrent.futures.html#future-objects

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-091 — B (3.5)

Bank source: [O048](study-operations.md#o048) · [original rationale](study-operations.md#o048)

Source: [A223](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** The new URL identity would not match the stated certificate.
- **B. Correct.** A CA bundle enables chain validation, while the matching hostname supports identity validation.
- **C. Incorrect.** Warning suppression does not restore verification.
- **D. Incorrect.** cert configures client authentication, not server trust; verification remains disabled.

Official references: https://requests.readthedocs.io/en/stable/user/advanced/#ssl-cert-verification

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-092 — D (2.1.a)

Bank source: [Z108](study-infrastructure-as-code.md#z108) · [original rationale](study-infrastructure-as-code.md#z108)

Source: [A093](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** Leaves the index and working tree untouched, including the conflict.
- **B. Incorrect.** Continues the merge rather than abandoning it.
- **C. Incorrect.** Inverts a committed change, not an unfinished merge.
- **D. Correct.** Aborts the in-progress merge and reconstructs the clean pre-merge state.

Official reference: https://git-scm.com/docs/git-merge/2.43.0

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-093 — A (4.1)

Bank source: [X025](study-ai-automation.md#x025) · [original rationale](study-ai-automation.md#x025)

Source: [A248](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Correct.** Matching versioned evidence and independent validation address the compatibility requirement.
- **B. Incorrect.** Unsupported fields can cause rejection.
- **C. Incorrect.** Fine-tuning on one question does not establish the API contract.
- **D. Incorrect.** The prior conflicts with the requested contract.

Official reference: https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-094 — B (2.3.b)

Bank source: [Z114](study-infrastructure-as-code.md#z114) · [original rationale](study-infrastructure-as-code.md#z114)

Source: [A162](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** The candidate can sever the same path needed for recovery.
- **B. Correct.** It identifies the explicit lockout and requires a validated alternative before change.
- **C. Incorrect.** The earlier matching deny takes precedence.
- **D. Incorrect.** Encryption does not bypass an IP ACL.

Official reference: https://www.cisco.com/c/en/us/support/docs/security/ios-firewall/23602-confaccesslists.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-095 — D (4.5)

Bank source: [X058](study-ai-automation.md#x058) · [original rationale](study-ai-automation.md#x058)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Accuracy is not either required gate.
- **B. Incorrect.** Accuracy and recall are different.
- **C. Incorrect.** Precision is 15/(15+10).
- **D. Correct.** Recall=15/20 and precision=15/25; recall fails.

Official reference: https://scikit-learn.org/stable/modules/generated/sklearn.metrics.recall_score.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-096 — A (1.2)

Bank source: [Z140](study-network-automation.md#z140) · [original rationale](study-network-automation.md#z140)

Source: [A067](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Correct.** Terraform recognizes the refactoring and can avoid address-driven destruction and recreation.
- **B. Incorrect.** The declaration changes an address, not the remote arguments.
- **C. Incorrect.** Providers are not renamed by moved blocks.
- **D. Incorrect.** It is not an import of another object.

Official reference: https://developer.hashicorp.com/terraform/language/modules/develop/refactoring

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-097 — B (3.4)

Bank source: [O037](study-operations.md#o037) · [original rationale](study-operations.md#o037)

Source: [A214](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** Identity alone misses the state regression.
- **B. Correct.** The required fields are preserved and state differs.
- **C. Incorrect.** This would reject permitted uptime changes.
- **D. Incorrect.** Uptime is explicitly not an invariant.

Official reference: https://developer.cisco.com/docs/pyats/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M01-098 — D (2.5)

Bank source: [Z086](study-infrastructure-as-code.md#z086) · [original rationale](study-infrastructure-as-code.md#z086)

Source: [A141](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** The shell exits immediately.
- **B. Incorrect.** The shell lifetime is bounded by sleep rather than the collector.
- **C. Incorrect.** Tail can keep the container running after the collector fails and does not propagate its exit status.
- **D. Correct.** The exec-form command makes the foreground collector the main container process, so its lifetime and exit status govern the container.

Official reference: https://docs.docker.com/reference/dockerfile/#cmd

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

## M01-099 — C (1.1)

Bank source: [Z005](study-network-automation.md#z005) · [original rationale](study-network-automation.md#z005)

- **A. Incorrect.** delegate_facts changes fact ownership, not batching.
- **B. Incorrect.** throttle limits concurrency, not invocation count.
- **C. Correct.** a separate localhost play runs once independently of the three serial batches; its registered result remains available through hostvars for this playbook run.
- **D. Incorrect.** removing delegation changes execution location, not run_once per-batch semantics.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_strategies.html#running-on-a-single-machine-with-run-once

## M01-100 — A (1.1)

Bank source: [Z028](study-network-automation.md#z028) · [original rationale](study-network-automation.md#z028)

Source: [A063](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Correct.** Matching the canonical running-config text in the correct parent gives the module an existing line to match on the second run.
- **B. Incorrect.** Disabling comparison allows the task to send commands even when the same configuration already exists.
- **C. Incorrect.** This overrides reporting. It leaves the comparison and possible command transmission intact.
- **D. Incorrect.** Block replacement controls what gets sent when a difference is detected. The abbreviated candidate still differs from canonical device text.

Official references

- [Cisco IOS collection, ios_config notes and match/replace parameters](https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_config_module.html)
- [Cisco IOS collection v11.4.1 ios_config source and option documentation](https://github.com/ansible-collections/cisco.ios/blob/v11.4.1/plugins/modules/ios_config.py)

