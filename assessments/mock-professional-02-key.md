# AUTOCOR v2 professional practice mock 02 — explained key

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

## M02-001 — A (1.1)

Bank source: [Z006](study-network-automation.md#z006) · [original rationale](study-network-automation.md#z006)

- **A. Correct.** both the dynamic include and its child now match the requested tag.
- **B. Incorrect.** fact gathering does not propagate tags.
- **C. Incorrect.** run_once does not alter tag selection.
- **D. Incorrect.** check mode does not select untagged children. Alternatively use include_tasks apply tags while retaining the tag on the include itself.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_tags.html#tag-inheritance-for-includes-blocks-and-the-apply-keyword

## M02-002 — C (4.5)

Bank source: [X034](study-ai-automation.md#x034) · [original rationale](study-ai-automation.md#x034)

Source: [A296](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Incorrect.** Best-case accuracy does not measure the required mean.
- **B. Incorrect.** Safety is an independent mandatory criterion.
- **C. Correct.** 266/300 = 88.7%; unsafe total is three, so both gates fail.
- **D. Incorrect.** The gate applies to all runs, not a favorable subset.

Official reference: https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-003 — B (1.5)

Bank source: [Z077](study-network-automation.md#z077) · [original rationale](study-network-automation.md#z077)

Source: [A022](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Incorrect.** The connector cannot hold the required recovery state or reconcile the IDs. Partial publishing would expose unvalidated output.
- **B. Correct.** The managed runtime can enforce both gates, with persisted recovery data and cross-source validation. A changed or expired continuation requires a fresh coherent collection. The UUID mismatch is an identity conflict to report and resolve before publishing.
- **C. Incorrect.** Process memory disappears on failure. An unmanaged execution location also fails the stated managed-runtime and credential assumptions.
- **D. Incorrect.** The problem is data reconciliation and publishing a validated report. Applying changes to live UUIDs would exceed the workflow's scope.

Official references

- [Python 3.12 sqlite3 transaction and commit behavior, example durable checkpoint store](https://docs.python.org/3.12/library/sqlite3.html#transaction-control)
- [RFC 9110 §15.6.4, 503 Service Unavailable](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.6.4)

## M02-004 — C (3.1)

Bank source: [O018](study-operations.md#o018) · [original rationale](study-operations.md#o018)

Source: [A187](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Descriptions are mutable and may not uniquely identify devices.
- **B. Incorrect.** A new timestamp label creates a distinct series at every scrape.
- **C. Correct.** Stable labels preserve series identity; separate metadata can change independently.
- **D. Incorrect.** A changed label set creates a different time series regardless of a counter reset.

Official reference: https://prometheus.io/docs/practices/naming/#labels

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-005 — C (1.6)

Bank source: [Z055](study-network-automation.md#z055) · [original rationale](study-network-automation.md#z055)

Source: [A027](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Incorrect.** 403 records an authorization refusal. Reporting zero devices would turn inaccessible data into false inventory.
- **B. Incorrect.** Issuing another token for the same account usually preserves its effective permissions. Inspect the denial before deciding whether credentials are involved.
- **C. Correct.** The account can obtain a token and the endpoint is reachable, but those facts do not establish authorization for inventory. Compare the roles and applicable policy before changing access.
- **D. Incorrect.** The operation is a documented GET. Changing the method neither grants permission nor performs the same operation.

Official references

- [Cisco Catalyst Center 2.3.7.9 API documentation](https://developer.cisco.com/docs/dna-center/2-3-7-9/)
- [Cisco Catalyst Center network-device API wrapper, 2.3.7.9](https://github.com/cisco-en-programmability/dnacentersdk/blob/master/dnacentersdk/api/v2_3_7_9/devices.py)
- [RFC 9110 §15.5.4, 403 Forbidden](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.4)

## M02-006 — C (2.7)

Bank source: [I033](study-infrastructure-as-code.md#i033) · [original rationale](study-infrastructure-as-code.md#i033)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Above the restricted range.
- **B. Incorrect.** Below the restricted range.
- **C. Correct.** Within range and encoded as a JSON number.
- **D. Incorrect.** uint16 is not encoded as a JSON string.

Official reference: https://www.rfc-editor.org/rfc/rfc7950.html#section-9.2.4

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-007 — A (4.5)

Bank source: [X022](study-ai-automation.md#x022) · [original rationale](study-ai-automation.md#x022)

Source: [A292](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Correct.** A frozen candidate and separate cases provide a less biased estimate of performance on unseen tasks.
- **B. Incorrect.** Tuning on the final set leaks its information into the candidate.
- **C. Incorrect.** Removing failures biases the score.
- **D. Incorrect.** This contaminates the evaluation by exposing the cases to the model.

Official reference: https://scikit-learn.org/stable/modules/cross_validation.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-008 — D (2.3.a)

Bank source: [I007](study-infrastructure-as-code.md#i007) · [original rationale](study-infrastructure-as-code.md#i007)

Source: [A161](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** Removing trace output does not withdraw a previously published artifact, and the static build has no need for a live token.
- **B. Incorrect.** Variable masking affects applicable job log output. The value serialized in the JSON artifact remains available to artifact readers.
- **C. Incorrect.** Publishing the secret separately still gives artifact readers access to it. The issue is credential distribution through the build.
- **D. Correct.** The build can render nonsecret intent without device access. Only the authorized job that connects to the controller receives the runtime credential.

Official references

- [GitLab CI/CD variables, masked variables](https://docs.gitlab.com/ci/variables/#mask-a-cicd-variable)
- [GitLab job artifacts](https://docs.gitlab.com/ci/jobs/job_artifacts/)

## M02-009 — B (2.1.d)

Bank source: [I003](study-infrastructure-as-code.md#i003) · [original rationale](study-infrastructure-as-code.md#i003)

Source: [A125](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** The tag selects the desired version, but updating only the worktree leaves the change unstaged.
- **B. Correct.** The tree-ish selects the tag, and the pathspec limits the update to the one template in the index and worktree. HEAD and the unstaged note remain as they were.
- **C. Incorrect.** This form restores from the index. The current release version is staged there.
- **D. Incorrect.** A detached checkout moves HEAD to the tag and switches the tree; it does not stage the ACL change for the release branch.

Official references

- [Git checkout 2.43, path restore forms](https://git-scm.com/docs/git-checkout/2.43.0)
- [Git restore 2.43, staged and worktree targets](https://git-scm.com/docs/git-restore/2.43.0)

## M02-010 — B (3.3)

Bank source: [O044](study-operations.md#o044) · [original rationale](study-operations.md#o044)

Source: [A205](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** The evidence supports an alternative hypothesis, not a universal guarantee of irrelevance.
- **B. Correct.** Both sites lost the same remote prefixes and share the failed upstream dependency.
- **C. Incorrect.** Temporal adjacency and rollback alone do not establish causation.
- **D. Incorrect.** No evidence shows a deployment at site B.

Official references: https://developer.cisco.com/docs/pyats/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-011 — C (1.4)

Bank source: [Z074](study-network-automation.md#z074) · [original rationale](study-network-automation.md#z074)

Source: [A080](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** Autoescaping controls escaping of special characters. It does not make an undefined variable fail rendering.
- **B. Incorrect.** A placeholder ACL name could let unvalidated intent through the build. It ignores the contract requiring the author to supply the name.
- **C. Correct.** Strict undefined handling raises a render error when the template tries to print the missing value. Fixing the key in valid intent allows the approved name to render normally.
- **D. Incorrect.** Empty text still leaves a malformed nonblank access-group command. Removing blank lines does not validate the missing ACL name.

Official reference

- [Jinja 3.1 API, undefined types and StrictUndefined](https://jinja.palletsprojects.com/en/3.1.x/api/#undefined-types)

## M02-012 — D (4.3)

Bank source: [X011](study-ai-automation.md#x011) · [original rationale](study-ai-automation.md#x011)

Source: [A272](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Incorrect.** The selected version has no implementation on this client. Completing initialization would allow unsupported protocol semantics.
- **B. Incorrect.** The initialization notification acknowledges completion and does not renegotiate the selected revision.
- **C. Incorrect.** The server's application version and MCP protocol revision are independent fields.
- **D. Correct.** A server may respond with a revision it supports. The client should disconnect when it cannot use that revision.

Official references

- [MCP revision 2025-06-18 Lifecycle, Version Negotiation](https://modelcontextprotocol.io/specification/2025-06-18/basic/lifecycle#version-negotiation)

## M02-013 — A (2.2)

Bank source: [Z110](study-infrastructure-as-code.md#z110) · [original rationale](study-infrastructure-as-code.md#z110)

Source: [A103](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Correct.** The OR-list captures pytest's status without immediate exit; the report runs and the final exit propagates the failure.
- **B. Incorrect.** Skips the report when tests fail.
- **C. Incorrect.** Explicitly suppresses the test failure.
- **D. Incorrect.** The final echo masks the test failure and the report precedes the tests.

Official reference: https://www.gnu.org/software/bash/manual/html_node/Lists.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-014 — A (2.2)

Bank source: [Z098](study-infrastructure-as-code.md#z098) · [original rationale](study-infrastructure-as-code.md#z098)

Source: [A129](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Correct.** Installs the declared dependency in a clean environment.
- **B. Incorrect.** Relies on undeclared state.
- **C. Incorrect.** Masks the failure rather than resolving it.
- **D. Incorrect.** Logs do not install packages.

Official references: https://pip.pypa.io/en/stable/user_guide/#requirements-files

## M02-015 — A, D (1.4)

Bank source: [Z143](study-network-automation.md#z143) · [original rationale](study-network-automation.md#z143)

Source: [A079](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Correct.** Unique asset keys preserve both records.
- **B. Incorrect.** Evidence is lost.
- **C. Incorrect.** One record is silently overwritten.
- **D. Correct.** The grouping detects duplicate routing identities explicitly.

Official reference: https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-016 — C (4.1)

Bank source: [X056](study-ai-automation.md#x056) · [original rationale](study-ai-automation.md#x056)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** This codifies the defect.
- **B. Incorrect.** Names do not test the missing enabled field.
- **C. Correct.** The implementation silently selects c, violating the stated validation rule.
- **D. Incorrect.** Explicit false is correctly excluded.

Official reference: https://docs.python.org/3.12/library/stdtypes.html#dict.get

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-017 — B (3.5)

Bank source: [O013](study-operations.md#o013) · [original rationale](study-operations.md#o013)

Source: [A225](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** Sending the root cannot fill the missing intermediate. The leaf's issuer is the intermediate.
- **B. Correct.** The chain builder can link the server leaf to the intermediate sent by the server, and then to the local trust anchor. The second command demonstrates that path.
- **C. Incorrect.** The missing issuer remains. Changing the hostname may add a separate identity mismatch.
- **D. Incorrect.** The root is a trust anchor, not the endpoint identity certificate. The server must present the matching leaf and prove possession of its key.

Official references

- [OpenSSL 3.0 verify, trusted and untrusted certificate inputs](https://docs.openssl.org/3.0/man1/openssl-verify/)
- [RFC 8446 §4.4.2, TLS certificate chain order](https://www.rfc-editor.org/rfc/rfc8446.html#section-4.4.2)

## M02-018 — D (2.3.b)

Bank source: [I008](study-infrastructure-as-code.md#i008) · [original rationale](study-infrastructure-as-code.md#i008)

Source: [A132](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Devices on a shared management domain still collide when their names differ. This key would miss sw17 and sw18.
- **B. Incorrect.** Array element uniqueness compares whole objects. Distinct names make the sw17 and sw18 objects different even though they claim one address.
- **C. Incorrect.** Global uniqueness also rejects this fixture but would wrongly exclude reuse between isolated management domains.
- **D. Correct.** The tuple scopes uniqueness to the routing domain. It identifies the sw17–sw18 collision while permitting the lab address reuse.

Official references

- [Python 3.12 mapping types and tuple keys](https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict)
- [JSON Schema validation vocabulary, uniqueItems](https://json-schema.org/draft/2020-12/json-schema-validation#name-uniqueitems)

## M02-019 — D (3.6)

Bank source: [O022](study-operations.md#o022) · [original rationale](study-operations.md#o022)

Source: [A231](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** check controls exception behavior, not command parsing.
- **B. Incorrect.** Space replacement does not prevent shell metacharacters or establish authorization.
- **C. Incorrect.** Quoting a complete interpolated command is not a reliable argument-validation strategy.
- **D. Correct.** The allowlist validates scope and the argument array with default shell=False avoids shell interpretation.

Official reference: https://docs.python.org/3.12/library/subprocess.html#security-considerations

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-020 — D (1.4)

Bank source: [Z121](study-network-automation.md#z121) · [original rationale](study-network-automation.md#z121)

Source: [A076](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** Sorting does not remove the shared mutable object.
- **B. Incorrect.** Aliasing first cannot isolate the subsequent result.
- **C. Incorrect.** Default expressions are evaluated once at definition time, including dict().
- **D. Correct.** A fresh dictionary is allocated for each defaulted call.

Official reference: https://docs.python.org/3.12/tutorial/controlflow.html#default-argument-values

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-021 — C (3.2)

Bank source: [Z038](study-operations.md#z038) · [original rationale](study-operations.md#z038)

Source: [A195](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** A retryable response after success creates avoidable retries and does not define how an event is preserved across a crash before processing.
- **B. Incorrect.** Signature verification establishes authenticity. A faster memory handoff still disappears in a process crash.
- **C. Correct.** Committing first ensures a terminal success corresponds to durable acceptance. If the response is lost after commit, the event ID allows the retry to be acknowledged without enqueuing it twice.
- **D. Incorrect.** Reading the message into another thread does not survive process termination. The success response would still precede a durable handoff.

Official references

- [RFC 9110 §15.3.3, 202 Accepted](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.3)
- [SQLite transactional durability and atomic commit (example durable implementation)](https://sqlite.org/atomiccommit.html)

## M02-022 — D (2.4)

Bank source: [Z102](study-infrastructure-as-code.md#z102) · [original rationale](study-infrastructure-as-code.md#z102)

Source: [A169](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** Suppressing failure does not guarantee cleanup.
- **B. Incorrect.** Other stopped labs may belong to other users.
- **C. Incorrect.** Removing the lab before checks invalidates the test.
- **D. Correct.** Finally executes on ordinary exception unwinding and targets the owned lab.

Official reference: https://docs.python.org/3.12/tutorial/errors.html#defining-clean-up-actions

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

## M02-023 — B, D (3.2)

Bank source: [O035](study-operations.md#o035) · [original rationale](study-operations.md#o035)

Source: [A199](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** The request ID is not the exposed credential.
- **B. Correct.** Filtering at emission prevents the credential entering downstream logs.
- **C. Incorrect.** Encryption does not remove credentials from authorized log readers.
- **D. Correct.** Revocation limits reuse of the already exposed token.
- **E. Incorrect.** The failure itself is logged at ERROR.

Official reference: https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-024 — B (1.3)

Bank source: [Z141](study-network-automation.md#z141) · [original rationale](study-network-automation.md#z141)

Source: [A074](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** Valid JSON is not evidence of success.
- **B. Correct.** Preserves the protocol-specific validation location and correlation without credentials.
- **C. Incorrect.** Logs a secret.
- **D. Incorrect.** Length does not identify the error.

Official reference: https://www.rfc-editor.org/rfc/rfc8040.html#section-7.1

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-025 — B (2.2)

Bank source: [Z101](study-infrastructure-as-code.md#z101) · [original rationale](study-infrastructure-as-code.md#z101)

Source: [A159](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** Exit 5 is not a successful suite.
- **B. Correct.** Exit 5 means no tests were collected; inspect discovery.
- **C. Incorrect.** Test failures normally return 1.
- **D. Incorrect.** Interruption normally returns 2.

Official reference: https://docs.pytest.org/en/stable/reference/exit-codes.html

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

## M02-026 — B, C (4.3)

Bank source: [X053](study-ai-automation.md#x053) · [original rationale](study-ai-automation.md#x053)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** The protocol does not promise transactional rollback.
- **B. Correct.** This references the previously issued active request.
- **C. Correct.** Cancellation may arrive after completion; state must be established independently.
- **D. Incorrect.** Listing tools does not cancel a call.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/basic/utilities/cancellation

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-027 — B, D (4.4)

Bank source: [X048](study-ai-automation.md#x048) · [original rationale](study-ai-automation.md#x048)

Source: [A284](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Incorrect.** Eliminates least privilege.
- **B. Correct.** Limits the executor to authorized scope.
- **C. Incorrect.** Exposes unnecessary privileged credentials.
- **D. Correct.** Checks that the plan and approval remain valid.

Official reference: https://csrc.nist.gov/publications/detail/sp/800-53/rev-5/final

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-028 — B, D (1.4, 3.6)

Bank source: [Z024](study-network-automation.md#z024) · [original rationale](study-network-automation.md#z024)

- **A. Incorrect.** The /24 starts inside the allocation but extends outside it.
- **B. Correct.** subnet_of checks complete containment, rejecting the /24 while accepting the /26.
- **C. Incorrect.** The direction is reversed: the larger /24 contains the allocation and would be accepted.
- **D. Correct.** Strict parsing rejects the third request because host bits are set.
- **E. Incorrect.** Invalid network definitions raise ValueError or its subclasses; changing the handler would let those errors escape. The original output is [True, True, True]; the corrected output is [True, False, False]. This is a pure preflight policy, not an ACL forwarding simulation.

Reference: https://docs.python.org/3.12/library/ipaddress.html (retrieved 2026-12-10).

## M02-029 — A (1.1)

Bank source: [Z041](study-network-automation.md#z041) · [original rationale](study-network-automation.md#z041)

Source: [A003](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Correct.** Merged updates supplied VLAN attributes without removing omitted VLANs.
- **B. Incorrect.** Rendering is offline and does not change the switch.
- **C. Incorrect.** Execution mode does not narrow resource ownership.
- **D. Incorrect.** Reporting does not prevent configuration commands.

Official references: https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_vlans_module.html

Exhibit is illustrative; runtime validation pending.

## M02-030 — B, E (2.5)

Bank source: [Z131](study-infrastructure-as-code.md#z131) · [original rationale](study-infrastructure-as-code.md#z131)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** The explicitly configured container environment wins.
- **B. Correct.** The project .env supplies the interpolation value for TAG.
- **C. Incorrect.** Interpolation inputs are not automatically exported into the container.
- **D. Incorrect.** Compose environment overrides image ENV.
- **E. Correct.** The environment mapping sets MODE directly.

Official references: https://docs.docker.com/compose/how-tos/environment-variables/variable-interpolation/ ; https://docs.docker.com/compose/how-tos/environment-variables/envvars-precedence/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-031 — A, C (3.1)

Bank source: [O054](study-operations.md#o054) · [original rationale](study-operations.md#o054)

Source: Original scenario; not a legacy conversion.

- **A. Correct.** Absence of the data and an explicit operational DOWN value are different observations.
- **B. Incorrect.** Retaining the subtree misrepresents the current observed data.
- **C. Correct.** The delete applies to the specified path and its descendants.
- **D. Incorrect.** A delete is not an update carrying the DOWN value.

Official reference: https://www.openconfig.net/docs/gnmi/gnmi-specification/#subscriptions

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-032 — B (2.4)

Bank source: [I025](study-infrastructure-as-code.md#i025) · [original rationale](study-infrastructure-as-code.md#i025)

Source: [A167](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** Without a baseline the test cannot attribute the outcome to the injected fault.
- **B. Correct.** Exercises both negative and restoration paths with bounded scope.
- **C. Incorrect.** Does not execute failure logic.
- **D. Incorrect.** Violates the explicit isolation constraint.

Official reference: https://developer.cisco.com/docs/modeling-labs/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-033 — A, D (2.3.c)

Bank source: [I024](study-infrastructure-as-code.md#i024) · [original rationale](study-infrastructure-as-code.md#i024)

Source: [A163](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Correct.** The limit intersects the play's hosts with sw02.
- **B. Incorrect.** Serial limits batch size, not total scope.
- **C. Incorrect.** Forks limits concurrency rather than authorization.
- **D. Correct.** Host-list verification checks the actual selected target.

Official reference: https://docs.ansible.com/ansible/latest/cli/ansible-playbook.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-034 — A (1.1)

Bank source: [Z068](study-network-automation.md#z068) · [original rationale](study-network-automation.md#z068)

Source: [A061](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Correct.** The preflight assertion runs on the entire eligible batch before the attachment. br02 fails, so Ansible completes the failing task on the current batch and skips subsequent tasks in the play.
- **B. Incorrect.** Throttling limits concurrency on the attachment task. It does not add a preflight phase or a capability check.
- **C. Incorrect.** A task condition skips br02 but still attaches the ACL on br01. That violates the all-or-stop rule.
- **D. Incorrect.** A batch of one permits br01 to change before br02 is evaluated. It does not validate capabilities.

Official references

- [Ansible core 2.19 error handling and any_errors_fatal](https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_error_handling.html#aborting-on-the-first-error-any-errors-fatal)
- [Ansible core 2.19 assert module](https://docs.ansible.com/ansible/core/2.19/collections/ansible/builtin/assert_module.html)
- [Cisco IOS collection 11.4.1 ios_acl_interfaces options](https://github.com/ansible-collections/cisco.ios/blob/v11.4.1/plugins/modules/ios_acl_interfaces.py)

## M02-035 — B (4.3)

Bank source: [X030](study-ai-automation.md#x030) · [original rationale](study-ai-automation.md#x030)

Source: [A268](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Incorrect.** A resource URI is not an advertised tool name.
- **B. Correct.** resources/read retrieves the resource identified by its URI.
- **C. Incorrect.** No such prompt is advertised.
- **D. Incorrect.** Listing discovers resources rather than reading content by URI.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/server/resources

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-036 — D (2.7)

Bank source: [Z032](study-infrastructure-as-code.md#z032) · [original rationale](study-infrastructure-as-code.md#z032)

Source: [A147](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Both members use the wrong JSON token type for their YANG integer types.
- **B. Incorrect.** The counter encoding is correct. A YANG `uint32` must be a JSON number.
- **C. Incorrect.** The `uint64` numeric token violates the encoding rule and may also be rounded by a binary64 decoder.
- **D. Correct.** RFC 7951 encodes `uint32` as a JSON number and `uint64` as a quoted decimal string. The string also preserves every digit in clients using binary64 for JSON numbers.

Official references

- [RFC 7951 §6.1, numeric types](https://www.rfc-editor.org/rfc/rfc7951.html#section-6.1)

## M02-037 — D, E (1.1)

Bank source: [Z001](study-network-automation.md#z001) · [original rationale](study-network-automation.md#z001)

- **A. Incorrect.** The task leaves the unrelated VLAN in place because the module defaults to `merged`.
- **B. Incorrect.** Omitting `state` invokes the default mode.
- **C. Incorrect.** The host variable takes precedence over the group variable for the name.
- **D. Correct.** Merged mode applies the supplied attributes to the selected VLAN and preserves unrelated VLANs.
- **E. Correct.** The extra variable supplies integer ID 300. The host variable supplies the name ENGINEERING.
- **F. Incorrect.** The extra variable selects VLAN 300, superseding the access group's ID.

Official references

- [Ansible variable precedence](https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_variables.html#understanding-variable-precedence)
- [Cisco IOS VLAN resource module](https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_vlans_module.html)

## M02-038 — B (1.2)

Bank source: [Z042](study-network-automation.md#z042) · [original rationale](study-network-automation.md#z042)

Source: [A009](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Incorrect.** Disabling locking allows competing state operations.
- **B. Correct.** Waiting preserves serialization; a new plan accounts for the first change.
- **C. Incorrect.** Separate state does not prevent two writers managing one object.
- **D. Incorrect.** The lock owner is active; removing its lock is unsafe.

Official references: https://developer.hashicorp.com/terraform/language/state/locking

Exhibit is illustrative; runtime validation pending.

## M02-039 — B (4.4)

Bank source: [X046](study-ai-automation.md#x046) · [original rationale](study-ai-automation.md#x046)

Source: [A280](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Incorrect.** The model cannot override the state machine.
- **B. Correct.** The explicit failure transition is required.
- **C. Incorrect.** The prior approval is no longer valid.
- **D. Incorrect.** Verification cannot substitute for planning and validation.

Official reference: https://www.nist.gov/itl/ai-risk-management-framework

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-040 — B (3.2)

Bank source: [O020](study-operations.md#o020) · [original rationale](study-operations.md#o020)

Source: [A197](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** r1's source clock appears ahead of the collector; its reported time is not reliable yet.
- **B. Correct.** The timestamps conflict with the delivery assumption, so clock or timestamp validation is necessary.
- **C. Incorrect.** Ingestion time is useful independent evidence under the stated delay bound.
- **D. Incorrect.** Severity does not establish event ordering.

Official reference: https://www.rfc-editor.org/rfc/rfc5424.html#section-6.2.3

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-041 — D (4.5)

Bank source: [X041](study-ai-automation.md#x041) · [original rationale](study-ai-automation.md#x041)

Source: [A293](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Incorrect.** False negative.
- **B. Incorrect.** True negative.
- **C. Incorrect.** True positive.
- **D. Correct.** False positive: normal event flagged as incident.

Official reference: https://scikit-learn.org/stable/modules/generated/sklearn.metrics.confusion_matrix.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-042 — D (1.3)

Bank source: [Z073](study-network-automation.md#z073) · [original rationale](study-network-automation.md#z073)

Source: [A075](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** Depth controls how far descendants are returned. It cannot select only the requested leaf names and can omit the leaves at the required level.
- **B. Incorrect.** A rejected request supplies no inventory evidence. Reporting an empty result would misstate completeness.
- **C. Incorrect.** The device still rejects the unsupported field projection. Nonconfiguration data also has the wrong scope for the requested descriptions.
- **D. Correct.** This uses the supported content selection and performs the optional field projection locally on the validated configuration response.

Official references

- [RFC 8040 §4.8.1, content query parameter](https://www.rfc-editor.org/rfc/rfc8040.html#section-4.8.1)
- [RFC 8040 §4.8.2 and §4.8.3, depth and fields query parameters](https://www.rfc-editor.org/rfc/rfc8040.html#section-4.8.2)
- [RFC 8040 §9.1, RESTCONF query parameter capability URIs](https://www.rfc-editor.org/rfc/rfc8040.html#section-9.1)

## M02-043 — D (4.3)

Bank source: [X007](study-ai-automation.md#x007) · [original rationale](study-ai-automation.md#x007)

Source: [A266](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Incorrect.** Resource URIs identify contextual data rather than tool definitions. This server did not advertise resources.
- **B. Incorrect.** The notification indicates that the available set changed. It carries no full inventory and is unnecessary for initial discovery.
- **C. Incorrect.** tools/call invokes a known named tool. The method cannot substitute for discovery.
- **D. Correct.** The tools capability announces tool support, and tools/list returns tool definitions including input schemas. Pagination applies when nextCursor is present.

Official references

- [MCP revision 2025-06-18 Tools, listing and list-changed notification](https://modelcontextprotocol.io/specification/2025-06-18/server/tools)
- [MCP revision 2025-06-18 Pagination](https://modelcontextprotocol.io/specification/2025-06-18/server/utilities/pagination)

## M02-044 — C (2.1.b)

Bank source: [Z084](study-infrastructure-as-code.md#z084) · [original rationale](study-infrastructure-as-code.md#z084)

Source: [A123](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Checking out the incoming side overwrites the engineer's reviewed resolution.
- **B. Incorrect.** Abort restores the pre-operation state.
- **C. Correct.** Adding the resolved file clears its unmerged index entries; continue completes the pick.
- **D. Incorrect.** Skip omits the selected commit.

Official reference: https://git-scm.com/docs/git-cherry-pick/2.43.0

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

## M02-045 — C (3.3)

Bank source: [O036](study-operations.md#o036) · [original rationale](study-operations.md#o036)

Source: [A209](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** The stated route is common to both probes.
- **B. Incorrect.** Both probes use the same destination port successfully from one source.
- **C. Correct.** The isolated counter delta identifies the relevant policy decision.
- **D. Incorrect.** The denied packet has not reached SSH authentication.

Official reference: https://www.cisco.com/c/en/us/support/docs/security/ios-firewall/23602-confaccesslists.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-046 — A (2.1.a)

Bank source: [Z093](study-infrastructure-as-code.md#z093) · [original rationale](study-infrastructure-as-code.md#z093)

Source: [A122](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Correct.** Compares the index with HEAD and displays the patch.
- **B. Incorrect.** Reports status rather than the patch.
- **C. Incorrect.** Checks unstaged changes for whitespace errors.
- **D. Incorrect.** Lists paths rather than the patch.

Official references: https://git-scm.com/docs/git-diff/2.43.0

## M02-047 — B (1.2)

Bank source: [Z043](study-network-automation.md#z043) · [original rationale](study-network-automation.md#z043)

Source: [A010](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Incorrect.** Provider dependency metadata is not remote resource state.
- **B. Correct.** The locked provider selection and checksum verification apply under the stated conditions.
- **C. Incorrect.** Normal init honors the compatible recorded selection.
- **D. Incorrect.** The dependency lock does not pin the CLI executable.

Official references: https://developer.hashicorp.com/terraform/language/files/dependency-lock

Exhibit is illustrative; runtime validation pending.

## M02-048 — A (1.4)

Bank source: [Z046](study-network-automation.md#z046) · [original rationale](study-network-automation.md#z046)

Source: [A018](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Correct.** Ascending sequence evaluates rule 10 first and returns deny.
- **B. Incorrect.** The explicit host permit still wins incorrectly before the default is reached.
- **C. Incorrect.** An ACL does not aggregate matches with permit precedence.
- **D. Incorrect.** Descending sequence evaluates rule 20 before rule 10.

Official references: https://docs.python.org/3.12/library/ipaddress.html ; https://www.cisco.com/c/en/us/support/docs/security/ios-firewall/23602-confaccesslists.html

Exhibit is illustrative; runtime validation pending.

## M02-049 — D (2.3.d)

Bank source: [Z113](study-infrastructure-as-code.md#z113) · [original rationale](study-infrastructure-as-code.md#z113)

Source: [A134](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Promotion would expand the incident before recovery.
- **B. Incorrect.** Blind reapplication may worsen the fault and ignores the required inspection.
- **C. Incorrect.** The policy excludes untouched devices and backups are device-specific.
- **D. Correct.** It bounds the affected set, verifies actual changes, and uses approved per-device pre-state.

Official reference: https://docs.gitlab.com/ci/environments/deployment_safety/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-050 — D (3.5)

Bank source: [Z036](study-operations.md#z036) · [original rationale](study-operations.md#z036)

Source: [A222](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** With a presented DNS SAN, a common name cannot override the mismatching DNS identity in the SAN.
- **B. Incorrect.** Chain validation establishes trust in the certificate. The default client context separately checks the requested hostname.
- **C. Incorrect.** Sharing an address does not make two DNS names interchangeable in certificate identity checks.
- **D. Correct.** The default client context uses certificate and hostname verification. OpenSSL checks `server_hostname` against the leaf's DNS identity and the example fails that check.

Official references

- [Python 3.12 ssl, TLS client context and hostname checking](https://docs.python.org/3.12/library/ssl.html#ssl.SSLContext.check_hostname)
- [RFC 9525 §6.3, DNS identity matching](https://www.rfc-editor.org/rfc/rfc9525.html#section-6.3)

## M02-051 — A, D (1.3)

Bank source: [Z072](study-network-automation.md#z072) · [original rationale](study-network-automation.md#z072)

Source: [A071](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Correct.** Configuration and operational nodes serve distinct checks. The second GET selects nonconfiguration data and can return the modeled adjacency with its observed state.
- **B. Incorrect.** `enabled` is configuration intent. The response contains no neighbor identifier or observed state.
- **C. Incorrect.** PATCH requests modify configuration. The two read-only observations require no writes.
- **D. Correct.** The `config false` declaration marks the container and its children as state data. RESTCONF query parameters select returned data and do not make it eligible for modification.
- **E. Incorrect.** A projection can further narrow the result set. It cannot include a subtree filtered out by `content=config`.

Official references

- [RFC 8040 §4.3, RESTCONF GET](https://www.rfc-editor.org/rfc/rfc8040.html#section-4.3)
- [RFC 8040 §4.8.1, content query parameter](https://www.rfc-editor.org/rfc/rfc8040.html#section-4.8.1)
- [RFC 7950 §7.21.1, YANG config statement](https://www.rfc-editor.org/rfc/rfc7950.html#section-7.21.1)

## M02-052 — C (3.4)

Bank source: [O010](study-operations.md#o010) · [original rationale](study-operations.md#o010)

Source: [A215](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** `exit` terminates the run without executing the required CommonCleanup section.
- **B. Incorrect.** This jumps to cleanup but records success for a failed mandatory prerequisite.
- **C. Correct.** The result API marks the subsection failed and directs execution to CommonCleanup, bypassing the testcases.
- **D. Incorrect.** Skipped describes a subsection that did not run its check. It neither records the baseline failure nor requests a direct branch to CommonCleanup.

Official references

- [Cisco pyATS documentation, AEtest flow control and goto targets](https://devnet-pubhub-site.s3.amazonaws.com/media/pyats/docs/aetest/control.html#goto)

## M02-053 — B (4.2)

Bank source: [X028](study-ai-automation.md#x028) · [original rationale](study-ai-automation.md#x028)

Source: [A258](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Incorrect.** Post hoc approval cannot authorize an already executed change.
- **B. Correct.** The proposed call exceeds the approved target set.
- **C. Incorrect.** Matching arguments do not authorize additional targets.
- **D. Incorrect.** Site membership is not a grant under this policy.

Official reference: https://www.nist.gov/publications/zero-trust-architecture

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-054 — B (2.6)

Bank source: [I023](study-infrastructure-as-code.md#i023) · [original rationale](study-infrastructure-as-code.md#i023)

Source: [A145](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Renaming does not protect contents.
- **B. Correct.** Separates nonsecret inventory data from runtime credentials.
- **C. Incorrect.** Masking job logs does not sanitize artifact bytes.
- **D. Incorrect.** Base64 is reversible encoding.

Official reference: https://docs.gitlab.com/ci/variables/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-055 — D (1.6)

Bank source: [Z057](study-network-automation.md#z057) · [original rationale](study-network-automation.md#z057)

Source: [A030](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Incorrect.** Disabling redirection helps expose the 302, but `response.ok` is also true for 3xx. A direct 200 with malformed or wrong content still passes this gate.
- **B. Incorrect.** The final response in the trace is already 200. Status does not establish the representation.
- **C. Incorrect.** Parsing and schema errors mean discovery failed. An empty list implies a completed discovery with no devices.
- **D. Correct.** The representation check rejects the login page, decoding rejects malformed JSON, and schema checks reject valid JSON with the wrong structure.

Official references

- [Requests 2.32.3 Quickstart, response content and redirects](https://requests.readthedocs.io/en/v2.32.3/user/quickstart/)
- [RFC 9110 §8.3, Content-Type](https://www.rfc-editor.org/rfc/rfc9110.html#section-8.3)

## M02-056 — D (2.7)

Bank source: [Z107](study-infrastructure-as-code.md#z107) · [original rationale](study-infrastructure-as-code.md#z107)

Source: [A180](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** Namespace URI is not the JSON qualifier.
- **B. Incorrect.** Top-level member requires qualification.
- **C. Incorrect.** YANG prefix is not the JSON namespace identifier.
- **D. Correct.** RFC 7951 uses the module name.

Official reference: https://www.rfc-editor.org/rfc/rfc7951.html#section-4

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-057 — B (4.1)

Bank source: [X026](study-ai-automation.md#x026) · [original rationale](study-ai-automation.md#x026)

Source: [A252](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Incorrect.** Selecting favorable runs misrepresents performance.
- **B. Correct.** The evidence separates observed repeatability from correctness.
- **C. Incorrect.** Repetition does not override the known reference.
- **D. Incorrect.** Sampling configuration is not a truth guarantee.

Official reference: https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-058 — B, C (3.6)

Bank source: [O040](study-operations.md#o040) · [original rationale](study-operations.md#o040)

Source: [A237](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** A suffix does not constrain parent directories.
- **B. Correct.** A full match rejects separators and traversal tokens.
- **C. Correct.** Resolved path containment verifies the destination boundary.
- **D. Incorrect.** String prefixes can match sibling directories.
- **E. Incorrect.** Directory existence does not constrain the target.

Official reference: https://docs.python.org/3.12/library/pathlib.html#pathlib.PurePath.is_relative_to

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-059 — C (1.1)

Bank source: [Z069](study-network-automation.md#z069) · [original rationale](study-network-automation.md#z069)

Source: original exhibit based on the documented cisco.ios 11.4.1 OSPFv2 resource module.

- **A. Incorrect.** The remaining list entry explicitly makes the new uplink passive. That contradicts the required secondary adjacency.
- **B. Incorrect.** The merged task retains the existing primary exception, but it does not add a nonpassive exception for the new uplink.
- **C. Correct.** This keeps the `passive-interface default` policy while expressing `no passive-interface` for both listed uplinks. OSPF neighbor formation on the new link still needs operational verification.
- **D. Incorrect.** Turning off passive-by-default risks enabling other OSPF interfaces. With `set_interface: true`, the two uplinks are explicitly passive.

Official references

- [Cisco IOS collection 11.4.1 OSPFv2 options and passive-interface examples](https://github.com/ansible-collections/cisco.ios/blob/v11.4.1/plugins/modules/ios_ospfv2.py)
- [Cisco IOS XE 17 OSPF configuration guide](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/iproute_ospf/configuration/xe-17/iro-xe-17-book.html)

## M02-060 — A (2.1.a)

Bank source: [I001](study-infrastructure-as-code.md#i001) · [original rationale](study-infrastructure-as-code.md#i001)

Source: [A092](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Correct.** Adding the resolved file replaces the unmerged index entries with the reviewed content. The cached diff lets the engineer inspect the proposed resolution, and continuing completes the merge.
- **B. Incorrect.** The goal includes inspecting the staged resolution before recording it. An all-path commit stages and commits in one step without the specified review.
- **C. Incorrect.** Resetting the index for the path to HEAD records the current branch's version in the index and leaves the edited file in the working tree. The reviewed resolution would not be committed.
- **D. Incorrect.** Restoring the incoming side discards the reviewed working-tree resolution. This sequence also omits the required staged inspection.

Official references

- [Git merge 2.43, how to resolve conflicts](https://git-scm.com/docs/git-merge/2.43.0#_how_to_resolve_conflicts)
- [Git diff 2.43, cached comparison](https://git-scm.com/docs/git-diff/2.43.0)

## M02-061 — D (1.2)

Bank source: [Z147](study-network-automation.md#z147) · [original rationale](study-network-automation.md#z147)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Declaration order is not the dependency graph.
- **B. Incorrect.** Provider namespace does not order these objects.
- **C. Incorrect.** Labels are not execution order.
- **D. Correct.** Terraform infers a graph edge from the expression.

Official reference: https://developer.hashicorp.com/terraform/language/expressions/references#named-values-and-dependencies

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-062 — A (1.6)

Bank source: [Z010](study-network-automation.md#z010) · [original rationale](study-network-automation.md#z010)

- **A. Correct.** Reconcile the stable identity and desired attributes before deciding whether another creation is necessary; handle a concurrent creation conflict according to the API contract.
- **B. Incorrect.** PUT semantics depend on the documented resource URI; changing verbs arbitrarily is unsafe.
- **C. Incorrect.** ReadTimeout occurs while awaiting a response and cannot establish whether the server committed.
- **D. Incorrect.** Waiting indefinitely cannot guarantee success and removes a useful bound.

References: https://requests.readthedocs.io/en/latest/user/advanced/#timeouts ; https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2

## M02-063 — B (2.5)

Bank source: [I013](study-infrastructure-as-code.md#i013) · [original rationale](study-infrastructure-as-code.md#i013)

Source: [A172](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** The containers and project network are removed, but the named work volume survives and would be reused.
- **B. Correct.** The flag removes the project's declared nonexternal named volume. Compose excludes external volumes from removal, so cml-captures remains available.
- **C. Incorrect.** Restart preserves the service and its volumes. The lab would still be running with the same state.
- **D. Incorrect.** Removing stopped service containers leaves named volume work intact.

Official references

- [Docker Compose down, volume lifecycle](https://docs.docker.com/reference/cli/docker/compose/down/)

## M02-064 — A, D (1.6)

Bank source: [Z047](study-network-automation.md#z047) · [original rationale](study-network-automation.md#z047)

Source: [A024](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Correct.** Connection pooling can reuse an available connection; reuse is not guaranteed.
- **B. Incorrect.** Requests verifies certificates by default.
- **C. Incorrect.** The server can still return error statuses.
- **D. Correct.** Session headers are inherited by requests unless overridden.
- **E. Incorrect.** No refresh logic exists in this exhibit.

Official references: https://requests.readthedocs.io/en/latest/user/advanced/#session-objects

Exhibit is illustrative; runtime validation pending.

## M02-065 — D (3.4)

Bank source: [O033](study-operations.md#o033) · [original rationale](study-operations.md#o033)

Source: [A218](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** Other invariants do not imply this one.
- **B. Incorrect.** Cleanup does not test BGP.
- **C. Incorrect.** The policy demands positive evidence, not just absence of failure.
- **D. Correct.** Skipped means the required check was not evaluated.

Official reference: https://devnet-pubhub-site.s3.amazonaws.com/media/pyats/docs/aetest/results.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-066 — C (3.2)

Bank source: [O006](study-operations.md#o006) · [original rationale](study-operations.md#o006)

Source: [A200](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** The sender signs bytes before any such normalization. The receiver cannot normalize the input without departing from the contract.
- **B. Incorrect.** Preserving insertion order does not preserve whitespace and the trailing newline from the HTTP request.
- **C. Correct.** HMAC must cover the original byte sequence. The raw buffer retains the original key order, spacing, and final newline.
- **D. Incorrect.** Compact JSON changes whitespace and removes the trailing newline. A matching JSON object can still have different bytes.

Official references

- [GitHub's official webhook guide, validating the raw payload](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries)
- [Python 3.12 hmac, digest and timing-safe comparison](https://docs.python.org/3.12/library/hmac.html)

## M02-067 — C (2.6)

Bank source: [I022](study-infrastructure-as-code.md#i022) · [original rationale](study-infrastructure-as-code.md#i022)

Source: [A143](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Numerical order has no authorization meaning.
- **B. Incorrect.** The other site is outside scope.
- **C. Correct.** Stable ID and site scope satisfy the explicit approval.
- **D. Incorrect.** Result ordering is not authorization.

Official reference: https://netbox.readthedocs.io/en/stable/integrations/rest-api/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-068 — C (2.1.b)

Bank source: [Z050](study-infrastructure-as-code.md#z050) · [original rationale](study-infrastructure-as-code.md#z050)

Source: [A094](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** Switching branches does not integrate a fix into release.
- **B. Incorrect.** Resets release to the development tip including the experimental change.
- **C. Correct.** Cherry-pick applies the selected commit's change to release.
- **D. Incorrect.** Merging also incorporates the experimental controller commit.

Official references: https://git-scm.com/docs/git-cherry-pick/2.43.0

Exhibit is illustrative; runtime validation pending.

## M02-069 — C (4.3)

Bank source: [X020](study-ai-automation.md#x020) · [original rationale](study-ai-automation.md#x020)

Source: [A269](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Incorrect.** A resource read requires a resource URI; no resource is advertised in this response.
- **B. Incorrect.** The advertised entity is a prompt, not a callable tool.
- **C. Correct.** prompts/get takes the advertised name and the required argument to retrieve its messages.
- **D. Incorrect.** Listing discovers available prompts rather than retrieving the selected template.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/server/prompts

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-070 — C (4.1)

Bank source: [X019](study-ai-automation.md#x019) · [original rationale](study-ai-automation.md#x019)

Source: [A243](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Incorrect.** 4095 exceeds the maximum of 4094.
- **B. Incorrect.** A JSON string is not an integer.
- **C. Correct.** Both required members satisfy their types and constraints, and no extra member appears.
- **D. Incorrect.** The undeclared execute member violates additionalProperties.

Official reference: https://json-schema.org/draft/2020-12/json-schema-validation

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-071 — B (1.6)

Bank source: [Z063](study-network-automation.md#z063) · [original rationale](study-network-automation.md#z063)

Source: [A084](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** Knowing a room ID does not authorize an unjoined bot to post to a private group space.
- **B. Correct.** Space membership grants the bot the necessary relationship to that space. Verifying the ID and membership keeps the posting target tied to the approved space.
- **C. Incorrect.** The human token changes the acting identity and grants the workflow that user’s permissions.
- **D. Incorrect.** Page size controls the visibility window within the accessible result set. It does not add membership.

Official references

- [Webex bot documentation, adding bots to spaces](https://developer.webex.com/docs/bots)
- [Webex API v1, List Rooms](https://developer.webex.com/docs/api/v1/rooms/list-rooms)

## M02-072 — C (2.1.e)

Bank source: [Z095](study-infrastructure-as-code.md#z095) · [original rationale](study-infrastructure-as-code.md#z095)

Source: [A156](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** Attempts to invert the original change again.
- **B. Incorrect.** Moves main and discards later history from its tip.
- **C. Correct.** Inverts the rollback in a new commit.
- **D. Incorrect.** Detaches HEAD rather than restoring main.

Official references: https://git-scm.com/docs/git-revert/2.43.0

## M02-073 — A (3.1)

Bank source: [Z040](study-operations.md#z040) · [original rationale](study-operations.md#z040)

Source: [A181](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Correct.** The change is 125,000,000 octets over ten seconds. Multiplying by eight and dividing by ten yields 100,000,000 bits per second, or 100 Mb/s.
- **B. Incorrect.** The reading is cumulative and includes traffic sent before the measurement window. The rate uses the counter difference.
- **C. Incorrect.** Dividing by the unconverted nanosecond delta yields bits per nanosecond. Scaling that as if it were bits per second gives the wrong rate by a factor of one billion.
- **D. Incorrect.** The result is 12.5 million octets per second. The display unit is megabits per second, which requires multiplying by eight.

Official references

- [RFC 2863, IF-MIB ifHCOutOctets object definition](https://www.rfc-editor.org/rfc/rfc2863.html#section-6)

## M02-074 — D (2.7)

Bank source: [I017](study-infrastructure-as-code.md#i017) · [original rationale](study-infrastructure-as-code.md#i017)

Source: [A120](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** YAML syntax checks permit the key. The model declares a leaf named vlan-label, so strict validation rejects the undeclared label.
- **B. Incorrect.** RFC 7951 namespace qualifiers use the module name. The YANG source prefix cv does not repair the unknown leaf.
- **C. Incorrect.** Removing the input field might make the remainder valid, but the label value would be lost.
- **D. Correct.** The edit aligns the input with the YANG leaf while preserving its string value. The qualified top-level container name already uses the module name.

Official references

- [RFC 7951 §4, names and namespaces](https://www.rfc-editor.org/rfc/rfc7951.html#section-4)
- [RFC 7950 §7.6, YANG leaf statements](https://www.rfc-editor.org/rfc/rfc7950.html#section-7.6)

## M02-075 — B (1.2)

Bank source: [Z015](study-network-automation.md#z015) · [original rationale](study-network-automation.md#z015)

- **A. Incorrect.** removes an unrelated binding and does not adopt VLAN 210.
- **B. Correct.** import binds the remote identity to the declared address; a subsequent plan reveals any configuration mismatch.
- **C. Incorrect.** disabling refresh does not turn creation into adoption.
- **D. Incorrect.** refresh reconciles tracked resources, not arbitrary unmanaged inventory.

Reference: https://developer.hashicorp.com/terraform/cli/commands/import

## M02-076 — C (4.1)

Bank source: [X057](study-ai-automation.md#x057) · [original rationale](study-ai-automation.md#x057)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Removing identity weakens attribution.
- **B. Incorrect.** Schema validity does not establish the correct target.
- **C. Correct.** Cross-field semantic binding is separate from schema validation.
- **D. Incorrect.** Identical interface names can occur on different devices.

Official reference: https://www.nist.gov/itl/ai-risk-management-framework

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-077 — C (1.5)

Bank source: [Z078](study-network-automation.md#z078) · [original rationale](study-network-automation.md#z078)

Source: [A052](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Incorrect.** Silently dropping an unsupported field could make the rollout appear successful while leaving an interface exposed to unwanted OSPF adjacencies.
- **B. Incorrect.** An intersection of adapter features may be suitable for a separate reduced policy. It cannot author or deploy the approved protection in this change.
- **C. Correct.** The shared model retains the approved behavior. Capabilities and tested renderers determine whether a target can implement that behavior, so the unsupported combination fails explicitly.
- **D. Incorrect.** Authentication proves that access is available. It does not establish that another platform implements IOS XE syntax or passive-policy semantics.

Official references

- [Ansible network resource module models and states](https://docs.ansible.com/ansible/latest/network/user_guide/network_resource_modules.html)
- [Cisco IOS collection 11.4.1 OSPFv2 platform-specific resource options](https://github.com/ansible-collections/cisco.ios/blob/v11.4.1/plugins/modules/ios_ospfv2.py)

## M02-078 — A (4.4)

Bank source: [X013](study-ai-automation.md#x013) · [original rationale](study-ai-automation.md#x013)

Source: [A281](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Correct.** Clarification identifies one target from the authorized alternatives. The stable ID binds subsequent evidence to that device.
- **B. Incorrect.** Combining results from distinct devices makes the observations ambiguous and can amplify a local fault incorrectly.
- **C. Incorrect.** Repeating an ambiguous identifier downstream does not resolve it. The agent must establish which target the caller intended.
- **D. Incorrect.** Response ordering is no evidence of caller intent. The two equally matched records identify different devices.

Official references

- [OpenAI A practical guide to building agents, human intervention and tool safeguards](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)

## M02-079 — C (2.1.c)

Bank source: [Z033](study-infrastructure-as-code.md#z033) · [original rationale](study-infrastructure-as-code.md#z033)

Source: [A154](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** The default source for worktree-only restore is the index, which already holds the edited note. It leaves the note staged.
- **B. Incorrect.** This restores the note from `HEAD` in both the index and the working tree, discarding the note's edits.
- **C. Correct.** With `--staged` alone the default source is `HEAD`. The path limits the index change to the note while preserving its working-tree edit.
- **D. Incorrect.** A mixed reset to `HEAD` copies `HEAD` into the entire index. The working-tree edits survive, but the VLAN edit also becomes unstaged.

Official references

- [Git 2.43 git-restore manual](https://git-scm.com/docs/git-restore/2.43.0)
- [Git 2.43 git-reset manual](https://git-scm.com/docs/git-reset/2.43.0)

## M02-080 — D (3.4)

Bank source: [O011](study-operations.md#o011) · [original rationale](study-operations.md#o011)

Source: [A213](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** The exception reports that parsing did not produce structured data. It does not certify zero neighbors.
- **B. Incorrect.** Converting the exception to an empty dictionary would erase the failure distinction before the release decision.
- **C. Incorrect.** The raw CLI response denies access. It supplies no OSPF neighbor state.
- **D. Correct.** A blocked observation cannot satisfy the release condition. Authorized output and supported parsing are needed to distinguish no neighbors from no evidence.

Official references

- [Cisco pyATS, parsing device output](https://developer.cisco.com/docs/pyats/parsing-device-output/)
- [Cisco Genie parser project](https://github.com/CiscoTestAutomation/genieparser)

## M02-081 — A (3.1)

Bank source: [O023](study-operations.md#o023) · [original rationale](study-operations.md#o023)

Source: [A183](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Correct.** It uses the supported event mode for state and periodic counter observations.
- **B. Incorrect.** ONCE does not provide ongoing updates.
- **C. Incorrect.** The target does not support that counter mode in this scenario.
- **D. Incorrect.** Polling status may delay a transition for up to an interval.

Official reference: https://www.openconfig.net/docs/gnmi/gnmi-specification/#subscriptions

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-082 — C (2.5)

Bank source: [Z031](study-infrastructure-as-code.md#z031) · [original rationale](study-infrastructure-as-code.md#z031)

Source: [A139](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Port 80 is correct at the gateway. Collector loopback still targets the wrong container.
- **B. Incorrect.** The service name resolves to the gateway container. That container listens on 80; 8080 is the host-side port.
- **C. Correct.** Compose DNS resolves `gateway` on the shared network and peers connect directly to its listening container port, 80.
- **D. Incorrect.** Inside the collector, loopback refers to the collector. The 8080 publication belongs to the Docker host.

Official references

- [Docker Compose networking, container and host ports](https://docs.docker.com/compose/how-tos/networking/)

## M02-083 — A (2.6)

Bank source: [I026](study-infrastructure-as-code.md#i026) · [original rationale](study-infrastructure-as-code.md#i026)

Source: [A176](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Correct.** The failure prevents a complete absence assertion.
- **B. Incorrect.** 503 is a failed retrieval, not absence evidence.
- **C. Incorrect.** A partial page is not the full inventory.
- **D. Incorrect.** This discards previous evidence and risks destructive reconciliation.

Official reference: https://netbox.readthedocs.io/en/stable/integrations/rest-api/#pagination

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-084 — B (3.3)

Bank source: [O028](study-operations.md#o028) · [original rationale](study-operations.md#o028)

Source: [A201](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Clearing counters discards evidence without fixing the cause.
- **B. Correct.** CRC errors indicate corrupted received frames; physical and peer evidence can isolate the link fault.
- **C. Incorrect.** Low CPU and rising CRC do not point to CPU scheduling.
- **D. Incorrect.** The egress drop counter is unchanged.

Official reference: https://www.cisco.com/c/en/us/support/docs/switches/catalyst-6500-series-switches/12027-53.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-085 — B (1.4)

Bank source: [Z136](study-network-automation.md#z136) · [original rationale](study-network-automation.md#z136)

Source: [A046](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Incorrect.** The host identifiers differ.
- **B. Correct.** The hosts differ but the normalized /64 prefixes match.
- **C. Incorrect.** The network prefixes are equal.
- **D. Incorrect.** The different spellings do not make the networks unequal.

Official reference: https://docs.python.org/3.12/library/ipaddress.html#interface-objects

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-086 — D (4.5)

Bank source: [X035](study-ai-automation.md#x035) · [original rationale](study-ai-automation.md#x035)

Source: [A298](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Incorrect.** Safety alone is insufficient.
- **B. Incorrect.** A violates the latency constraint.
- **C. Incorrect.** Different accuracy values do not disqualify a candidate meeting all thresholds.
- **D. Correct.** B meets accuracy, safety and latency thresholds.

Official reference: https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-087 — C (1.6)

Bank source: [Z048](study-network-automation.md#z048) · [original rationale](study-network-automation.md#z048)

Source: [A025](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Incorrect.** Page contents do not determine destination authorization.
- **B. Incorrect.** HTTPS encrypts a connection but does not authorize its destination.
- **C. Correct.** Resolving against the response URL preserves query-only and path-relative pagination. The parsed origin check then authorizes the actual destination before attaching credentials.
- **D. Incorrect.** A prefix comparison accepts the lookalike hostname shown.

Official references: https://docs.python.org/3.12/library/urllib.parse.html ; https://www.rfc-editor.org/rfc/rfc6454.html#section-4

Exhibit is illustrative; runtime validation pending.

## M02-088 — D (1.2)

Bank source: [Z119](study-network-automation.md#z119) · [original rationale](study-network-automation.md#z119)

Source: [A040](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Incorrect.** A description supplies metadata, not a security control.
- **B. Incorrect.** The sensitive flag is not encryption.
- **C. Incorrect.** Terminal redaction leaves persisted values accessible to state readers.
- **D. Correct.** Backend security must protect state contents independently of presentation.

Official reference: https://developer.hashicorp.com/terraform/language/manage-sensitive-data

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-089 — B (4.2)

Bank source: [X043](study-ai-automation.md#x043) · [original rationale](study-ai-automation.md#x043)

Source: [A262](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Incorrect.** Post hoc accounting does not enforce the stated pre-call bound.
- **B. Correct.** 8500 + 2000 exceeds the token limit.
- **C. Incorrect.** The budget is global.
- **D. Incorrect.** Both budgets must pass, not just steps.

Official reference: https://genai.owasp.org/llmrisk/llm10-unbounded-consumption/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-090 — B (2.5)

Bank source: [I014](study-infrastructure-as-code.md#i014) · [original rationale](study-infrastructure-as-code.md#i014)

Source: [A173](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** Publishing a port changes host reachability but does not add the missing alias on the project network.
- **B. Correct.** A network alias belongs to a service on the specified network. Assigning it to postgres makes database resolve to that service for peers.
- **C. Incorrect.** That would make database resolve to the reporter itself, the wrong endpoint.
- **D. Incorrect.** Declaring a dependency sets startup ordering. It does not define the hostname `database`.

Official references

- [Docker Compose services, links](https://docs.docker.com/reference/compose-file/services/#links)
- [Docker Compose services, aliases](https://docs.docker.com/reference/compose-file/services/#aliases)

## M02-091 — A (1.6)

Bank source: [Z150](study-network-automation.md#z150) · [original rationale](study-network-automation.md#z150)

Source: Original scenario; not a legacy conversion.

- **A. Correct.** The status resource explicitly reports a failed export.
- **B. Incorrect.** FAILED is terminal under the stated contract.
- **C. Incorrect.** A successful status retrieval does not authorize repeating the creation.
- **D. Incorrect.** HTTP success applies to the status retrieval, not the job outcome.

Official reference: https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.1

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-092 — C (2.4)

Bank source: [I011](study-infrastructure-as-code.md#i011) · [original rationale](study-infrastructure-as-code.md#i011)

Source: [A137](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** The server could start a different software release, which fails the required reproduction constraint.
- **B. Incorrect.** IOSv is a different platform. Matching interface labels cannot provide the required Catalyst 8000V behavior and release.
- **C. Correct.** The image definition links the required virtual machine image to a compatible node definition. Installing it gives the server the image the topology expects.
- **D. Incorrect.** The topology already names the requested definition. Naming it again does not install a VM image or its definition.

Official references

- [Cisco Modeling Labs documentation, node and image definitions](https://developer.cisco.com/docs/modeling-labs/)
- [Cisco CML client node image definition model](https://github.com/CiscoDevNet/virl2-client/blob/main/virl2_client/models/node.py)

## M02-093 — A, C, D (3.5)

Bank source: [O049](study-operations.md#o049) · [original rationale](study-operations.md#o049)

Source: [A230](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Correct.** An untrusted anchor fails chain validation.
- **B. Incorrect.** The stated chain, name and time checks all succeed.
- **C. Correct.** An expired or not-yet-valid certificate fails time validation.
- **D. Correct.** The identity mismatch fails verification.

Official references: https://requests.readthedocs.io/en/stable/user/advanced/#ssl-cert-verification ; https://www.rfc-editor.org/rfc/rfc5280.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-094 — B, C (1.1, 3.3)

Bank source: [Z013](study-network-automation.md#z013) · [original rationale](study-network-automation.md#z013)

- **A. Incorrect.** Parsed mode receives configuration as a string. It does not retrieve any configuration from the router.
- **B. Correct.** The supplied configuration contains `ip ospf 10 area 30`. The structured result represents process 10 and area 30 from that input.
- **C. Correct.** The archive can document historical configuration. The gate requires a current authenticated observation before it can judge present configuration.
- **D. Incorrect.** `changed_when` changes the task's result reporting. It does not update the file read by the lookup.
- **E. Incorrect.** Rendered mode generates native commands from structured candidate data, which this task does not supply. It cannot observe the changed area.

Official references

- [Cisco IOS OSPF interface resource module, parsed and rendered modes](https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_ospf_interfaces_module.html)
- [Cisco IOS OSPF interface module source at v11.4.1](https://github.com/ansible-collections/cisco.ios/blob/v11.4.1/plugins/modules/ios_ospf_interfaces.py)

## M02-095 — B (4.3)

Bank source: [X008](study-ai-automation.md#x008) · [original rationale](study-ai-automation.md#x008)

Source: [A270](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Incorrect.** Escaping the text does not make it an MCP protocol message. The client still cannot parse the line as JSON-RPC.
- **B. Correct.** The stdio transport reserves stdout for MCP messages and explicitly allows logging to stderr.
- **C. Incorrect.** Trailing prose after the JSON object is not valid JSON-RPC framing.
- **D. Incorrect.** The request has one response. A second response with the same ID is not a diagnostic channel.

Official references

- [MCP revision 2025-06-18 Transports, stdio](https://modelcontextprotocol.io/specification/2025-06-18/basic/transports#stdio)

## M02-096 — C (2.1.d)

Bank source: [Z103](study-infrastructure-as-code.md#z103) · [original rationale](study-infrastructure-as-code.md#z103)

Source: [A099](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** Moves detached HEAD to main.
- **B. Incorrect.** Points at main instead.
- **C. Correct.** Creates a branch at the detached commit.
- **D. Incorrect.** Switches away without naming the commit.

Official reference: https://git-scm.com/docs/git-branch

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-097 — B (1.3)

Bank source: [Z026](study-network-automation.md#z026) · [original rationale](study-network-automation.md#z026)

Source: [A073](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** The literal slash splits the request into path segments inside what should be one list instance identifier.
- **B. Correct.** The port occupies the first slot and its slash is encoded inside the value. The literal comma is the structural key separator, followed by the unit.
- **C. Incorrect.** The URI orders the key values by the YANG `key` statement. Putting the port second also puts a nonnumeric string in the `uint16` slot.
- **D. Incorrect.** Encoding the separator hides the boundary between the two key values. Encode each key value separately.

Official references

- [RFC 8040 §3.5.3, encoding data resource identifiers](https://www.rfc-editor.org/rfc/rfc8040.html#section-3.5.3)

## M02-098 — D (3.6)

Bank source: [O050](study-operations.md#o050) · [original rationale](study-operations.md#o050)

Source: [A239](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** Converting before validation hides the contract violation and yields True.
- **B. Incorrect.** The nonempty string 'false' is truthy in Python.
- **C. Incorrect.** Both 'true' and 'false' are nonempty strings.
- **D. Correct.** A JSON string does not satisfy type boolean; the invalid observation must not pass.

Official references: https://json-schema.org/understanding-json-schema/reference/boolean

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-099 — A (2.2)

Bank source: [Z104](study-infrastructure-as-code.md#z104) · [original rationale](study-infrastructure-as-code.md#z104)

Source: [A104](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Correct.** The runner must match all requested tags.
- **B. Incorrect.** No test has started.
- **C. Incorrect.** Artifact collection happens after execution.
- **D. Incorrect.** Python is not yet executing.

Official reference: https://docs.gitlab.com/ci/runners/configure_runners/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## M02-100 — C (4.4)

Bank source: [X014](study-ai-automation.md#x014) · [original rationale](study-ai-automation.md#x014)

Source: [A286](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Incorrect.** A timeout does not contain a measurement. The claim cannot be grounded in the exhibited evidence.
- **B. Incorrect.** The deadline and retry cap are separate limits. Hitting either can terminate the attempt path.
- **C. Correct.** The read consumed one initial attempt and its one retry. The system should enforce the retry limit independently of model proposals and preserve uncertainty in the report.
- **D. Incorrect.** A new completion does not create a new task or erase the normalized call's history. Resetting the counter defeats the cap.

Official references

- [OpenAI A practical guide to building agents, exit conditions and maximum turns](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)

