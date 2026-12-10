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

## Z011

Ansible core 2.19, linear strategy. A task registers `probe` and has `failed_when: probe.rc != 0 and 'already exists' not in probe.stderr`. The command returns rc=1 and stderr='permission denied'. What happens? (Choose one.)

A. Task succeeds because rc is nonzero.
B. Task fails.
C. Task is skipped.
D. Task retries automatically.

## Z012

Ansible core 2.19. A task has two failed_when list entries: `result.rc != 0` and `'ERROR' in result.stdout`. The result is rc=2, stdout='warning'. What is the task failure status under these conditions? (Choose one.)

A. Failed because either condition suffices.
B. Unreachable.
C. Failed because stdout is nonempty.
D. Not failed because the list uses implicit AND.

## Z013

Cisco IOS VLAN resource module. A saved native configuration contains VLAN 10 USERS. The live switch now has VLAN 10 STAFF. An offline runner passes the saved configuration as running_config with state: parsed. What should the returned parsed name be? (Choose one.)

A. USERS.
B. STAFF.
C. Both names.
D. No result until SSH succeeds.

## Z014

Python 3.12 requests 2.x. A controller returns HTTP 200 and JSON `{"items": [], "next": "/devices?page=2"}`. The documented contract says next=null terminates pagination. The client breaks when items is empty. Which correction is appropriate? (Choose one.)

A. Treat every empty page as HTTP failure.
B. Restart from page one.
C. Follow the documented next pointer with origin and loop checks.
D. Change GET to POST.

## Z015

Terraform 1.5+ with a configured provider. A VLAN exists remotely but is absent from state. Configuration declares it at `example_vlan.users`. A plan proposes creation. The provider supports import using ID 210. Which action adopts the existing object without intentionally creating another? (Choose one.)

A. Run terraform apply twice.
B. Import ID 210 to example_vlan.users, then inspect plan.
C. Remove the resource from configuration.
D. Run terraform state rm example_vlan.users.

## Z016

RESTCONF server supports strong ETags and conditional PATCH. GET returns ETag `"v7"`; another writer updates the resource to `"v8"`. Client sends PATCH with If-Match: "v7" and receives 412. What is the safest next step? (Choose one.)

A. Remove If-Match and resend.
B. Change PATCH to PUT with the old body.
C. Treat 412 as success.
D. Read fresh state and reconcile intended changes before a new conditional request.
