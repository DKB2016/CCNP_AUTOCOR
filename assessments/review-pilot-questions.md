# Network Automation — closed-book reviewed-format pilot

Existing canonical IDs; illustrative exhibits. Choose the stated number of answers. See separate key after completion.

## Z001

Refer to the exhibit. Assume ansible-core 2.19, cisco.ios 11.4.1, and IOS XE 17.15. The switch is in the `access` inventory group. The role is executed by `site.yml`. No other variables or tasks affect these VLANs.

```yaml
# roles/vlans/defaults/main.yml
vlan_id: 100
vlan_name: USERS
```

```yaml
# group_vars/access.yml
vlan_id: 200
vlan_name: STAFF
```

```yaml
# host_vars/sw01.yml
vlan_name: ENGINEERING
```

```yaml
# roles/vlans/tasks/main.yml
- cisco.ios.ios_vlans:
    config:
      - vlan_id: '{{ vlan_id }}'
        name: '{{ vlan_name }}'
```

```console
$ ansible-playbook site.yml -e '{"vlan_id": 300}' --limit sw01
```

Existing VLANs are 100 USERS, 200 STAFF, 300 LEGACY, and 400 MGMT. Which two outcomes occur? (Choose two.)

A. VLAN 200 becomes ENGINEERING.
B. VLAN 300 becomes ENGINEERING.
C. VLAN 300 becomes STAFF.
D. VLAN 400 is removed.
E. Unrelated VLANs remain unchanged.
F. Missing state causes failure.

---

## Z002

Refer to the exhibit. Assume ansible-core 2.19 and cisco.ios 11.4.1. The controller needs the IOS interface addressing commands for a change proposal while the switch is unreachable.

```yaml
# preview.yml
- hosts: localhost
  connection: local
  gather_facts: false
  tasks:
    - cisco.ios.ios_l3_interfaces:
        config:
          - name: GigabitEthernet0/0/0
            ipv4:
              - address: 192.0.2.2/30
        state: rendered
      register: result
```

Which registered field contains the command preview? (Choose one.)

A. result.gathered
B. result.parsed
C. result.rendered
D. result.after

---

## Z003

Refer to the exhibit. Assume ansible-core 2.19, cisco.ios 11.4.1 and IOS XE 17.15. The interface must be able to forward traffic after the change.

```yaml
# tasks/uplink.yml
- cisco.ios.ios_config:
    parents: interface GigabitEthernet1/0/1
    lines:
      - description UPLINK
```

The two successful runs report `changed=true` and then `changed=false`. No other actor edits the interface between the runs and the postcheck. An independent postcheck returns the following illustrative output.

```text
sw01# show running-config interface GigabitEthernet1/0/1
interface GigabitEthernet1/0/1
 description UPLINK
 shutdown
sw01# show interfaces GigabitEthernet1/0/1
GigabitEthernet1/0/1 is administratively down, line protocol is down (disabled)
```

Which conclusion is supported? (Choose one.)

A. Description converged, but operational intent remains unmet.
B. The second run proves the uplink is operational.
C. The module automatically removed shutdown on the first run.
D. The second run rolled back the first run.

---

## Z004

Refer to the exhibit. Ansible core 2.19, default handler settings, IOS XE 17.x. The switch remains reachable. The maintenance objective is to persist a VLAN only after its postcheck succeeds.

```yaml
- hosts: access
  gather_facts: false
  tasks:
    - name: Configure VLAN
      cisco.ios.ios_vlans:
        config:
          - vlan_id: 210
            name: VOICE
      notify: save config
    - name: Verify upstream readiness
      ansible.builtin.assert:
        that: upstream_ready | bool
  handlers:
    - name: save config
      cisco.ios.ios_config:
        save_when: always
```

Illustrative output:
```text
TASK [Configure VLAN]
changed: [sw01]
TASK [Verify upstream readiness]
fatal: [sw01]: FAILED! => {"evaluated_to": false}
```

No other tasks save or roll back configuration. Which outcome should the engineer expect? (Choose one.)

A. The VLAN change remains in running configuration; the notified handler is normally suppressed on sw01.
B. Notification immediately saves the VLAN before the assertion executes.
C. The failed assertion automatically restores the previous running configuration.
D. The handler executes because save_when overrides failed-host handler suppression.

---

## Z005

Refer to the exhibit. Ansible core 2.19, linear strategy, six reachable switches. The change system requires exactly one ticket per maintenance window.

```yaml
- hosts: access
  gather_facts: false
  serial: 2
  tasks:
    - name: Allocate change ticket
      ansible.builtin.command:
        cmd: /opt/change/bin/new-ticket
      delegate_to: localhost
      run_once: true
      register: ticket
    - name: Record ticket
      ansible.builtin.debug:
        var: ticket.stdout
```

```ini
[access]
sw01
sw02
sw03
sw04
sw05
sw06
```

Assume the fictional ticket utility creates a distinct ticket per invocation and all tasks succeed. Which modification reliably allocates one ticket before any switch batch starts? (Choose one.)

A. Add throttle: 1 to the ticket task.
B. Add delegate_facts: true to the ticket task.
C. Move ticket allocation into a preceding localhost-only play and reference its registered result through hostvars['localhost'].
D. Remove delegate_to while retaining run_once.

---

## Z006

Refer to the exhibit. Ansible core 2.19. The engineer wants the verification assertion to execute during a tagged run without selecting unrelated configuration tasks.

```yaml
# site.yml
- hosts: access
  gather_facts: false
  tasks:
    - name: Load verification tasks
      ansible.builtin.include_tasks: verify.yml
      tags: [verify]
```

