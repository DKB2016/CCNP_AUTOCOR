# Bank Z — explained key

## Z001 — B, E
A: extra vars override group VLAN ID. B: extra ID and host name win. C: host name overrides group name. D: merged preserves unrelated VLANs. E: correct, merged is the default. F: state is optional.

## Z002 — C
A: gathered reads device state. B: parsed consumes native configuration. C: rendered produces native commands offline. D: after is not the rendered result.

## Z003 — A
A: correct, configuration convergence is not operational verification. B: changed=false does not prove forwarding. C: no no-shutdown command was requested. D: no rollback occurred in the exhibit.

References: https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_vlans_module.html
https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_config_module.html
https://docs.ansible.com/ansible/core/2.19/reference_appendices/general_precedence.html

All three authored; independent review and device execution pending.


## Z004 — A

A: Correct. The VLAN task changed running configuration, but default handler scheduling suppresses notified handlers on a host that later fails. B: notify queues a handler rather than executing immediately. C: assert does not provide transaction rollback. D: save_when controls behavior only once ios_config is invoked. A failed postcheck can therefore leave unsaved running changes; explicit recovery is needed.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_error_handling.html#handlers-and-failure

## Z005 — C

A: throttle limits concurrency, not invocation count. B: delegate_facts changes fact ownership, not batching. C: a separate localhost play runs once independently of the three serial batches; its registered result remains available through hostvars for this playbook run. D: removing delegation changes execution location, not run_once per-batch semantics.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_strategies.html#running-on-a-single-machine-with-run-once

## Z006 — B

A: fact gathering does not propagate tags. B: both the dynamic include and its child now match the requested tag. C: run_once does not alter tag selection. D: check mode does not select untagged children. Alternatively use include_tasks apply tags while retaining the tag on the include itself.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_tags.html#tag-inheritance-for-includes-blocks-and-the-apply-keyword

## Z007 — C

A: A new dictionary still references the same list. B: extend mutates that same shared list. C: correct; the None sentinel permits a fresh list for each omitted argument. D: copying after append is too late because the shared default has already been mutated; subsequent plans inherit earlier commands.

Reference: https://docs.python.org/3.12/tutorial/controlflow.html#default-argument-values

## Z008 — A, D

A: correct; assigning an existing dictionary key replaces its value. B: assignment does not raise KeyError for an existing key. C: setdefault preserves the first value but does not report a conflict by itself. D: correct; membership and equality checks before assignment distinguish identical repeats from conflicting records. E: enumerate changes iteration metadata, not dictionary key semantics.

Reference: https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict

## Z009 — B

A: the replacement marker and summary explicitly show destruction and creation. B: correct; withholding apply preserves the remote object, and a fresh plan checks whether reverting intent removes the replacement. C: refresh reads remote state; it cannot change provider replacement semantics. D: create_before_destroy changes ordering but does not guarantee coexistence, forwarding continuity or authorization to migrate.

Reference: https://developer.hashicorp.com/terraform/language/meta-arguments/lifecycle
https://developer.hashicorp.com/terraform/cli/commands/plan

## Z010 — C (1.6)

A: ReadTimeout occurs while awaiting a response and cannot establish whether the server committed. B: PUT semantics depend on the documented resource URI; changing verbs arbitrarily is unsafe. C: Correct. Reconcile the stable identity and desired attributes before deciding whether another creation is necessary; handle a concurrent creation conflict according to the API contract. D: Waiting indefinitely cannot guarantee success and removes a useful bound.

References: https://requests.readthedocs.io/en/latest/user/advanced/#timeouts ; https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2

## Z011 — A (1.1, 3.3)

A: Correct. Only documented codes 0 and 1 are accepted, and code 3 fails regardless of diagnostic text. B: Explicitly accepts code 3 and rejects code 1. C: Tests empty diagnostics rather than the exit-code contract. D: Rejects the documented existing-reservation code while accepting code 3. The original substring condition accidentally accepts the supplied error; changed_when does not control failure.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_error_handling.html#defining-failure

