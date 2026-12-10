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
