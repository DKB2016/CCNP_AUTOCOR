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
A: default handler behavior skips failed hosts. B: notification queues execution. C: no automatic rollback. D: save_when controls saving only when invoked.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_error_handling.html


## Z005 — C
A: run_once is per serial batch. B: not once per host. C: six hosts divided into batches of two yields three executions. D: two is batch size, not batch count.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_strategies.html


## Z006 — B
A: dynamic includes do not inherit tags by default. B: selection of the include does not select untagged children. C: the include itself has the requested tag. D: check mode does not change tag selection.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_tags.html


## Z007 — D
A: a references the shared list. B: append does not replace the first entry. C: neither call clears it. D: the default list is evaluated once at definition and reused; use None and allocate inside the function.

Reference: https://docs.python.org/3.12/tutorial/controlflow.html#default-argument-values


## Z008 — A
A: assignment replaces the previous value at the same key. B: dictionary assignment does not aggregate. C: later assignment wins. D: assigning an existing key is valid. Detect duplicates before assignment to prevent silently hiding pagination anomalies.

Reference: https://docs.python.org/3.12/tutorial/datastructures.html#dictionaries


## Z009 — C
A: replacement is not in-place. B: plan proposes remote changes. C: -/+ denotes destroy then create; create_before_destroy can alter ordering when supported. D: plan alone does not apply changes.

Reference: https://developer.hashicorp.com/terraform/language/meta-arguments/lifecycle


## Z010 — B
A: the first request may have succeeded. B: reconcile uncertain outcome through documented lookup; if lookup is inconclusive, stop rather than blindly retry. C: transport timeout does not prove rollback. D: destructive collection operation is unjustified.

Reference: https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2

## Z011 — B

A: nonzero is not success here. B: both predicates are true. C: failed_when is not when. D: retries require separate configuration.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_error_handling.html

## Z012 — D

A: list entries are ANDed. B: transport failure is not shown. C: nonempty stdout is not the predicate. D: second condition is false, so conjunction is false.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_error_handling.html

## Z013 — A

A: parsing consumes supplied text. B: live state is not queried. C: no reconciliation occurs. D: parsed works offline.

Reference: https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_vlans_module.html

## Z014 — C

A: empty page is allowed by the stated contract. B: restarting can loop. C: termination is based on next, with safety bounds. D: method change is unrelated.

Reference: https://docs.python.org/3.12/library/urllib.parse.html

## Z015 — B

A: creation may conflict or duplicate. B: import associates the remote object with the address; subsequent plan reveals drift. C: does not adopt it. D: removes a binding, not adds one.

Reference: https://developer.hashicorp.com/terraform/cli/commands/import

## Z016 — D

A: bypasses concurrency protection. B: can overwrite competing changes. C: precondition failed. D: refresh and reconcile before using a current validator.

Reference: https://www.rfc-editor.org/rfc/rfc9110.html#section-13.1.1