## Z012 — B, D (1.1, 3.3)

A: List entries are implicitly ANDed. B: Correct. The nonzero condition is true but the marker condition is false, so the conjunction is false. C: changed_when controls change reporting independently. D: Correct. A single expression with explicit OR fails on either signal. E: ignore_errors permits continuation after failure; it does not repair detection or enforce a deployment gate.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_error_handling.html#defining-failure

## Z013 — B, D (1.1, 3.3)

A: parsed does not retrieve live state. B: Correct; the archived native text is the parser input. C: rendered translates structured intent to native commands, not live discovery. D: Correct; freshness is a separate evidence property. E: changed_when affects change reporting, not input acquisition. Reference: https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_vlans_module.html

## Z014 — A (1.6)

A: Correct; the documented continuation pointer, not item count, defines completion. B: discards URL validation and mishandles null. C: contradicts the permitted empty intermediate page. D: risks repeated requests without advancing. Reference: https://requests.readthedocs.io/en/latest/user/quickstart/#json-response-content ; https://docs.python.org/3.12/library/urllib.parse.html#urllib.parse.urljoin . Pagination contract is fictional, not a Requests default.

## Z015 — C (1.2)

A: refresh reconciles tracked resources, not arbitrary unmanaged inventory. B: removes an unrelated binding and does not adopt VLAN 210. C: Correct; import binds the remote identity to the declared address; a subsequent plan reveals any configuration mismatch. D: disabling refresh does not turn creation into adoption. Reference: https://developer.hashicorp.com/terraform/cli/commands/import

## Z016 — D (1.3, 3.6)

A: wildcard checks existence rather than matching the previously read version. B: stale replacement can overwrite the concurrent enabled change. C: 412 indicates the precondition failed, not successful application. D: Correct; re-read, reconcile, and conditionally update only authorized intent. Reference: https://www.rfc-editor.org/rfc/rfc9110.html#section-13.1.1 ; https://www.rfc-editor.org/rfc/rfc8040.html#section-3.4.1 ; https://www.rfc-editor.org/rfc/rfc8072.html

## Z017 — A, D (1.1, 3.3)

A: Correct. A task-level check_mode: false forces normal execution even when the playbook is invoked with --check. B: changed_when changes reporting, not external effects. C: normal execution does not make a mutating executable read-only. D: Correct. The magic variable reflects the playbook's check-mode invocation; the conditional skips the task in preview and allows normal execution otherwise. E: register captures a result and does not suppress execution. The executable contract is illustrative; no external reservation was performed.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_checkmode.html

## Z018 — C (1.4)

A: Both an omitted key and explicit false are falsey, so the second interface would be shut down; true also receives no command. B: The default True turns omitted intent into an unauthorized enable command. C: Correct. Membership distinguishes omission from presence; the Boolean selects shutdown or no shutdown only for present keys. D: Both Boolean values are non-None, so explicit false incorrectly enables the first interface. Expected command suffixes are shutdown, no additional command, and no shutdown respectively. No device execution is implied.

Reference: https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict ; https://docs.python.org/3.12/library/stdtypes.html#truth-value-testing

## Z019 — C, D (1.4, 3.3)

A: Incorrect. The global observed union contains both IDs. B: Incorrect. Both unions are identical, so symmetric difference is also empty. C: Correct. The global aggregation discards router identity. D: Correct. For each router r, compute expected[r] - observed[r]; edge-a then reports 10.0.0.1 and edge-b reports no missing neighbors. E: Incorrect. Sorting cannot recover information discarded by union. Reference: https://docs.python.org/3.12/library/stdtypes.html#set-types-set-frozenset (retrieved 2026-12-10). Exhibit is synthetic; no device output is claimed.

## Z020 — A (1.4, 3.3)

