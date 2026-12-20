# Network Automation — review batch 02 explained key

Author structural review only; no independent or live acceptance.

## Z013

**Answer: B, D** · Objectives 1.1, 3.3

- **A. Incorrect.** Parsed mode receives configuration as a string. It does not retrieve any configuration from the router.
- **B. Correct.** The supplied configuration contains `ip ospf 10 area 30`. The structured result represents process 10 and area 30 from that input.
- **C. Incorrect.** Rendered mode generates native commands from structured candidate data, which this task does not supply. It cannot observe the changed area.
- **D. Correct.** The archive can document historical configuration. The gate requires a current authenticated observation before it can judge present configuration.
- **E. Incorrect.** `changed_when` changes the task's result reporting. It does not update the file read by the lookup.

Official references

- [Cisco IOS OSPF interface resource module, parsed and rendered modes](https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_ospf_interfaces_module.html)
- [Cisco IOS OSPF interface module source at v11.4.1](https://github.com/ansible-collections/cisco.ios/blob/v11.4.1/plugins/modules/ios_ospf_interfaces.py)

---

## Z014

**Answer: A** · Objectives 1.6

- **A. Correct.** the documented continuation pointer, not item count, defines completion.
- **B. Incorrect.** discards URL validation and mishandles null.
- **C. Incorrect.** contradicts the permitted empty intermediate page.
- **D. Incorrect.** risks repeated requests without advancing.

Official references

- https://requests.readthedocs.io/en/latest/user/quickstart/#json-response-content
- https://docs.python.org/3.12/library/urllib.parse.html#urllib.parse.urljoin . Pagination contract is fictional, not a Requests default.

---

## Z015

**Answer: C** · Objectives 1.2

- **A. Incorrect.** refresh reconciles tracked resources, not arbitrary unmanaged inventory.
- **B. Incorrect.** removes an unrelated binding and does not adopt VLAN 210.
- **C. Correct.** import binds the remote identity to the declared address; a subsequent plan reveals any configuration mismatch.
- **D. Incorrect.** disabling refresh does not turn creation into adoption.

Official references

- https://developer.hashicorp.com/terraform/cli/commands/import

---

## Z016

**Answer: D** · Objectives 1.3, 3.6

- **A. Incorrect.** wildcard checks existence rather than matching the previously read version.
- **B. Incorrect.** stale replacement can overwrite the concurrent enabled change.
- **C. Incorrect.** 412 indicates the precondition failed, not successful application.
- **D. Correct.** re-read, reconcile, and conditionally update only authorized intent.

Official references

- https://www.rfc-editor.org/rfc/rfc9110.html#section-13.1.1
- https://www.rfc-editor.org/rfc/rfc8040.html#section-3.4.1
- https://www.rfc-editor.org/rfc/rfc8072.html

---

## Z017

**Answer: A, D** · Objectives 1.1, 3.3

- **A. Correct.** A task-level check_mode: false forces normal execution even when the playbook is invoked with --check.
- **B. Incorrect.** changed_when changes reporting, not external effects.
- **C. Incorrect.** normal execution does not make a mutating executable read-only.
- **D. Correct.** The magic variable reflects the playbook's check-mode invocation; the conditional skips the task in preview and allows normal execution otherwise.
- **E. Incorrect.** register captures a result and does not suppress execution. The executable contract is illustrative; no external reservation was performed.

Official references

- https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_checkmode.html

---

## Z018

**Answer: C** · Objectives 1.4

- **A. Incorrect.** Both an omitted key and explicit false are falsey, so the second interface would be shut down; true also receives no command.
- **B. Incorrect.** The default True turns omitted intent into an unauthorized enable command.
- **C. Correct.** Membership distinguishes omission from presence; the Boolean selects shutdown or no shutdown only for present keys.
- **D. Incorrect.** Both Boolean values are non-None, so explicit false incorrectly enables the first interface. Expected command suffixes are shutdown, no additional command, and no shutdown respectively. No device execution is implied.

Official references

- https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict
- https://docs.python.org/3.12/library/stdtypes.html#truth-value-testing

---

## Z019

**Answer: C, D** · Objectives 1.4, 3.3

- **A. Incorrect.** The global observed union contains both IDs.
- **B. Incorrect.** Both unions are identical, so symmetric difference is also empty.
- **C. Correct.** The global aggregation discards router identity.
- **D. Correct.** For each router r, compute expected[r] - observed[r]; edge-a then reports 10.0.0.1 and edge-b reports no missing neighbors.
- **E. Incorrect.** Sorting cannot recover information discarded by union.

Official references

- https://docs.python.org/3.12/library/stdtypes.html#set-types-set-frozenset (retrieved 2026-12-10). Exhibit is synthetic; no device output is claimed.

---

## Z020

**Answer: A** · Objectives 1.4, 3.3

- **A. Correct.** Each Future is already mapped to its originating host. Looking up that mapping preserves attribution regardless of completion order, and the existing timeout handler records False for the correct device.
- **B. Incorrect.** Sorting submission order does not constrain completion order.
- **C. Incorrect.** done() reports completion or cancellation, not successful ACL validation; a failed future can be done.
- **D. Incorrect.** Omitting a failed observation can allow all() to return True over the remaining successful results (even an empty collection). In the supplied trace the original code incorrectly attributes the timeout to access-02; the corrected code attributes it to access-01. Both deny deployment for this particular trace, but only the corrected version produces reliable evidence.

Official references

- https://docs.python.org/3.12/library/concurrent.futures.html#concurrent.futures.as_completed and https://docs.python.org/3.12/library/concurrent.futures.html#concurrent.futures.Future.result (retrieved 2026-12-10). Synthetic trace; no device execution.

---

## Z021

**Answer: A, D** · Objectives 1.1, 3.3

- **A. Correct.** A successful rescue recovers the failed block for play execution; the following success task can run even though the postcheck failed.
- **B. Incorrect.** always executes regardless of the block outcome; moving rollback there also restores successful changes and does not itself establish a failure gate.
- **C. Incorrect.** Ignoring the assertion failure prevents normal rescue triggering for that ignored failure.
- **D. Correct.** After successful restoration, explicitly fail with a message such as "Postcheck failed; baseline restored". The always section still runs, but the subsequent ordinary success task does not execute for the failed host; the single-host playbook exits nonzero.
- **E. Incorrect.** changed_when affects change reporting, not failure propagation. This scenario assumes ordinary task failure, not an unreachable host or invalid task definition; those do not trigger rescue in the same way.

Official references

- https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_blocks.html and https://docs.ansible.com/ansible/core/2.19/collections/ansible/builtin/fail_module.html . Author reasoning only; source retrieval unavailable this run and no Ansible execution claimed.

---

## Z022

**Answer: B, D** · Objectives 1.4, 3.3

- **A. Incorrect.** The outer list is copied, so appending to candidate does not extend baseline.
- **B. Correct.** The outer copy retains references to the same rule dictionaries; editing the first dictionary changes the baseline's first rule.
- **C. Incorrect.** list(baseline) also makes a shallow outer copy.
- **D. Correct.** Copying each rule dictionary creates independent dictionaries, sufficient because the stated field values are immutable integers and strings. A nested mutable schema would require a deeper copy or explicit reconstruction.
- **E. Incorrect.** Sorting changes order, not object identity. The illustrative defect compromises rollback evidence even before any device call.

Official references

- https://docs.python.org/3.12/library/stdtypes.html#mutable-sequence-types and https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict (retrieved 2026-12-10).

---

## Z023

**Answer: C** · Objectives 1.4, 3.6

- **A. Incorrect.** Non-strict parsing masks host bits; printing the network address loses the intended host.
- **B. Incorrect.** ip_address does not accept a slash prefix, and address equality cannot detect overlapping networks.
- **C. Correct.** Import IPv4Interface, assign iface = IPv4Interface(cidr), then net = iface.network; retain the per-VRF overlap check and print(port, iface). All three rows are permitted: the blue networks are disjoint, and the red overlap is isolated by VRF.
- **D. Incorrect.** A global overlap check rejects the permitted red assignment. The original code fails on the first row because ip_network defaults to strict=True.

Official references

- https://docs.python.org/3.12/library/ipaddress.html (retrieved 2026-12-10).

---

## Z024

**Answer: A, D** · Objectives 1.4, 3.6

- **A. Correct.** Strict parsing rejects the third request because host bits are set.
- **B. Incorrect.** The direction is reversed: the larger /24 contains the allocation and would be accepted.
- **C. Incorrect.** The /24 starts inside the allocation but extends outside it.
- **D. Correct.** subnet_of checks complete containment, rejecting the /24 while accepting the /26.
- **E. Incorrect.** Invalid network definitions raise ValueError or its subclasses; changing the handler would let those errors escape. The original output is [True, True, True]; the corrected output is [True, False, False]. This is a pure preflight policy, not an ACL forwarding simulation.

Official references

- https://docs.python.org/3.12/library/ipaddress.html (retrieved 2026-12-10).

---

