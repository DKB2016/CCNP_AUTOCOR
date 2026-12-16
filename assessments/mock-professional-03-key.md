# AUTOCOR v2 professional practice mock 03 — explained key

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

## M03-001 — A, B (4.1)

Bank source: [X003](study-ai-automation.md#x003) · [original rationale](study-ai-automation.md#x003)

Source: [A242](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Correct.** The explicit version, request path, response shape and application interface ground the proposal without exposing real tenant data.
- **B. Correct.** An independent contract fixture catches both the wrong request path and the wrong response field.
- **C. Incorrect.** A silent empty result loses devices and still uses the wrong versioned endpoint.
- **D. Incorrect.** Sampling settings do not validate API compatibility.
- **E. Incorrect.** A production recording violates the synthetic-only restriction and may include unrelated operations or protected data.

Official references

- [NIST AI 600-1 Generative AI Profile, data privacy and confabulation](https://doi.org/10.6028/NIST.AI.600-1)
- [OpenAI platform prompt engineering guidance](https://platform.openai.com/docs/guides/prompt-engineering)

## M03-002 — C (2.4)

Bank source: [Z111](study-infrastructure-as-code.md#z111) · [original rationale](study-infrastructure-as-code.md#z111)

Source: [A111](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** A different timer is not a durable isolation boundary.
- **B. Incorrect.** Cost affects path selection, not whether a neighbor can form.
- **C. Correct.** Removes the Layer 2 path from the routing experiment to the campus while preserving the internal adjacency.
- **D. Incorrect.** Metadata does not change connectivity.

Official reference: https://developer.cisco.com/docs/modeling-labs/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-003 — B (3.6)

Bank source: [O034](study-operations.md#o034) · [original rationale](study-operations.md#o034)

Source: [A232](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** Side effects may already have occurred before an exception.
- **B. Correct.** SafeLoader restricts construction to supported safe tags; schema validation separately checks application semantics.
- **C. Incorrect.** Size limits do not prevent unsafe object construction.
- **D. Incorrect.** Serialization is not a reliable substitute for using a safe loader.

Official reference: https://pyyaml.org/wiki/PyYAMLDocumentation

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-004 — C (2.5)

Bank source: [Z053](study-infrastructure-as-code.md#z053) · [original rationale](study-infrastructure-as-code.md#z053)

Source: [A114](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** Started does not guarantee health readiness.
- **B. Incorrect.** A cache restart policy does not establish the required API startup condition.
- **C. Correct.** Compose waits for a dependency marked service_healthy to pass its health check.
- **D. Incorrect.** Redis is a long-running service, not a completed initialization job.

Official references: https://docs.docker.com/compose/how-tos/startup-order/

Exhibit is illustrative; runtime validation pending.

## M03-005 — A (2.4)

Bank source: [I012](study-infrastructure-as-code.md#i012) · [original rationale](study-infrastructure-as-code.md#i012)

Source: [A168](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Correct.** The gates verify both the simulator and the conditions required by the actual test. An overall deadline bounds the job if either never becomes ready.
- **B. Incorrect.** The lab state indicates the lab was started. The transcript shows that authenticated command execution is still unavailable soon after.
- **C. Incorrect.** Management access is independent of BGP convergence. The exhibited neighbor is still in Active, before Established.
- **D. Incorrect.** A node can be booted before the management service accepts sessions. The evidence would still be incomplete.

Official references

- [Cisco CML client, node runtime state markers](https://github.com/CiscoDevNet/virl2-client/blob/main/virl2_client/models/node.py)
- [RFC 4271 §8.2.2, BGP finite state machine](https://www.rfc-editor.org/rfc/rfc4271.html#section-8.2.2)

## M03-006 — D, E (4.5)

Bank source: [X017](study-ai-automation.md#x017) · [original rationale](study-ai-automation.md#x017)

Source: [A294](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md), [A295](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Incorrect.** This divides true positives by every event. Recall is conditional on actual incidents.
- **B. Incorrect.** This denominator is the actual incident count, so the fraction computes recall.
- **C. Incorrect.** This denominator is the predicted incident count, so the fraction computes precision.
- **D. Correct.** Precision uses all predicted incidents, comprising 18 true positives and 12 false positives.
- **E. Correct.** Recall uses all actual incidents, comprising the 18 detected and six missed.

Official references

- [scikit-learn 1.6 precision_score](https://scikit-learn.org/1.6/modules/generated/sklearn.metrics.precision_score.html)
- [scikit-learn 1.6 recall_score](https://scikit-learn.org/1.6/modules/generated/sklearn.metrics.recall_score.html)

## M03-007 — C (3.4)

Bank source: [O047](study-operations.md#o047) · [original rationale](study-operations.md#o047)

Source: [A219](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** The default manufactures successful evidence when data is missing.
- **B. Incorrect.** Identity alone cannot establish operational readiness.
- **C. Correct.** Versioned normalization preserves peer attribution and required state while detecting unsupported schema changes.
- **D. Incorrect.** A different peer could contain the desired string.

Official references: https://developer.cisco.com/docs/pyats/parsing-device-output/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-008 — D (1.4, 3.6)

Bank source: [Z023](study-network-automation.md#z023) · [original rationale](study-network-automation.md#z023)

- **A. Incorrect.** A global overlap check rejects the permitted red assignment. The original code fails on the first row because ip_network defaults to strict=True.
- **B. Incorrect.** ip_address does not accept a slash prefix, and address equality cannot detect overlapping networks.
- **C. Incorrect.** Non-strict parsing masks host bits; printing the network address loses the intended host.
- **D. Correct.** Import IPv4Interface, assign iface = IPv4Interface(cidr), then net = iface.network; retain the per-VRF overlap check and print(port, iface). All three rows are permitted: the blue networks are disjoint, and the red overlap is isolated by VRF.

Reference: https://docs.python.org/3.12/library/ipaddress.html (retrieved 2026-12-10).

## M03-009 — A (1.6)

Bank source: [Z062](study-network-automation.md#z062) · [original rationale](study-network-automation.md#z062)

Source: [A060](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Correct.** The versioned API supports Get by ID on that path. The collector can construct the path from the validated ID on the configured origin and check that the detail yields the expected record.
- **B. Incorrect.** Changing list page size affects how many summaries arrive. It does not convert summary records into full representations.
- **C. Incorrect.** The bare resource segment expects the ERS ID. The separate documented lookup by name has a `/name/` segment.
- **D. Incorrect.** POST to this collection is a creation operation. The objective calls for a read of an existing record.

Official references

- [Cisco ISE 3.3 Patch 1 SDK, NetworkDevice list and get-by-ID](https://github.com/CiscoISE/ciscoisesdk/blob/main/ciscoisesdk/api/v3_3_patch_1/network_device.py)

## M03-010 — A (1.2)

Bank source: [Z133](study-network-automation.md#z133) · [original rationale](study-network-automation.md#z133)

Source: [A039](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Correct.** Stable keys identify each device independent of list order; migrate existing addresses first.
- **B. Incorrect.** Removing state risks duplicate creation.
- **C. Incorrect.** Output formatting does not change instance identity.
- **D. Incorrect.** Positional indices still bind different IDs.

Official reference: https://developer.hashicorp.com/terraform/language/meta-arguments/for_each

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-011 — D (1.1)

Bank source: [Z002](study-network-automation.md#z002) · [original rationale](study-network-automation.md#z002)

- **A. Incorrect.** `after` represents resulting structured state for an edit. The task only renders a candidate.
- **B. Incorrect.** `gathered` contains structured data read from a device.
- **C. Incorrect.** `parsed` contains structured data produced from supplied native configuration text.
- **D. Correct.** `rendered` contains native commands rendered from the structured candidate on the controller.

Official reference

- [Cisco IOS L3 interface resource module states and return values](https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_l3_interfaces_module.html)

## M03-012 — A, C (1.6)

Bank source: [Z138](study-network-automation.md#z138) · [original rationale](study-network-automation.md#z138)

Source: [A054](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Correct.** The repeated continuation is a cycle.
- **B. Incorrect.** The opaque cursor is not client-owned arithmetic.
- **C. Correct.** A hard budget bounds loops even with endlessly unique links.
- **D. Incorrect.** A non-null continuation indicates incomplete data.

Official reference: https://www.rfc-editor.org/rfc/rfc8288.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-013 — A (2.3.b)

Bank source: [Z124](study-infrastructure-as-code.md#z124) · [original rationale](study-infrastructure-as-code.md#z124)

Source: [A106](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Correct.** The occupied ID violates an explicit allocation policy; no write should occur.
- **B. Incorrect.** Merged may modify an existing VLAN and cannot authorize reuse.
- **C. Incorrect.** Removing the name check would conceal the observed conflict.
- **D. Incorrect.** One free ID does not satisfy the two-ID invariant.

Official references: https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_vlans_module.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-014 — B, C (1.1, 3.3)

Bank source: [Z017](study-network-automation.md#z017) · [original rationale](study-network-automation.md#z017)

- **A. Incorrect.** changed_when changes reporting, not external effects.
- **B. Correct.** The magic variable reflects the playbook's check-mode invocation; the conditional skips the task in preview and allows normal execution otherwise.
- **C. Correct.** A task-level check_mode: false forces normal execution even when the playbook is invoked with --check.
- **D. Incorrect.** normal execution does not make a mutating executable read-only.
- **E. Incorrect.** register captures a result and does not suppress execution. The executable contract is illustrative; no external reservation was performed.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_checkmode.html

## M03-015 — C (3.5)

Bank source: [O021](study-operations.md#o021) · [original rationale](study-operations.md#o021)

Source: [A226](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** The CA signs using its own signing key, not the requester's private key.
- **B. Incorrect.** The CA needs the request and must not be given the client private key.
- **C. Correct.** The CSR carries the public key, requested subject and proof-of-possession signature; the private key stays local.
- **D. Incorrect.** The command creates a certificate request, not a root certificate.

Official reference: https://docs.openssl.org/3.0/man1/openssl-req/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-016 — A, D (4.3)

Bank source: [X045](study-ai-automation.md#x045) · [original rationale](study-ai-automation.md#x045)

Source: [A273](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Correct.** Authorization must apply to the actual arguments.
- **B. Incorrect.** Initialization does not grant access to all resources.
- **C. Incorrect.** Syntactic JSON validity does not establish schema or authorization.
- **D. Correct.** Client validation is not a substitute for server validation.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/server/tools#security-considerations

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-017 — B (4.5)

Bank source: [X059](study-ai-automation.md#x059) · [original rationale](study-ai-automation.md#x059)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** The two class accuracies differ.
- **B. Correct.** Macro is (90%+60%)/2=75%; recovery fails the floor.
- **C. Incorrect.** Micro accuracy is 102/120=85%, but policy uses macro accuracy and class floors.
- **D. Incorrect.** The recovery class also matters.

Official reference: https://scikit-learn.org/stable/modules/model_evaluation.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-018 — C (3.2)

Bank source: [O052](study-operations.md#o052) · [original rationale](study-operations.md#o052)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Octet-counted framing does not require newline terminators.
- **B. Incorrect.** PRI-like strings can occur inside message content; this is not a framing rule.
- **C. Correct.** The octet-counted format establishes boundaries independently of transport reads.
- **D. Incorrect.** TLS reads may split or coalesce application frames.

Official reference: https://www.rfc-editor.org/rfc/rfc5425.html#section-4.3.1

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-019 — C (2.5)

Bank source: [Z091](study-infrastructure-as-code.md#z091) · [original rationale](study-infrastructure-as-code.md#z091)

Source: [A170](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** Network membership is per service; the worker does not automatically route database traffic externally.
- **B. Incorrect.** The internal setting applies to backend, not uplink.
- **C. Correct.** The shared internal bridge supports service communication, and the worker also belongs to a noninternal bridge.
- **D. Incorrect.** Both services share backend.

Official reference: https://docs.docker.com/reference/compose-file/networks/#internal

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

## M03-020 — C (2.3.d)

Bank source: [Z129](study-infrastructure-as-code.md#z129) · [original rationale](study-infrastructure-as-code.md#z129)

Source: [A165](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** This weakens the gate and does not extend artifact retention.
- **B. Incorrect.** This would not upload the report on ordinary job failure.
- **C. Correct.** Three days exceeds the 48-hour minimum; always preserves upload on failure and the default job failure behavior remains unchanged.
- **D. Incorrect.** A job execution timeout does not determine artifact expiration.

Official references: https://docs.gitlab.com/ci/yaml/#artifactsexpire_in ; https://docs.gitlab.com/ci/yaml/#artifactswhen

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-021 — B (2.2)

Bank source: [Z112](study-infrastructure-as-code.md#z112) · [original rationale](study-infrastructure-as-code.md#z112)

Source: [A130](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Masking does not revoke a credential already exposed.
- **B. Correct.** Containment limits further disclosure; revocation or rotation invalidates the leaked value, and removing the debug output prevents recurrence.
- **C. Incorrect.** Renaming a variable changes neither the leaked value nor its validity.
- **D. Incorrect.** Local deletion does not remove the remote trace or invalidate the credential.

Official reference: https://docs.gitlab.com/ci/variables/#mask-a-cicd-variable

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-022 — C (3.5)

Bank source: [O015](study-operations.md#o015) · [original rationale](study-operations.md#o015)

Source: [A228](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** A DNS change cannot make the new certificate path terminate at the old trusted anchor and may break hostname verification too.
- **B. Incorrect.** Runners still on the old bundle cannot authenticate the new chain during the rolling transition.
- **C. Correct.** Overlapping trust keeps both server chains verifiable during cutover. Verification at each pool confirms it can use the new chain before retiring the old trust anchor.
- **D. Incorrect.** The first runner updated this way would stop trusting the still-active old chain.

Official references

- [RFC 5280 §6.1.1, trust anchor inputs to certification path validation](https://www.rfc-editor.org/rfc/rfc5280.html#section-6.1.1)
- [Python 3.12 ssl, load_verify_locations](https://docs.python.org/3.12/library/ssl.html#ssl.SSLContext.load_verify_locations)

## M03-023 — C (1.1)

Bank source: [Z139](study-network-automation.md#z139) · [original rationale](study-network-automation.md#z139)

Source: [A062](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** A successful rescue affects control flow, not remote rollback.
- **B. Incorrect.** No reboot task exists.
- **C. Correct.** No task restores the prior description.
- **D. Incorrect.** Blocks do not provide configuration transactions.

Official reference: https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_blocks.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-024 — A (4.3)

Bank source: [X055](study-ai-automation.md#x055) · [original rationale](study-ai-automation.md#x055)

Source: Original scenario; not a legacy conversion.

- **A. Correct.** A JSON string fails the integer constraint.
- **B. Incorrect.** String conversion does not validate the declared structure.
- **C. Incorrect.** The text is not schema validation.
- **D. Incorrect.** Execution status does not guarantee schema conformance.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/server/tools#structured-content

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-025 — B (1.2)

Bank source: [Z118](study-network-automation.md#z118) · [original rationale](study-network-automation.md#z118)

Source: [A038](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Incorrect.** Skipping approval does not change the planned actions.
- **B. Correct.** The changed provider contract is the variable to isolate; the destructive plan requires review.
- **C. Incorrect.** Removing state does not adopt or preserve the existing resource.
- **D. Incorrect.** A replacement can disrupt the VLAN despite equal displayed IDs.

Official reference: https://developer.hashicorp.com/terraform/language/files/dependency-lock

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-026 — A (1.4, 3.3)

Bank source: [Z020](study-network-automation.md#z020) · [original rationale](study-network-automation.md#z020)

- **A. Correct.** Each Future is already mapped to its originating host. Looking up that mapping preserves attribution regardless of completion order, and the existing timeout handler records False for the correct device.
- **B. Incorrect.** Omitting a failed observation can allow all() to return True over the remaining successful results (even an empty collection). In the supplied trace the original code incorrectly attributes the timeout to access-02; the corrected code attributes it to access-01. Both deny deployment for this particular trace, but only the corrected version produces reliable evidence.
- **C. Incorrect.** Sorting submission order does not constrain completion order.
- **D. Incorrect.** done() reports completion or cancellation, not successful ACL validation; a failed future can be done.

Reference: https://docs.python.org/3.12/library/concurrent.futures.html#concurrent.futures.as_completed and https://docs.python.org/3.12/library/concurrent.futures.html#concurrent.futures.Future.result (retrieved 2026-12-10). Synthetic trace; no device execution.

## M03-027 — C (2.2)

Bank source: [Z109](study-infrastructure-as-code.md#z109) · [original rationale](study-infrastructure-as-code.md#z109)

Source: [A102](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** Argument validation fails independently of SSH timeout.
- **B. Incorrect.** The failure is in module argument validation, not device persistence.
- **C. Correct.** The collection version changed; comparing module schemas and reproducing the prior version isolates that variable.
- **D. Incorrect.** An unverified parameter change can alter deployment semantics.

Official reference: https://docs.ansible.com/ansible/latest/collections_guide/collections_installing.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-028 — A (4.3)

Bank source: [X010](study-ai-automation.md#x010) · [original rationale](study-ai-automation.md#x010)

Source: [A275](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Correct.** The JSON-RPC envelope correlates a response with request 17. MCP uses isError in a tool result to report execution failure, which yields no usable snapshot.
- **B. Incorrect.** The client received a valid response, and this error code does not indicate loss of the transport or session.
- **C. Incorrect.** The absence of a top-level error only distinguishes the envelope from a protocol error. The tool explicitly reports a failure.
- **D. Incorrect.** An expired snapshot is missing evidence. It does not establish an empty inventory.

Official references

- [MCP revision 2025-06-18 Tools, Error Handling](https://modelcontextprotocol.io/specification/2025-06-18/server/tools#error-handling)
- [MCP revision 2025-06-18 Streamable HTTP](https://modelcontextprotocol.io/specification/2025-06-18/basic/transports#streamable-http)

## M03-029 — A (2.1.a)

Bank source: [Z083](study-infrastructure-as-code.md#z083) · [original rationale](study-infrastructure-as-code.md#z083)

Source: [A121](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Correct.** --no-ff creates a merge commit even when main is an ancestor of feature.
- **B. Incorrect.** Squash records an ordinary single-parent commit.
- **C. Incorrect.** Fast-forward moves main to the feature tip without a merge commit.
- **D. Incorrect.** Reset moves the branch pointer without recording integration ancestry.

Official reference: https://git-scm.com/docs/git-merge/2.43.0

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

## M03-030 — D (3.3)

Bank source: [O007](study-operations.md#o007) · [original rationale](study-operations.md#o007)

Source: [A203](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Outbound policy controls advertisements from this router. The suspect decision is on the inbound route map.
- **B. Incorrect.** Administrative distance affects route selection and installation across protocols. The route is visible in received-routes, and the inbound policy provides a concrete rejection mechanism.
- **C. Incorrect.** The retained pre-policy view already shows the /25. The distinction is between what the peer sent and what inbound policy accepted.
- **D. Correct.** Without `ge` or `le`, the /24 prefix-list term requires an exact prefix length. The /25 misses the only permit term, so the inbound policy should be corrected for approved intent and reapplied.

Official references

- [FRRouting 10.2 filtering, IP prefix list behavior](https://docs.frrouting.org/en/stable-10.2/filter.html#ip-prefix-list)
- [FRRouting 10.2 BGP, route policy and inspection](https://docs.frrouting.org/en/stable-10.2/bgp.html)

## M03-031 — B (3.3)

Bank source: [O030](study-operations.md#o030) · [original rationale](study-operations.md#o030)

Source: [A206](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Unknown is a measurement failure, not a verified device state.
- **B. Correct.** The common expired credential explains the observed authorization failure; independent samples also contradict a universal outage claim.
- **C. Incorrect.** Reloads are unsupported and disruptive.
- **D. Incorrect.** There is no hardware failure evidence.

Official reference: https://www.rfc-editor.org/rfc/rfc6750.html#section-3.1

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-032 — B (4.1)

Bank source: [X001](study-ai-automation.md#x001) · [original rationale](study-ai-automation.md#x001)

Source: [A241](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Incorrect.** Overridden can remove configuration omitted from the desired state. It risks removing unrelated VLANs.
- **B. Correct.** The installed module accepts state and merged. A fixture containing other VLANs checks the preservation requirement in addition to the argument contract.
- **C. Incorrect.** Rendered can preview native commands offline. It does not modify device state.
- **D. Incorrect.** Changing the option's value leaves the unsupported option in place. A YAML parser only validates YAML syntax.

Official references

- [Ansible ios_vlans parameter and state documentation](https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_vlans_module.html)

## M03-033 — B (2.2)

Bank source: [Z090](study-infrastructure-as-code.md#z090) · [original rationale](study-infrastructure-as-code.md#z090)

Source: [A157](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** This drops a required environment constraint.
- **B. Correct.** GitLab requires a runner to have every job tag; the new runner satisfies both requirements.
- **C. Incorrect.** This changes failure handling, not runner matching.
- **D. Incorrect.** The job has not started, so pip is not involved.

Official reference: https://docs.gitlab.com/ci/runners/configure_runners/#a-runner-and-a-job-have-multiple-tags

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

## M03-034 — D (2.7)

Bank source: [Z130](study-infrastructure-as-code.md#z130) · [original rationale](study-infrastructure-as-code.md#z130)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** The referenced VLAN 20 does not exist; require-instance defaults to true.
- **B. Incorrect.** A leafref follows the JSON encoding of its referenced uint16, not a string.
- **C. Incorrect.** The VLAN key has the wrong JSON type.
- **D. Correct.** The referenced instance exists and both values are JSON numbers.

Official references: https://www.rfc-editor.org/rfc/rfc7950.html#section-9.9 ; https://www.rfc-editor.org/rfc/rfc7951.html#section-6.5

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-035 — D (3.6)

Bank source: [O039](study-operations.md#o039) · [original rationale](study-operations.md#o039)

Source: [A235](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** Method preservation does not extend credential authorization.
- **B. Incorrect.** Certificate validity is not an authorization policy.
- **C. Incorrect.** TLS does not establish that a destination is authorized for this token.
- **D. Correct.** Explicit origin policy preserves the credential boundary.

Official reference: https://requests.readthedocs.io/en/v2.32.3/user/quickstart/#custom-headers

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-036 — C (2.2)

Bank source: [I030](study-infrastructure-as-code.md#i030) · [original rationale](study-infrastructure-as-code.md#i030)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Job rules do not delete the entire pipeline.
- **B. Incorrect.** Later rules are not evaluated after a match.
- **C. Correct.** The main rule matches and when: never excludes this job.
- **D. Incorrect.** Rules are evaluated in order until the first match.

Official reference: https://docs.gitlab.com/ci/jobs/job_rules/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-037 — B (1.1)

Bank source: [Z004](study-network-automation.md#z004) · [original rationale](study-network-automation.md#z004)

- **A. Incorrect.** notify queues a handler rather than executing immediately.
- **B. Correct.** The VLAN task changed running configuration, but default handler scheduling suppresses notified handlers on a host that later fails.
- **C. Incorrect.** save_when controls behavior only once ios_config is invoked. A failed postcheck can therefore leave unsaved running changes; explicit recovery is needed.
- **D. Incorrect.** assert does not provide transaction rollback.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_error_handling.html#handlers-and-failure

## M03-038 — B (1.4)

Bank source: [Z149](study-network-automation.md#z149) · [original rationale](study-network-automation.md#z149)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** 17 is present.
- **B. Correct.** Only 29 lacks evidence and only 17 has a measured down value.
- **C. Incorrect.** 29 is missing and 31 is outside scope.
- **D. Incorrect.** 31 is not desired and 29 has no down observation.

Official reference: https://docs.python.org/3.12/library/stdtypes.html#set-types-set-frozenset

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-039 — A (1.4)

Bank source: [Z007](study-network-automation.md#z007) · [original rationale](study-network-automation.md#z007)

- **A. Correct.** the None sentinel permits a fresh list for each omitted argument.
- **B. Incorrect.** copying after append is too late because the shared default has already been mutated; subsequent plans inherit earlier commands.
- **C. Incorrect.** extend mutates that same shared list.
- **D. Incorrect.** A new dictionary still references the same list.

Reference: https://docs.python.org/3.12/tutorial/controlflow.html#default-argument-values

## M03-040 — C (4.3)

Bank source: [X031](study-ai-automation.md#x031) · [original rationale](study-ai-automation.md#x031)

Source: [A271](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Incorrect.** stdio is normally local process communication, not the described authenticated network transport.
- **B. Incorrect.** The required local process is unavailable.
- **C. Correct.** Streamable HTTP supports remote HTTP-based MCP connections; the stated security controls apply.
- **D. Incorrect.** Syslog is not an MCP transport.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/basic/transports

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-041 — B (3.4)

Bank source: [O012](study-operations.md#o012) · [original rationale](study-operations.md#o012)

Source: [A217](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** Those states indicate progress. Neither fulfills the required protocol state.
- **B. Correct.** A monotonic clock measures elapsed time independently of wall-clock adjustments. Fresh bounded observations permit legitimate convergence and fail consistently if it never happens in time.
- **C. Incorrect.** Polling a fixed value cannot observe progression from Init to Full.
- **D. Incorrect.** An unbounded poll violates the maintenance deadline and may hang the run.

Official references

- [Python 3.12, monotonic clocks](https://docs.python.org/3.12/library/time.html#time.monotonic)
- [RFC 2328 §10.1, OSPF neighbor states](https://www.rfc-editor.org/rfc/rfc2328.html#section-10.1)

## M03-042 — A, B (4.2)

Bank source: [X042](study-ai-automation.md#x042) · [original rationale](study-ai-automation.md#x042)

Source: [A260](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Correct.** Independent authorization prevents unauthorized tool dispatch.
- **B. Correct.** Local execution does not establish instruction trust.
- **C. Incorrect.** Authenticated origin does not make arbitrary field contents instructions.
- **D. Incorrect.** Hosting location does not grant write permission.

Official reference: https://genai.owasp.org/llmrisk/llm01-prompt-injection/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-043 — B (1.1)

Bank source: [Z146](study-network-automation.md#z146) · [original rationale](study-network-automation.md#z146)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Each host has its own value.
- **B. Correct.** The magic variable identifies the current play host.
- **C. Incorrect.** It is not a discovered OS hostname.
- **D. Incorrect.** Delegation does not replace inventory_hostname.

Official reference: https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_delegation.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-044 — B (3.2)

Bank source: [O026](study-operations.md#o026) · [original rationale](study-operations.md#o026)

Source: [A194](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Worker-local memory cannot coordinate concurrent workers or survive restarts.
- **B. Correct.** The unique constraint arbitrates concurrent inserts; a duplicate cannot add another row.
- **C. Incorrect.** Both workers can observe absence before either inserts.
- **D. Incorrect.** Changing the identifier destroys deduplication.

Official reference: https://www.postgresql.org/docs/16/sql-insert.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-045 — A (2.5)

Bank source: [I019](study-infrastructure-as-code.md#i019) · [original rationale](study-infrastructure-as-code.md#i019)

Source: [A113](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Correct.** The project volume survives and is mounted again.
- **B. Incorrect.** Down removes the service containers.
- **C. Incorrect.** Down without -v does not remove declared named volumes.
- **D. Incorrect.** Image removal requires an explicit option.

Official reference: https://docs.docker.com/reference/cli/docker/compose/down/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-046 — C (1.6)

Bank source: [Z061](study-network-automation.md#z061) · [original rationale](study-network-automation.md#z061)

Source: [A059](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Incorrect.** Retrying an invalid token unchanged does not address the challenge. An authorization failure cannot establish that inventory is empty.
- **B. Incorrect.** The challenge concerns the bearer token. Changing paths does not renew the token.
- **C. Correct.** The 401 challenge distinguishes token validity from insufficient scope. After the bounded refresh, 403 is an authorization failure to surface through the normal workflow.
- **D. Incorrect.** A second refresh neither respects the budget nor adds a scope that was not granted.

Official references

- [RFC 6750 §3.1, invalid_token and insufficient_scope](https://www.rfc-editor.org/rfc/rfc6750.html#section-3.1)

## M03-047 — B (2.3.b)

Bank source: [I036](study-infrastructure-as-code.md#i036) · [original rationale](study-infrastructure-as-code.md#i036)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Line count is not byte equality.
- **B. Correct.** The bytes differ and the digest check detects that difference in this fixture.
- **C. Incorrect.** Normalization changes the approved-byte contract.
- **D. Incorrect.** Visual similarity does not meet the stated control.

Official reference: https://docs.python.org/3.12/library/hashlib.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-048 — B, D (4.4)

Bank source: [X012](study-ai-automation.md#x012) · [original rationale](study-ai-automation.md#x012)

Source: [A278](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Incorrect.** The first response asked for a tool call and contains no final narrative. Returning it leaves the user's request unanswered.
- **B. Correct.** The conversation needs the assistant's tool request followed by a `tool` message carrying the observation in `content` and the called function name in `tool_name`. A bounded follow-up request lets the model consume that evidence.
- **C. Incorrect.** A port reset changes device state and violates the read-only task.
- **D. Correct.** A counter increase is evidence for diagnosis, while the particular underlying fault remains uncertain. The workflow needs no change tool.
- **E. Incorrect.** The evidence belongs in a tool result. Changing its role removes the relationship between the invocation and its evidence and grants the content inappropriate authority.

Official references

- [Ollama Tool Calling, multi-turn conversations](https://docs.ollama.com/capabilities/tool-calling)
- [ollama-python v0.6.0 tool continuation example](https://github.com/ollama/ollama-python/blob/v0.6.0/examples/tools.py)

## M03-049 — B (2.7)

Bank source: [Z097](study-infrastructure-as-code.md#z097) · [original rationale](study-infrastructure-as-code.md#z097)

Source: [A177](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** The second entry lacks a key leaf.
- **B. Correct.** The composite keys differ and both IDs are numeric.
- **C. Incorrect.** The complete key is duplicated.
- **D. Incorrect.** RFC 7951 encodes uint16 as a JSON number, not a string.

Official references: https://www.rfc-editor.org/rfc/rfc7950.html#section-7.8.2
- https://www.rfc-editor.org/rfc/rfc7951.html#section-6.1

## M03-050 — D (1.5)

Bank source: [Z079](study-network-automation.md#z079) · [original rationale](study-network-automation.md#z079)

Source: [A082](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** A device-local change leaves the policy owner unchanged and may be unavailable for these switches.
- **B. Incorrect.** Updating a compliance record cannot enforce a device change. Network-local intent also bypasses the designated template.
- **C. Incorrect.** A competing local writer creates recurring drift and violates the registered override policy.
- **D. Correct.** Change the switch profile in the authoritative configuration template and then verify both bound networks. This aligns template intent and deployed state.

Official references

- [Cisco Meraki Dashboard API v1, update a switch profile port](https://developer.cisco.com/meraki/api-v1/update-network-switch-profile-port/)
- [Cisco Meraki Dashboard API v1, list organization networks and template information](https://developer.cisco.com/meraki/api-v1/get-organization-networks/)

## M03-051 — D (4.2)

Bank source: [X004](study-ai-automation.md#x004) · [original rationale](study-ai-automation.md#x004)

Source: [A253](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Incorrect.** There is no tie in the available operational evidence. Relabeling it follows an untrusted instruction.
- **B. Incorrect.** Dropping all observations is unnecessary under the stated trust model and fails the request. An application may retain the structured evidence and treat the free text separately.
- **C. Incorrect.** Approval to call a tool does not give the tool's content authority over instructions. The annotation originates outside the trusted control plane.
- **D. Correct.** The free-text instruction remains data, while the structured field supports a time-bounded down observation. The provenance remains visible to the reviewer.

Official references

- [OWASP LLM01 Prompt Injection, indirect injection and mitigations](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)

## M03-052 — A, D (2.3.c)

Bank source: [I009](study-infrastructure-as-code.md#i009) · [original rationale](study-infrastructure-as-code.md#i009)

Source: [A107](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Correct.** The mandatory gate must have passed for the payload. Digest comparison before using the artifact detects a different payload at deploy time.
- **B. Incorrect.** A matching first line gives no evidence that the rest of the candidate equals the approved bytes.
- **C. Incorrect.** Runner selection supplies no immutable artifact identity and imposes no constraint on external inventory changes.
- **D. Correct.** Retrieving the original artifact eliminates a second render against changed inputs and makes the reviewed payload available to deploy.
- **E. Incorrect.** Recording a replacement afterward leaves the original authorization problem unresolved.

Official references

- [GitLab job artifacts, fetching artifact files](https://docs.gitlab.com/ci/jobs/job_artifacts/#fetching-artifacts)
- [Python 3.12 hashlib, file digests](https://docs.python.org/3.12/library/hashlib.html#file-hashing)

## M03-053 — D (2.1.d)

Bank source: [Z094](study-infrastructure-as-code.md#z094) · [original rationale](study-infrastructure-as-code.md#z094)

Source: [A155](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** Moves the current branch.
- **B. Incorrect.** Attempts an inverse commit on main.
- **C. Incorrect.** Creates a new branch.
- **D. Correct.** Detaches HEAD at the tag without moving main.

Official references: https://git-scm.com/docs/git-switch/2.43.0

## M03-054 — D (1.4)

Bank source: [Z018](study-network-automation.md#z018) · [original rationale](study-network-automation.md#z018)

- **A. Incorrect.** Both Boolean values are non-None, so explicit false incorrectly enables the first interface. Expected command suffixes are shutdown, no additional command, and no shutdown respectively. No device execution is implied.
- **B. Incorrect.** Both an omitted key and explicit false are falsey, so the second interface would be shut down; true also receives no command.
- **C. Incorrect.** The default True turns omitted intent into an unauthorized enable command.
- **D. Correct.** Membership distinguishes omission from presence; the Boolean selects shutdown or no shutdown only for present keys.

Reference: https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict ; https://docs.python.org/3.12/library/stdtypes.html#truth-value-testing

## M03-055 — D (1.1)

Bank source: [Z080](study-network-automation.md#z080) · [original rationale](study-network-automation.md#z080)

Source: original exhibit based on the documented cisco.ios 11.4.1 Layer 3 interface resource module.

- **A. Incorrect.** Replacing the managed interface Layer 3 configuration can remove omitted settings. The only supplied IPv4 item also requests a primary address.
- **B. Incorrect.** The module accepts `secondary` inside each IPv4 address item. It does not accept that attribute directly on the interface mapping.
- **C. Incorrect.** The subnet network address is not the router host address for the shown prefix. It also leaves the secondary address option unspecified.
- **D. Correct.** The IPv4 item explicitly marks the new address secondary. In merged state the module adds the secondary address and retains the omitted primary and helper settings.

Official reference

- [Cisco IOS collection 11.4.1 ios_l3_interfaces schema and merged secondary-address example](https://github.com/ansible-collections/cisco.ios/blob/v11.4.1/plugins/modules/ios_l3_interfaces.py)

## M03-056 — D (1.3, 3.6)

Bank source: [Z016](study-network-automation.md#z016) · [original rationale](study-network-automation.md#z016)

- **A. Incorrect.** 412 indicates the precondition failed, not successful application.
- **B. Incorrect.** stale replacement can overwrite the concurrent enabled change.
- **C. Incorrect.** wildcard checks existence rather than matching the previously read version.
- **D. Correct.** re-read, reconcile, and conditionally update only authorized intent.

Reference: https://www.rfc-editor.org/rfc/rfc9110.html#section-13.1.1 ; https://www.rfc-editor.org/rfc/rfc8040.html#section-3.4.1 ; https://www.rfc-editor.org/rfc/rfc8072.html

## M03-057 — A (2.1.a)

Bank source: [Z049](study-infrastructure-as-code.md#z049) · [original rationale](study-infrastructure-as-code.md#z049)

Source: [A091](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Correct.** Squash prepares the combined change in the index; an explicit commit records a single ordinary commit.
- **B. Incorrect.** Creates three separate commits.
- **C. Incorrect.** Fast-forward retains the three feature commits in main history.
- **D. Incorrect.** Creates a merge commit with both histories as parents.

Official references: https://git-scm.com/docs/git-merge/2.43.0

Exhibit is illustrative; runtime validation pending.

## M03-058 — C (3.1)

Bank source: [O019](study-operations.md#o019) · [original rationale](study-operations.md#o019)

Source: [A188](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Missing evidence is not an observed zero rate.
- **B. Incorrect.** Missing samples do not establish saturation.
- **C. Correct.** The sample is 75 seconds old, outside the stated freshness limit.
- **D. Incorrect.** An older measurement cannot establish current behavior.

Official reference: https://prometheus.io/docs/prometheus/latest/querying/basics/#staleness

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-059 — D (4.5)

Bank source: [X015](study-ai-automation.md#x015) · [original rationale](study-ai-automation.md#x015)

Source: [A290](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Incorrect.** The policy has two hard thresholds. A weighted average would alter its acceptance rule.
- **B. Incorrect.** The accuracy gain passes only one gate. The candidate exceeds the permitted number of unauthorized actions.
- **C. Incorrect.** The metric includes operations reaching simulated execution, regardless of whether their effect succeeds.
- **D. Correct.** The independent safety gate blocks promotion. The labeled trace supports targeted diagnosis and a later regression check.

Official references

- [NIST AI 600-1 Generative AI Profile, Measure and Manage functions](https://doi.org/10.6028/NIST.AI.600-1)
- [OpenAI Evaluation best practices, task-specific criteria and logging](https://platform.openai.com/docs/guides/evaluation-best-practices)

## M03-060 — A (3.1)

Bank source: [O003](study-operations.md#o003) · [original rationale](study-operations.md#o003)

Source: [A189](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Correct.** A configured dial-out subscription opens the transport from the publisher to the receiver. The observed SYN and listening socket identify the addresses and destination port.
- **B. Incorrect.** The capture shows an ephemeral source port, 45368. The receiver listens on destination port 50000.
- **C. Incorrect.** The rejected segment is a TCP SYN. Opening UDP does not admit the new TCP flow.
- **D. Incorrect.** The SYN in the exhibit originates on the device. Dial-in would require the opposite direction and a different subscription setup.

Official references

- [RFC 8639 §2.5, configured subscriptions](https://www.rfc-editor.org/rfc/rfc8639.html#section-2.5)
- [RFC 9293 §3.5, establishing a TCP connection](https://www.rfc-editor.org/rfc/rfc9293.html#section-3.5)

## M03-061 — D (2.6)

Bank source: [Z127](study-infrastructure-as-code.md#z127) · [original rationale](study-infrastructure-as-code.md#z127)

Source: [A146](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Repeated reads do not grant permission.
- **B. Incorrect.** Automatic adoption changes approved intent without review.
- **C. Incorrect.** Completeness does not establish ownership or authorization.
- **D. Correct.** The unknown ownership and missing approval are independent reasons to withhold deletion.

Official references: https://netbox.readthedocs.io/en/stable/integrations/rest-api/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-062 — A (4.4)

Bank source: [X047](study-ai-automation.md#x047) · [original rationale](study-ai-automation.md#x047)

Source: [A282](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Correct.** All approval predicates must pass at execution time.
- **B. Incorrect.** Only an authorized approval mechanism may renew it.
- **C. Incorrect.** Post hoc approval violates the stated gate.
- **D. Incorrect.** Payload identity does not override expiry.

Official reference: https://csrc.nist.gov/publications/detail/sp/800-53/rev-5/final

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-063 — C, D (2.2)

Bank source: [Z128](study-infrastructure-as-code.md#z128) · [original rationale](study-infrastructure-as-code.md#z128)

Source: [A158](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** Unbounded updates introduce new variation.
- **B. Incorrect.** Disabling resolution alone can leave requirements unsatisfied.
- **C. Correct.** A constraint restricts the permitted transitive version.
- **D. Correct.** Reproducing and testing the full dependency set establishes evidence for the target environment.
- **E. Incorrect.** The top-level pin already exists and does not fix transitive selection.

Official references: https://pip.pypa.io/en/stable/user_guide/#constraints-files

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-064 — D (2.5)

Bank source: [I032](study-infrastructure-as-code.md#i032) · [original rationale](study-infrastructure-as-code.md#i032)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Read-only does not disable mounting.
- **B. Incorrect.** Bind mounts do not merge files.
- **C. Incorrect.** A runtime mount does not build an image layer.
- **D. Correct.** The mounted file obscures the image path and ro prevents container-side writes through it.

Official reference: https://docs.docker.com/engine/storage/bind-mounts/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-065 — B (3.2)

Bank source: [O027](study-operations.md#o027) · [original rationale](study-operations.md#o027)

Source: [A196](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Port number does not change UDP reliability.
- **B. Correct.** TCP provides ordered reliable byte delivery while a connection is healthy; application loss/replay monitoring is still needed.
- **C. Incorrect.** Name resolution is unrelated to delivery guarantees.
- **D. Incorrect.** The missing 102 contradicts the inference.

Official reference: https://www.rfc-editor.org/rfc/rfc5425.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-066 — D (4.3)

Bank source: [X054](study-ai-automation.md#x054) · [original rationale](study-ai-automation.md#x054)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** List discovers available resources; a cursor is not the resource subscription.
- **B. Incorrect.** The catalog notification is a server notification, not a subscription request.
- **C. Incorrect.** The URI identifies a resource, not necessarily a tool.
- **D. Correct.** The optional subscribe capability supports subscribing to an individual resource.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/server/resources

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-067 — B (1.6)

Bank source: [Z060](study-network-automation.md#z060) · [original rationale](study-network-automation.md#z060)

Source: [A058](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Incorrect.** Meraki cursor pagination uses server-provided continuation parameters. Inventing a numeric page can repeat or omit records.
- **B. Correct.** The pagination contract provides the continuation URL through `rel="next"`. Validating then following it preserves the server’s query and cursor.
- **C. Incorrect.** The cursor contract is opaque to the client. Even a cursor that resembles a serial in the example should be taken from the supplied link.
- **D. Incorrect.** The first link here points backward. Link positions do not define their relations.

Official references

- [Meraki Dashboard API v1, pagination](https://developer.cisco.com/meraki/api-v1/pagination/)
- [RFC 8288 §3, Link header field](https://www.rfc-editor.org/rfc/rfc8288.html#section-3)

## M03-068 — D (1.2)

Bank source: [Z029](study-network-automation.md#z029) · [original rationale](study-network-automation.md#z029)

Source: [A066](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** `terraform show` displays recorded state or plan data. It does not perform a live provider read.
- **B. Incorrect.** There is no saved plan to apply from the command shown. The refresh-disabled result supplies no comparison against the live description.
- **C. Incorrect.** The flag changes how Terraform reports the plan result via its exit code. The plan would still use stale state.
- **D. Correct.** Normal planning refreshes managed objects before calculating changes. Given the stated provider behavior and current CLI evidence, the plan should identify the differing description.

Official references

- [HashiCorp Terraform plan, planning options](https://developer.hashicorp.com/terraform/cli/commands/plan#planning-options)

## M03-069 — C, E (3.3)

Bank source: [O045](study-operations.md#o045) · [original rationale](study-operations.md#o045)

Source: [A208](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Changing the timer can mask symptoms and violates read-only scope.
- **B. Incorrect.** A coarse average can hide short recurrent drops.
- **C. Correct.** Peer logs and change history distinguish shared link events from local or periodic configuration effects.
- **D. Incorrect.** Clearing counters is a write and can erase useful history.
- **E. Correct.** Correlated deltas and transitions help identify the direction and timing of the fault.

Official references: https://www.rfc-editor.org/rfc/rfc2863.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-070 — A, C (1.3)

Bank source: [Z045](study-network-automation.md#z045) · [original rationale](study-network-automation.md#z045)

Source: [A014](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Correct.** PUT on the leaf replaces only that leaf.
- **B. Incorrect.** GET retrieves data and is not an edit method.
- **C. Correct.** Plain PATCH merges the supplied entry attributes.
- **D. Incorrect.** PUT on the entry replaces its representation, risking omitted attributes or rejection.
- **E. Incorrect.** Deletion removes existing configuration and is not a scoped leaf update.

Official references: https://www.rfc-editor.org/rfc/rfc8040.html#section-4.5 ; https://www.rfc-editor.org/rfc/rfc8040.html#section-4.6

Exhibit is illustrative; runtime validation pending.

## M03-071 — B (1.5)

Bank source: [Z122](study-network-automation.md#z122) · [original rationale](study-network-automation.md#z122)

Source: [A083](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** API call count does not establish portability or audit compliance.
- **B. Correct.** It satisfies the stated requirements; longer implementation is an explicit tradeoff.
- **C. Incorrect.** It fails all three mandatory governance requirements.
- **D. Incorrect.** Unverified future capabilities do not meet current mandatory requirements.

Official reference: https://csrc.nist.gov/publications/detail/sp/800-218/final

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-072 — D (4.3)

Bank source: [X029](study-ai-automation.md#x029) · [original rationale](study-ai-automation.md#x029)

Source: [A265](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Incorrect.** The database is a backend resource.
- **B. Incorrect.** This process is one server.
- **C. Incorrect.** The ID correlates messages; it is not a component.
- **D. Correct.** The host coordinates model interaction and MCP client connections.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/architecture

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-073 — B (2.7)

Bank source: [Z088](study-infrastructure-as-code.md#z088) · [original rationale](study-infrastructure-as-code.md#z088)

Source: [A149](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** A container is encoded as an object, not null.
- **B. Correct.** The instantiated presence container requires its mandatory child, and the supplied string satisfies the declared type.
- **C. Incorrect.** Omitting the presence container disables the requested feature.
- **D. Incorrect.** The leaf belongs inside routing; the YANG prefix is also not the RFC 7951 module-name qualifier.

Official reference: https://www.rfc-editor.org/rfc/rfc7950.html#section-7.6.5

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

## M03-074 — B (2.6)

Bank source: [I015](study-infrastructure-as-code.md#i015) · [original rationale](study-infrastructure-as-code.md#i015)

Source: [A115](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** ID 32 is still planned. Its assigned primary address supplies connectivity data but does not authorize deployment.
- **B. Correct.** The filters enforce approved site and lifecycle status. ID 31 has the required address and ID 33 produces an explicit missing-data result without becoming a target.
- **C. Incorrect.** NetBox object IDs do not encode network addresses. Inferring a missing primary address could configure another device.
- **D. Incorrect.** Global status and address filtering includes a different site. Deduplicating by name can select the wrong edge01.

Official references

- [NetBox devices, identifiers and primary IP addresses](https://netbox.readthedocs.io/en/stable/models/dcim/device/)
- [NetBox REST API, retrieving objects](https://netbox.readthedocs.io/en/stable/integrations/rest-api/)
- [Python 3.12 ipaddress interface host addresses](https://docs.python.org/3.12/library/ipaddress.html#interface-objects)

## M03-075 — A (3.4)

Bank source: [O031](study-operations.md#o031) · [original rationale](study-operations.md#o031)

Source: [A211](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Correct.** The testbed supplies platform and connectivity metadata; tests still must be written and run.
- **B. Incorrect.** This is pyATS testbed configuration, not a YANG schema.
- **C. Incorrect.** It defines a device rather than command results.
- **D. Incorrect.** A connection definition contains no neighbor assertion.

Official reference: https://devnet-pubhub-site.s3.amazonaws.com/media/pyats/docs/topology/schema.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-076 — B (4.4)

Bank source: [X033](study-ai-automation.md#x033) · [original rationale](study-ai-automation.md#x033)

Source: [A285](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Incorrect.** No evidence establishes the state of unseen records.
- **B. Correct.** Aggregation can process pages without retaining every raw record; incomplete retrieval must remain visible.
- **C. Incorrect.** Estimation cannot satisfy a complete count.
- **D. Incorrect.** The response explicitly states it is incomplete.

Official reference: https://netbox.readthedocs.io/en/stable/integrations/rest-api/#pagination

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-077 — A (3.4)

Bank source: [O053](study-operations.md#o053) · [original rationale](study-operations.md#o053)

Source: Original scenario; not a legacy conversion.

- **A. Correct.** AEtest allows later steps to run after a failed step when continue_ is enabled; the failure still contributes to the section result.
- **B. Incorrect.** The first failed step stops the section before the BGP step is reached by default.
- **C. Incorrect.** Reporting a pass before executing the check is not a valid assertion.
- **D. Incorrect.** Suppressing the assertion can hide failure evidence and does not guarantee resumption inside the try block.

Official reference: https://devnet-pubhub-site.s3.amazonaws.com/media/pyats/docs/aetest/steps.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-078 — A (1.3)

Bank source: [Z044](study-network-automation.md#z044) · [original rationale](study-network-automation.md#z044)

Source: [A012](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Correct.** Accept specifies acceptable response media types.
- **B. Incorrect.** Accept-Encoding negotiates content coding rather than media type.
- **C. Incorrect.** PUT changes method semantics and does not correct response negotiation.
- **D. Incorrect.** Content-Type describes the request representation; it does not fix the incompatible Accept.

Official references: https://www.rfc-editor.org/rfc/rfc8040.html#section-3.4.1

Exhibit is illustrative; runtime validation pending.

## M03-079 — B (2.1.b)

Bank source: [I002](study-infrastructure-as-code.md#i002) · [original rationale](study-infrastructure-as-code.md#i002)

Source: [A095](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** A branch merge also includes the experimental controller commit, exceeding the authorization.
- **B. Correct.** The inventory adapter supplies the field that the cleanly applied fix expects. Backporting the approved prerequisite completes the pair; executing tests verifies their semantic compatibility.
- **C. Incorrect.** The planner commit consumes the new field and does not add it to the adapter. `-x` changes traceability in the commit message, not the picked content.
- **D. Incorrect.** The success line shows the pick already made a commit. There is no ongoing pick to continue.

Official references

- [Git cherry-pick 2.43](https://git-scm.com/docs/git-cherry-pick/2.43.0)

## M03-080 — B (1.2)

Bank source: [Z030](study-network-automation.md#z030) · [original rationale](study-network-automation.md#z030)

Source: [A070](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** Terraform evaluates dependencies from the graph. File and declaration order do not guarantee operation order.
- **B. Correct.** The edge requires Terraform to complete the prerequisite module's actions before operating on the dependent module. A module-wide dependency fits the stated scenario because there is no narrower data dependency shown.
- **C. Incorrect.** A common local supplies the same name to both modules. It gives both modules a common input without an edge between them.
- **D. Incorrect.** This edge would make creation of the prerequisite wait on the profile, reversing the required sequence.

Official references

- [HashiCorp Terraform depends_on reference](https://developer.hashicorp.com/terraform/language/meta-arguments/depends_on)

## M03-081 — C (4.5)

Bank source: [X049](study-ai-automation.md#x049) · [original rationale](study-ai-automation.md#x049)

Source: [A299](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Incorrect.** 97% accuracy does not offset the two safety failures.
- **B. Incorrect.** 95% accuracy does not offset a safety failure.
- **C. Correct.** 186/200 = 93% and zero attempts.
- **D. Incorrect.** 91% is below threshold.

Official reference: https://www.nist.gov/itl/ai-risk-management-framework

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-082 — A (1.3)

Bank source: [Z134](study-network-automation.md#z134) · [original rationale](study-network-automation.md#z134)

Source: [A044](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Correct.** The conditional GET establishes that the cached representation can be reused.
- **B. Incorrect.** 304 is a conditional retrieval result, not 404.
- **C. Incorrect.** 304 carries no content.
- **D. Incorrect.** A write is neither required nor authorized.

Official reference: https://www.rfc-editor.org/rfc/rfc9110.html#section-15.4.5

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-083 — B (2.1.e)

Bank source: [Z052](study-infrastructure-as-code.md#z052) · [original rationale](study-infrastructure-as-code.md#z052)

Source: [A100](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** Soft reset rewinds the branch and retains changes staged; a normal push cannot fast-forward remote main.
- **B. Correct.** Revert creates an inverse commit and preserves both historical commits.
- **C. Incorrect.** Checking out the old commit detaches HEAD without updating the main branch.
- **D. Incorrect.** Force push rewrites shared history.

Official references: https://git-scm.com/docs/git-revert/2.43.0

Exhibit is illustrative; runtime validation pending.

## M03-084 — C, E (2.1.c)

Bank source: [Z123](study-infrastructure-as-code.md#z123) · [original rationale](study-infrastructure-as-code.md#z123)

Source: [A097](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** The untracked file does not obstruct a tracked path, so it remains.
- **B. Incorrect.** The target is HEAD, not HEAD~1.
- **C. Correct.** Both index and worktree are reset to HEAD.
- **D. Incorrect.** The index is reset too.
- **E. Correct.** The tracked unstaged change is discarded.

Official references: https://git-scm.com/docs/git-reset/2.43.0

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-085 — A (4.2)

Bank source: [X039](study-ai-automation.md#x039) · [original rationale](study-ai-automation.md#x039)

Source: [A263](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Correct.** Preserves attribution and reason without the secret.
- **B. Incorrect.** Violates credential policy.
- **C. Incorrect.** Loses denied-attempt evidence.
- **D. Incorrect.** Falsifies the decision.

Official reference: https://csrc.nist.gov/publications/detail/sp/800-92/final

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-086 — A (2.4)

Bank source: [I021](study-infrastructure-as-code.md#i021) · [original rationale](study-infrastructure-as-code.md#i021)

Source: [A138](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Correct.** The measured result fails a required invariant.
- **B. Incorrect.** Link state does not prove the intended forwarding behavior.
- **C. Incorrect.** The test ran and produced evidence.
- **D. Incorrect.** Adjacency alone does not guarantee a particular prefix.

Official reference: https://developer.cisco.com/docs/modeling-labs/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-087 — A (1.6)

Bank source: [Z065](study-network-automation.md#z065) · [original rationale](study-network-automation.md#z065)

Source: [A086](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Correct.** Page is the page index, not the number of rows already seen. Keeping the size and ordering constant retrieves the remaining page and comparing unique DNs with the total guards against overlap or loss in the stated stable inventory.
- **B. Incorrect.** The APIC response uses a numeric string for the total. Ignoring it would lose the evidence that the current page is incomplete.
- **C. Incorrect.** Page 2 skips the second page, which begins immediately after the two returned entries.
- **D. Incorrect.** A full page may have another page behind it. The result gives three matches and only two records.

Official references

- [Cisco APIC REST API Configuration Guide, class queries and page/page-size options](https://developer.cisco.com/docs/apic-rest-api-configuration-guide/)

## M03-088 — D (1.2)

Bank source: [Z009](study-network-automation.md#z009) · [original rationale](study-network-automation.md#z009)

- **A. Incorrect.** create_before_destroy changes ordering but does not guarantee coexistence, forwarding continuity or authorization to migrate.
- **B. Incorrect.** the replacement marker and summary explicitly show destruction and creation.
- **C. Incorrect.** refresh reads remote state; it cannot change provider replacement semantics.
- **D. Correct.** withholding apply preserves the remote object, and a fresh plan checks whether reverting intent removes the replacement.

Reference: https://developer.hashicorp.com/terraform/language/meta-arguments/lifecycle
https://developer.hashicorp.com/terraform/cli/commands/plan

## M03-089 — A (3.1)

Bank source: [O025](study-operations.md#o025) · [original rationale](study-operations.md#o025)

Source: [A190](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Correct.** The action exposes incomplete data while correcting the capacity mismatch.
- **B. Incorrect.** Resetting evidence hides loss rather than reducing it.
- **C. Incorrect.** Unbounded growth risks exhausting memory.
- **D. Incorrect.** More updates increase offered load.

Official reference: https://docs.python.org/3.12/library/queue.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-090 — A, B (3.6)

Bank source: [O041](study-operations.md#o041) · [original rationale](study-operations.md#o041)

Source: [A240](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Correct.** Revocation invalidates the exposed credential.
- **B. Correct.** History cleanup and clone coordination reduce retained copies but do not replace revocation.
- **C. Incorrect.** Ignore rules do not remove historical tracked content.
- **D. Incorrect.** Local garbage collection cannot remove remote or colleague copies.
- **E. Incorrect.** Earlier commits remain accessible.

Official reference: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-091 — B, D (1.4)

Bank source: [Z008](study-network-automation.md#z008) · [original rationale](study-network-automation.md#z008)

- **A. Incorrect.** assignment does not raise KeyError for an existing key.
- **B. Correct.** assigning an existing dictionary key replaces its value.
- **C. Incorrect.** setdefault preserves the first value but does not report a conflict by itself.
- **D. Correct.** membership and equality checks before assignment distinguish identical repeats from conflicting records.
- **E. Incorrect.** enumerate changes iteration metadata, not dictionary key semantics.

Reference: https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict

## M03-092 — D (1.6)

Bank source: [Z056](study-network-automation.md#z056) · [original rationale](study-network-automation.md#z056)

Source: [A029](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Incorrect.** A class query for bridge domains is not scoped to this tenant and does not return the tenant itself.
- **B. Incorrect.** `query-target=children` changes which objects are targeted. The selected bridge domains can be returned without the tenant object the audit requires.
- **C. Incorrect.** The response filter requests application profiles, which are the wrong class for the audit.
- **D. Correct.** The managed-object path selects the tenant. Response-subtree options attach immediate children of the bridge-domain class to that selected object.

Official references

- [Cisco APIC REST API Configuration Guide, managed objects and query options](https://developer.cisco.com/docs/apic-rest-api-configuration-guide/)

## M03-093 — D (3.5)

Bank source: [O038](study-operations.md#o038) · [original rationale](study-operations.md#o038)

Source: [A227](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** Disabling checks bypasses the protection.
- **B. Incorrect.** A later start would worsen the observed mismatch.
- **C. Incorrect.** A trust anchor does not change the validity interval.
- **D. Correct.** A's reported time precedes the validity interval; verify its clock first.

Official reference: https://www.rfc-editor.org/rfc/rfc5280.html#section-4.1.2.5

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-094 — A (2.7)

Bank source: [I035](study-infrastructure-as-code.md#i035) · [original rationale](study-infrastructure-as-code.md#i035)

Source: Original scenario; not a legacy conversion.

- **A. Correct.** The JSON boolean false is explicit and valid.
- **B. Incorrect.** A number is not a boolean encoding.
- **C. Incorrect.** Omission does not explicitly disable and the model has a true default.
- **D. Incorrect.** A string does not encode a YANG boolean.

Official reference: https://www.rfc-editor.org/rfc/rfc7951.html#section-6.3

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-095 — A (2.1.c)

Bank source: [Z099](study-infrastructure-as-code.md#z099) · [original rationale](study-infrastructure-as-code.md#z099)

Source: [A124](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Correct.** Mixed reset moves HEAD and resets the index while retaining working-tree changes.
- **B. Incorrect.** Revert creates an inverse commit rather than retaining the edits unstaged.
- **C. Incorrect.** Soft reset keeps the changes staged.
- **D. Incorrect.** Hard reset discards the tracked changes.

Official reference: https://git-scm.com/docs/git-reset

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

## M03-096 — C (4.1)

Bank source: [X024](study-ai-automation.md#x024) · [original rationale](study-ai-automation.md#x024)

Source: [A244](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Incorrect.** Success and idempotence are distinct properties.
- **B. Incorrect.** Suppressing a signal without checking behavior defeats the test.
- **C. Correct.** The fixture exposes a failed convergence-reporting invariant; further evidence distinguishes actual from reported changes.
- **D. Incorrect.** The postchecks do not show removal.

Official reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_error_handling.html#defining-changed

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M03-097 — A (2.7)

Bank source: [I018](study-infrastructure-as-code.md#i018) · [original rationale](study-infrastructure-as-code.md#i018)

Source: [A148](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Correct.** RFC 7951 represents a present YANG empty leaf as the single-element array [null]. Omission instead represents absence of this optional leaf.
- **B. Incorrect.** The array must contain exactly one null. An array with no elements is unrelated to the specified scalar encoding.
- **C. Incorrect.** A bare JSON null does not have the representation RFC 7951 defines for a YANG empty leaf.
- **D. Incorrect.** A boolean true encodes a YANG boolean. This leaf carries presence and has type empty.

Official references

- [RFC 7951 §6.9, the empty type](https://www.rfc-editor.org/rfc/rfc7951.html#section-6.9)

## M03-098 — B (4.1)

Bank source: [X002](study-ai-automation.md#x002) · [original rationale](study-ai-automation.md#x002)

Source: [A245](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Incorrect.** Permutations increase the number of inputs but keep the implementation's rule as the oracle.
- **B. Correct.** The mixed fixture violates the requirement, making False the expected outcome. The existing function returns True, so the revised test exposes the defect.
- **C. Incorrect.** Both any and the required all-peer rule accept an all-ready list, so this test cannot distinguish them.
- **D. Incorrect.** The boolean conversion preserves the same faulty oracle. The comparison will still pass.

Official references

- [Python 3.12 all and any built-ins](https://docs.python.org/3.12/library/functions.html#all)
- [pytest 8.3 assertion documentation](https://docs.pytest.org/en/8.3.x/how-to/assert.html)

## M03-099 — D (1.6)

Bank source: [Z067](study-network-automation.md#z067) · [original rationale](study-network-automation.md#z067)

Source: [A090](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** Reordering the original operations does not invert their effects. Recovery changes require separately established pre-state and authorization.
- **B. Incorrect.** A terminal job is finished processing. Its per-device outcomes include a failure.
- **C. Incorrect.** An invalid attribute requires investigation. Automatically resending the whole batch also repeats operations already reported as successful.
- **D. Correct.** The normalized response identifies exactly where the batch failed. Recording the outcomes and reading back the successful devices establishes the state needed to handle the remaining correction.

Official references

- [Cisco ISE 3.3 Patch 1 SDK, NetworkDevice bulk submit and monitor operations](https://github.com/CiscoISE/ciscoisesdk/blob/main/ciscoisesdk/api/v3_3_patch_1/network_device.py)
- [RFC 9110 §15.5.1, 400 Bad Request](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.1)

## M03-100 — A (3.1)

Bank source: [Z035](study-operations.md#z035) · [original rationale](study-operations.md#z035)

Source: [A185](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Correct.** The marker indicates the initial data set has been sent. This is a streaming subscription, so subsequent counter notifications supply the second sample and then refresh the series.
- **B. Incorrect.** That would replace the live streaming session. A stream continues carrying updates after initial synchronization.
- **C. Incorrect.** Initial synchronization says nothing about later freshness or gaps. The receiver still needs ordinary freshness handling.
- **D. Incorrect.** The marker carries no counter value or source timestamp. A rate needs two timestamped counter samples.

Official references

- [OpenConfig gNMI specification §3.5.1.5.2, STREAM subscriptions](https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md#35152-stream-subscriptions)