A: Correct. Each Future is already mapped to its originating host. Looking up that mapping preserves attribution regardless of completion order, and the existing timeout handler records False for the correct device. B: Sorting submission order does not constrain completion order. C: done() reports completion or cancellation, not successful ACL validation; a failed future can be done. D: Omitting a failed observation can allow all() to return True over the remaining successful results (even an empty collection). In the supplied trace the original code incorrectly attributes the timeout to access-02; the corrected code attributes it to access-01. Both deny deployment for this particular trace, but only the corrected version produces reliable evidence. Reference: https://docs.python.org/3.12/library/concurrent.futures.html#concurrent.futures.as_completed and https://docs.python.org/3.12/library/concurrent.futures.html#concurrent.futures.Future.result (retrieved 2026-12-10). Synthetic trace; no device execution.

## Z021 — A, D (1.1, 3.3)

A: Correct. A successful rescue recovers the failed block for play execution; the following success task can run even though the postcheck failed. B: always executes regardless of the block outcome; moving rollback there also restores successful changes and does not itself establish a failure gate. C: Ignoring the assertion failure prevents normal rescue triggering for that ignored failure. D: Correct. After successful restoration, explicitly fail with a message such as "Postcheck failed; baseline restored". The always section still runs, but the subsequent ordinary success task does not execute for the failed host; the single-host playbook exits nonzero. E: changed_when affects change reporting, not failure propagation. This scenario assumes ordinary task failure, not an unreachable host or invalid task definition; those do not trigger rescue in the same way. Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_blocks.html and https://docs.ansible.com/ansible/core/2.19/collections/ansible/builtin/fail_module.html . Author reasoning only; source retrieval unavailable this run and no Ansible execution claimed.

## Z022 — B, D (1.4, 3.3)

A: Incorrect. The outer list is copied, so appending to candidate does not extend baseline. B: Correct. The outer copy retains references to the same rule dictionaries; editing the first dictionary changes the baseline's first rule. C: Incorrect. list(baseline) also makes a shallow outer copy. D: Correct. Copying each rule dictionary creates independent dictionaries, sufficient because the stated field values are immutable integers and strings. A nested mutable schema would require a deeper copy or explicit reconstruction. E: Incorrect. Sorting changes order, not object identity. The illustrative defect compromises rollback evidence even before any device call. Reference: https://docs.python.org/3.12/library/stdtypes.html#mutable-sequence-types and https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict (retrieved 2026-12-10).

## Z023 — C (1.4, 3.6)

A: Incorrect. Non-strict parsing masks host bits; printing the network address loses the intended host. B: Incorrect. ip_address does not accept a slash prefix, and address equality cannot detect overlapping networks. C: Correct. Import ip_interface, assign iface = ip_interface(cidr), then net = iface.network; retain the per-VRF overlap check and print(port, iface). All three rows are permitted: the blue networks are disjoint, and the red overlap is isolated by VRF. D: Incorrect. A global overlap check rejects the permitted red assignment. The original code fails on the first row because ip_network defaults to strict=True. For a production gate restricted to IPv4, use IPv4Interface explicitly; the exhibit supplies only IPv4 rows. Reference: https://docs.python.org/3.12/library/ipaddress.html (retrieved 2026-12-10).

## Z024 — A, D (1.4, 3.6)

A: Correct. Strict parsing rejects the third request because host bits are set. B: Incorrect. The direction is reversed: the larger /24 contains the allocation and would be accepted. C: Incorrect. The /24 starts inside the allocation but extends outside it. D: Correct. subnet_of checks complete containment, rejecting the /24 while accepting the /26. E: Incorrect. Invalid network definitions raise ValueError or its subclasses; changing the handler would let those errors escape. The original output is [True, True, True]; the corrected output is [True, False, False]. This is a pure preflight policy, not an ACL forwarding simulation. Reference: https://docs.python.org/3.12/library/ipaddress.html (retrieved 2026-12-10).

