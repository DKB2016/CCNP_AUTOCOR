# Bank Z — explained key

## Z001 — B, E (1.1)

- **A. Incorrect.** The extra variable selects VLAN 300, superseding the access group's ID.
- **B. Correct.** The extra variable supplies integer ID 300. The host variable supplies the name ENGINEERING.
- **C. Incorrect.** The host variable takes precedence over the group variable for the name.
- **D. Incorrect.** The task leaves the unrelated VLAN in place because the module defaults to `merged`.
- **E. Correct.** Merged mode applies the supplied attributes to the selected VLAN and preserves unrelated VLANs.
- **F. Incorrect.** Omitting `state` invokes the default mode.

Official references

- [Ansible variable precedence](https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_variables.html#understanding-variable-precedence)
- [Cisco IOS VLAN resource module](https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_vlans_module.html)

## Z002 — C (1.1)

- **A. Incorrect.** `gathered` contains structured data read from a device.
- **B. Incorrect.** `parsed` contains structured data produced from supplied native configuration text.
- **C. Correct.** `rendered` contains native commands rendered from the structured candidate on the controller.
- **D. Incorrect.** `after` represents resulting structured state for an edit. The task only renders a candidate.

Official reference

- [Cisco IOS L3 interface resource module states and return values](https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_l3_interfaces_module.html)

## Z003 — A (1.1)

- **A. Correct.** The configured description matches the task. The independent check shows the interface is administratively down, so the intended forwarding outcome remains unmet.
- **B. Incorrect.** A second run with zero changes reports configuration convergence within the task's scope. The interface check is separate evidence.
- **C. Incorrect.** The candidate line changes the description. The postcheck still shows `shutdown`.
- **D. Incorrect.** The second run matched the candidate in running configuration, and the configured description persisted.

Official reference

- [Cisco IOS configuration module comparison and return values](https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_config_module.html)

## Z004 — A (1.1)

- **A. Correct.** The VLAN task changed running configuration, but default handler scheduling suppresses notified handlers on a host that later fails.
- **B. Incorrect.** Notify queues a handler rather than executing immediately.
- **C. Incorrect.** Assert does not provide transaction rollback.
- **D. Incorrect.** Save_when controls behavior only once ios_config is invoked. A failed postcheck can therefore leave unsaved running changes; explicit recovery is needed.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_error_handling.html#handlers-and-failure

## Z005 — C (1.1)

- **A. Incorrect.** Throttle limits concurrency, not invocation count.
- **B. Incorrect.** Delegate_facts changes fact ownership, not batching.
- **C. Correct.** A separate localhost play runs once independently of the three serial batches; its registered result remains available through hostvars for this playbook run.
- **D. Incorrect.** Removing delegation changes execution location, not run_once per-batch semantics.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_strategies.html#running-on-a-single-machine-with-run-once

## Z006 — B (1.1)

- **A. Incorrect.** Fact gathering does not propagate tags.
- **B. Correct.** Both the dynamic include and its child now match the requested tag.
- **C. Incorrect.** Run_once does not alter tag selection.
- **D. Incorrect.** Check mode does not select untagged children. Alternatively use include_tasks apply tags while retaining the tag on the include itself.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_tags.html#tag-inheritance-for-includes-blocks-and-the-apply-keyword

## Z007 — C (1.4)

- **A. Incorrect.** A new dictionary still references the same list.
- **B. Incorrect.** Extend mutates that same shared list.
- **C. Correct.** The None sentinel permits a fresh list for each omitted argument.
- **D. Incorrect.** Copying after append is too late because the shared default has already been mutated; subsequent plans inherit earlier commands.

Reference: https://docs.python.org/3.12/tutorial/controlflow.html#default-argument-values

## Z008 — A, D (1.4)

- **A. Correct.** Assigning an existing dictionary key replaces its value.
- **B. Incorrect.** Assignment does not raise KeyError for an existing key.
- **C. Incorrect.** Setdefault preserves the first value but does not report a conflict by itself.
- **D. Correct.** Membership and equality checks before assignment distinguish identical repeats from conflicting records.
- **E. Incorrect.** Enumerate changes iteration metadata, not dictionary key semantics.

Reference: https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict

## Z009 — B (1.2)

- **A. Incorrect.** The replacement marker and summary explicitly show destruction and creation.
- **B. Correct.** Withholding apply preserves the remote object, and a fresh plan checks whether reverting intent removes the replacement.
- **C. Incorrect.** Refresh reads remote state; it cannot change provider replacement semantics.
- **D. Incorrect.** Create_before_destroy changes ordering but does not guarantee coexistence, forwarding continuity or authorization to migrate.

Reference: https://developer.hashicorp.com/terraform/language/meta-arguments/lifecycle
https://developer.hashicorp.com/terraform/cli/commands/plan

## Z010 — C (1.6)

- **A. Incorrect.** ReadTimeout occurs while awaiting a response and cannot establish whether the server committed.
- **B. Incorrect.** PUT semantics depend on the documented resource URI; changing verbs arbitrarily is unsafe.
- **C. Correct.** Reconcile the stable identity and desired attributes before deciding whether another creation is necessary; handle a concurrent creation conflict according to the API contract.
- **D. Incorrect.** Waiting indefinitely cannot guarantee success and removes a useful bound.

References: https://requests.readthedocs.io/en/latest/user/advanced/#timeouts ; https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2

## Z011 — A (1.1, 3.3)

- **A. Correct.** Only documented codes 0 and 1 are accepted, and code 3 fails regardless of diagnostic text.
- **B. Incorrect.** Explicitly accepts code 3 and rejects code 1.
- **C. Incorrect.** Tests empty diagnostics rather than the exit-code contract.
- **D. Incorrect.** Rejects the documented existing-reservation code while accepting code 3. The original substring condition accidentally accepts the supplied error; changed_when does not control failure.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_error_handling.html#defining-failure

## Z012 — B, D (1.1, 3.3)

- **A. Incorrect.** List entries are implicitly ANDed.
- **B. Correct.** The nonzero condition is true but the marker condition is false, so the conjunction is false.
- **C. Incorrect.** Changed_when controls change reporting independently.
- **D. Correct.** A single expression with explicit OR fails on either signal.
- **E. Incorrect.** Ignore_errors permits continuation after failure; it does not repair detection or enforce a deployment gate.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_error_handling.html#defining-failure

## Z013 — B, D (1.1, 3.3)

- **A. Incorrect.** Parsed mode receives configuration as a string. It does not retrieve any configuration from the router.
- **B. Correct.** The supplied configuration contains `ip ospf 10 area 30`. The structured result represents process 10 and area 30 from that input.
- **C. Incorrect.** Rendered mode generates native commands from structured candidate data, which this task does not supply. It cannot observe the changed area.
- **D. Correct.** The archive can document historical configuration. The gate requires a current authenticated observation before it can judge present configuration.
- **E. Incorrect.** `changed_when` changes the task's result reporting. It does not update the file read by the lookup.

Official references

- [Cisco IOS OSPF interface resource module, parsed and rendered modes](https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_ospf_interfaces_module.html)
- [Cisco IOS OSPF interface module source at v11.4.1](https://github.com/ansible-collections/cisco.ios/blob/v11.4.1/plugins/modules/ios_ospf_interfaces.py)

## Z014 — A (1.6)

- **A. Correct.** the documented continuation pointer, not item count, defines completion.
- **B. Incorrect.** discards URL validation and mishandles null.
- **C. Incorrect.** contradicts the permitted empty intermediate page.
- **D. Incorrect.** risks repeated requests without advancing.

Official references

- https://requests.readthedocs.io/en/latest/user/quickstart/#json-response-content
- https://docs.python.org/3.12/library/urllib.parse.html#urllib.parse.urljoin . Pagination contract is fictional, not a Requests default.

## Z015 — C (1.2)

- **A. Incorrect.** refresh reconciles tracked resources, not arbitrary unmanaged inventory.
- **B. Incorrect.** removes an unrelated binding and does not adopt VLAN 210.
- **C. Correct.** import binds the remote identity to the declared address; a subsequent plan reveals any configuration mismatch.
- **D. Incorrect.** disabling refresh does not turn creation into adoption.

Official references

- https://developer.hashicorp.com/terraform/cli/commands/import

## Z016 — D (1.3, 3.6)

- **A. Incorrect.** wildcard checks existence rather than matching the previously read version.
- **B. Incorrect.** stale replacement can overwrite the concurrent enabled change.
- **C. Incorrect.** 412 indicates the precondition failed, not successful application.
- **D. Correct.** re-read, reconcile, and conditionally update only authorized intent.

Official references

- https://www.rfc-editor.org/rfc/rfc9110.html#section-13.1.1
- https://www.rfc-editor.org/rfc/rfc8040.html#section-3.4.1
- https://www.rfc-editor.org/rfc/rfc8072.html

## Z017 — A, D (1.1, 3.3)

- **A. Correct.** A task-level check_mode: false forces normal execution even when the playbook is invoked with --check.
- **B. Incorrect.** changed_when changes reporting, not external effects.
- **C. Incorrect.** normal execution does not make a mutating executable read-only.
- **D. Correct.** The magic variable reflects the playbook's check-mode invocation; the conditional skips the task in preview and allows normal execution otherwise.
- **E. Incorrect.** register captures a result and does not suppress execution. The executable contract is illustrative; no external reservation was performed.

Official references

- https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_checkmode.html

## Z018 — C (1.4)

- **A. Incorrect.** Both an omitted key and explicit false are falsey, so the second interface would be shut down; true also receives no command.
- **B. Incorrect.** The default True turns omitted intent into an unauthorized enable command.
- **C. Correct.** Membership distinguishes omission from presence; the Boolean selects shutdown or no shutdown only for present keys.
- **D. Incorrect.** Both Boolean values are non-None, so explicit false incorrectly enables the first interface. Expected command suffixes are shutdown, no additional command, and no shutdown respectively. No device execution is implied.

Official references

- https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict
- https://docs.python.org/3.12/library/stdtypes.html#truth-value-testing

## Z019 — C, D (1.4, 3.3)

- **A. Incorrect.** The global observed union contains both IDs.
- **B. Incorrect.** Both unions are identical, so symmetric difference is also empty.
- **C. Correct.** The global aggregation discards router identity.
- **D. Correct.** For each router r, compute expected[r] - observed[r]; edge-a then reports 10.0.0.1 and edge-b reports no missing neighbors.
- **E. Incorrect.** Sorting cannot recover information discarded by union.

Official references

- https://docs.python.org/3.12/library/stdtypes.html#set-types-set-frozenset (retrieved 2026-12-10). Exhibit is synthetic; no device output is claimed.

## Z020 — A (1.4, 3.3)

- **A. Correct.** Each Future is already mapped to its originating host. Looking up that mapping preserves attribution regardless of completion order, and the existing timeout handler records False for the correct device.
- **B. Incorrect.** Sorting submission order does not constrain completion order.
- **C. Incorrect.** done() reports completion or cancellation, not successful ACL validation; a failed future can be done.
- **D. Incorrect.** Omitting a failed observation can allow all() to return True over the remaining successful results (even an empty collection). In the supplied trace the original code incorrectly attributes the timeout to access-02; the corrected code attributes it to access-01. Both deny deployment for this particular trace, but only the corrected version produces reliable evidence.

Official references

- https://docs.python.org/3.12/library/concurrent.futures.html#concurrent.futures.as_completed and https://docs.python.org/3.12/library/concurrent.futures.html#concurrent.futures.Future.result (retrieved 2026-12-10). Synthetic trace; no device execution.

## Z021 — A, D (1.1, 3.3)

- **A. Correct.** A successful rescue recovers the failed block for play execution; the following success task can run even though the postcheck failed.
- **B. Incorrect.** always executes regardless of the block outcome; moving rollback there also restores successful changes and does not itself establish a failure gate.
- **C. Incorrect.** Ignoring the assertion failure prevents normal rescue triggering for that ignored failure.
- **D. Correct.** After successful restoration, explicitly fail with a message such as "Postcheck failed; baseline restored". The always section still runs, but the subsequent ordinary success task does not execute for the failed host; the single-host playbook exits nonzero.
- **E. Incorrect.** changed_when affects change reporting, not failure propagation. This scenario assumes ordinary task failure, not an unreachable host or invalid task definition; those do not trigger rescue in the same way.

Official references

- https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_blocks.html and https://docs.ansible.com/ansible/core/2.19/collections/ansible/builtin/fail_module.html . Author reasoning only; source retrieval unavailable this run and no Ansible execution claimed.

## Z022 — B, D (1.4, 3.3)

- **A. Incorrect.** The outer list is copied, so appending to candidate does not extend baseline.
- **B. Correct.** The outer copy retains references to the same rule dictionaries; editing the first dictionary changes the baseline's first rule.
- **C. Incorrect.** list(baseline) also makes a shallow outer copy.
- **D. Correct.** Copying each rule dictionary creates independent dictionaries, sufficient because the stated field values are immutable integers and strings. A nested mutable schema would require a deeper copy or explicit reconstruction.
- **E. Incorrect.** Sorting changes order, not object identity. The illustrative defect compromises rollback evidence even before any device call.

Official references

- https://docs.python.org/3.12/library/stdtypes.html#mutable-sequence-types and https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict (retrieved 2026-12-10).

## Z023 — C (1.4, 3.6)

- **A. Incorrect.** Non-strict parsing masks host bits; printing the network address loses the intended host.
- **B. Incorrect.** ip_address does not accept a slash prefix, and address equality cannot detect overlapping networks.
- **C. Correct.** Import IPv4Interface, assign iface = IPv4Interface(cidr), then net = iface.network; retain the per-VRF overlap check and print(port, iface). All three rows are permitted: the blue networks are disjoint, and the red overlap is isolated by VRF.
- **D. Incorrect.** A global overlap check rejects the permitted red assignment. The original code fails on the first row because ip_network defaults to strict=True.

Official references

- https://docs.python.org/3.12/library/ipaddress.html (retrieved 2026-12-10).

## Z024 — A, D (1.4, 3.6)

- **A. Correct.** Strict parsing rejects the third request because host bits are set.
- **B. Incorrect.** The direction is reversed: the larger /24 contains the allocation and would be accepted.
- **C. Incorrect.** The /24 starts inside the allocation but extends outside it.
- **D. Correct.** subnet_of checks complete containment, rejecting the /24 while accepting the /26.
- **E. Incorrect.** Invalid network definitions raise ValueError or its subclasses; changing the handler would let those errors escape. The original output is [True, True, True]; the corrected output is [True, False, False]. This is a pure preflight policy, not an ACL forwarding simulation.

Official references

- https://docs.python.org/3.12/library/ipaddress.html (retrieved 2026-12-10).

## Z025 — B (1.2)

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
- **B. Correct.** Resolving against the response URL preserves query-only and path-relative pagination. The parsed origin check then authorizes the actual destination before attaching credentials.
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

## Z054 — D (1.6)

Source: [A026](network-automation-a.md).

- **A. Incorrect.** A read timeout limits waiting for response bytes. It does not delay the start of the request.
- **B. Incorrect.** Five seconds is less than the 12-second retry delay.
- **C. Incorrect.** The wait honors the server’s delay. An unbounded final attempt breaches the caller’s deadline.
- **D. Correct.** The earliest retry time is 27 + 12 = 39. One retry fits the attempt limit and must finish by t=45.

Official references

- [Meraki Dashboard API rate limits](https://developer.cisco.com/meraki/api-v1/rate-limit/)
- [RFC 9110 §10.2.3, Retry-After](https://www.rfc-editor.org/rfc/rfc9110.html#section-10.2.3)

## Z055 — B (1.6)

Source: [A027](network-automation-a.md).

- **A. Incorrect.** Issuing another token for the same account usually preserves its effective permissions. Inspect the denial before deciding whether credentials are involved.
- **B. Correct.** The account can obtain a token and the endpoint is reachable, but those facts do not establish authorization for inventory. Compare the roles and applicable policy before changing access.
- **C. Incorrect.** The operation is a documented GET. Changing the method neither grants permission nor performs the same operation.
- **D. Incorrect.** 403 records an authorization refusal. Reporting zero devices would turn inaccessible data into false inventory.

Official references

- [Cisco Catalyst Center 2.3.7.9 API documentation](https://developer.cisco.com/docs/dna-center/2-3-7-9/)
- [Cisco Catalyst Center network-device API wrapper, 2.3.7.9](https://github.com/cisco-en-programmability/dnacentersdk/blob/master/dnacentersdk/api/v2_3_7_9/devices.py)
- [RFC 9110 §15.5.4, 403 Forbidden](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.4)

## Z056 — C (1.6)

Source: [A029](network-automation-a.md).

- **A. Incorrect.** A class query for bridge domains is not scoped to this tenant and does not return the tenant itself.
- **B. Incorrect.** `query-target=children` changes which objects are targeted. The selected bridge domains can be returned without the tenant object the audit requires.
- **C. Correct.** The managed-object path selects the tenant. Response-subtree options attach immediate children of the bridge-domain class to that selected object.
- **D. Incorrect.** The response filter requests application profiles, which are the wrong class for the audit.

Official references

- [Cisco APIC REST API Configuration Guide, managed objects and query options](https://developer.cisco.com/docs/apic-rest-api-configuration-guide/)

## Z057 — B (1.6)

Source: [A030](network-automation-a.md).

- **A. Incorrect.** The final response in the trace is already 200. Status does not establish the representation.
- **B. Correct.** The representation check rejects the login page, decoding rejects malformed JSON, and schema checks reject valid JSON with the wrong structure.
- **C. Incorrect.** Disabling redirection helps expose the 302, but `response.ok` is also true for 3xx. A direct 200 with malformed or wrong content still passes this gate.
- **D. Incorrect.** Parsing and schema errors mean discovery failed. An empty list implies a completed discovery with no devices.

Official references

- [Requests 2.32.3 Quickstart, response content and redirects](https://requests.readthedocs.io/en/v2.32.3/user/quickstart/)
- [RFC 9110 §8.3, Content-Type](https://www.rfc-editor.org/rfc/rfc9110.html#section-8.3)

## Z058 — A (1.6)

Source: [A056](network-automation-b.md).

- **A. Correct.** 204 signals successful fulfillment and has no response content. The message ID is already available from the requested operation.
- **B. Incorrect.** An empty byte sequence is not JSON. Even an empty object would contain no ID.
- **C. Incorrect.** The server already reported success. Another DELETE is unnecessary and may find the message absent.
- **D. Incorrect.** Accept expresses a representation preference, but it does not turn a 204 into a response with a body.

Official references

- [Webex API v1, Delete a Message](https://developer.webex.com/docs/api/v1/messages/delete-a-message)
- [Requests 2.32.3 Quickstart, JSON response content](https://requests.readthedocs.io/en/v2.32.3/user/quickstart/#json-response-content)
- [RFC 9110 §15.3.5, 204 No Content](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.5)

## Z059 — C (1.6)

Source: [A057](network-automation-b.md).

- **A. Incorrect.** The audience is checked, but an expired token can pass because expiry verification is disabled.
- **B. Incorrect.** Merely requiring `aud` establishes presence. Disabling audience verification allows a token intended for weekly reporting.
- **C. Correct.** PyJWT with signature verification enabled checks the configured audience and the expiry value. Requiring `exp` also rejects a token with no expiry claim. The fixture is unexpired but fails its audience check.
- **D. Incorrect.** The decoder’s expected audience must come from local policy. Reading it from the token makes the audience check meaningless.

Official references

- [PyJWT 2.10.1 API reference, decode](https://pyjwt.readthedocs.io/en/2.10.1/api.html#jwt.decode)
- [RFC 7519 §4.1.3–4.1.4, audience and expiration time](https://www.rfc-editor.org/rfc/rfc7519.html#section-4.1.3)

## Z060 — A (1.6)

Source: [A058](network-automation-b.md).

- **A. Correct.** The pagination contract provides the continuation URL through `rel="next"`. Validating then following it preserves the server’s query and cursor.
- **B. Incorrect.** The first link here points backward. Link positions do not define their relations.
- **C. Incorrect.** The cursor contract is opaque to the client. Even a cursor that resembles a serial in the example should be taken from the supplied link.
- **D. Incorrect.** Meraki cursor pagination uses server-provided continuation parameters. Inventing a numeric page can repeat or omit records.

Official references

- [Meraki Dashboard API v1, pagination](https://developer.cisco.com/meraki/api-v1/pagination/)
- [RFC 8288 §3, Link header field](https://www.rfc-editor.org/rfc/rfc8288.html#section-3)

## Z061 — D (1.6)

Source: [A059](network-automation-b.md).

- **A. Incorrect.** Retrying an invalid token unchanged does not address the challenge. An authorization failure cannot establish that inventory is empty.
- **B. Incorrect.** A second refresh neither respects the budget nor adds a scope that was not granted.
- **C. Incorrect.** The challenge concerns the bearer token. Changing paths does not renew the token.
- **D. Correct.** The 401 challenge distinguishes token validity from insufficient scope. After the bounded refresh, 403 is an authorization failure to surface through the normal workflow.

Official references

- [RFC 6750 §3.1, invalid_token and insufficient_scope](https://www.rfc-editor.org/rfc/rfc6750.html#section-3.1)

## Z062 — B (1.6)

Source: [A060](network-automation-b.md).

- **A. Incorrect.** Changing list page size affects how many summaries arrive. It does not convert summary records into full representations.
- **B. Correct.** The versioned API supports Get by ID on that path. The collector can construct the path from the validated ID on the configured origin and check that the detail yields the expected record.
- **C. Incorrect.** The bare resource segment expects the ERS ID. The separate documented lookup by name has a `/name/` segment.
- **D. Incorrect.** POST to this collection is a creation operation. The objective calls for a read of an existing record.

Official references

- [Cisco ISE 3.3 Patch 1 SDK, NetworkDevice list and get-by-ID](https://github.com/CiscoISE/ciscoisesdk/blob/main/ciscoisesdk/api/v3_3_patch_1/network_device.py)

## Z063 — C (1.6)

Source: [A084](network-automation-c.md).

- **A. Incorrect.** Page size controls the visibility window within the accessible result set. It does not add membership.
- **B. Incorrect.** The human token changes the acting identity and grants the workflow that user’s permissions.
- **C. Correct.** Space membership grants the bot the necessary relationship to that space. Verifying the ID and membership keeps the posting target tied to the approved space.
- **D. Incorrect.** Knowing a room ID does not authorize an unjoined bot to post to a private group space.

Official references

- [Webex bot documentation, adding bots to spaces](https://developer.webex.com/docs/bots)
- [Webex API v1, List Rooms](https://developer.webex.com/docs/api/v1/rooms/list-rooms)

## Z064 — A (1.6)

Source: [A085](network-automation-c.md).

- **A. Correct.** The Manager token endpoint supplies the anti-CSRF value associated with the authenticated session. The protected request carries both the session cookie and the token header.
- **B. Incorrect.** The cookie identifies the authenticated session. It is not the separate token value.
- **C. Incorrect.** The session establishes the context for obtaining and later using the token. An unauthenticated token request cannot supply the matching value.
- **D. Incorrect.** The Manager’s documented sequence here uses the session and token. Sending the login form credentials as Basic auth does not complete that sequence.

Official references

- [Cisco Catalyst SD-WAN REST API, Authentication](https://developer.cisco.com/docs/sdwan/authentication/)

## Z065 — B (1.6)

Source: [A086](network-automation-c.md).

- **A. Incorrect.** A full page may have another page behind it. The result gives three matches and only two records.
- **B. Correct.** Page is the page index, not the number of rows already seen. Keeping the size and ordering constant retrieves the remaining page and comparing unique DNs with the total guards against overlap or loss in the stated stable inventory.
- **C. Incorrect.** Page 2 skips the second page, which begins immediately after the two returned entries.
- **D. Incorrect.** The APIC response uses a numeric string for the total. Ignoring it would lose the evidence that the current page is incomplete.

Official references

- [Cisco APIC REST API Configuration Guide, class queries and page/page-size options](https://developer.cisco.com/docs/apic-rest-api-configuration-guide/)

## Z066 — A, C (1.6)

Source: [A087](network-automation-c.md).

- **A. Correct.** 202 confirms acceptance for processing. The task contract provides the final controller outcome.
- **B. Incorrect.** The HTTP response does not report completed processing. The exhibit explicitly reports a queued task.
- **C. Correct.** The change window also requires evidence of applied state at the approved target, separately from the controller’s processing result.
- **D. Incorrect.** A queued task is an expected intermediate state. Reposting risks duplicate processing.
- **E. Incorrect.** The caller’s deadline bounds observation time. Work can continue after it expires and must be reconciled before any retry.

Official references

- [RFC 9110 §15.3.3, 202 Accepted](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.3)
- [Cisco Catalyst Center 2.3.7.9 SDK task API as a controller task-monitoring example](https://github.com/cisco-en-programmability/dnacentersdk/blob/master/dnacentersdk/api/v2_3_7_9/task.py)

## Z067 — D (1.6)

Source: [A090](network-automation-c.md).

- **A. Incorrect.** A terminal job is finished processing. Its per-device outcomes include a failure.
- **B. Incorrect.** Reordering the original operations does not invert their effects. Recovery changes require separately established pre-state and authorization.
- **C. Incorrect.** An invalid attribute requires investigation. Automatically resending the whole batch also repeats operations already reported as successful.
- **D. Correct.** The normalized response identifies exactly where the batch failed. Recording the outcomes and reading back the successful devices establishes the state needed to handle the remaining correction.

Official references

- [Cisco ISE 3.3 Patch 1 SDK, NetworkDevice bulk submit and monitor operations](https://github.com/CiscoISE/ciscoisesdk/blob/main/ciscoisesdk/api/v3_3_patch_1/network_device.py)
- [RFC 9110 §15.5.1, 400 Bad Request](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.1)

## Z068 — B (1.1)

Source: [A061](network-automation-c.md).

- **A. Incorrect.** A task condition skips br02 but still attaches the ACL on br01. That violates the all-or-stop rule.
- **B. Correct.** The preflight assertion runs on the entire eligible batch before the attachment. br02 fails, so Ansible completes the failing task on the current batch and skips subsequent tasks in the play.
- **C. Incorrect.** A batch of one permits br01 to change before br02 is evaluated. It does not validate capabilities.
- **D. Incorrect.** Throttling limits concurrency on the attachment task. It does not add a preflight phase or a capability check.

Official references

- [Ansible core 2.19 error handling and any_errors_fatal](https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_error_handling.html#aborting-on-the-first-error-any-errors-fatal)
- [Ansible core 2.19 assert module](https://docs.ansible.com/ansible/core/2.19/collections/ansible/builtin/assert_module.html)
- [Cisco IOS collection 11.4.1 ios_acl_interfaces options](https://github.com/ansible-collections/cisco.ios/blob/v11.4.1/plugins/modules/ios_acl_interfaces.py)

## Z069 — C (1.1)

Source: original exhibit based on the documented cisco.ios 11.4.1 OSPFv2 resource module.

- **A. Incorrect.** Turning off passive-by-default risks enabling other OSPF interfaces. With `set_interface: true`, the two uplinks are explicitly passive.
- **B. Incorrect.** The merged task retains the existing primary exception, but it does not add a nonpassive exception for the new uplink.
- **C. Correct.** This keeps the `passive-interface default` policy while expressing `no passive-interface` for both listed uplinks. OSPF neighbor formation on the new link still needs operational verification.
- **D. Incorrect.** The remaining list entry explicitly makes the new uplink passive. That contradicts the required secondary adjacency.

Official references

- [Cisco IOS collection 11.4.1 OSPFv2 options and passive-interface examples](https://github.com/ansible-collections/cisco.ios/blob/v11.4.1/plugins/modules/ios_ospfv2.py)
- [Cisco IOS XE 17 OSPF configuration guide](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/iproute_ospf/configuration/xe-17/iro-xe-17-book.html)

## Z070 — D (1.2)

Source: [A068](network-automation-c.md).

- **A. Incorrect.** Terraform retains recorded progress from a partially failed apply. The old saved plan was calculated against the pre-rollout state and may be stale.
- **B. Incorrect.** Removing br01's state binding would leave the confirmed remote attachment unmanaged. A new plan could attempt duplicate creation or replacement.
- **C. Incorrect.** br01's outcome supplies no evidence about br02. A timeout can leave the second outcome uncertain.
- **D. Correct.** Compare the resource bindings and live controller state on both devices. If a remote attachment exists without a binding, adopt it only by the documented provider procedure. Review a fresh plan for the remaining work, then verify each interface after applying.

Official references

- [Terraform apply behavior and saved plan mode](https://developer.hashicorp.com/terraform/cli/commands/apply)
- [HashiCorp tutorial on recovering from Terraform apply errors](https://developer.hashicorp.com/terraform/tutorials/cli/apply)
- [Terraform import into state with a provider-defined identity](https://developer.hashicorp.com/terraform/cli/commands/import)

## Z071 — A (1.2)

Source: [A069](network-automation-c.md).

- **A. Correct.** The optional description remains configurable. The rate is computed-only, so Terraform reads a value provided at runtime and can expose that value through an output.
- **B. Incorrect.** `ignore_changes` affects which differences drive updates. It cannot make a computed-only argument writable.
- **C. Incorrect.** A computed-only argument remains invalid even if the assigned number comes from a local expression.
- **D. Incorrect.** Removing the description forfeits the requested intent and leaves the invalid argument in place.

Official references

- [Terraform provider schema JSON representation](https://developer.hashicorp.com/terraform/cli/commands/providers/schema)
- [Terraform Plugin Framework, computed attributes](https://developer.hashicorp.com/terraform/plugin/framework/handling-data/attributes#computed)
- [Terraform output values](https://developer.hashicorp.com/terraform/language/values/outputs)

## Z072 — B, C (1.3)

Source: [A071](network-automation-c.md).

- **A. Incorrect.** `enabled` is configuration intent. The response contains no neighbor identifier or observed state.
- **B. Correct.** Configuration and operational nodes serve distinct checks. The second GET selects nonconfiguration data and can return the modeled adjacency with its observed state.
- **C. Correct.** The `config false` declaration marks the container and its children as state data. RESTCONF query parameters select returned data and do not make it eligible for modification.
- **D. Incorrect.** A projection can further narrow the result set. It cannot include a subtree filtered out by `content=config`.
- **E. Incorrect.** PATCH requests modify configuration. The two read-only observations require no writes.

Official references

- [RFC 8040 §4.3, RESTCONF GET](https://www.rfc-editor.org/rfc/rfc8040.html#section-4.3)
- [RFC 8040 §4.8.1, content query parameter](https://www.rfc-editor.org/rfc/rfc8040.html#section-4.8.1)
- [RFC 7950 §7.21.1, YANG config statement](https://www.rfc-editor.org/rfc/rfc7950.html#section-7.21.1)

## Z073 — C (1.3)

Source: [A075](network-automation-c.md).

- **A. Incorrect.** A rejected request supplies no inventory evidence. Reporting an empty result would misstate completeness.
- **B. Incorrect.** Depth controls how far descendants are returned. It cannot select only the requested leaf names and can omit the leaves at the required level.
- **C. Correct.** This uses the supported content selection and performs the optional field projection locally on the validated configuration response.
- **D. Incorrect.** The device still rejects the unsupported field projection. Nonconfiguration data also has the wrong scope for the requested descriptions.

Official references

- [RFC 8040 §4.8.1, content query parameter](https://www.rfc-editor.org/rfc/rfc8040.html#section-4.8.1)
- [RFC 8040 §4.8.2 and §4.8.3, depth and fields query parameters](https://www.rfc-editor.org/rfc/rfc8040.html#section-4.8.2)
- [RFC 8040 §9.1, RESTCONF query parameter capability URIs](https://www.rfc-editor.org/rfc/rfc8040.html#section-9.1)

## Z074 — A (1.4)

Source: [A080](network-automation-c.md).

- **A. Correct.** Strict undefined handling raises a render error when the template tries to print the missing value. Fixing the key in valid intent allows the approved name to render normally.
- **B. Incorrect.** A placeholder ACL name could let unvalidated intent through the build. It ignores the contract requiring the author to supply the name.
- **C. Incorrect.** Autoescaping controls escaping of special characters. It does not make an undefined variable fail rendering.
- **D. Incorrect.** Empty text still leaves a malformed nonblank access-group command. Removing blank lines does not validate the missing ACL name.

Official reference

- [Jinja 3.1 API, undefined types and StrictUndefined](https://jinja.palletsprojects.com/en/3.1.x/api/#undefined-types)

## Z075 — D (1.4)

Source: [A077](network-automation-c.md).

- **A. Incorrect.** An integer and its decimal string representation compare unequal. The method also treats invalid observations as drift.
- **B. Incorrect.** `int(1500.9)` truncates the float to 1500. Converting before validation falsely marks edge03 compliant.
- **C. Incorrect.** The string comparison handles the first pair but treats the malformed numeric type as drift instead of rejecting it.
- **D. Correct.** Use an exact integer type check or a string predicate such as `value.isascii() and value.isdecimal()` after checking for `str`. This rejects float truncation and Python's integer subclass `bool`. Convert the permitted string before comparing values.

Official references

- [Python 3.12 int conversion](https://docs.python.org/3.12/library/functions.html#int)
- [Python 3.12 numeric types and bool behavior](https://docs.python.org/3.12/library/stdtypes.html#numeric-types-int-float-complex)
- [Python 3.12 ASCII and decimal string predicates](https://docs.python.org/3.12/library/stdtypes.html#str.isascii)

## Z076 — B (1.5)

Source: [A051](network-automation-b.md).

- **A. Incorrect.** Managed resources introduce unnecessary lifecycle handling for a read-only report, plus a new provider to build and maintain.
- **B. Correct.** The existing connector meets scheduling, managed credentials, pagination, failure, audit and portability requirements. Exercising those behaviors before publishing tests the assumptions on which that selection depends.
- **C. Incorrect.** Per-switch jobs add operating and collection overhead and replace the available authoritative organization inventory with distributed outputs.
- **D. Incorrect.** Publishing individual pages violates the completeness check. Automatic failure handling must happen before release of the report.

Official references

- [Cisco Meraki Dashboard API v1, organization device inventory](https://developer.cisco.com/meraki/api-v1/get-organization-devices/)
- [Cisco Meraki Dashboard API v1, pagination](https://developer.cisco.com/meraki/api-v1/pagination/)

## Z077 — C (1.5)

Source: [A022](network-automation-a.md).

- **A. Incorrect.** The connector cannot hold the required recovery state or reconcile the IDs. Partial publishing would expose unvalidated output.
- **B. Incorrect.** Process memory disappears on failure. An unmanaged execution location also fails the stated managed-runtime and credential assumptions.
- **C. Correct.** The managed runtime can enforce both gates, with persisted recovery data and cross-source validation. A changed or expired continuation requires a fresh coherent collection. The UUID mismatch is an identity conflict to report and resolve before publishing.
- **D. Incorrect.** The problem is data reconciliation and publishing a validated report. Applying changes to live UUIDs would exceed the workflow's scope.

Official references

- [Python 3.12 sqlite3 transaction and commit behavior, example durable checkpoint store](https://docs.python.org/3.12/library/sqlite3.html#transaction-control)
- [RFC 9110 §15.6.4, 503 Service Unavailable](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.6.4)

## Z078 — A (1.5)

Source: [A052](network-automation-b.md).

- **A. Correct.** The shared model retains the approved behavior. Capabilities and tested renderers determine whether a target can implement that behavior, so the unsupported combination fails explicitly.
- **B. Incorrect.** Authentication proves that access is available. It does not establish that another platform implements IOS XE syntax or passive-policy semantics.
- **C. Incorrect.** Silently dropping an unsupported field could make the rollout appear successful while leaving an interface exposed to unwanted OSPF adjacencies.
- **D. Incorrect.** An intersection of adapter features may be suitable for a separate reduced policy. It cannot author or deploy the approved protection in this change.

Official references

- [Ansible network resource module models and states](https://docs.ansible.com/ansible/latest/network/user_guide/network_resource_modules.html)
- [Cisco IOS collection 11.4.1 OSPFv2 platform-specific resource options](https://github.com/ansible-collections/cisco.ios/blob/v11.4.1/plugins/modules/ios_ospfv2.py)

## Z079 — D (1.5)

Source: [A082](network-automation-c.md).

- **A. Incorrect.** A device-local change leaves the policy owner unchanged and may be unavailable for these switches.
- **B. Incorrect.** A competing local writer creates recurring drift and violates the registered override policy.
- **C. Incorrect.** Updating a compliance record cannot enforce a device change. Network-local intent also bypasses the designated template.
- **D. Correct.** Change the switch profile in the authoritative configuration template and then verify both bound networks. This aligns template intent and deployed state.

Official references

- [Cisco Meraki Dashboard API v1, update a switch profile port](https://developer.cisco.com/meraki/api-v1/update-network-switch-profile-port/)
- [Cisco Meraki Dashboard API v1, list organization networks and template information](https://developer.cisco.com/meraki/api-v1/get-organization-networks/)

## Z080 — A (1.1)

Source: original exhibit based on the documented cisco.ios 11.4.1 Layer 3 interface resource module.

- **A. Correct.** The IPv4 item explicitly marks the new address secondary. In merged state the module adds the secondary address and retains the omitted primary and helper settings.
- **B. Incorrect.** Replacing the managed interface Layer 3 configuration can remove omitted settings. The only supplied IPv4 item also requests a primary address.
- **C. Incorrect.** The module accepts `secondary` inside each IPv4 address item. It does not accept that attribute directly on the interface mapping.
- **D. Incorrect.** The subnet network address is not the router host address for the shown prefix. It also leaves the secondary address option unspecified.

Official reference

- [Cisco IOS collection 11.4.1 ios_l3_interfaces schema and merged secondary-address example](https://github.com/ansible-collections/cisco.ios/blob/v11.4.1/plugins/modules/ios_l3_interfaces.py)

## Z081 — B, C (1.2)

Source: [A037](network-automation-b.md).

- **A. Incorrect.** A saved plan can contain sensitive values that Terraform obscures when displaying them. Its storage needs access controls.
- **B. Correct.** The digest binds approval to immutable plan bytes, and restricting access limits who can inspect the plan artifact.
- **C. Correct.** The saved-plan apply mode applies that artifact's actions. A stale-plan rejection requires new evidence and a new approval under the stated policy.
- **D. Incorrect.** The new plan may differ because of state changes or refreshed values. Verifying the original digest only authorizes the original bytes.
- **E. Incorrect.** Apply without a filename creates a new plan. The working tree alone cannot establish that the resulting actions equal the reviewed plan.

Official references

- [Terraform saved plans and sensitive contents](https://developer.hashicorp.com/terraform/cli/commands/plan#out-filename)
- [Terraform saved-plan apply mode](https://developer.hashicorp.com/terraform/cli/commands/apply#saved-plan-mode)
- [Cisco IOS XE provider v1.2.0 VLAN resource](https://github.com/CiscoDevNet/terraform-provider-iosxe/blob/v1.2.0/docs/resources/vlan.md)

## Z082 — B (1.2)

Source: Original scenario based on the documented provider schema and OSPF packet checks.

- **A. Incorrect.** IOS XE process numbers identify local processes. The area mismatch would persist even with identical local process numbers.
- **B. Correct.** OSPF packets include an area ID, and both ends of this normal transit link must use the same area. The local resource can select area 0 without changing process 40 or editing the peer.
- **C. Incorrect.** Cost influences routing calculations. It does not correct the area ID in the OSPF packet header.
- **D. Incorrect.** Terraform convergence confirms the configured value, which is the wrong area for this link. Adjacency is separate operational evidence.

Official references

- [Cisco IOS XE provider v1.2.0 interface OSPF resource](https://github.com/CiscoDevNet/terraform-provider-iosxe/blob/v1.2.0/docs/resources/interface_ospf.md)
- [RFC 2328 §8.2, OSPF area checks on received packets](https://www.rfc-editor.org/rfc/rfc2328.html#section-8.2)

## Z083 — B (2.1.a)

Source: [A121](infrastructure-as-code-b.md).

- **A. Incorrect.** Fast-forward moves main to the feature tip without a merge commit.
- **B. Correct.** --no-ff creates a merge commit even when main is an ancestor of feature.
- **C. Incorrect.** Squash records an ordinary single-parent commit.
- **D. Incorrect.** Reset moves the branch pointer without recording integration ancestry.

Official reference: https://git-scm.com/docs/git-merge/2.43.0

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

## Z084 — C (2.1.b)

Source: [A123](infrastructure-as-code-b.md).

- **A. Incorrect.** Skip omits the selected commit.
- **B. Incorrect.** Abort restores the pre-operation state.
- **C. Correct.** Adding the resolved file clears its unmerged index entries; continue completes the pick.
- **D. Incorrect.** Checking out the incoming side overwrites the engineer's reviewed resolution.

Official reference: https://git-scm.com/docs/git-cherry-pick/2.43.0

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

## Z085 — D (2.5)

Source: [A140](infrastructure-as-code-b.md).

- **A. Incorrect.** Read-only controls writes, not whether the mount obscures image files.
- **B. Incorrect.** Startup ordering cannot change mount visibility.
- **C. Incorrect.** The same bind mount still obscures the rebuilt directory.
- **D. Correct.** Moving the mount preserves the image directory and exposes the separate host override directory.

Official reference: https://docs.docker.com/engine/storage/bind-mounts/#bind-mounting-over-existing-data

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

## Z086 — A (2.5)

Source: [A141](infrastructure-as-code-b.md).

- **A. Correct.** The exec-form command makes the foreground collector the main container process, so its lifetime and exit status govern the container.
- **B. Incorrect.** The shell exits immediately.
- **C. Incorrect.** The shell lifetime is bounded by sleep rather than the collector.
- **D. Incorrect.** Tail can keep the container running after the collector fails and does not propagate its exit status.

Official reference: https://docs.docker.com/reference/dockerfile/#cmd

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

## Z087 — B (2.5)

Source: [A142](infrastructure-as-code-b.md).

- **A. Incorrect.** Project-scoped networks are separate by default and attaching every service violates isolation.
- **B. Correct.** Both projects reference the existing external network; explicit membership limits shared connectivity to the selected services while retaining their default-network access.
- **C. Incorrect.** Host port publication does not join the selected services to the shared bridge.
- **D. Incorrect.** Host networking bypasses the requested bridge isolation.

Official reference: https://docs.docker.com/compose/how-tos/networking/#use-an-existing-network

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

## Z088 — C (2.7)

Source: [A149](infrastructure-as-code-b.md).

- **A. Incorrect.** A container is encoded as an object, not null.
- **B. Incorrect.** Omitting the presence container disables the requested feature.
- **C. Correct.** The instantiated presence container requires its mandatory child, and the supplied string satisfies the declared type.
- **D. Incorrect.** The leaf belongs inside routing; the YANG prefix is also not the RFC 7951 module-name qualifier.

Official reference: https://www.rfc-editor.org/rfc/rfc7950.html#section-7.6.5

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

## Z089 — A (2.1.b)

Source: [A153](infrastructure-as-code-c.md).

- **A. Correct.** The -x option appends the original commit reference to the new commit message for a conflict-free pick.
- **B. Incorrect.** This applies changes without creating the required commit.
- **C. Incorrect.** This integrates branch history, potentially including unrelated changes.
- **D. Incorrect.** Signoff adds a Signed-off-by trailer, not the original commit reference.

Official reference: https://git-scm.com/docs/git-cherry-pick/2.43.0

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

## Z090 — C (2.2)

Source: [A157](infrastructure-as-code-c.md).

- **A. Incorrect.** The job has not started, so pip is not involved.
- **B. Incorrect.** This drops a required environment constraint.
- **C. Correct.** GitLab requires a runner to have every job tag; the new runner satisfies both requirements.
- **D. Incorrect.** This changes failure handling, not runner matching.

Official reference: https://docs.gitlab.com/ci/runners/configure_runners/#a-runner-and-a-job-have-multiple-tags

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

## Z091 — D (2.5)

Source: [A170](infrastructure-as-code-c.md).

- **A. Incorrect.** Both services share backend.
- **B. Incorrect.** Network membership is per service; the worker does not automatically route database traffic externally.
- **C. Incorrect.** The internal setting applies to backend, not uplink.
- **D. Correct.** The shared internal bridge supports service communication, and the worker also belongs to a noninternal bridge.

Official reference: https://docs.docker.com/reference/compose-file/networks/#internal

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

## Z092 — B (2.7)

Source: [A179](infrastructure-as-code-c.md).

- **A. Incorrect.** The two leaves belong to mutually exclusive cases.
- **B. Correct.** The dynamic case alone is selected; the empty leaf uses the RFC 7951 encoding.
- **C. Incorrect.** Neither case is selected, violating the mandatory choice.
- **D. Incorrect.** The fixed case is valid but does not satisfy DHCP intent.

Official reference: https://www.rfc-editor.org/rfc/rfc7950.html#section-7.9

JSON encoding: https://www.rfc-editor.org/rfc/rfc7951.html#section-6.9

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

## Z093 — A (2.1.a)

Source: [A122](infrastructure-as-code-b.md).

- **A. Correct.** Compares the index with HEAD and displays the patch.
- **B. Incorrect.** Lists paths rather than the patch.
- **C. Incorrect.** Checks unstaged changes for whitespace errors.
- **D. Incorrect.** Reports status rather than the patch.

Official references: https://git-scm.com/docs/git-diff/2.43.0


## Z094 — B (2.1.d)

Source: [A155](infrastructure-as-code-c.md).

- **A. Incorrect.** Moves the current branch.
- **B. Correct.** Detaches HEAD at the tag without moving main.
- **C. Incorrect.** Creates a new branch.
- **D. Incorrect.** Attempts an inverse commit on main.

Official references: https://git-scm.com/docs/git-switch/2.43.0


## Z095 — C (2.1.e)

Source: [A156](infrastructure-as-code-c.md).

- **A. Incorrect.** Moves main and discards later history from its tip.
- **B. Incorrect.** Attempts to invert the original change again.
- **C. Correct.** Inverts the rollback in a new commit.
- **D. Incorrect.** Detaches HEAD rather than restoring main.

Official references: https://git-scm.com/docs/git-revert/2.43.0


## Z096 — D (2.7)

Source: [A150](infrastructure-as-code-b.md).

- **A. Incorrect.** Silently loses the second request.
- **B. Incorrect.** Silently loses the first request.
- **C. Incorrect.** Changes the data model without authorization.
- **D. Correct.** YAML mapping keys must be unique; reject ambiguity before conversion.

Official references: https://yaml.org/spec/1.2.2/#mapping


## Z097 — A (2.7)

Source: [A177](infrastructure-as-code-c.md).

- **A. Correct.** The composite keys differ and both IDs are numeric.
- **B. Incorrect.** The complete key is duplicated.
- **C. Incorrect.** The second entry lacks a key leaf.
- **D. Incorrect.** RFC 7951 encodes uint16 as a JSON number, not a string.

Official references: https://www.rfc-editor.org/rfc/rfc7950.html#section-7.8.2
- https://www.rfc-editor.org/rfc/rfc7951.html#section-6.1


## Z098 — B (2.2)

Source: [A129](infrastructure-as-code-b.md).

- **A. Incorrect.** Relies on undeclared state.
- **B. Correct.** Installs the declared dependency in a clean environment.
- **C. Incorrect.** Masks the failure rather than resolving it.
- **D. Incorrect.** Logs do not install packages.

Official references: https://pip.pypa.io/en/stable/user_guide/#requirements-files

## Z099 — B (2.1.c)

Source: [A124](infrastructure-as-code-b.md).

- **A. Incorrect.** Soft reset keeps the changes staged.
- **B. Correct.** Mixed reset moves HEAD and resets the index while retaining working-tree changes.
- **C. Incorrect.** Hard reset discards the tracked changes.
- **D. Incorrect.** Revert creates an inverse commit rather than retaining the edits unstaged.

Official reference: https://git-scm.com/docs/git-reset

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

## Z100 — C (2.1.d)

Source: [A098](infrastructure-as-code-a.md).

- **A. Incorrect.** Explicit HEAD restores both index and working tree to the committed version.
- **B. Incorrect.** Path reset changes the index, not the working tree.
- **C. Correct.** With no tree argument checkout restores the working tree from the index.
- **D. Incorrect.** The ours selector is for unmerged index entries; this path is not unmerged.

Official reference: https://git-scm.com/docs/git-checkout

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

## Z101 — D (2.2)

Source: [A159](infrastructure-as-code-c.md).

- **A. Incorrect.** Test failures normally return 1.
- **B. Incorrect.** Interruption normally returns 2.
- **C. Incorrect.** Exit 5 is not a successful suite.
- **D. Correct.** Exit 5 means no tests were collected; inspect discovery.

Official reference: https://docs.pytest.org/en/stable/reference/exit-codes.html

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

## Z102 — A (2.4)

Source: [A169](infrastructure-as-code-c.md).

- **A. Correct.** Finally executes on ordinary exception unwinding and targets the owned lab.
- **B. Incorrect.** Other stopped labs may belong to other users.
- **C. Incorrect.** Suppressing failure does not guarantee cleanup.
- **D. Incorrect.** Removing the lab before checks invalidates the test.

Official reference: https://docs.python.org/3.12/tutorial/errors.html#defining-clean-up-actions

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

## Z103 — A (2.1.d)

Source: [A099](infrastructure-as-code-a.md).

- **A. Correct.** Creates a branch at the detached commit.
- **B. Incorrect.** Points at main instead.
- **C. Incorrect.** Switches away without naming the commit.
- **D. Incorrect.** Moves detached HEAD to main.

Official reference: https://git-scm.com/docs/git-branch

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## Z104 — C (2.2)

Source: [A104](infrastructure-as-code-a.md).

- **A. Incorrect.** No test has started.
- **B. Incorrect.** Artifact collection happens after execution.
- **C. Correct.** The runner must match all requested tags.
- **D. Incorrect.** Python is not yet executing.

Official reference: https://docs.gitlab.com/ci/runners/configure_runners/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## Z105 — B (2.4)

Source: [A136](infrastructure-as-code-b.md).

- **A. Incorrect.** Restart can retain state.
- **B. Correct.** Wipe resets node state; the scenario authorizes destructive reset.
- **C. Incorrect.** Stop does not wipe persistent state.
- **D. Incorrect.** Renaming does not reset state.

Official reference: https://developer.cisco.com/docs/modeling-labs/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## Z106 — D (2.7)

Source: [A178](infrastructure-as-code-c.md).

- **A. Incorrect.** Operational state is not configuration.
- **B. Incorrect.** Includes a config false leaf.
- **C. Incorrect.** Description inherits config true.
- **D. Correct.** Description is writable configuration.

Official reference: https://www.rfc-editor.org/rfc/rfc7950.html#section-7.21.1

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## Z107 — C (2.7)

Source: [A180](infrastructure-as-code-c.md).

- **A. Incorrect.** YANG prefix is not the JSON namespace identifier.
- **B. Incorrect.** Top-level member requires qualification.
- **C. Correct.** RFC 7951 uses the module name.
- **D. Incorrect.** Namespace URI is not the JSON qualifier.

Official reference: https://www.rfc-editor.org/rfc/rfc7951.html#section-4

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## Z108 — B (2.1.a)

Source: [A093](infrastructure-as-code-a.md).

- **A. Incorrect.** Continues the merge rather than abandoning it.
- **B. Correct.** Aborts the in-progress merge and reconstructs the clean pre-merge state.
- **C. Incorrect.** Inverts a committed change, not an unfinished merge.
- **D. Incorrect.** Leaves the index and working tree untouched, including the conflict.

Official reference: https://git-scm.com/docs/git-merge/2.43.0

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z109 — C (2.2)

Source: [A102](infrastructure-as-code-a.md).

- **A. Incorrect.** Argument validation fails independently of SSH timeout.
- **B. Incorrect.** An unverified parameter change can alter deployment semantics.
- **C. Correct.** The collection version changed; comparing module schemas and reproducing the prior version isolates that variable.
- **D. Incorrect.** The failure is in module argument validation, not device persistence.

Official reference: https://docs.ansible.com/ansible/latest/collections_guide/collections_installing.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z110 — D (2.2)

Source: [A103](infrastructure-as-code-a.md).

- **A. Incorrect.** Explicitly suppresses the test failure.
- **B. Incorrect.** Skips the report when tests fail.
- **C. Incorrect.** The final echo masks the test failure and the report precedes the tests.
- **D. Correct.** The OR-list captures pytest's status without immediate exit; the report runs and the final exit propagates the failure.

Official reference: https://www.gnu.org/software/bash/manual/html_node/Lists.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z111 — A (2.4)

Source: [A111](infrastructure-as-code-a.md).

- **A. Correct.** Removes the Layer 2 path from the routing experiment to the campus while preserving the internal adjacency.
- **B. Incorrect.** A different timer is not a durable isolation boundary.
- **C. Incorrect.** Metadata does not change connectivity.
- **D. Incorrect.** Cost affects path selection, not whether a neighbor can form.

Official reference: https://developer.cisco.com/docs/modeling-labs/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z112 — B (2.2)

Source: [A130](infrastructure-as-code-b.md).

- **A. Incorrect.** Masking does not revoke a credential already exposed.
- **B. Correct.** Containment limits further disclosure; revocation or rotation invalidates the leaked value, and removing the debug output prevents recurrence.
- **C. Incorrect.** Local deletion does not remove the remote trace or invalidate the credential.
- **D. Incorrect.** Renaming a variable changes neither the leaked value nor its validity.

Official reference: https://docs.gitlab.com/ci/variables/#mask-a-cicd-variable

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z113 — C (2.3.d)

Source: [A134](infrastructure-as-code-b.md).

- **A. Incorrect.** The policy excludes untouched devices and backups are device-specific.
- **B. Incorrect.** Promotion would expand the incident before recovery.
- **C. Correct.** It bounds the affected set, verifies actual changes, and uses approved per-device pre-state.
- **D. Incorrect.** Blind reapplication may worsen the fault and ignores the required inspection.

Official reference: https://docs.gitlab.com/ci/environments/deployment_safety/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z114 — D (2.3.b)

Source: [A162](infrastructure-as-code-c.md).

- **A. Incorrect.** The earlier matching deny takes precedence.
- **B. Incorrect.** Encryption does not bypass an IP ACL.
- **C. Incorrect.** The candidate can sever the same path needed for recovery.
- **D. Correct.** It identifies the explicit lockout and requires a validated alternative before change.

Official reference: https://www.cisco.com/c/en/us/support/docs/security/ios-firewall/23602-confaccesslists.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z115 — A (2.4)

Source: [A166](infrastructure-as-code-c.md).

- **A. Correct.** The topology and device evidence agree on the actual test interface.
- **B. Incorrect.** The first interface is not the approved virtual link and already has an address.
- **C. Incorrect.** Interface numbering differs by platform and is not guaranteed by OS family.
- **D. Incorrect.** This exceeds scope and introduces address collisions.

Official reference: https://developer.cisco.com/docs/modeling-labs/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z116 — B (2.6)

Source: [A174](infrastructure-as-code-c.md).

- **A. Incorrect.** Stable identity does not establish that the approved intent remains current.
- **B. Correct.** The digest mismatch shows the relevant intent changed; reapproval restores the required link between intent and authorization.
- **C. Incorrect.** Editing the approval record bypasses review.
- **D. Incorrect.** Source-of-truth authority is not equivalent to deployment approval.

Official reference: https://netbox.readthedocs.io/en/stable/integrations/rest-api/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z117 — C (2.1.a)

Source: [A152](infrastructure-as-code-c.md).

- **A. Incorrect.** S is an ordinary single-parent commit.
- **B. Incorrect.** Squashing does not rewrite the source branch's ancestry.
- **C. Correct.** The histories diverge from B; an ordinary merge compares changes since their common ancestor, so earlier edits can be revisited.
- **D. Incorrect.** The merge base is a common ancestor, not necessarily either tip.

Official reference: https://git-scm.com/docs/git-merge/2.43.0

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## Z118 — B (1.2)

Source: [A038](network-automation-b.md).

- **A. Incorrect.** A replacement can disrupt the VLAN despite equal displayed IDs.
- **B. Correct.** The changed provider contract is the variable to isolate; the destructive plan requires review.
- **C. Incorrect.** Removing state does not adopt or preserve the existing resource.
- **D. Incorrect.** Skipping approval does not change the planned actions.

Official reference: https://developer.hashicorp.com/terraform/language/files/dependency-lock

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z119 — C (1.2)

Source: [A040](network-automation-b.md).

- **A. Incorrect.** The sensitive flag is not encryption.
- **B. Incorrect.** Terminal redaction leaves persisted values accessible to state readers.
- **C. Correct.** Backend security must protect state contents independently of presentation.
- **D. Incorrect.** A description supplies metadata, not a security control.

Official reference: https://developer.hashicorp.com/terraform/language/manage-sensitive-data

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z120 — D (1.4)

Source: [A049](network-automation-b.md).

- **A. Incorrect.** Descending lexical order is not ascending numeric order.
- **B. Incorrect.** Sorting rule text loses the sequence keys.
- **C. Incorrect.** The loop would use integers against string keys and raise KeyError.
- **D. Correct.** The sort compares numeric values but returns the original string keys: 5, 20, 100.

Official reference: https://docs.python.org/3.12/howto/sorting.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z121 — A (1.4)

Source: [A076](network-automation-c.md).

- **A. Correct.** A fresh dictionary is allocated for each defaulted call.
- **B. Incorrect.** Default expressions are evaluated once at definition time, including dict().
- **C. Incorrect.** Sorting does not remove the shared mutable object.
- **D. Incorrect.** Aliasing first cannot isolate the subsequent result.

Official reference: https://docs.python.org/3.12/tutorial/controlflow.html#default-argument-values

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z122 — B (1.5)

Source: [A083](network-automation-c.md).

- **A. Incorrect.** It fails all three mandatory governance requirements.
- **B. Correct.** It satisfies the stated requirements; longer implementation is an explicit tradeoff.
- **C. Incorrect.** Unverified future capabilities do not meet current mandatory requirements.
- **D. Incorrect.** API call count does not establish portability or audit compliance.

Official reference: https://csrc.nist.gov/publications/detail/sp/800-218/final

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## Z123 — A, C (2.1.c)

Source: [A097](infrastructure-as-code-a.md).

- **A. Correct.** Both index and worktree are reset to HEAD.
- **B. Incorrect.** The untracked file does not obstruct a tracked path, so it remains.
- **C. Correct.** The tracked unstaged change is discarded.
- **D. Incorrect.** The target is HEAD, not HEAD~1.
- **E. Incorrect.** The index is reset too.

Official references: https://git-scm.com/docs/git-reset/2.43.0

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z124 — B (2.3.b)

Source: [A106](infrastructure-as-code-a.md).

- **A. Incorrect.** One free ID does not satisfy the two-ID invariant.
- **B. Correct.** The occupied ID violates an explicit allocation policy; no write should occur.
- **C. Incorrect.** Merged may modify an existing VLAN and cannot authorize reuse.
- **D. Incorrect.** Removing the name check would conceal the observed conflict.

Official references: https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_vlans_module.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z125 — B, C (2.6)

Source: [A117](infrastructure-as-code-a.md).

- **A. Incorrect.** The unseen record has not been retrieved.
- **B. Correct.** The results array has two entries.
- **C. Correct.** A non-null next link and count of three show an incomplete first page.
- **D. Incorrect.** Null previous indicates no preceding page.
- **E. Incorrect.** Count describes the matching collection, not this page's contents.

Official references: https://netbox.readthedocs.io/en/stable/integrations/rest-api/#pagination

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z126 — C (2.4)

Source: [A135](infrastructure-as-code-b.md).

- **A. Incorrect.** Display labels are not unique in this fixture.
- **B. Incorrect.** Concurrent resets would contaminate both jobs.
- **C. Correct.** Unique owned IDs separate state and scope cleanup.
- **D. Incorrect.** The other pipeline's lab is outside the job's ownership.

Official references: https://developer.cisco.com/docs/modeling-labs/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z127 — D (2.6)

Source: [A146](infrastructure-as-code-b.md).

- **A. Incorrect.** Completeness does not establish ownership or authorization.
- **B. Incorrect.** Automatic adoption changes approved intent without review.
- **C. Incorrect.** Repeated reads do not grant permission.
- **D. Correct.** The unknown ownership and missing approval are independent reasons to withhold deletion.

Official references: https://netbox.readthedocs.io/en/stable/integrations/rest-api/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z128 — A, C (2.2)

Source: [A158](infrastructure-as-code-c.md).

- **A. Correct.** A constraint restricts the permitted transitive version.
- **B. Incorrect.** Unbounded updates introduce new variation.
- **C. Correct.** Reproducing and testing the full dependency set establishes evidence for the target environment.
- **D. Incorrect.** The top-level pin already exists and does not fix transitive selection.
- **E. Incorrect.** Disabling resolution alone can leave requirements unsatisfied.

Official references: https://pip.pypa.io/en/stable/user_guide/#constraints-files

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z129 — B (2.3.d)

Source: [A165](infrastructure-as-code-c.md).

- **A. Incorrect.** This would not upload the report on ordinary job failure.
- **B. Correct.** Three days exceeds the 48-hour minimum; always preserves upload on failure and the default job failure behavior remains unchanged.
- **C. Incorrect.** This weakens the gate and does not extend artifact retention.
- **D. Incorrect.** A job execution timeout does not determine artifact expiration.

Official references: https://docs.gitlab.com/ci/yaml/#artifactsexpire_in ; https://docs.gitlab.com/ci/yaml/#artifactswhen

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## Z130 — C (2.7)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** A leafref follows the JSON encoding of its referenced uint16, not a string.
- **B. Incorrect.** The referenced VLAN 20 does not exist; require-instance defaults to true.
- **C. Correct.** The referenced instance exists and both values are JSON numbers.
- **D. Incorrect.** The VLAN key has the wrong JSON type.

Official references: https://www.rfc-editor.org/rfc/rfc7950.html#section-9.9 ; https://www.rfc-editor.org/rfc/rfc7951.html#section-6.5

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z131 — A, C (2.5)

Source: Original scenario; not a legacy conversion.

- **A. Correct.** The project .env supplies the interpolation value for TAG.
- **B. Incorrect.** The explicitly configured container environment wins.
- **C. Correct.** The environment mapping sets MODE directly.
- **D. Incorrect.** Interpolation inputs are not automatically exported into the container.
- **E. Incorrect.** Compose environment overrides image ENV.

Official references: https://docs.docker.com/compose/how-tos/environment-variables/variable-interpolation/ ; https://docs.docker.com/compose/how-tos/environment-variables/envvars-precedence/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z132 — D (2.2)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Outside rules, manual jobs default to optional; true preserves that behavior.
- **B. Incorrect.** Always can run despite a failed approval.
- **C. Incorrect.** Interruptibility controls cancellation, not blocking behavior.
- **D. Correct.** False makes this manual job blocking and its successful completion required before the later default stage.

Official references: https://docs.gitlab.com/ci/jobs/job_control/#types-of-manual-jobs

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## Z133 — B (1.2)

Source: [A039](network-automation-b.md).

- **A. Incorrect.** Output formatting does not change instance identity.
- **B. Correct.** Stable keys identify each device independent of list order; migrate existing addresses first.
- **C. Incorrect.** Positional indices still bind different IDs.
- **D. Incorrect.** Removing state risks duplicate creation.

Official reference: https://developer.hashicorp.com/terraform/language/meta-arguments/for_each

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z134 — C (1.3)

Source: [A044](network-automation-b.md).

- **A. Incorrect.** 304 carries no content.
- **B. Incorrect.** 304 is a conditional retrieval result, not 404.
- **C. Correct.** The conditional GET establishes that the cached representation can be reused.
- **D. Incorrect.** A write is neither required nor authorized.

Official reference: https://www.rfc-editor.org/rfc/rfc9110.html#section-15.4.5

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## Z135 — A (1.3)

Source: [A045](network-automation-b.md).

- **A. Correct.** The key in the body must match the key in the target URI.
- **B. Incorrect.** A list entry representation must include its key.
- **C. Incorrect.** PUT does not change an existing resource's key.
- **D. Incorrect.** A different media type does not repair the mismatch.

Official reference: https://www.rfc-editor.org/rfc/rfc8040.html#section-4.5

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## Z136 — D (1.4)

Source: [A046](network-automation-b.md).

- **A. Incorrect.** The host identifiers differ.
- **B. Incorrect.** The network prefixes are equal.
- **C. Incorrect.** The different spellings do not make the networks unequal.
- **D. Correct.** The hosts differ but the normalized /64 prefixes match.

Official reference: https://docs.python.org/3.12/library/ipaddress.html#interface-objects

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## Z137 — B (1.4)

Source: [A048](network-automation-b.md).

- **A. Incorrect.** Global transport remains a dependency.
- **B. Correct.** The pure calculation is independently testable using fixtures.
- **C. Incorrect.** Mocking print does not remove I/O.
- **D. Incorrect.** Global caching introduces hidden state.

Official reference: https://docs.python.org/3.12/library/unittest.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z138 — A, D (1.6)

Source: [A054](network-automation-b.md).

- **A. Correct.** The repeated continuation is a cycle.
- **B. Incorrect.** A non-null continuation indicates incomplete data.
- **C. Incorrect.** The opaque cursor is not client-owned arithmetic.
- **D. Correct.** A hard budget bounds loops even with endlessly unique links.

Official reference: https://www.rfc-editor.org/rfc/rfc8288.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z139 — C (1.1)

Source: [A062](network-automation-c.md).

- **A. Incorrect.** Blocks do not provide configuration transactions.
- **B. Incorrect.** A successful rescue affects control flow, not remote rollback.
- **C. Correct.** No task restores the prior description.
- **D. Incorrect.** No reboot task exists.

Official reference: https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_blocks.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z140 — D (1.2)

Source: [A067](network-automation-c.md).

- **A. Incorrect.** Providers are not renamed by moved blocks.
- **B. Incorrect.** The declaration changes an address, not the remote arguments.
- **C. Incorrect.** It is not an import of another object.
- **D. Correct.** Terraform recognizes the refactoring and can avoid address-driven destruction and recreation.

Official reference: https://developer.hashicorp.com/terraform/language/modules/develop/refactoring

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z141 — A (1.3)

Source: [A074](network-automation-c.md).

- **A. Correct.** Preserves the protocol-specific validation location and correlation without credentials.
- **B. Incorrect.** Length does not identify the error.
- **C. Incorrect.** Logs a secret.
- **D. Incorrect.** Valid JSON is not evidence of success.

Official reference: https://www.rfc-editor.org/rfc/rfc8040.html#section-7.1

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z142 — B (1.4)

Source: [A078](network-automation-c.md).

- **A. Incorrect.** Completion does not mean success.
- **B. Correct.** The worker exception is re-raised by result(); cancellation is checked separately.
- **C. Incorrect.** The identities are not exchanged.
- **D. Incorrect.** Both paths explicitly record a status.

Official reference: https://docs.python.org/3.12/library/concurrent.futures.html#future-objects

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## Z143 — C, D (1.4)

Source: [A079](network-automation-c.md).

- **A. Incorrect.** One record is silently overwritten.
- **B. Incorrect.** Evidence is lost.
- **C. Correct.** Unique asset keys preserve both records.
- **D. Correct.** The grouping detects duplicate routing identities explicitly.

Official reference: https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z144 — D (1.5)

Source: [A081](network-automation-c.md).

- **A. Incorrect.** Violates separation and unattended-write policy.
- **B. Incorrect.** Untrusted event data cannot grant authorization.
- **C. Incorrect.** Read-only detection is already permitted.
- **D. Correct.** Separates detection, approval and execution.

Official reference: https://csrc.nist.gov/publications/detail/sp/800-53/rev-5/final

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z145 — A (1.6)

Source: [A088](network-automation-c.md).

- **A. Correct.** The scheme is part of the security boundary.
- **B. Incorrect.** Matching hostname does not provide TLS.
- **C. Incorrect.** Method preservation does not authorize a downgrade.
- **D. Incorrect.** Plain HTTP lacks the required authenticated transport.

Official reference: https://www.rfc-editor.org/rfc/rfc9110.html#section-4.2.2

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z146 — B (1.1)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Delegation does not replace inventory_hostname.
- **B. Correct.** The magic variable identifies the current play host.
- **C. Incorrect.** Each host has its own value.
- **D. Incorrect.** It is not a discovered OS hostname.

Official reference: https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_delegation.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z147 — C (1.2)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Labels are not execution order.
- **B. Incorrect.** Provider namespace does not order these objects.
- **C. Correct.** Terraform infers a graph edge from the expression.
- **D. Incorrect.** Declaration order is not the dependency graph.

Official reference: https://developer.hashicorp.com/terraform/language/expressions/references#named-values-and-dependencies

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z148 — D (1.3)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Depth is not pagination.
- **B. Incorrect.** It is not a value-length parameter.
- **C. Incorrect.** Content controls config versus state.
- **D. Correct.** The target is depth 1 and immediate children depth 2.

Official reference: https://www.rfc-editor.org/rfc/rfc8040.html#section-4.8.2

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z149 — A (1.4)

Source: Original scenario; not a legacy conversion.

- **A. Correct.** Only 29 lacks evidence and only 17 has a measured down value.
- **B. Incorrect.** 17 is present.
- **C. Incorrect.** 31 is not desired and 29 has no down observation.
- **D. Incorrect.** 29 is missing and 31 is outside scope.

Official reference: https://docs.python.org/3.12/library/stdtypes.html#set-types-set-frozenset

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## Z150 — B (1.6)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** HTTP success applies to the status retrieval, not the job outcome.
- **B. Correct.** The status resource explicitly reports a failed export.
- **C. Incorrect.** FAILED is terminal under the stated contract.
- **D. Incorrect.** A successful status retrieval does not authorize repeating the creation.

Official reference: https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.1

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

