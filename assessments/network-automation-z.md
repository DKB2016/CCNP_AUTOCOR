# Bank Z — exhibit-driven assessment pilot

Original questions; illustrative exhibits. Ansible core 2.19, Cisco IOS resource module documented defaults. Choose one unless specified. Answers in separate key.

## Z001
Refer to the exhibit.
```yaml
# role defaults
vlan_id: 100
vlan_name: USERS
# group_vars/access.yml
vlan_id: 200
vlan_name: STAFF
# host_vars/sw01.yml
vlan_name: ENGINEERING
# task
- cisco.ios.ios_vlans:
    config:
      - vlan_id: '{{ vlan_id }}'
        name: '{{ vlan_name }}'
```
Command: `ansible-playbook site.yml -e vlan_id=300 --limit sw01`. Existing VLANs: 100 USERS, 200 STAFF, 300 LEGACY, 400 MGMT. Which two outcomes occur? (Choose two.)

A. VLAN 200 becomes ENGINEERING.
B. VLAN 300 becomes ENGINEERING.
C. VLAN 300 becomes STAFF.
D. VLAN 400 is removed.
E. Unrelated VLANs remain unchanged.
F. Missing state causes failure.

## Z002
Refer to the exhibit.
```yaml
- cisco.ios.ios_vlans:
    config:
      - vlan_id: 210
        name: VOICE
    state: rendered
  register: result
```
The controller cannot reach the switch. The engineer needs a command preview without connecting. Which result should be consumed? (Choose one.)

A. result.gathered
B. result.parsed
C. result.rendered
D. result.after

## Z003
Refer to the exhibit.
```yaml
- cisco.ios.ios_config:
    parents: interface GigabitEthernet1/0/1
    lines:
      - description UPLINK
```
Run 1: changed=true. Run 2: changed=false. Independent verification: Gi1/0/1 is administratively down. The intended uplink must forward traffic. Which conclusion is supported? (Choose one.)

A. Description converged, but operational intent remains unmet.
B. The second run proves the uplink is operational.
C. The module automatically removed shutdown on the first run.
D. The second run rolled back the first run.


## Z004
Refer to the exhibit. (Choose one.)

A maintenance task uses `notify: save config` after changing a VLAN. The next task fails on the same host. No `force_handlers` setting is present. The handler uses `ios_config: {save_when: always}`. Which outcome is expected?

A. The handler normally does not run on that failed host.
B. The handler runs immediately after notification.
C. The failed task rolls back the VLAN.
D. The handler runs because save_when overrides handler scheduling.


## Z005
Refer to the exhibit. (Choose one.)

A play has `serial: 2` and targets six switches. A task uses `run_once: true` to obtain a change ticket. All hosts succeed. How many times is the task executed?

A. One
B. Six
C. Three
D. Two


## Z006
Refer to the exhibit. (Choose one.)

An engineer runs `ansible-playbook site.yml --tags verify`. A dynamic `include_tasks: verify.yml` is tagged `verify`, but the included assertion has no tags. No apply option is configured. What happens?

A. All included tasks inherit verify automatically.
B. The include is selected but the untagged assertion is skipped.
C. The include is skipped because it is dynamic.
D. The assertion runs only if check mode is enabled.


## Z007
Refer to the exhibit. (Choose one.)

A Python 3.12 inventory script contains `def add(host, hosts=[]): hosts.append(host); return hosts`. It calls `a = add('sw1')` and then `b = add('sw2')`. What does `a` contain after both calls?

A. ['sw1']
B. ['sw2']
C. []
D. ['sw1', 'sw2']


## Z008
Refer to the exhibit. (Choose one.)

A Python 3.12 REST inventory script executes `for device in payload['items']: inventory[device['id']] = device` against two pages. Page 1 contains ID 7 with name EDGE1; page 2 contains ID 7 with name EDGE2. No duplicate checks exist. What is the resulting value at key 7?

A. The EDGE2 object
B. A list of both objects
C. The EDGE1 object
D. A KeyError


## Z009
Refer to the exhibit. (Choose one.)

A Terraform 1.5+ plan shows `-/+ resource "example_vlan" "users"` and `# forces replacement` next to an immutable attribute. The provider supports delete/create and no lifecycle overrides exist. What should the engineer infer?

A. Terraform will update the resource in place.
B. Terraform will only modify state.
C. Terraform plans destruction followed by creation; assess outage before apply.
D. Terraform has already deleted the resource.


## Z010
Refer to the exhibit. (Choose one.)

A REST client sends a POST to create a network device. The connection times out after the request body is transmitted. The API has no documented idempotency key. Which action best avoids duplicate creation?

A. Repeat POST immediately with a longer timeout.
B. Query using the intended unique identifier and reconcile before deciding whether to retry.
C. Assume timeout means the server rolled back.
D. Send DELETE against the collection endpoint.
