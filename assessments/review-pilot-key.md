# Network Automation — pilot explained key

Existing canonical IDs; structural extraction, not independent technical acceptance.

## Z001

**Answer: B, E** · Objectives 1.1

- **A. Incorrect.** The extra variable selects VLAN 300, superseding the access group's ID.
- **B. Correct.** The extra variable supplies integer ID 300. The host variable supplies the name ENGINEERING.
- **C. Incorrect.** The host variable takes precedence over the group variable for the name.
- **D. Incorrect.** The task leaves the unrelated VLAN in place because the module defaults to `merged`.
- **E. Correct.** Merged mode applies the supplied attributes to the selected VLAN and preserves unrelated VLANs.
- **F. Incorrect.** Omitting `state` invokes the default mode.

Official references

- [Ansible variable precedence](https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_variables.html#understanding-variable-precedence)
- [Cisco IOS VLAN resource module](https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_vlans_module.html)

---

## Z002

**Answer: C** · Objectives 1.1

- **A. Incorrect.** `gathered` contains structured data read from a device.
- **B. Incorrect.** `parsed` contains structured data produced from supplied native configuration text.
- **C. Correct.** `rendered` contains native commands rendered from the structured candidate on the controller.
- **D. Incorrect.** `after` represents resulting structured state for an edit. The task only renders a candidate.

Official reference

- [Cisco IOS L3 interface resource module states and return values](https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_l3_interfaces_module.html)

---

## Z003

**Answer: A** · Objectives 1.1

- **A. Correct.** The configured description matches the task. The independent check shows the interface is administratively down, so the intended forwarding outcome remains unmet.
- **B. Incorrect.** A second run with zero changes reports configuration convergence within the task's scope. The interface check is separate evidence.
- **C. Incorrect.** The candidate line changes the description. The postcheck still shows `shutdown`.
- **D. Incorrect.** The second run matched the candidate in running configuration, and the configured description persisted.

Official reference

- [Cisco IOS configuration module comparison and return values](https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_config_module.html)

---

## Z004

**Answer: A** · Objectives 1.1

- **A. Correct.** The VLAN task changed running configuration, but default handler scheduling suppresses notified handlers on a host that later fails.
- **B. Incorrect.** Notify queues a handler rather than executing immediately.
- **C. Incorrect.** Assert does not provide transaction rollback.
- **D. Incorrect.** Save_when controls behavior only once ios_config is invoked. A failed postcheck can therefore leave unsaved running changes; explicit recovery is needed.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_error_handling.html#handlers-and-failure

---

## Z005

**Answer: C** · Objectives 1.1

- **A. Incorrect.** Throttle limits concurrency, not invocation count.
- **B. Incorrect.** Delegate_facts changes fact ownership, not batching.
- **C. Correct.** A separate localhost play runs once independently of the three serial batches; its registered result remains available through hostvars for this playbook run.
- **D. Incorrect.** Removing delegation changes execution location, not run_once per-batch semantics.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_strategies.html#running-on-a-single-machine-with-run-once

---

## Z006

**Answer: B** · Objectives 1.1

- **A. Incorrect.** Fact gathering does not propagate tags.
- **B. Correct.** Both the dynamic include and its child now match the requested tag.
- **C. Incorrect.** Run_once does not alter tag selection.
- **D. Incorrect.** Check mode does not select untagged children. Alternatively use include_tasks apply tags while retaining the tag on the include itself.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_tags.html#tag-inheritance-for-includes-blocks-and-the-apply-keyword

---

## Z007

**Answer: C** · Objectives 1.4

- **A. Incorrect.** A new dictionary still references the same list.
- **B. Incorrect.** Extend mutates that same shared list.
- **C. Correct.** The None sentinel permits a fresh list for each omitted argument.
- **D. Incorrect.** Copying after append is too late because the shared default has already been mutated; subsequent plans inherit earlier commands.

Reference: https://docs.python.org/3.12/tutorial/controlflow.html#default-argument-values

---

## Z008

**Answer: A, D** · Objectives 1.4

- **A. Correct.** Assigning an existing dictionary key replaces its value.
- **B. Incorrect.** Assignment does not raise KeyError for an existing key.
- **C. Incorrect.** Setdefault preserves the first value but does not report a conflict by itself.
- **D. Correct.** Membership and equality checks before assignment distinguish identical repeats from conflicting records.
- **E. Incorrect.** Enumerate changes iteration metadata, not dictionary key semantics.

Reference: https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict

---

## Z009

**Answer: B** · Objectives 1.2

- **A. Incorrect.** The replacement marker and summary explicitly show destruction and creation.
- **B. Correct.** Withholding apply preserves the remote object, and a fresh plan checks whether reverting intent removes the replacement.
- **C. Incorrect.** Refresh reads remote state; it cannot change provider replacement semantics.
- **D. Incorrect.** Create_before_destroy changes ordering but does not guarantee coexistence, forwarding continuity or authorization to migrate.

Reference: https://developer.hashicorp.com/terraform/language/meta-arguments/lifecycle
https://developer.hashicorp.com/terraform/cli/commands/plan

---

## Z010

**Answer: C** · Objectives 1.6

- **A. Incorrect.** ReadTimeout occurs while awaiting a response and cannot establish whether the server committed.
- **B. Incorrect.** PUT semantics depend on the documented resource URI; changing verbs arbitrarily is unsafe.
- **C. Correct.** Reconcile the stable identity and desired attributes before deciding whether another creation is necessary; handle a concurrent creation conflict according to the API contract.
- **D. Incorrect.** Waiting indefinitely cannot guarantee success and removes a useful bound.

References: https://requests.readthedocs.io/en/latest/user/advanced/#timeouts ; https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2

---

## Z011

**Answer: A** · Objectives 1.1, 3.3

- **A. Correct.** Only documented codes 0 and 1 are accepted, and code 3 fails regardless of diagnostic text.
- **B. Incorrect.** Explicitly accepts code 3 and rejects code 1.
- **C. Incorrect.** Tests empty diagnostics rather than the exit-code contract.
- **D. Incorrect.** Rejects the documented existing-reservation code while accepting code 3. The original substring condition accidentally accepts the supplied error; changed_when does not control failure.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_error_handling.html#defining-failure

---

## Z012

**Answer: B, D** · Objectives 1.1, 3.3

- **A. Incorrect.** List entries are implicitly ANDed.
- **B. Correct.** The nonzero condition is true but the marker condition is false, so the conjunction is false.
- **C. Incorrect.** Changed_when controls change reporting independently.
- **D. Correct.** A single expression with explicit OR fails on either signal.
- **E. Incorrect.** Ignore_errors permits continuation after failure; it does not repair detection or enforce a deployment gate.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_error_handling.html#defining-failure