## Z025 — B (Infrastructure as Code)

A: Incorrect. Creation ordering does not eliminate the destruction and creation caused by changed instance addresses. B: Correct. The moved block maps the old state address to the new configuration address before planning; unchanged input means no replacement is needed, and access-b retains its address. Expected plan: a move annotation and 0 to add, 0 to change, 0 to destroy. C: Incorrect. The direction is reversed; the existing object is at access-a, not access-east. D: Incorrect. Ignoring an input attribute does not preserve an instance whose for_each key has disappeared. The built-in resource demonstrates address identity without contacting network equipment; provider-specific replacement behavior is outside this exhibit. Reference: https://developer.hashicorp.com/terraform/language/modules/develop/refactoring and https://developer.hashicorp.com/terraform/language/meta-arguments/for_each . Author reasoning; illustrative plan, not captured execution.

## Z026 — C (1.3)

Source: [A073](network-automation-c.md).

- **A. Incorrect.** The URI orders the key values by the YANG `key` statement. Putting the port second also puts a nonnumeric string in the `uint16` slot.
- **B. Incorrect.** The literal slash splits the request into path segments inside what should be one list instance identifier.
- **C. Correct.** The port occupies the first slot and its slash is encoded inside the value. The literal comma is the structural key separator, followed by the unit.
- **D. Incorrect.** Encoding the separator hides the boundary between the two key values. Encode each key value separately.

Official references

