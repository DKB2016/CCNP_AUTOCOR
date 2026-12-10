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