```yaml
# verify.yml
- name: Verify management reachability
  ansible.builtin.assert:
    that: management_reachable | bool
```

```bash
ansible-playbook site.yml --tags verify
```

Assume management_reachable is defined. Which change makes the assertion execute while retaining the dynamic include? (Choose one.)

A. Set gather_facts: true.
B. Add tags: [verify] to the assertion in verify.yml.
C. Add run_once: true to the include.
D. Add --check to the command without changing the playbook.

---

## Z007

Refer to the exhibit. Python 3.12. A change planner must maintain a separate command list for each switch.

```python
def plan(host, commands=[]):
    commands.append(f"hostname {host}")
    return {"host": host, "commands": commands}

edge = plan("EDGE1")
core = plan("CORE1")
print(edge["commands"])
```

Which modification prevents commands from one switch leaking into another plan? (Choose one.)

A. Return dict(host=host, commands=commands) instead.
B. Replace append with commands.extend([f"hostname {host}"]).
C. Change the default to None and initialize commands = [] inside the function when commands is None.
D. Add commands = list(commands) immediately after append.

---

## Z008

Refer to the exhibit. Python 3.12. A controller inventory collector must reject conflicting records for the same stable device ID rather than silently overwrite them.

```python
pages = [
    [{"id": 7, "name": "EDGE1"}],
    [{"id": 7, "name": "EDGE2"}],
]
inventory = {}
for page in pages:
    for device in page:
        inventory[device["id"]] = device
print(inventory[7]["name"])
```

Which two statements are correct? (Choose two.)

A. The printed name is EDGE2.
B. Python raises KeyError on the second assignment.
C. Using setdefault alone detects conflicting names.
D. Checking whether the ID already exists and comparing its stored record before assignment can detect the conflict.
E. Changing the outer loop to enumerate prevents overwrites.

---

## Z009

Refer to the exhibit. Terraform 1.5.7, illustrative provider schema. A production VLAN resource has an immutable identifier; no lifecycle overrides are configured.

```hcl
resource "example_vlan" "users" {
  vlan_id = 220
  name    = "USERS"
}
```

Illustrative plan:
```text
-/+ resource "example_vlan" "users" {
      ~ vlan_id = 210 -> 220 # forces replacement
        name    = "USERS"
    }
Plan: 1 to add, 0 to change, 1 to destroy.
```

The engineer must preserve the existing VLAN until a separately approved migration. Which action meets that requirement? (Choose one.)

A. Apply the plan because the unchanged name guarantees continuity.
B. Do not apply; restore the declared identifier to 210, inspect a new plan, and design a separate migration.
C. Run terraform refresh to convert replacement into an in-place update.
D. Add create_before_destroy and apply immediately; this guarantees no traffic loss.

---

## Z010

Refer to the exhibit. Python 3.12, Requests 2.32.x. A controller inventory API enforces uniqueness of serialNumber and provides an authoritative lookup by that field. The change window permits creation of exactly one record. The following trace is illustrative.

```python
payload = {"serialNumber": "LAB-001", "name": "EDGE1"}
try:
    response = session.post(url, json=payload, timeout=(3, 10))
    response.raise_for_status()
except requests.exceptions.ReadTimeout:
    queue_for_retry(payload)
```

```text
POST /devices
Request body transmitted
ReadTimeout: response not received within 10 seconds
```

The API does not document an idempotency key. Which change best addresses the uncertain outcome? (Choose one.)

A. Retry POST immediately because ReadTimeout proves the server did not commit.
B. Change the request to PUT on the collection URL without consulting its contract.
C. Query the authoritative serial-number lookup, compare the returned record with intent, and retry only after confirming absence and applying the documented conflict-handling policy.
D. Disable the read timeout so that every future request is guaranteed to succeed.

---

## Z011

Refer to the exhibit. Ansible core 2.19. A controller-side preflight utility returns zero for success, one for an existing reservation, and other nonzero values for errors. The reservation is a prerequisite for switch deployment.

```yaml
- hosts: localhost
  gather_facts: false
  tasks:
    - name: Reserve change slot
      ansible.builtin.command: /opt/lab/reserve-slot
      register: probe
      changed_when: probe.rc == 0
      failed_when: probe.rc != 0 and 'already exists' not in probe.stderr
    - name: Authorize deployment
      ansible.builtin.debug:
        msg: Reservation accepted
```

Illustrative utility result:
```json
{"rc": 3, "stdout": "", "stderr": "permission denied: already exists check unavailable"}
```

Which replacement for failed_when rejects this error while accepting only the documented success and existing-reservation exit codes? (Choose one.)

A. failed_when: probe.rc not in [0, 1]
B. failed_when: probe.rc != 0 and probe.rc != 3
C. failed_when: probe.stderr == ''
D. failed_when: probe.rc == 1

---

## Z012

Refer to the exhibit. Ansible core 2.19. A controller-side validation utility reports failure either through a nonzero exit code or an ERROR marker in stdout. Both conditions independently prohibit deployment.

```yaml
- name: Validate generated ACL
  ansible.builtin.command: /opt/lab/check-acl
  register: result
  changed_when: false
  failed_when:
    - result.rc != 0
    - "'ERROR' in result.stdout"
```

Illustrative utility result:
```json
{"rc": 2, "stdout": "validation incomplete", "stderr": ""}
```

Which two statements are correct? (Choose two.)

A. The current task fails because a list of conditions is evaluated with OR.
B. The current task is not marked failed by these conditions.
C. Removing changed_when makes the failure conditions use OR.
D. Replacing the list with failed_when: result.rc != 0 or 'ERROR' in result.stdout enforces the stated policy.
E. Setting ignore_errors: true enforces the stated policy.