- [RFC 8040 §3.5.3, encoding data resource identifiers](https://www.rfc-editor.org/rfc/rfc8040.html#section-3.5.3)

## Z027 — A (1.3)

Source: [A072](network-automation-c.md).

- **A. Correct.** POST on the parent creates a child. A collision with an existing data resource yields 409 and `data-exists`; the client can retrieve that entry and decide whether a separate update is needed.
- **B. Incorrect.** Creation via POST does not merge into an existing child. A scoped update uses a separate request.
- **C. Incorrect.** The list key `name` identifies a single instance. A duplicate entry cannot be created under the same parent.
- **D. Incorrect.** There is no conditional request header in this exchange. The existing key triggers a creation conflict.

Official references

- [RFC 8040 §4.4.1, create data resources](https://www.rfc-editor.org/rfc/rfc8040.html#section-4.4.1)
- [RFC 8343 §5, interface data model](https://www.rfc-editor.org/rfc/rfc8343.html#section-5)

## Z028 — D (1.1)

Source: [A063](network-automation-c.md).

- **A. Incorrect.** Disabling comparison allows the task to send commands even when the same configuration already exists.
- **B. Incorrect.** Block replacement controls what gets sent when a difference is detected. The abbreviated candidate still differs from canonical device text.
- **C. Incorrect.** This overrides reporting. It leaves the comparison and possible command transmission intact.
- **D. Correct.** Matching the canonical running-config text in the correct parent gives the module an existing line to match on the second run.

Official references

- [Cisco IOS collection, ios_config notes and match/replace parameters](https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_config_module.html)
- [Cisco IOS collection v11.4.1 ios_config source and option documentation](https://github.com/ansible-collections/cisco.ios/blob/v11.4.1/plugins/modules/ios_config.py)

## Z029 — B (1.2)

Source: [A066](network-automation-c.md).

- **A. Incorrect.** There is no saved plan to apply from the command shown. The refresh-disabled result supplies no comparison against the live description.
- **B. Correct.** Normal planning refreshes managed objects before calculating changes. Given the stated provider behavior and current CLI evidence, the plan should identify the differing description.
- **C. Incorrect.** The flag changes how Terraform reports the plan result via its exit code. The plan would still use stale state.
- **D. Incorrect.** `terraform show` displays recorded state or plan data. It does not perform a live provider read.

Official references

- [HashiCorp Terraform plan, planning options](https://developer.hashicorp.com/terraform/cli/commands/plan#planning-options)

## Z030 — A (1.2)

Source: [A070](network-automation-c.md).

- **A. Correct.** The edge requires Terraform to complete the prerequisite module's actions before operating on the dependent module. A module-wide dependency fits the stated scenario because there is no narrower data dependency shown.
- **B. Incorrect.** Terraform evaluates dependencies from the graph. File and declaration order do not guarantee operation order.
- **C. Incorrect.** This edge would make creation of the prerequisite wait on the profile, reversing the required sequence.
- **D. Incorrect.** A common local supplies the same name to both modules. It gives both modules a common input without an edge between them.

Official references

- [HashiCorp Terraform depends_on reference](https://developer.hashicorp.com/terraform/language/meta-arguments/depends_on)

## Z031 — D (2.5)

Source: [A139](infrastructure-as-code-b.md).

- **A. Incorrect.** Inside the collector, loopback refers to the collector. The 8080 publication belongs to the Docker host.
- **B. Incorrect.** The service name resolves to the gateway container. That container listens on 80; 8080 is the host-side port.
- **C. Incorrect.** Port 80 is correct at the gateway. Collector loopback still targets the wrong container.
- **D. Correct.** Compose DNS resolves `gateway` on the shared network and peers connect directly to its listening container port, 80.

Official references

- [Docker Compose networking, container and host ports](https://docs.docker.com/compose/how-tos/networking/)

## Z032 — B (2.7)

Source: [A147](infrastructure-as-code-b.md).

- **A. Incorrect.** The counter encoding is correct. A YANG `uint32` must be a JSON number.
- **B. Correct.** RFC 7951 encodes `uint32` as a JSON number and `uint64` as a quoted decimal string. The string also preserves every digit in clients using binary64 for JSON numbers.
- **C. Incorrect.** The `uint64` numeric token violates the encoding rule and may also be rounded by a binary64 decoder.
- **D. Incorrect.** Both members use the wrong JSON token type for their YANG integer types.

Official references

- [RFC 7951 §6.1, numeric types](https://www.rfc-editor.org/rfc/rfc7951.html#section-6.1)

## Z033 — C (2.1.c)

Source: [A154](infrastructure-as-code-c.md).

- **A. Incorrect.** The default source for worktree-only restore is the index, which already holds the edited note. It leaves the note staged.
- **B. Incorrect.** A mixed reset to `HEAD` copies `HEAD` into the entire index. The working-tree edits survive, but the VLAN edit also becomes unstaged.
- **C. Correct.** With `--staged` alone the default source is `HEAD`. The path limits the index change to the note while preserving its working-tree edit.
- **D. Incorrect.** This restores the note from `HEAD` in both the index and the working tree, discarding the note's edits.

Official references

- [Git 2.43 git-restore manual](https://git-scm.com/docs/git-restore/2.43.0)
- [Git 2.43 git-reset manual](https://git-scm.com/docs/git-reset/2.43.0)

## Z034 — A, C (2.3.c)

Source: [A133](infrastructure-as-code-b.md).

- **A. Correct.** GitLab queues jobs with the same resource-group key across pipelines in the project. The expanded device ID allows different devices to use separate groups.
- **B. Incorrect.** Interruptibility controls cancellation behavior. It does not serialize jobs.
- **C. Correct.** The check runs while the per-device lock is held. An earlier job could have updated the device while this job waited, so the script must compare against the newly observed pre-state.
- **D. Incorrect.** Another deployment can change the pre-state between an earlier check and the deploy job acquiring the group.
- **E. Incorrect.** One shared group serializes different devices as well, violating the parallelism requirement.

Official references

- [GitLab 17.11 resource groups](https://archives.docs.gitlab.com/17.11/ci/resource_groups/)
- [GitLab 17.11 CI/CD YAML, resource_group](https://archives.docs.gitlab.com/17.11/ci/yaml/#resource_group)

## Z035 — B (3.1)

Source: [A185](operations-a.md).

- **A. Incorrect.** The marker carries no counter value or source timestamp. A rate needs two timestamped counter samples.
- **B. Correct.** The marker indicates the initial data set has been sent. This is a streaming subscription, so subsequent counter notifications supply the second sample and then refresh the series.
- **C. Incorrect.** Initial synchronization says nothing about later freshness or gaps. The receiver still needs ordinary freshness handling.
- **D. Incorrect.** That would replace the live streaming session. A stream continues carrying updates after initial synchronization.

Official references

- [OpenConfig gNMI specification §3.5.1.5.2, STREAM subscriptions](https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md#35152-stream-subscriptions)

## Z036 — D (3.5)

Source: [A222](operations-b.md).

- **A. Incorrect.** Chain validation establishes trust in the certificate. The default client context separately checks the requested hostname.
- **B. Incorrect.** Sharing an address does not make two DNS names interchangeable in certificate identity checks.
- **C. Incorrect.** With a presented DNS SAN, a common name cannot override the mismatching DNS identity in the SAN.
- **D. Correct.** The default client context uses certificate and hostname verification. OpenSSL checks `server_hostname` against the leaf's DNS identity and the example fails that check.

Official references

- [Python 3.12 ssl, TLS client context and hostname checking](https://docs.python.org/3.12/library/ssl.html#ssl.SSLContext.check_hostname)
- [RFC 9525 §6.3, DNS identity matching](https://www.rfc-editor.org/rfc/rfc9525.html#section-6.3)

## Z037 — A (3.4)

Source: [A220](operations-b.md).

- **A. Correct.** The difference computes required pre-change prefixes and the subset test checks that each still exists. `10.20.0.0/24` is missing, so this fails. An added route does not affect the gate.
- **B. Incorrect.** Both sides contain two entries after the allowed withdrawal is accounted for. Equal cardinality masks the substitution of one route for another.
- **C. Incorrect.** The subset test is reversed. It disallows additions and can still pass when required routes are missing.
- **D. Incorrect.** The symmetric difference contains both additions and removals. Comparing it to the withdrawal list rejects permitted new prefixes and treats listed withdrawals as mandatory.

Official references

- [Python 3.12 set operations](https://docs.python.org/3.12/library/stdtypes.html#set-types-set-frozenset)

## Z038 — C (3.2)

Source: [A195](operations-a.md).

- **A. Incorrect.** Signature verification establishes authenticity. A faster memory handoff still disappears in a process crash.
- **B. Incorrect.** Reading the message into another thread does not survive process termination. The success response would still precede a durable handoff.
- **C. Correct.** Committing first ensures a terminal success corresponds to durable acceptance. If the response is lost after commit, the event ID allows the retry to be acknowledged without enqueuing it twice.
- **D. Incorrect.** A retryable response after success creates avoidable retries and does not define how an event is preserved across a crash before processing.

Official references

- [RFC 9110 §15.3.3, 202 Accepted](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.3)
- [SQLite transactional durability and atomic commit (example durable implementation)](https://sqlite.org/atomiccommit.html)

## Z039 — B (3.6)

Source: [A238](operations-b.md).

- **A. Incorrect.** A per-requirement hash activates hash-checking mode even without the flag. The missing hash remains a failure.
- **B. Correct.** Hash-checking mode requires pinned requirements and approved hashes for the artifacts to be installed. The `certifi` version pin supplies a version constraint but does not verify artifact bytes.
- **C. Incorrect.** An open-ended requirement and a logged version do not provide a pinned, verified distribution.
- **D. Incorrect.** The option skips dependency discovery. `certifi` is explicitly requested and still needs its own hash.

Official references

- [pip 24.3.1 secure installs, hash-checking mode](https://pip.pypa.io/en/24.3.1/topics/secure-installs/#hash-checking-mode)

## Z040 — D (3.1)

Source: [A181](operations-a.md).

- **A. Incorrect.** The result is 12.5 million octets per second. The display unit is megabits per second, which requires multiplying by eight.
- **B. Incorrect.** Dividing by the unconverted nanosecond delta yields bits per nanosecond. Scaling that as if it were bits per second gives the wrong rate by a factor of one billion.
- **C. Incorrect.** The reading is cumulative and includes traffic sent before the measurement window. The rate uses the counter difference.
- **D. Correct.** The change is 125,000,000 octets over ten seconds. Multiplying by eight and dividing by ten yields 100,000,000 bits per second, or 100 Mb/s.

Official references

- [RFC 2863, IF-MIB ifHCOutOctets object definition](https://www.rfc-editor.org/rfc/rfc2863.html#section-6)

## Z041 — B (1.1)

Source: [A003](network-automation-a.md).

- **A. Incorrect.** Execution mode does not narrow resource ownership.
- **B. Correct.** Merged updates supplied VLAN attributes without removing omitted VLANs.
- **C. Incorrect.** Rendering is offline and does not change the switch.
- **D. Incorrect.** Reporting does not prevent configuration commands.

Official references: https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_vlans_module.html

Exhibit is illustrative; runtime validation pending.

## Z042 — D (1.2)

Source: [A009](network-automation-a.md).

- **A. Incorrect.** The lock owner is active; removing its lock is unsafe.
- **B. Incorrect.** Disabling locking allows competing state operations.
- **C. Incorrect.** Separate state does not prevent two writers managing one object.
- **D. Correct.** Waiting preserves serialization; a new plan accounts for the first change.

Official references: https://developer.hashicorp.com/terraform/language/state/locking

Exhibit is illustrative; runtime validation pending.

## Z043 — C (1.2)

Source: [A010](network-automation-a.md).

- **A. Incorrect.** Normal init honors the compatible recorded selection.
- **B. Incorrect.** The dependency lock does not pin the CLI executable.
- **C. Correct.** The locked provider selection and checksum verification apply under the stated conditions.
- **D. Incorrect.** Provider dependency metadata is not remote resource state.

Official references: https://developer.hashicorp.com/terraform/language/files/dependency-lock

Exhibit is illustrative; runtime validation pending.

## Z044 — A (1.3)

Source: [A012](network-automation-a.md).

- **A. Correct.** Accept specifies acceptable response media types.
- **B. Incorrect.** Content-Type describes the request representation; it does not fix the incompatible Accept.
- **C. Incorrect.** Accept-Encoding negotiates content coding rather than media type.
- **D. Incorrect.** PUT changes method semantics and does not correct response negotiation.

Official references: https://www.rfc-editor.org/rfc/rfc8040.html#section-3.4.1

Exhibit is illustrative; runtime validation pending.

## Z045 — B, E (1.3)

Source: [A014](network-automation-a.md).

- **A. Incorrect.** PUT on the entry replaces its representation, risking omitted attributes or rejection.
- **B. Correct.** Plain PATCH merges the supplied entry attributes.
- **C. Incorrect.** Deletion removes existing configuration and is not a scoped leaf update.
- **D. Incorrect.** GET retrieves data and is not an edit method.
- **E. Correct.** PUT on the leaf replaces only that leaf.

Official references: https://www.rfc-editor.org/rfc/rfc8040.html#section-4.5 ; https://www.rfc-editor.org/rfc/rfc8040.html#section-4.6

Exhibit is illustrative; runtime validation pending.

## Z046 — D (1.4)

Source: [A018](network-automation-a.md).

- **A. Incorrect.** The explicit host permit still wins incorrectly before the default is reached.
- **B. Incorrect.** An ACL does not aggregate matches with permit precedence.
- **C. Incorrect.** Descending sequence evaluates rule 20 before rule 10.
- **D. Correct.** Ascending sequence evaluates rule 10 first and returns deny.

Official references: https://docs.python.org/3.12/library/ipaddress.html ; https://www.cisco.com/c/en/us/support/docs/security/ios-firewall/23602-confaccesslists.html

Exhibit is illustrative; runtime validation pending.

## Z047 — A, C (1.6)

Source: [A024](network-automation-a.md).

- **A. Correct.** Connection pooling can reuse an available connection; reuse is not guaranteed.
- **B. Incorrect.** No refresh logic exists in this exhibit.
- **C. Correct.** Session headers are inherited by requests unless overridden.
- **D. Incorrect.** The server can still return error statuses.
- **E. Incorrect.** Requests verifies certificates by default.

Official references: https://requests.readthedocs.io/en/latest/user/advanced/#session-objects

Exhibit is illustrative; runtime validation pending.

## Z048 — B (1.6)

Source: [A025](network-automation-a.md).

- **A. Incorrect.** A prefix comparison accepts the lookalike hostname shown.
- **B. Correct.** Parsed origin matching checks the actual destination before attaching credentials.
- **C. Incorrect.** HTTPS encrypts a connection but does not authorize its destination.
- **D. Incorrect.** Page contents do not determine destination authorization.

Official references: https://docs.python.org/3.12/library/urllib.parse.html ; https://www.rfc-editor.org/rfc/rfc6454.html#section-4

Exhibit is illustrative; runtime validation pending.

## Z049 — C (2.1.a)

Source: [A091](infrastructure-as-code-a.md).

- **A. Incorrect.** Creates a merge commit with both histories as parents.
- **B. Incorrect.** Creates three separate commits.
- **C. Correct.** Squash prepares the combined change in the index; an explicit commit records a single ordinary commit.
- **D. Incorrect.** Fast-forward retains the three feature commits in main history.

Official references: https://git-scm.com/docs/git-merge/2.43.0

Exhibit is illustrative; runtime validation pending.

## Z050 — D (2.1.b)

Source: [A094](infrastructure-as-code-a.md).

- **A. Incorrect.** Merging also incorporates the experimental controller commit.
- **B. Incorrect.** Resets release to the development tip including the experimental change.
- **C. Incorrect.** Switching branches does not integrate a fix into release.
- **D. Correct.** Cherry-pick applies the selected commit's change to release.

Official references: https://git-scm.com/docs/git-cherry-pick/2.43.0

Exhibit is illustrative; runtime validation pending.

## Z051 — A (2.1.c)

Source: [A096](infrastructure-as-code-a.md).

- **A. Correct.** Soft reset moves the branch pointer without changing index or working tree.
- **B. Incorrect.** Mixed reset also resets the index, leaving the changes unstaged.
- **C. Incorrect.** Hard reset discards the tracked differences from index and working tree.
- **D. Incorrect.** Revert adds an inverse commit rather than moving HEAD to its parent.

Official references: https://git-scm.com/docs/git-reset/2.43.0

Exhibit is illustrative; runtime validation pending.

## Z052 — C (2.1.e)

Source: [A100](infrastructure-as-code-a.md).

- **A. Incorrect.** Force push rewrites shared history.
- **B. Incorrect.** Soft reset rewinds the branch and retains changes staged; a normal push cannot fast-forward remote main.
- **C. Correct.** Revert creates an inverse commit and preserves both historical commits.
- **D. Incorrect.** Checking out the old commit detaches HEAD without updating the main branch.

Official references: https://git-scm.com/docs/git-revert/2.43.0

Exhibit is illustrative; runtime validation pending.

## Z053 — B (2.5)

Source: [A114](infrastructure-as-code-a.md).

- **A. Incorrect.** Started does not guarantee health readiness.
- **B. Correct.** Compose waits for a dependency marked service_healthy to pass its health check.
- **C. Incorrect.** Redis is a long-running service, not a completed initialization job.
- **D. Incorrect.** A cache restart policy does not establish the required API startup condition.

Official references: https://docs.docker.com/compose/how-tos/startup-order/

Exhibit is illustrative; runtime validation pending.
