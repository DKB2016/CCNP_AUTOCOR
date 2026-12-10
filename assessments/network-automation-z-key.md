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
