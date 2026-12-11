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
