# Network Automation — self-contained study bank

90 original practice items for AUTOCOR v2 domain 1. Answer each question before opening its explanation. IDs, exhibits, answers, rationale and official references are preserved from the existing professional banks. Exhibits are illustrative; this consolidation is not independent technical acceptance.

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

<details>
<summary>Reveal answer and explanation</summary>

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

</details>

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 1.1

- **A. Incorrect.** `gathered` contains structured data read from a device.
- **B. Incorrect.** `parsed` contains structured data produced from supplied native configuration text.
- **C. Correct.** `rendered` contains native commands rendered from the structured candidate on the controller.
- **D. Incorrect.** `after` represents resulting structured state for an edit. The task only renders a candidate.

Official reference

- [Cisco IOS L3 interface resource module states and return values](https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_l3_interfaces_module.html)

</details>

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 1.1

- **A. Correct.** The configured description matches the task. The independent check shows the interface is administratively down, so the intended forwarding outcome remains unmet.
- **B. Incorrect.** A second run with zero changes reports configuration convergence within the task's scope. The interface check is separate evidence.
- **C. Incorrect.** The candidate line changes the description. The postcheck still shows `shutdown`.
- **D. Incorrect.** The second run matched the candidate in running configuration, and the configured description persisted.

Official reference

- [Cisco IOS configuration module comparison and return values](https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_config_module.html)

</details>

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 1.1

- **A. Correct.** The VLAN task changed running configuration, but default handler scheduling suppresses notified handlers on a host that later fails.
- **B. Incorrect.** Notify queues a handler rather than executing immediately.
- **C. Incorrect.** Assert does not provide transaction rollback.
- **D. Incorrect.** Save_when controls behavior only once ios_config is invoked. A failed postcheck can therefore leave unsaved running changes; explicit recovery is needed.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_error_handling.html#handlers-and-failure

</details>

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 1.1

- **A. Incorrect.** Throttle limits concurrency, not invocation count.
- **B. Incorrect.** Delegate_facts changes fact ownership, not batching.
- **C. Correct.** A separate localhost play runs once independently of the three serial batches; its registered result remains available through hostvars for this playbook run.
- **D. Incorrect.** Removing delegation changes execution location, not run_once per-batch semantics.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_strategies.html#running-on-a-single-machine-with-run-once

</details>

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 1.1

- **A. Incorrect.** Fact gathering does not propagate tags.
- **B. Correct.** Both the dynamic include and its child now match the requested tag.
- **C. Incorrect.** Run_once does not alter tag selection.
- **D. Incorrect.** Check mode does not select untagged children. Alternatively use include_tasks apply tags while retaining the tag on the include itself.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_tags.html#tag-inheritance-for-includes-blocks-and-the-apply-keyword

</details>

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 1.4

- **A. Incorrect.** A new dictionary still references the same list.
- **B. Incorrect.** Extend mutates that same shared list.
- **C. Correct.** The None sentinel permits a fresh list for each omitted argument.
- **D. Incorrect.** Copying after append is too late because the shared default has already been mutated; subsequent plans inherit earlier commands.

Reference: https://docs.python.org/3.12/tutorial/controlflow.html#default-argument-values

</details>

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A, D** · Objectives 1.4

- **A. Correct.** Assigning an existing dictionary key replaces its value.
- **B. Incorrect.** Assignment does not raise KeyError for an existing key.
- **C. Incorrect.** Setdefault preserves the first value but does not report a conflict by itself.
- **D. Correct.** Membership and equality checks before assignment distinguish identical repeats from conflicting records.
- **E. Incorrect.** Enumerate changes iteration metadata, not dictionary key semantics.

Reference: https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict

</details>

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 1.2

- **A. Incorrect.** The replacement marker and summary explicitly show destruction and creation.
- **B. Correct.** Withholding apply preserves the remote object, and a fresh plan checks whether reverting intent removes the replacement.
- **C. Incorrect.** Refresh reads remote state; it cannot change provider replacement semantics.
- **D. Incorrect.** Create_before_destroy changes ordering but does not guarantee coexistence, forwarding continuity or authorization to migrate.

Reference: https://developer.hashicorp.com/terraform/language/meta-arguments/lifecycle
https://developer.hashicorp.com/terraform/cli/commands/plan

</details>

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 1.6

- **A. Incorrect.** ReadTimeout occurs while awaiting a response and cannot establish whether the server committed.
- **B. Incorrect.** PUT semantics depend on the documented resource URI; changing verbs arbitrarily is unsafe.
- **C. Correct.** Reconcile the stable identity and desired attributes before deciding whether another creation is necessary; handle a concurrent creation conflict according to the API contract.
- **D. Incorrect.** Waiting indefinitely cannot guarantee success and removes a useful bound.

References: https://requests.readthedocs.io/en/latest/user/advanced/#timeouts ; https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2

</details>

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 1.1, 3.3

- **A. Correct.** Only documented codes 0 and 1 are accepted, and code 3 fails regardless of diagnostic text.
- **B. Incorrect.** Explicitly accepts code 3 and rejects code 1.
- **C. Incorrect.** Tests empty diagnostics rather than the exit-code contract.
- **D. Incorrect.** Rejects the documented existing-reservation code while accepting code 3. The original substring condition accidentally accepts the supplied error; changed_when does not control failure.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_error_handling.html#defining-failure

</details>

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B, D** · Objectives 1.1, 3.3

- **A. Incorrect.** List entries are implicitly ANDed.
- **B. Correct.** The nonzero condition is true but the marker condition is false, so the conjunction is false.
- **C. Incorrect.** Changed_when controls change reporting independently.
- **D. Correct.** A single expression with explicit OR fails on either signal.
- **E. Incorrect.** Ignore_errors permits continuation after failure; it does not repair detection or enforce a deployment gate.

Reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_error_handling.html#defining-failure

</details>

---

## Z013

Refer to the exhibit. Assume ansible-core 2.19, cisco.ios 11.4.1, and IOS XE 17.15. A compliance pipeline runs on an isolated controller. The interface excerpt was captured before a subsequent OSPF area change.

```text
! artifacts/r01-interfaces.cfg
interface GigabitEthernet0/0/0
 ip ospf 10 area 30
```

```yaml
# audit.yml
- hosts: localhost
  connection: local
  gather_facts: false
  tasks:
    - cisco.ios.ios_ospf_interfaces:
        running_config: "{{ lookup('ansible.builtin.file', 'artifacts/r01-interfaces.cfg') }}"
        state: parsed
      register: audit
    - ansible.builtin.debug:
        var: audit.parsed
```

An operator independently reports that the interface is now in area 40 for process 10. The audit gate requires a fresh authenticated configuration snapshot as input. Which two statements are correct? (Choose two.)

A. The parsed result reflects area 40 because the module retrieves current configuration.
B. The parsed result reflects area 30 because the supplied file is the parser input.
C. Changing to `state: rendered` retrieves the current area without connectivity.
D. The audit gate needs a newly collected, authenticated snapshot before using parser output to certify current configuration.
E. Setting `changed_when: false` causes the parser to refresh the archived file.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B, D** · Objectives 1.1, 3.3

- **A. Incorrect.** Parsed mode receives configuration as a string. It does not retrieve any configuration from the router.
- **B. Correct.** The supplied configuration contains `ip ospf 10 area 30`. The structured result represents process 10 and area 30 from that input.
- **C. Incorrect.** Rendered mode generates native commands from structured candidate data, which this task does not supply. It cannot observe the changed area.
- **D. Correct.** The archive can document historical configuration. The gate requires a current authenticated observation before it can judge present configuration.
- **E. Incorrect.** `changed_when` changes the task's result reporting. It does not update the file read by the lookup.

Official references

- [Cisco IOS OSPF interface resource module, parsed and rendered modes](https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_ospf_interfaces_module.html)
- [Cisco IOS OSPF interface module source at v11.4.1](https://github.com/ansible-collections/cisco.ios/blob/v11.4.1/plugins/modules/ios_ospf_interfaces.py)

</details>

---

## Z014

Refer to the exhibit. Python 3.12, Requests 2.32.x. A fictional controller documents that next is either an origin-relative path or null. Empty intermediate pages are permitted. The collector already rejects repeated URLs and cross-origin redirects, and has a fixed request budget.

```python
url = "https://controller.example/devices?page=1"
while url is not None:
    page = checked_get(url).json()
    if not page["items"]:
        break
    inventory.extend(page["items"])
    url = checked_next(url, page["next"])
```

Illustrative responses:
```json
{"items": [], "next": "/devices?page=2"}
```
```json
{"items": [{"id": "edge-01"}], "next": null}
```

Assume checked_next validates the documented path and returns None for null. Which modification preserves complete discovery without weakening the existing safeguards? (Choose one.)

A. Remove the empty-items break and retain checked_next as the termination mechanism.
B. Replace checked_next with unconditional string concatenation of the origin and next.
C. Terminate when the number of returned items is below the requested page size.
D. Retry the same URL whenever items is empty until a nonempty response arrives.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 1.6

- **A. Correct.** the documented continuation pointer, not item count, defines completion.
- **B. Incorrect.** discards URL validation and mishandles null.
- **C. Incorrect.** contradicts the permitted empty intermediate page.
- **D. Incorrect.** risks repeated requests without advancing.

Official references

- https://requests.readthedocs.io/en/latest/user/quickstart/#json-response-content
- https://docs.python.org/3.12/library/urllib.parse.html#urllib.parse.urljoin . Pagination contract is fictional, not a Requests default.

</details>

---

## Z015

Refer to the exhibit. Terraform 1.5.7, illustrative provider with documented import ID 210. An existing remote VLAN must be brought under management without creating a duplicate. The selected workspace and provider target have been verified.

```hcl
resource "example_vlan" "voice" {
  vlan_id = 210
  name    = "VOICE"
}
```

Illustrative terminal output:
```text
$ terraform state list
example_vlan.management
$ terraform plan
  # example_vlan.voice will be created
  + resource "example_vlan" "voice" {
      + vlan_id = 210
      + name    = "VOICE"
    }
Plan: 1 to add, 0 to change, 0 to destroy.
```

Which action should precede any configuration apply? (Choose one.)

A. Run terraform refresh and assume it discovers all unmanaged VLANs.
B. Run terraform state rm example_vlan.management to release the existing VLAN ID.
C. Run terraform import example_vlan.voice 210, then inspect a fresh plan for drift.
D. Apply with -refresh=false to prevent the provider from detecting the duplicate.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 1.2

- **A. Incorrect.** refresh reconciles tracked resources, not arbitrary unmanaged inventory.
- **B. Incorrect.** removes an unrelated binding and does not adopt VLAN 210.
- **C. Correct.** import binds the remote identity to the declared address; a subsequent plan reveals any configuration mismatch.
- **D. Incorrect.** disabling refresh does not turn creation into adoption.

Official references

- https://developer.hashicorp.com/terraform/cli/commands/import

</details>

---

## Z016

Refer to the exhibit. An RFC 8040 and RFC 8072 RESTCONF server supports strong ETags and conditional YANG Patch. Two automation clients manage different attributes of the same interface. The following HTTP exchanges are illustrative; the server uses a resource-wide validator.

```http
GET /restconf/data/ietf-interfaces:interfaces/interface=GigabitEthernet1 HTTP/1.1
Host: router.example
Accept: application/yang-data+json

HTTP/1.1 200 OK
ETag: "v7"
Content-Type: application/yang-data+json

{"ietf-interfaces:interface":[{"name":"GigabitEthernet1","description":"OLD","type":"iana-if-type:ethernetCsmacd","enabled":true}]}
```

Another authorized client disables the interface, advancing the validator to v8. The first client submits:

```http
PATCH /restconf/data/ietf-interfaces:interfaces/interface=GigabitEthernet1 HTTP/1.1
Host: router.example
If-Match: "v7"
Content-Type: application/yang-patch+json

{"ietf-yang-patch:yang-patch":{"patch-id":"p1","edit":[{"edit-id":"e1","operation":"replace","target":"/description","value":{"ietf-interfaces:description":"UPLINK"}}]}}

HTTP/1.1 412 Precondition Failed
```

The change authorizes only the description. The deployment gate requires review of the current representation and a match on its exact strong ETag. Which response satisfies both requirements? (Choose one.)

A. Repeat the same request with If-Match: * to bypass version comparison.
B. Send a PUT containing the original GET body with the new description.
C. Record success because the server received the patch.
D. Retrieve fresh state and its validator, reassess the description change, and if still authorized submit a new conditional patch limited to that attribute.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 1.3, 3.6

- **A. Incorrect.** wildcard checks existence rather than matching the previously read version.
- **B. Incorrect.** stale replacement can overwrite the concurrent enabled change.
- **C. Incorrect.** 412 indicates the precondition failed, not successful application.
- **D. Correct.** re-read, reconcile, and conditionally update only authorized intent.

Official references

- https://www.rfc-editor.org/rfc/rfc9110.html#section-13.1.1
- https://www.rfc-editor.org/rfc/rfc8040.html#section-3.4.1
- https://www.rfc-editor.org/rfc/rfc8072.html

</details>

---

## Z017

Refer to the exhibit. Ansible core 2.19, linear strategy. A maintenance pipeline invokes a playbook in check mode to preview an ACL deployment. The controller-side executable shown below reserves a change window in an external system whenever executed; it has no dry-run option.

```yaml
- hosts: localhost
  gather_facts: false
  tasks:
    - name: Reserve change window
      ansible.builtin.command: /opt/lab/reserve-window ACL-210
      check_mode: false
      changed_when: false
    - name: Display preview notice
      ansible.builtin.debug:
        msg: Preview complete
```

```bash
ansible-playbook acl-preview.yml --check
```

The requirement is that preview runs never reserve a window, but ordinary runs still execute the reservation. Which two statements are correct? (Choose two.)

A. The explicit check_mode setting permits the reservation command to execute during preview.
B. changed_when: false prevents the external reservation from being created.
C. Removing --check from the invocation makes the reservation read-only.
D. Adding when: not ansible_check_mode to the reservation task prevents execution during preview.
E. Adding register: reservation prevents execution during preview.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A, D** · Objectives 1.1, 3.3

- **A. Correct.** A task-level check_mode: false forces normal execution even when the playbook is invoked with --check.
- **B. Incorrect.** changed_when changes reporting, not external effects.
- **C. Incorrect.** normal execution does not make a mutating executable read-only.
- **D. Correct.** The magic variable reflects the playbook's check-mode invocation; the conditional skips the task in preview and allows normal execution otherwise.
- **E. Incorrect.** register captures a result and does not suppress execution. The executable contract is illustrative; no external reservation was performed.

Official references

- https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_checkmode.html

</details>

---

## Z018

Refer to the exhibit. Python 3.12. A network change planner consumes normalized interface records from a source of truth. The schema permits an omitted enabled field, which means leave administrative state unchanged; explicit false means shut down the interface. Input validation has already rejected non-Boolean values for this field.

```python
def plan(record):
    commands = [f"interface {record['name']}"]
    if record.get("enabled"):
        commands.append("no shutdown")
    return commands

records = [
    {"name": "GigabitEthernet1", "enabled": False},
    {"name": "GigabitEthernet2"},
    {"name": "GigabitEthernet3", "enabled": True},
]
```

The planner must preserve the distinction between omitted and explicitly disabled interfaces. Which replacement for the if block satisfies all three records? (Choose one.)

A. `if not record.get("enabled"): commands.append("shutdown")`
B. `commands.append("no shutdown" if record.get("enabled", True) else "shutdown")`
C. `if "enabled" in record: commands.append("no shutdown" if record["enabled"] else "shutdown")`
D. `if record.get("enabled") is not None: commands.append("no shutdown")`

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 1.4

- **A. Incorrect.** Both an omitted key and explicit false are falsey, so the second interface would be shut down; true also receives no command.
- **B. Incorrect.** The default True turns omitted intent into an unauthorized enable command.
- **C. Correct.** Membership distinguishes omission from presence; the Boolean selects shutdown or no shutdown only for present keys.
- **D. Incorrect.** Both Boolean values are non-None, so explicit false incorrectly enables the first interface. Expected command suffixes are shutdown, no additional command, and no shutdown respectively. No device execution is implied.

Official references

- https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict
- https://docs.python.org/3.12/library/stdtypes.html#truth-value-testing

</details>

---

## Z019

Refer to the exhibit. Python 3.12. A change planner must detect missing OSPF neighbors on each router independently. Router IDs can repeat across isolated routing domains. All observations are complete.

```python
expected = {"edge-a": {"10.0.0.1", "10.0.0.2"},
            "edge-b": {"10.0.0.1"}}
observed = {"edge-a": {"10.0.0.2"},
            "edge-b": {"10.0.0.1"}}
missing = set().union(*expected.values()) - set().union(*observed.values())
print(missing)
```

Which two statements explain the defect and its correction? (Choose two.)

A. The output contains 10.0.0.1 because edge-a lacks it.
B. Replacing subtraction with symmetric difference on the two global unions detects the missing adjacency.
C. The output is an empty set because the observation on edge-b masks the missing adjacency on edge-a.
D. Comparing expected and observed sets separately for each router preserves the required scope.
E. Sorting both global unions before comparison restores router identity.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C, D** · Objectives 1.4, 3.3

- **A. Incorrect.** The global observed union contains both IDs.
- **B. Incorrect.** Both unions are identical, so symmetric difference is also empty.
- **C. Correct.** The global aggregation discards router identity.
- **D. Correct.** For each router r, compute expected[r] - observed[r]; edge-a then reports 10.0.0.1 and edge-b reports no missing neighbors.
- **E. Incorrect.** Sorting cannot recover information discarded by union.

Official references

- https://docs.python.org/3.12/library/stdtypes.html#set-types-set-frozenset (retrieved 2026-12-10). Exhibit is synthetic; no device output is claimed.

</details>

---

## Z020

Refer to the exhibit. Python 3.12. A read-only predeployment collector checks ACL presence on three switches concurrently. A failed collection must be reported against its own switch and must prevent deployment. The collector returns a Boolean or raises TimeoutError; all other exceptions must propagate.

```python
from concurrent.futures import ThreadPoolExecutor, as_completed

devices = ["access-01", "access-02", "access-03"]
results = {}
with ThreadPoolExecutor(max_workers=3) as pool:
    pending = {pool.submit(check_acl, host): host for host in devices}
    for host, future in zip(devices, as_completed(pending)):
        try:
            results[host] = future.result()
        except TimeoutError:
            results[host] = False
deploy_allowed = all(results.values())
```

Illustrative completion trace (in yield order):

```text
access-03: True
access-01: TimeoutError
access-02: True
```

Which modification preserves concurrent collection, correct device attribution and the failure gate? (Choose one.)

A. Replace the loop header with `for future in as_completed(pending):` and set `host = pending[future]` before the try block.
B. Sort devices alphabetically before submitting the futures.
C. Replace future.result() with future.done() and remove the exception handler.
D. Skip timed-out futures and retain all(results.values()) as the only deployment gate.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 1.4, 3.3

- **A. Correct.** Each Future is already mapped to its originating host. Looking up that mapping preserves attribution regardless of completion order, and the existing timeout handler records False for the correct device.
- **B. Incorrect.** Sorting submission order does not constrain completion order.
- **C. Incorrect.** done() reports completion or cancellation, not successful ACL validation; a failed future can be done.
- **D. Incorrect.** Omitting a failed observation can allow all() to return True over the remaining successful results (even an empty collection). In the supplied trace the original code incorrectly attributes the timeout to access-02; the corrected code attributes it to access-01. Both deny deployment for this particular trace, but only the corrected version produces reliable evidence.

Official references

- https://docs.python.org/3.12/library/concurrent.futures.html#concurrent.futures.as_completed and https://docs.python.org/3.12/library/concurrent.futures.html#concurrent.futures.Future.result (retrieved 2026-12-10). Synthetic trace; no device execution.

</details>

---

## Z021

Refer to the exhibit. Ansible core 2.19, linear strategy, one reachable IOS XE switch. The change wrapper reports a successful configuration operation, but the independent postcheck returns false. All controller-side tasks and the rollback succeed. The pipeline uses the playbook exit status as its deployment gate.

```yaml
- hosts: access01
  gather_facts: false
  vars:
    postcheck_ok: false
  tasks:
    - block:
        - name: Apply approved VLAN change
          ansible.builtin.command: /opt/lab/apply-vlan access01 210
          delegate_to: localhost
        - name: Verify forwarding intent
          ansible.builtin.assert:
            that: postcheck_ok
      rescue:
        - name: Restore approved baseline
          ansible.builtin.command: /opt/lab/restore-vlan access01 210
          delegate_to: localhost
      always:
        - name: Emit audit marker
          ansible.builtin.debug:
            msg: Change attempt finished
    - name: Publish deployment success
      ansible.builtin.debug:
        msg: Deployment accepted
```

The two executables are illustrative wrappers with exit code zero. The requirement is to restore the baseline after a failed postcheck, emit the audit marker, and prevent the success task and pipeline from reporting success. Which two statements are correct? (Choose two.)

A. The existing successful rescue can allow the play to continue to the success task.
B. Moving the rollback into always guarantees that the success task is skipped.
C. Adding ignore_errors: true to the assertion preserves the required rollback behavior.
D. Adding an ansible.builtin.fail task after the restore task inside rescue makes the recovered change fail the pipeline while always still executes.
E. Setting changed_when: false on the restore task makes the original assertion failure propagate.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A, D** · Objectives 1.1, 3.3

- **A. Correct.** A successful rescue recovers the failed block for play execution; the following success task can run even though the postcheck failed.
- **B. Incorrect.** always executes regardless of the block outcome; moving rollback there also restores successful changes and does not itself establish a failure gate.
- **C. Incorrect.** Ignoring the assertion failure prevents normal rescue triggering for that ignored failure.
- **D. Correct.** After successful restoration, explicitly fail with a message such as "Postcheck failed; baseline restored". The always section still runs, but the subsequent ordinary success task does not execute for the failed host; the single-host playbook exits nonzero.
- **E. Incorrect.** changed_when affects change reporting, not failure propagation. This scenario assumes ordinary task failure, not an unreachable host or invalid task definition; those do not trigger rescue in the same way.

Official references

- https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_blocks.html and https://docs.ansible.com/ansible/core/2.19/collections/ansible/builtin/fail_module.html . Author reasoning only; source retrieval unavailable this run and no Ansible execution claimed.

</details>

---

## Z022

Refer to the exhibit. Python 3.12. An ACL deployment service receives validated rules in ascending sequence order. Each rule is a dictionary containing an integer sequence and a string action. The approved baseline must remain unchanged in memory until the candidate passes review.

```python
baseline = [
    {"seq": 10, "action": "permit"},
    {"seq": 20, "action": "deny"},
]
candidate = baseline.copy()
candidate[0]["action"] = "deny"
candidate.append({"seq": 30, "action": "deny"})
print(baseline)
```

Which two statements correctly describe the resulting state and a correction that isolates candidate edits for this schema? (Choose two.)

A. The baseline now contains three rules.
B. The baseline still contains two rules, but sequence 10 now has action deny.
C. Replacing the copy with list(baseline) isolates the rule dictionaries.
D. Replacing the copy with [rule.copy() for rule in baseline] isolates the rule dictionaries.
E. Sorting candidate by sequence before editing prevents the baseline mutation.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B, D** · Objectives 1.4, 3.3

- **A. Incorrect.** The outer list is copied, so appending to candidate does not extend baseline.
- **B. Correct.** The outer copy retains references to the same rule dictionaries; editing the first dictionary changes the baseline's first rule.
- **C. Incorrect.** list(baseline) also makes a shallow outer copy.
- **D. Correct.** Copying each rule dictionary creates independent dictionaries, sufficient because the stated field values are immutable integers and strings. A nested mutable schema would require a deeper copy or explicit reconstruction.
- **E. Incorrect.** Sorting changes order, not object identity. The illustrative defect compromises rollback evidence even before any device call.

Official references

- https://docs.python.org/3.12/library/stdtypes.html#mutable-sequence-types and https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict (retrieved 2026-12-10).

</details>

---

## Z023

Refer to the exhibit. Python 3.12. A source-of-truth export contains IPv4 interface assignments for three routed switch ports. The deployment gate must preserve each assigned host address, reject malformed input, and reject overlapping connected networks within the same VRF. Overlap across different VRFs is permitted.

```python
from ipaddress import ip_network

rows = [
    ("blue", "Gi1/0/1", "192.0.2.1/25"),
    ("blue", "Gi1/0/2", "192.0.2.129/26"),
    ("red",  "Gi1/0/3", "192.0.2.2/25"),
]
seen = {}
for vrf, port, cidr in rows:
    net = ip_network(cidr)
    if any(net.overlaps(old) for old in seen.get(vrf, [])):
        raise ValueError("overlap")
    seen.setdefault(vrf, []).append(net)
    print(port, net)
```

Which modification satisfies the gate and preserves the intended address in the emitted configuration data? (Choose one.)

A. Set strict=False on ip_network and print net.network_address.
B. Replace ip_network with ip_address(cidr) and compare address equality.
C. Parse each CIDR with IPv4Interface(cidr), use its network attribute for the existing overlap check, and print the interface object instead of net.
D. Parse with IPv4Interface(cidr), but maintain a single global list of networks regardless of VRF.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 1.4, 3.6

- **A. Incorrect.** Non-strict parsing masks host bits; printing the network address loses the intended host.
- **B. Incorrect.** ip_address does not accept a slash prefix, and address equality cannot detect overlapping networks.
- **C. Correct.** Import IPv4Interface, assign iface = IPv4Interface(cidr), then net = iface.network; retain the per-VRF overlap check and print(port, iface). All three rows are permitted: the blue networks are disjoint, and the red overlap is isolated by VRF.
- **D. Incorrect.** A global overlap check rejects the permitted red assignment. The original code fails on the first row because ip_network defaults to strict=True.

Official references

- https://docs.python.org/3.12/library/ipaddress.html (retrieved 2026-12-10).

</details>

---

## Z024

Refer to the exhibit. Python 3.12. An ACL preflight service accepts only canonical IPv4 network prefixes, not interface addresses. An upstream syntax check already requires dotted-quad IPv4 followed by a decimal prefix length. The approved allocation is 198.51.100.0/25. A requested prefix must be entirely contained within that allocation; malformed or noncanonical input must be rejected before any device operation.

```python
from ipaddress import IPv4Network

allocation = IPv4Network("198.51.100.0/25")
requests = [
    "198.51.100.64/26",
    "198.51.100.0/24",
    "198.51.100.65/26",
]

def permitted(raw):
    try:
        candidate = IPv4Network(raw, strict=False)
        return candidate.overlaps(allocation)
    except ValueError:
        return False

print([permitted(raw) for raw in requests])
```

Which two changes together produce the required result [True, False, False]? (Choose two.)

A. Remove strict=False, retaining the default strict behavior.
B. Replace overlaps with allocation.subnet_of(candidate).
C. Compare only candidate.network_address membership in allocation.
D. Replace overlaps with candidate.subnet_of(allocation).
E. Catch TypeError instead of ValueError.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A, D** · Objectives 1.4, 3.6

- **A. Correct.** Strict parsing rejects the third request because host bits are set.
- **B. Incorrect.** The direction is reversed: the larger /24 contains the allocation and would be accepted.
- **C. Incorrect.** The /24 starts inside the allocation but extends outside it.
- **D. Correct.** subnet_of checks complete containment, rejecting the /24 while accepting the /26.
- **E. Incorrect.** Invalid network definitions raise ValueError or its subclasses; changing the handler would let those errors escape. The original output is [True, True, True]; the corrected output is [True, False, False]. This is a pure preflight policy, not an ACL forwarding simulation.

Official references

- https://docs.python.org/3.12/library/ipaddress.html (retrieved 2026-12-10).

</details>

---

## Z025

Refer to the exhibit. Terraform 1.9, built-in terraform_data resource used as an offline stand-in for a network provisioning object. Existing state contains two objects keyed by switch name. The engineer must rename the inventory key for the first switch without replacing its existing managed object; the second switch must remain untouched. No other inputs change.

```hcl
locals {
  switches = {
    access-a = "192.0.2.10"
    access-b = "192.0.2.11"
  }
}
resource "terraform_data" "switch" {
  for_each = local.switches
  input    = each.value
}
```

After changing the key access-a to access-east, Terraform produces this illustrative plan excerpt:

```text
# terraform_data.switch["access-a"] will be destroyed
# terraform_data.switch["access-east"] will be created
Plan: 1 to add, 0 to change, 1 to destroy.
```

Which additional configuration achieves the requirement on the next plan? (Choose one.)

A. Add lifecycle { create_before_destroy = true } to the resource.
B. Add the following block:

```hcl
moved {
  from = terraform_data.switch["access-a"]
  to   = terraform_data.switch["access-east"]
}
```

C. Add the following block:

```hcl
moved {
  from = terraform_data.switch["access-east"]
  to   = terraform_data.switch["access-a"]
}
```

D. Add lifecycle { ignore_changes = [input] } to the resource.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 1.2

- **A. Incorrect.** Creation ordering does not eliminate destruction and creation caused by changed instance addresses.
- **B. Correct.** The moved block maps the old state address to the new configuration address before planning. With unchanged input, expect a move annotation and zero additions, changes or destructions. The second switch retains its address.
- **C. Incorrect.** The direction is reversed: the existing object is at access-a, not access-east.
- **D. Incorrect.** Ignoring an input attribute does not preserve an instance whose for_each key has disappeared.

Official references

- [Terraform module refactoring](https://developer.hashicorp.com/terraform/language/modules/develop/refactoring)
- [Terraform for_each](https://developer.hashicorp.com/terraform/language/meta-arguments/for_each)

Author reasoning using the built-in resource; illustrative plan, not captured execution. Provider-specific behavior is outside the exhibit.

</details>

---

## Z026

Refer to the exhibit. The inventory client must fetch one subinterface from a RESTCONF server implementing RFC 8040. The server advertises the fictional YANG 1.1 module below. The intended key values are `Ethernet1/1` and `210`.

```yang
module site-ports {
  yang-version 1.1;
  namespace "urn:example:site-ports";
  prefix sp;
  container ports {
    list subinterface {
      key "port unit";
      leaf port { type string; }
      leaf unit { type uint16; }
      leaf description { type string; }
    }
  }
}
```

Which GET request target selects that exact entry? (Choose one.)

A. `/restconf/data/site-ports:ports/subinterface=210,Ethernet1%2F1`
B. `/restconf/data/site-ports:ports/subinterface=Ethernet1/1,210`
C. `/restconf/data/site-ports:ports/subinterface=Ethernet1%2F1,210`
D. `/restconf/data/site-ports:ports/subinterface=Ethernet1%2F1%2C210`

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 1.3

Source: [A073](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** The URI orders the key values by the YANG `key` statement. Putting the port second also puts a nonnumeric string in the `uint16` slot.
- **B. Incorrect.** The literal slash splits the request into path segments inside what should be one list instance identifier.
- **C. Correct.** The port occupies the first slot and its slash is encoded inside the value. The literal comma is the structural key separator, followed by the unit.
- **D. Incorrect.** Encoding the separator hides the boundary between the two key values. Encode each key value separately.

Official references

- [RFC 8040 §3.5.3, encoding data resource identifiers](https://www.rfc-editor.org/rfc/rfc8040.html#section-3.5.3)

</details>

---

## Z027

Refer to the exhibit. A provisioning client sends the following request to an RFC 8040 server exposing RFC 8343 `ietf-interfaces`. This is an illustrative exchange excerpt. The authenticated identity may create entries, the physical interface already exists in configuration under the same key, and all submitted values are otherwise valid.

```http
POST /restconf/data/ietf-interfaces:interfaces HTTP/1.1
Host: router.example.net
Content-Type: application/yang-data+json
Content-Length: 125

{"ietf-interfaces:interface":[{"name":"GigabitEthernet1","type":"iana-if-type:ethernetCsmacd","description":"Transit east"}]}
```

Which response should the client handle as a duplicate creation attempt? (Choose one.)

A. `409 Conflict` with RESTCONF error-tag `data-exists`
B. `204 No Content` with the description merged into the existing entry
C. `201 Created` with a second list instance sharing the name
D. `412 Precondition Failed` with an ETag mismatch

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 1.3

Source: [A072](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Correct.** POST on the parent creates a child. A collision with an existing data resource yields 409 and `data-exists`; the client can retrieve that entry and decide whether a separate update is needed.
- **B. Incorrect.** Creation via POST does not merge into an existing child. A scoped update uses a separate request.
- **C. Incorrect.** The list key `name` identifies a single instance. A duplicate entry cannot be created under the same parent.
- **D. Incorrect.** There is no conditional request header in this exchange. The existing key triggers a creation conflict.

Official references

- [RFC 8040 §4.4.1, create data resources](https://www.rfc-editor.org/rfc/rfc8040.html#section-4.4.1)
- [RFC 8343 §5, interface data model](https://www.rfc-editor.org/rfc/rfc8343.html#section-5)

</details>

---

## Z028

Refer to the exhibit. A team requires a second playbook run against the same access port to report no change. Assume ansible-core 2.19, cisco.ios 11.4.1, IOS XE 17.12, default line matching, and no intervening edits. The exhibit shows `tasks/configure.yml` and an illustrative running-config excerpt after its first successful run.

```yaml
# tasks/configure.yml
- name: Set the access VLAN
  cisco.ios.ios_config:
    parents: interface GigabitEthernet1/0/12
    lines:
      - sw acc vlan 210
```

```text
sw12# show running-config interface GigabitEthernet1/0/12
interface GigabitEthernet1/0/12
 switchport access vlan 210
```

Which edit makes the task converge under ordinary line matching? (Choose one.)

A. Set `match: none` and keep the abbreviated command.
B. Set `replace: block` and keep the abbreviated command.
C. Keep the task and mark it `changed_when: false`.
D. Use `switchport access vlan 210` under the same parent.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 1.1

Source: [A063](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** Disabling comparison allows the task to send commands even when the same configuration already exists.
- **B. Incorrect.** Block replacement controls what gets sent when a difference is detected. The abbreviated candidate still differs from canonical device text.
- **C. Incorrect.** This overrides reporting. It leaves the comparison and possible command transmission intact.
- **D. Correct.** Matching the canonical running-config text in the correct parent gives the module an existing line to match on the second run.

Official references

- [Cisco IOS collection, ios_config notes and match/replace parameters](https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_config_module.html)
- [Cisco IOS collection v11.4.1 ios_config source and option documentation](https://github.com/ansible-collections/cisco.ios/blob/v11.4.1/plugins/modules/ios_config.py)

</details>

---

## Z029

Refer to the exhibit. A reviewer must determine whether the managed interface description drifted. Terraform 1.9 is configured with a provider whose Read operation reports the live description. The backend snapshot predates a recent console edit. The terminal output is illustrative.

```console
$ terraform plan -refresh=false
No changes. Your infrastructure matches the configuration.

$ ssh ops@edge01.example.net
edge01# show running-config interface GigabitEthernet1
interface GigabitEthernet1
 description TEMP-CIRCUIT
```

Configuration and the stored Terraform snapshot both contain `TRANSIT-A`. Which next step produces a plan that evaluates the live value? (Choose one.)

A. Apply the no-change result to update the provider's description cache.
B. Run a fresh `terraform plan` with normal refresh enabled and inspect the description diff.
C. Run the same refresh-disabled plan with `-detailed-exitcode`.
D. Use `terraform show` on the existing state snapshot to make Terraform reread the interface.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 1.2

Source: [A066](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** There is no saved plan to apply from the command shown. The refresh-disabled result supplies no comparison against the live description.
- **B. Correct.** Normal planning refreshes managed objects before calculating changes. Given the stated provider behavior and current CLI evidence, the plan should identify the differing description.
- **C. Incorrect.** The flag changes how Terraform reports the plan result via its exit code. The plan would still use stale state.
- **D. Incorrect.** `terraform show` displays recorded state or plan data. It does not perform a live provider read.

Official references

- [HashiCorp Terraform plan, planning options](https://developer.hashicorp.com/terraform/cli/commands/plan#planning-options)

</details>

---

## Z030

Refer to the exhibit. Two child modules configure a controller for a new site. Assume Terraform 1.9, no dependency references elsewhere, and that `site_ready` completes only after the site becomes usable. Applying `port_profile` first fails because the site is missing.

```hcl
# main.tf
module "site_ready" {
  source    = "./modules/site"
  site_name = "Branch-17"
}

module "port_profile" {
  source    = "./modules/port-profile"
  site_name = "Branch-17"
  profile   = "ACCESS-VOICE"
}
```

Which edit explicitly represents this operational dependency in the graph? (Choose one.)

A. Add `depends_on = [module.site_ready]` inside `module "port_profile"`.
B. Move `module "port_profile"` to the last file loaded alphabetically.
C. Add `depends_on = [module.port_profile]` inside `module "site_ready"`.
D. Pass `local.site_name` to both modules instead of using the same literal twice.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 1.2

Source: [A070](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Correct.** The edge requires Terraform to complete the prerequisite module's actions before operating on the dependent module. A module-wide dependency fits the stated scenario because there is no narrower data dependency shown.
- **B. Incorrect.** Terraform evaluates dependencies from the graph. File and declaration order do not guarantee operation order.
- **C. Incorrect.** This edge would make creation of the prerequisite wait on the profile, reversing the required sequence.
- **D. Incorrect.** A common local supplies the same name to both modules. It gives both modules a common input without an edge between them.

Official references

- [HashiCorp Terraform depends_on reference](https://developer.hashicorp.com/terraform/language/meta-arguments/depends_on)

</details>

---

## Z041

Refer to the exhibit. cisco.ios 11.4.1 on IOS XE 17.15. The task owns VLAN 20 only; ordinary VLAN 30 carries an unrelated service. Neither VLAN is reserved.

```yaml
# Before: VLAN 20 DATA, VLAN 30 VOICE
- cisco.ios.ios_vlans:
    config:
      - vlan_id: 20
        name: USERS
    state: overridden
```

Which change preserves VLAN 30 while making the requested change to VLAN 20? (Choose one.)

A. Keep overridden and add check_mode: false.

B. Change state to merged.

C. Change state to rendered and deploy nothing.

D. Set changed_when: false without changing state.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 1.1

Source: [A003](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Incorrect.** Execution mode does not narrow resource ownership.
- **B. Correct.** Merged updates supplied VLAN attributes without removing omitted VLANs.
- **C. Incorrect.** Rendering is offline and does not change the switch.
- **D. Incorrect.** Reporting does not prevent configuration commands.

Official references: https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_vlans_module.html

Exhibit is illustrative; runtime validation pending.

</details>

---

## Z042

Refer to the exhibit. Terraform 1.9. Two CI jobs manage the same backend and workspace. The backend supports state locking. Job A is still applying an approved change.

```text
job-A: terraform apply approved.tfplan
job-A: example_vlan.users: Modifying...
job-B: terraform plan
Error: Error acquiring the state lock
Lock Info:
  Operation: OperationTypeApply
  Who: runner-a
  ID: 1728b4c0-0000-4000-8000-000000000001
```

Which action should job B take before making its own change? (Choose one.)

A. Force-unlock the displayed ID and rerun plan.

B. Run plan and apply with -lock=false.

C. Copy the state into a separate workspace and apply to the same VLAN.

D. Wait using a bounded -lock-timeout; generate and review a fresh plan after A releases the lock.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 1.2

Source: [A009](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Incorrect.** The lock owner is active; removing its lock is unsafe.
- **B. Incorrect.** Disabling locking allows competing state operations.
- **C. Incorrect.** Separate state does not prevent two writers managing one object.
- **D. Correct.** Waiting preserves serialization; a new plan accounts for the first change.

Official references: https://developer.hashicorp.com/terraform/language/state/locking

Exhibit is illustrative; runtime validation pending.

</details>

---

## Z043

Refer to the exhibit. Terraform 1.9. The registry offers provider releases 3.2.1 and 3.3.0. Both satisfy the requirement. The committed lock entry records 3.2.1 and a valid checksum for the runner platform.

```hcl
# main.tf
terraform {
  required_providers {
    random = {
      source  = "hashicorp/random"
      version = "~> 3.2"
    }
  }
}
# .terraform.lock.hcl (hashes omitted from exhibit)
provider "registry.terraform.io/hashicorp/random" {
  version     = "3.2.1"
  constraints = "~> 3.2"
}
# CI command: terraform init
```

Which result should a clean checkout produce under normal initialization without -upgrade? (Choose one.)

A. Select 3.3.0 because the registry has a newer compatible version.

B. Install Terraform CLI version 3.2.1.

C. Select provider 3.2.1 and verify its package against the recorded checksums.

D. Read VLAN device state from the lock file.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 1.2

Source: [A010](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Incorrect.** Normal init honors the compatible recorded selection.
- **B. Incorrect.** The dependency lock does not pin the CLI executable.
- **C. Correct.** The locked provider selection and checksum verification apply under the stated conditions.
- **D. Incorrect.** Provider dependency metadata is not remote resource state.

Official references: https://developer.hashicorp.com/terraform/language/files/dependency-lock

Exhibit is illustrative; runtime validation pending.

</details>

---

## Z044

Refer to the exhibit. RFC 8040 RESTCONF. The server supports only YANG JSON for this resource. Authentication and TLS succeed. The HTTP exchange is illustrative.

```http
GET /restconf/data/ietf-interfaces:interfaces HTTP/1.1
Host: router.example
Accept: application/xml

HTTP/1.1 406 Not Acceptable
Content-Length: 0
```

Which change corrects response representation negotiation without turning the request into a write? (Choose one.)

A. Set Accept: application/yang-data+json.

B. Set Content-Type: application/yang-data+json but retain the current Accept.

C. Set Accept-Encoding: application/yang-data+json.

D. Change GET to PUT and retain the Accept header.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 1.3

Source: [A012](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Correct.** Accept specifies acceptable response media types.
- **B. Incorrect.** Content-Type describes the request representation; it does not fix the incompatible Accept.
- **C. Incorrect.** Accept-Encoding negotiates content coding rather than media type.
- **D. Incorrect.** PUT changes method semantics and does not correct response negotiation.

Official references: https://www.rfc-editor.org/rfc/rfc8040.html#section-3.4.1

Exhibit is illustrative; runtime validation pending.

</details>

---

## Z045

Refer to the exhibit. RFC 8040 plain PATCH and RFC 7951 JSON supported. The interface description is writable and no concurrent change occurs. Each option is a separate proposed transaction, with appropriate YANG JSON Content-Type for writes.

```json
{
  "ietf-interfaces:interface": [
    {
      "name": "GigabitEthernet1",
      "description": "OLD",
      "type": "iana-if-type:ethernetCsmacd",
      "enabled": true
    }
  ]
}
```

Which two transactions change only the description to CORE without replacing the entire interface entry? (Choose two.)

A. PUT /restconf/data/ietf-interfaces:interfaces/interface=GigabitEthernet1 with only name and description.

B. PATCH /restconf/data/ietf-interfaces:interfaces/interface=GigabitEthernet1 with {"ietf-interfaces:interface":[{"name":"GigabitEthernet1","description":"CORE"}]}.

C. DELETE the interface entry, then recreate it with the new description.

D. GET the interface entry with a JSON body containing the new description.

E. PUT /restconf/data/ietf-interfaces:interfaces/interface=GigabitEthernet1/description with {"ietf-interfaces:description":"CORE"}.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B, E** · Objectives 1.3

Source: [A014](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Incorrect.** PUT on the entry replaces its representation, risking omitted attributes or rejection.
- **B. Correct.** Plain PATCH merges the supplied entry attributes.
- **C. Incorrect.** Deletion removes existing configuration and is not a scoped leaf update.
- **D. Incorrect.** GET retrieves data and is not an edit method.
- **E. Correct.** PUT on the leaf replaces only that leaf.

Official references: https://www.rfc-editor.org/rfc/rfc8040.html#section-4.5 ; https://www.rfc-editor.org/rfc/rfc8040.html#section-4.6

Exhibit is illustrative; runtime validation pending.

</details>

---

## Z046

Refer to the exhibit. Python 3.12. A simplified IPv4 standard ACL evaluator models IOS ordered first-match behavior. The rules contain contiguous masks, no other match conditions, and an implicit deny.

```python
from ipaddress import ip_address, ip_network

rules = [(10, "deny", "192.0.2.0/24"),
         (20, "permit", "192.0.2.10/32")]
def evaluate(source):
    for seq, action, prefix in sorted(
            rules, key=lambda r: ip_network(r[2]).prefixlen,
            reverse=True):
        if ip_address(source) in ip_network(prefix):
            return action
    return "deny"

print(evaluate("192.0.2.10"))
```

Which change makes this evaluator produce the correct decision for the exhibit and preserve configured ACL order? (Choose one.)

A. Keep the sort and change the default action to permit.

B. Evaluate every rule and prefer permit whenever any rule matches.

C. Sort by sequence descending and return the first match.

D. Sort by sequence ascending and return the first match.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 1.4

Source: [A018](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Incorrect.** The explicit host permit still wins incorrectly before the default is reached.
- **B. Incorrect.** An ACL does not aggregate matches with permit precedence.
- **C. Incorrect.** Descending sequence evaluates rule 20 before rule 10.
- **D. Correct.** Ascending sequence evaluates rule 10 first and returns deny.

Official references: https://docs.python.org/3.12/library/ipaddress.html ; https://www.cisco.com/c/en/us/support/docs/security/ios-firewall/23602-confaccesslists.html

Exhibit is illustrative; runtime validation pending.

</details>

---

## Z047

Refer to the exhibit. Python 3.12, Requests 2.32. An authorized HTTPS inventory endpoint returns complete non-streaming responses. Assume `token` is a valid bearer token, neither request redirects and no local credential source overrides the header. No custom auth adapter, retry handler or token refresh callback is installed.

```python
import requests

with requests.Session() as s:
    s.headers.update({"Authorization": "Bearer " + token})
    a = s.get("https://controller.example/api/devices", timeout=5)
    b = s.get("https://controller.example/api/sites", timeout=5)
    a.raise_for_status()
    b.raise_for_status()
```

Which two statements describe the session behavior? (Choose two.)

A. The session can reuse a connection to the same origin.

B. A 401 response automatically obtains a new bearer token.

C. The Authorization header is included in both requests unless overridden.

D. Creating a session makes HTTP error responses impossible.

E. TLS certificate verification is disabled by default.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A, C** · Objectives 1.6

Source: [A024](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Correct.** Connection pooling can reuse an available connection; reuse is not guaranteed.
- **B. Incorrect.** No refresh logic exists in this exhibit.
- **C. Correct.** Session headers are inherited by requests unless overridden.
- **D. Incorrect.** The server can still return error statuses.
- **E. Incorrect.** Requests verifies certificates by default.

Official references: https://requests.readthedocs.io/en/latest/user/advanced/#session-objects

Exhibit is illustrative; runtime validation pending.

</details>

---

## Z048

Refer to the exhibit. Python 3.12, Requests 2.32. The client is authorized only for https://controller.example:443. Redirects are disabled and token forwarding to any other origin is forbidden. The response body is untrusted.

```python
import requests

url = "https://controller.example/api/devices"
while url:
    r = requests.get(url, headers={"Authorization": f"Bearer {token}"},
                     timeout=5, allow_redirects=False)
    r.raise_for_status()
    page = r.json()
    process(page["results"])
    url = page["next"]

# Example page["next"]:
# https://controller.example.attacker.example/api/devices?page=2
```

Which guard prevents the next request from disclosing the credential while allowing valid same-origin pagination? (Choose one.)

A. Require url.startswith('https://controller.example').

B. Resolve relative links against the current response URL, parse the destination, reject userinfo, and verify HTTPS, normalized host, and effective port against the approved origin before sending each request.

C. Require only the https scheme.

D. Check that the response contains a nonempty results array.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 1.6

Source: [A025](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Incorrect.** A prefix comparison accepts the lookalike hostname shown.
- **B. Correct.** Resolving against the response URL preserves query-only and path-relative pagination. The parsed origin check then authorizes the actual destination before attaching credentials.
- **C. Incorrect.** HTTPS encrypts a connection but does not authorize its destination.
- **D. Incorrect.** Page contents do not determine destination authorization.

Official references: https://docs.python.org/3.12/library/urllib.parse.html ; https://www.rfc-editor.org/rfc/rfc6454.html#section-4

Exhibit is illustrative; runtime validation pending.

</details>

---

## Z054

Refer to the exhibit. Python 3.12, Requests 2.32 and Meraki Dashboard API v1. A read-only organization collector permits one more attempt before its deadline. The times below use the caller’s monotonic clock. A scheduler enforces the hard deadline. Treat the trace as illustrative.

```text
t=27.0  GET /api/v1/organizations/667540/devices -> 429
        Retry-After: 12
t=27.0  request_budget_remaining=1 deadline=45.0
```

Which retry policy respects the response and the deadline? (Choose one.)

A. Retry at t=27 with a 12-second read timeout.
B. Retry at t=32 and cancel at t=45 if the response stalls.
C. Wait until t=39 and allow the attempt to finish even if it exceeds the deadline.
D. Wait until t=39 and allow one GET under the remaining six-second hard deadline.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 1.6

Source: [A026](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Incorrect.** A read timeout limits waiting for response bytes. It does not delay the start of the request.
- **B. Incorrect.** Five seconds is less than the 12-second retry delay.
- **C. Incorrect.** The wait honors the server’s delay. An unbounded final attempt breaches the caller’s deadline.
- **D. Correct.** The earliest retry time is 27 + 12 = 39. One retry fits the attempt limit and must finish by t=45.

Official references

- [Meraki Dashboard API rate limits](https://developer.cisco.com/meraki/api-v1/rate-limit/)
- [RFC 9110 §10.2.3, Retry-After](https://www.rfc-editor.org/rfc/rfc9110.html#section-10.2.3)

</details>

---

## Z055

Refer to the exhibit. Cisco Catalyst Center 2.3.7.9. An authorized inventory job gets a fresh token for its service account. A second approved account on the same runner can use the inventory endpoint. The abbreviated HTTP transcript is illustrative and all secrets are redacted.

```http
POST /dna/system/api/v1/auth/token HTTP/1.1
Authorization: Basic [redacted]

HTTP/1.1 200 OK
Content-Type: application/json

{"Token":"[redacted]"}

GET /dna/intent/api/v1/network-device HTTP/1.1
X-Auth-Token: [redacted]

HTTP/1.1 403 Forbidden
```

Which investigation best explains the evidence and preserves least privilege? (Choose one.)

A. Increase the token refresh frequency until the request returns 200.
B. Inspect the service account’s effective roles and applicable authorization policy for the inventory endpoint, then request the required read privilege through the approved role.
C. Change the inventory call to POST and keep the current token.
D. Treat the 403 as an empty inventory because authentication already succeeded.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 1.6

Source: [A027](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Incorrect.** Issuing another token for the same account usually preserves its effective permissions. Inspect the denial before deciding whether credentials are involved.
- **B. Correct.** The account can obtain a token and the endpoint is reachable, but those facts do not establish authorization for inventory. Compare the roles and applicable policy before changing access.
- **C. Incorrect.** The operation is a documented GET. Changing the method neither grants permission nor performs the same operation.
- **D. Incorrect.** 403 records an authorization refusal. Reporting zero devices would turn inaccessible data into false inventory.

Official references

- [Cisco Catalyst Center 2.3.7.9 API documentation](https://developer.cisco.com/docs/dna-center/2-3-7-9/)
- [Cisco Catalyst Center network-device API wrapper, 2.3.7.9](https://github.com/cisco-en-programmability/dnacentersdk/blob/master/dnacentersdk/api/v2_3_7_9/devices.py)
- [RFC 9110 §15.5.4, 403 Forbidden](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.4)

</details>

---

## Z056

Refer to the exhibit. Cisco ACI APIC 6.0. A read-only audit already has a trusted APIC session and the distinguished name of a tenant. It must retrieve that tenant and its immediate bridge-domain children in one response. A similarly named application profile exists in a different tenant. The earlier result below is illustrative.

```json
{
  "totalCount": "1",
  "imdata": [
    {"fvTenant": {"attributes": {"dn": "uni/tn-LAB", "name": "LAB"}}}
  ]
}
```

Which request meets the audit scope? (Choose one.)

A. `GET /api/class/fvBD.json?query-target=self`
B. `GET /api/mo/uni/tn-LAB.json?query-target=children&target-subtree-class=fvBD`
C. `GET /api/mo/uni/tn-LAB.json?rsp-subtree=children&rsp-subtree-class=fvBD`
D. `GET /api/mo/uni/tn-LAB.json?rsp-subtree=full&rsp-subtree-class=fvAp`

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 1.6

Source: [A029](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Incorrect.** A class query for bridge domains is not scoped to this tenant and does not return the tenant itself.
- **B. Incorrect.** `query-target=children` changes which objects are targeted. The selected bridge domains can be returned without the tenant object the audit requires.
- **C. Correct.** The managed-object path selects the tenant. Response-subtree options attach immediate children of the bridge-domain class to that selected object.
- **D. Incorrect.** The response filter requests application profiles, which are the wrong class for the audit.

Official references

- [Cisco APIC REST API Configuration Guide, managed objects and query options](https://developer.cisco.com/docs/apic-rest-api-configuration-guide/)

</details>

---

## Z057

Refer to the exhibit. Python 3.12 and Requests 2.32. A fictional inventory API documents a JSON object with a required `devices` array. The deployment gateway redirects unauthenticated calls to an HTML sign-in page on the same origin. The trace uses default Requests GET redirection and is illustrative.

```python
response = session.get(
    "https://controller.example.net/api/inventory",
    timeout=5,
)
response.raise_for_status()
if response.ok:
    publish_inventory(response.text)

# response.history[0].status_code == 302
# response.url == "https://controller.example.net/login"
# response.status_code == 200
# response.headers["Content-Type"] == "text/html; charset=utf-8"
```

Which gate reliably prevents publishing invalid discovery output even if a proxy later returns an HTML or malformed JSON body directly with status 200? (Choose one.)

A. Require only `response.status_code == 200` and keep publishing the body.
B. Require the expected JSON media type, decode it, validate the documented object and required array, and fail discovery on any mismatch.
C. Set `allow_redirects=False` and accept any response for which `response.ok` is true.
D. Normalize any parser error or missing array to an empty inventory.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 1.6

Source: [A030](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Incorrect.** The final response in the trace is already 200. Status does not establish the representation.
- **B. Correct.** The representation check rejects the login page, decoding rejects malformed JSON, and schema checks reject valid JSON with the wrong structure.
- **C. Incorrect.** Disabling redirection helps expose the 302, but `response.ok` is also true for 3xx. A direct 200 with malformed or wrong content still passes this gate.
- **D. Incorrect.** Parsing and schema errors mean discovery failed. An empty list implies a completed discovery with no devices.

Official references

- [Requests 2.32.3 Quickstart, response content and redirects](https://requests.readthedocs.io/en/v2.32.3/user/quickstart/)
- [RFC 9110 §8.3, Content-Type](https://www.rfc-editor.org/rfc/rfc9110.html#section-8.3)

</details>

---

## Z058

Refer to the exhibit. Python 3.12, Requests 2.32 and Webex REST API v1. A moderation tool is authorized to remove its own bot’s test message. It calls Delete a Message and receives the illustrative, complete status and header excerpt below. A job wrapper currently marks this deletion as failed when an exception occurs.

```python
def delete_message(session, message_id):
    response = session.delete(
        f"https://webexapis.com/v1/messages/{message_id}",
        timeout=5,
    )
    response.raise_for_status()
    return {"deleted": response.json()["id"]}

# DELETE /v1/messages/Y2lzY29zcGFyazovL21lc3NhZ2VzLzQz
# HTTP/1.1 204 No Content
# Trackingid: ROUTER_01_example
```

Which change makes the wrapper report the observed response correctly? (Choose one.)

A. Handle 204 as a successful deletion with no response document and return the requested ID from local context.
B. Parse the empty body as an empty JSON object and require a response `id`.
C. Retry the deletion until the same endpoint returns HTTP 200 and a JSON document.
D. Add `Accept: application/json` and require the server to return the deleted object.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 1.6

Source: [A056](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Correct.** 204 signals successful fulfillment and has no response content. The message ID is already available from the requested operation.
- **B. Incorrect.** An empty byte sequence is not JSON. Even an empty object would contain no ID.
- **C. Incorrect.** The server already reported success. Another DELETE is unnecessary and may find the message absent.
- **D. Incorrect.** Accept expresses a representation preference, but it does not turn a 204 into a response with a body.

Official references

- [Webex API v1, Delete a Message](https://developer.webex.com/docs/api/v1/messages/delete-a-message)
- [Requests 2.32.3 Quickstart, JSON response content](https://requests.readthedocs.io/en/v2.32.3/user/quickstart/#json-response-content)
- [RFC 9110 §15.3.5, 204 No Content](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.5)

</details>

---

## Z059

Refer to the exhibit. Python 3.12 and PyJWT 2.10. An internal controller proxy uses an issuer that signs tokens for multiple services with the same trusted key. It requires a signed token intended for `edge-inventory`, with an unexpired `exp` claim. The example below is a decoded fixture with no credentials.

```python
import jwt

policy = {"iss": "https://id.example.net", "aud": "edge-inventory"}
claims_from_example_token = {
    "iss": "https://id.example.net",
    "aud": "weekly-reporting",
    "exp": 1797000000,
}
# Validation time in the fixture: 1796999700.
# The token signature is valid under the configured RS256 key.
```

Which pair of decoder settings enforces both policy requirements in addition to the pinned signature algorithm and issuer? (Choose one.)

A. `audience=policy['aud'], options={'verify_exp': False}`
B. `options={'require': ['aud', 'exp'], 'verify_aud': False}`
C. `audience=policy['aud'], options={'require': ['exp']}`
D. `audience=claims_from_example_token['aud'], options={'require': ['exp']}`

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 1.6

Source: [A057](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Incorrect.** The audience is checked, but an expired token can pass because expiry verification is disabled.
- **B. Incorrect.** Merely requiring `aud` establishes presence. Disabling audience verification allows a token intended for weekly reporting.
- **C. Correct.** PyJWT with signature verification enabled checks the configured audience and the expiry value. Requiring `exp` also rejects a token with no expiry claim. The fixture is unexpired but fails its audience check.
- **D. Incorrect.** The decoder’s expected audience must come from local policy. Reading it from the token makes the audience check meaningless.

Official references

- [PyJWT 2.10.1 API reference, decode](https://pyjwt.readthedocs.io/en/2.10.1/api.html#jwt.decode)
- [RFC 7519 §4.1.3–4.1.4, audience and expiration time](https://www.rfc-editor.org/rfc/rfc7519.html#section-4.1.3)

</details>

---

## Z060

Refer to the exhibit. Meraki Dashboard API v1 and Requests 2.32. A read-only collection job starts with `perPage=3`. The illustrated page is a middle page. A helper already validates each resolved link against the approved origin, resource path and organization ID.

```http
HTTP/1.1 200 OK
Content-Type: application/json
Link: <https://api.meraki.com/api/v1/organizations/667540/devices?perPage=3&endingBefore=Q2XX-01>; rel="prev", <https://api.meraki.com/api/v1/organizations/667540/devices?perPage=3&startingAfter=Q2XX-09>; rel="next"

[{"serial":"Q2XX-01"},{"serial":"Q2XX-05"},{"serial":"Q2XX-09"}]
```

Which continuation rule retrieves the following page without relying on assumptions about the cursor? (Choose one.)

A. Read the URL whose link relation is `next`, validate it with the helper, and request it as supplied.
B. Follow the first link in the header because link ordering defines the next page.
C. Derive `startingAfter` from the last item of the array without checking for a next link.
D. Increment an integer `page` parameter and retain the current query’s cursor.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 1.6

Source: [A058](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Correct.** The pagination contract provides the continuation URL through `rel="next"`. Validating then following it preserves the server’s query and cursor.
- **B. Incorrect.** The first link here points backward. Link positions do not define their relations.
- **C. Incorrect.** The cursor contract is opaque to the client. Even a cursor that resembles a serial in the example should be taken from the supplied link.
- **D. Incorrect.** Meraki cursor pagination uses server-provided continuation parameters. Inventing a numeric page can repeat or omit records.

Official references

- [Meraki Dashboard API v1, pagination](https://developer.cisco.com/meraki/api-v1/pagination/)
- [RFC 8288 §3, Link header field](https://www.rfc-editor.org/rfc/rfc8288.html#section-3)

</details>

---

## Z061

Refer to the exhibit. Python 3.12, Requests 2.32 and an OAuth 2.0 bearer-token inventory API conforming to RFC 6750. The client has an authorized refresh path, with at most one refresh per logical read. Its token response and TLS validation succeeded. These two abbreviated HTTP exchanges are illustrative.

```http
GET /inventory HTTP/1.1
Authorization: Bearer [expired]

HTTP/1.1 401 Unauthorized
WWW-Authenticate: Bearer error="invalid_token"

GET /inventory HTTP/1.1
Authorization: Bearer [new]

HTTP/1.1 403 Forbidden
WWW-Authenticate: Bearer error="insufficient_scope", scope="inventory.read"
```

Which client trace is consistent with both challenges? (Choose one.)

A. Retry the original request once with the expired token, then return an empty list if 403 occurs.
B. Refresh a token on both responses and keep issuing GET until success.
C. Try a different URL with the same credential when the first challenge names an invalid token.
D. Refresh once after the invalid-token challenge and retry the GET. Stop on insufficient scope and report the missing authorization.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 1.6

Source: [A059](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Incorrect.** Retrying an invalid token unchanged does not address the challenge. An authorization failure cannot establish that inventory is empty.
- **B. Incorrect.** A second refresh neither respects the budget nor adds a scope that was not granted.
- **C. Incorrect.** The challenge concerns the bearer token. Changing paths does not renew the token.
- **D. Correct.** The 401 challenge distinguishes token validity from insufficient scope. After the bounded refresh, 403 is an authorization failure to surface through the normal workflow.

Official references

- [RFC 6750 §3.1, invalid_token and insufficient_scope](https://www.rfc-editor.org/rfc/rfc6750.html#section-3.1)

</details>

---

## Z062

Refer to the exhibit. Cisco ISE 3.3 Patch 1 ERS on its configured 9060 listener, using an approved read-only account over verified TLS. The collector already read all list pages and checked stable unique IDs. To reconcile the management address it now needs each device’s detailed record. The exhibit is a shortened illustrative list response.

```json
{
  "SearchResult": {
    "total": 1,
    "resources": [
      {
        "id": "a1e3eb8e-34ee-4a77-9a1c-393163054820",
        "name": "edge-r1",
        "link": {
          "rel": "self",
          "href": "https://ise.example.net:9060/ers/config/networkdevice/a1e3eb8e-34ee-4a77-9a1c-393163054820",
          "type": "application/json"
        }
      }
    ]
  }
}
```

What additional request should a collector send to its configured ISE ERS origin for this record? (Choose one.)

A. `GET /ers/config/networkdevice?size=100` and read IPAddress from the resulting list summary.
B. `GET /ers/config/networkdevice/a1e3eb8e-34ee-4a77-9a1c-393163054820` and validate the detail response before using its address.
C. `GET /ers/config/networkdevice/edge-r1` because names occupy the ID slot.
D. `POST /ers/config/networkdevice` with the summary ID to request expansion.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 1.6

Source: [A060](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Incorrect.** Changing list page size affects how many summaries arrive. It does not convert summary records into full representations.
- **B. Correct.** The versioned API supports Get by ID on that path. The collector can construct the path from the validated ID on the configured origin and check that the detail yields the expected record.
- **C. Incorrect.** The bare resource segment expects the ERS ID. The separate documented lookup by name has a `/name/` segment.
- **D. Incorrect.** POST to this collection is a creation operation. The objective calls for a read of an existing record.

Official references

- [Cisco ISE 3.3 Patch 1 SDK, NetworkDevice list and get-by-ID](https://github.com/CiscoISE/ciscoisesdk/blob/main/ciscoisesdk/api/v3_3_patch_1/network_device.py)

</details>

---

## Z063

Refer to the exhibit. Webex REST API v1. A notification bot must post to the approved private group space Deployments. A human member can see the space, but an administrator confirms the bot has never been added. The bot’s valid token is used for the following illustrative completed room listing with no further pages.

```http
GET /v1/rooms HTTP/1.1
Host: webexapis.com
Authorization: Bearer [bot token]

HTTP/1.1 200 OK
Content-Type: application/json

{"items":[{"id":"Y2lzY29zcGFyazovL3Jvb21zLzM=","title":"Bot Sandbox","type":"group"}]}
```

Which change permits the intended workflow while retaining the bot identity? (Choose one.)

A. Set a large `max` value on `GET /v1/rooms` to include rooms beyond the bot’s memberships.
B. Reuse the human member’s bearer token on the job and keep reporting the sender as the bot.
C. Have an authorized space member add the bot to Deployments, then verify its membership and use the bot token and the approved room ID.
D. Keep the bot outside the space and set `roomId` directly on every post.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 1.6

Source: [A084](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** Page size controls the visibility window within the accessible result set. It does not add membership.
- **B. Incorrect.** The human token changes the acting identity and grants the workflow that user’s permissions.
- **C. Correct.** Space membership grants the bot the necessary relationship to that space. Verifying the ID and membership keeps the posting target tied to the approved space.
- **D. Incorrect.** Knowing a room ID does not authorize an unjoined bot to post to a private group space.

Official references

- [Webex bot documentation, adding bots to spaces](https://developer.webex.com/docs/bots)
- [Webex API v1, List Rooms](https://developer.webex.com/docs/api/v1/rooms/list-rooms)

</details>

---

## Z064

Refer to the exhibit. Cisco Catalyst SD-WAN Manager 20.12 with token-based authentication protection enabled. This Manager requires the session token on its inventory route. A Python Requests session authenticated through `/j_security_check`; it retained the JSESSIONID. The controller has already granted the account read rights. The exhibit is an illustrative HTTP trace with redacted values.

```http
POST /j_security_check HTTP/1.1
Content-Type: application/x-www-form-urlencoded

j_username=%5Bredacted%5D&j_password=%5Bredacted%5D

HTTP/1.1 200 OK
Set-Cookie: JSESSIONID=[redacted]; Secure; HttpOnly

GET /dataservice/device HTTP/1.1
Cookie: JSESSIONID=[redacted]

HTTP/1.1 403 Forbidden
Content-Type: text/plain

CSRF token missing
```

Which authentication step completes the current session for this Manager? (Choose one.)

A. Make `GET /dataservice/client/token` using the authenticated session, then send the returned value in `X-XSRF-TOKEN` on the protected request in that session.
B. Copy the cookie value directly into `X-XSRF-TOKEN` without requesting the token.
C. Request a token in a separate fresh session with no cookie and attach it to the current session.
D. Convert the original login form values to Basic authentication on `/dataservice/device` and omit the session.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 1.6

Source: [A085](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Correct.** The Manager token endpoint supplies the anti-CSRF value associated with the authenticated session. The protected request carries both the session cookie and the token header.
- **B. Incorrect.** The cookie identifies the authenticated session. It is not the separate token value.
- **C. Incorrect.** The session establishes the context for obtaining and later using the token. An unauthenticated token request cannot supply the matching value.
- **D. Incorrect.** The Manager’s documented sequence here uses the session and token. Sending the login form credentials as Basic auth does not complete that sequence.

Official references

- [Cisco Catalyst SD-WAN REST API, Authentication](https://developer.cisco.com/docs/sdwan/authentication/)

</details>

---

## Z065

Refer to the exhibit. Cisco ACI APIC 6.0. A read-only tenant reconciliation requires a complete inventory. The controller supports zero-based class paging and stable DN order. The inventory is stable during this illustrative trace. A separate probe confirms `totalCount` refers to all matching tenants.

```http
GET /api/class/fvTenant.json?page=0&page-size=2&order-by=fvTenant.dn%7Casc HTTP/1.1
Host: apic.example.net

HTTP/1.1 200 OK
Content-Type: application/json

{"totalCount":"3","imdata":[
  {"fvTenant":{"attributes":{"dn":"uni/tn-App"}}},
  {"fvTenant":{"attributes":{"dn":"uni/tn-Lab"}}}
]}
```

Which follow-up can establish completeness for the original query? (Choose one.)

A. Accept both returned objects as the full inventory because the requested page is full.
B. Request page 1 with the same size and ordering, then require three unique DNs across the collected pages.
C. Request page 2 with the same size because page 0 has already returned two objects.
D. Interpret the string total as a representation error and assume there are two devices because imdata has length two.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 1.6

Source: [A086](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** A full page may have another page behind it. The result gives three matches and only two records.
- **B. Correct.** Page is the page index, not the number of rows already seen. Keeping the size and ordering constant retrieves the remaining page and comparing unique DNs with the total guards against overlap or loss in the stated stable inventory.
- **C. Incorrect.** Page 2 skips the second page, which begins immediately after the two returned entries.
- **D. Incorrect.** The APIC response uses a numeric string for the total. Ignoring it would lose the evidence that the current page is incomplete.

Official references

- [Cisco APIC REST API Configuration Guide, class queries and page/page-size options](https://developer.cisco.com/docs/apic-rest-api-configuration-guide/)

</details>

---

## Z066

Refer to the exhibit. A fictional version 2 controller adapter conforms to HTTP semantics and documents a same-origin task reference. Its task state moves from `queued` to `running`, followed by `succeeded` or `failed`. A successful task reports that the controller finished processing; the change window requires independent device readback. The approved change uses the following illustrative exchange.

```http
POST /v2/site-jobs HTTP/1.1
Host: orchestration.example.net
Content-Type: application/json

{"siteId":"branch17","profile":"access-v2"}

HTTP/1.1 202 Accepted
Location: /v2/tasks/9781
Content-Type: application/json

{"state":"queued","taskId":"9781"}
```

Which two client behaviors are necessary to support a final success claim? (Choose two.)

A. Poll the documented task resource within a deadline and require its terminal success state.
B. Mark the change complete because 202 is a successful HTTP class.
C. After successful processing, verify that the approved state is visible through the independent readback.
D. Resend the original POST if the first task poll reports `queued`.
E. Treat timeout waiting for a terminal state as evidence that no configuration was applied.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A, C** · Objectives 1.6

Source: [A087](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Correct.** 202 confirms acceptance for processing. The task contract provides the final controller outcome.
- **B. Incorrect.** The HTTP response does not report completed processing. The exhibit explicitly reports a queued task.
- **C. Correct.** The change window also requires evidence of applied state at the approved target, separately from the controller’s processing result.
- **D. Incorrect.** A queued task is an expected intermediate state. Reposting risks duplicate processing.
- **E. Incorrect.** The caller’s deadline bounds observation time. Work can continue after it expires and must be reconciled before any retry.

Official references

- [RFC 9110 §15.3.3, 202 Accepted](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.3)
- [Cisco Catalyst Center 2.3.7.9 SDK task API as a controller task-monitoring example](https://github.com/cisco-en-programmability/dnacentersdk/blob/master/dnacentersdk/api/v2_3_7_9/task.py)

</details>

---

## Z067

Refer to the exhibit. Cisco ISE 3.3 Patch 1 ERS network-device bulk update. The adapter normalizes monitor results into the illustrative fixture below. An approved job changes one field on each of three devices. The controller finished the job, but the API does not promise atomic rollback and no retry has been authorized.

```json
{
  "jobId": "ers-67",
  "terminal": true,
  "results": [
    {"id": "edge-a", "httpStatus": 200, "outcome": "updated"},
    {"id": "edge-b", "httpStatus": 400, "outcome": "invalid attribute"},
    {"id": "edge-c", "httpStatus": 200, "outcome": "updated"}
  ]
}
```

What should the next workflow step do? (Choose one.)

A. Report success for the batch because the monitor now shows a terminal job.
B. Roll back all three devices by resubmitting the original requests in reverse order.
C. Automatically resend the entire request because the worker now knows the failed ID.
D. Report partial failure with per-device outcomes, verify the successful devices, then reconcile and reapprove the correction for edge-b before any retry.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 1.6

Source: [A090](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** A terminal job is finished processing. Its per-device outcomes include a failure.
- **B. Incorrect.** Reordering the original operations does not invert their effects. Recovery changes require separately established pre-state and authorization.
- **C. Incorrect.** An invalid attribute requires investigation. Automatically resending the whole batch also repeats operations already reported as successful.
- **D. Correct.** The normalized response identifies exactly where the batch failed. Recording the outcomes and reading back the successful devices establishes the state needed to handle the remaining correction.

Official references

- [Cisco ISE 3.3 Patch 1 SDK, NetworkDevice bulk submit and monitor operations](https://github.com/CiscoISE/ciscoisesdk/blob/main/ciscoisesdk/api/v3_3_patch_1/network_device.py)
- [RFC 9110 §15.5.1, 400 Bad Request](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.1)

</details>

---

## Z068

Refer to the exhibit. Ansible core 2.19 with the linear strategy, no serial batching, and cisco.ios 11.4.1. The inventory group is the complete approved batch. The flags come from the current, validated asset inventory. The ACL already exists on every capable IOS XE device. The change window requires the entire batch to stop before writing any configuration if a member cannot support the requested attachment.

```yaml
# inventory.yml
all:
  children:
    branch_egress:
      hosts:
        br01:
          can_bind_ipv4_acl: true
        br02:
          can_bind_ipv4_acl: false
```

```yaml
# site.yml excerpt
- hosts: branch_egress
  gather_facts: false
  tasks:
    - name: Bind approved IPv4 ACL
      cisco.ios.ios_acl_interfaces:
        state: merged
        config:
          - name: GigabitEthernet0/1
            access_groups:
              - afi: ipv4
                acls:
                  - name: BRANCH-EGRESS
                    direction: out
```

Which change enforces the batch requirement? (Choose one.)

A. Add `when: can_bind_ipv4_acl | bool` to the attachment task.

B. Add a `pre_tasks` assertion on every host for `can_bind_ipv4_acl | default(false) | bool`, and enable play-level `any_errors_fatal: true`.

C. Set play-level `serial: 1` so each attachment finishes before the next host starts.

D. Put the unsupported host at the end of the inventory and use `throttle: 1` on the attachment task.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 1.1

Source: [A061](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** A task condition skips br02 but still attaches the ACL on br01. That violates the all-or-stop rule.
- **B. Correct.** The preflight assertion runs on the entire eligible batch before the attachment. br02 fails, so Ansible completes the failing task on the current batch and skips subsequent tasks in the play.
- **C. Incorrect.** A batch of one permits br01 to change before br02 is evaluated. It does not validate capabilities.
- **D. Incorrect.** Throttling limits concurrency on the attachment task. It does not add a preflight phase or a capability check.

Official references

- [Ansible core 2.19 error handling and any_errors_fatal](https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_error_handling.html#aborting-on-the-first-error-any-errors-fatal)
- [Ansible core 2.19 assert module](https://docs.ansible.com/ansible/core/2.19/collections/ansible/builtin/assert_module.html)
- [Cisco IOS collection 11.4.1 ios_acl_interfaces options](https://github.com/ansible-collections/cisco.ios/blob/v11.4.1/plugins/modules/ios_acl_interfaces.py)

</details>

---

## Z069

Refer to the exhibit. Cisco IOS XE 17.15 and cisco.ios 11.4.1. Both routed uplinks already belong to area 0 in OSPF process 40. The new redundant uplink must be eligible for neighbor formation, the existing primary uplink must remain active, and every other OSPF interface must stay passive. The neighbor and link settings on the new uplink are otherwise correct.

```text
! Illustrative running configuration
router ospf 40
 passive-interface default
 no passive-interface GigabitEthernet0/0
```

```yaml
# tasks/ospf.yml
- name: Admit the two routed uplinks
  cisco.ios.ios_ospfv2:
    state: merged
    config:
      processes:
        - process_id: 40
          passive_interfaces:
            default: true
            interface:
              set_interface: true
              name:
                - GigabitEthernet0/0
                - GigabitEthernet0/1
```

Which edit expresses the intended OSPF policy in the task? (Choose one.)

A. Leave the list unchanged and set `default: false`.

B. Delete the `interface` mapping and keep `default: true`.

C. Keep `default: true` and both interface names, and set `set_interface: false`.

D. Keep `default: true` and `set_interface: true`, and list only GigabitEthernet0/1.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 1.1

Source: original exhibit based on the documented cisco.ios 11.4.1 OSPFv2 resource module.

- **A. Incorrect.** Turning off passive-by-default risks enabling other OSPF interfaces. With `set_interface: true`, the two uplinks are explicitly passive.
- **B. Incorrect.** The merged task retains the existing primary exception, but it does not add a nonpassive exception for the new uplink.
- **C. Correct.** This keeps the `passive-interface default` policy while expressing `no passive-interface` for both listed uplinks. OSPF neighbor formation on the new link still needs operational verification.
- **D. Incorrect.** The remaining list entry explicitly makes the new uplink passive. That contradicts the required secondary adjacency.

Official references

- [Cisco IOS collection 11.4.1 OSPFv2 options and passive-interface examples](https://github.com/ansible-collections/cisco.ios/blob/v11.4.1/plugins/modules/ios_ospfv2.py)
- [Cisco IOS XE 17 OSPF configuration guide](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/iproute_ospf/configuration/xe-17/iro-xe-17-book.html)

</details>

---

## Z070

Refer to the exhibit. Terraform 1.9 uses the fictional `example_acl_binding` resource to attach an approved policy to two branch interfaces. The provider can read the actual attachments. The approved plan has already been applied once, and no operator is making concurrent changes. This terminal output is illustrative.

```console
$ terraform apply rollout.tfplan
example_acl_binding.egress["br01"]: Creation complete after 3s [id=br01:Gi0/1:out]
example_acl_binding.egress["br02"]: Creating...
Error: timeout waiting for controller acknowledgment
  with example_acl_binding.egress["br02"],
  on egress.tf line 12, in resource "example_acl_binding" "egress":
  12: resource "example_acl_binding" "egress" {
```

What should the operator do before attempting the rest of the rollout? (Choose one.)

A. Assume both attachments were rolled back and apply `rollout.tfplan` again.

B. Remove the recorded br01 state binding so the second apply treats both devices as new.

C. Assume both attachments are present because the controller acknowledged br01, and close the change ticket.

D. Inspect current Terraform state and both live attachments, reconcile their actual status using provider-supported adoption if necessary, then review a fresh plan.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 1.2

Source: [A068](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** Terraform retains recorded progress from a partially failed apply. The old saved plan was calculated against the pre-rollout state and may be stale.
- **B. Incorrect.** Removing br01's state binding would leave the confirmed remote attachment unmanaged. A new plan could attempt duplicate creation or replacement.
- **C. Incorrect.** br01's outcome supplies no evidence about br02. A timeout can leave the second outcome uncertain.
- **D. Correct.** Compare the resource bindings and live controller state on both devices. If a remote attachment exists without a binding, adopt it only by the documented provider procedure. Review a fresh plan for the remaining work, then verify each interface after applying.

Official references

- [Terraform apply behavior and saved plan mode](https://developer.hashicorp.com/terraform/cli/commands/apply)
- [HashiCorp tutorial on recovering from Terraform apply errors](https://developer.hashicorp.com/terraform/tutorials/cli/apply)
- [Terraform import into state with a provider-defined identity](https://developer.hashicorp.com/terraform/cli/commands/import)

</details>

---

## Z071

Refer to the exhibit. Terraform 1.9 and a fictional network provider. The engineering objective is to manage the configured interface description and observe the negotiated line rate. The transceiver and remote peer determine the negotiated rate. The two entries from `terraform providers schema -json` are the entire attribute definitions relevant to this decision.

```json
{
  "description": {
    "type": "string",
    "optional": true
  },
  "negotiated_speed_mbps": {
    "type": "number",
    "computed": true
  }
}
```

```hcl
# main.tf excerpt
resource "example_interface" "uplink" {
  device_id             = "edge01"
  name                  = "Ethernet1"
  description           = "Transit"
  negotiated_speed_mbps = 10000
}
```

Which change makes the configuration valid while preserving both the managed description and visibility into the line rate? (Choose one.)

A. Keep the description, remove the rate assignment, and expose `example_interface.uplink.negotiated_speed_mbps` in an output.

B. Keep the rate assignment and add it to `lifecycle.ignore_changes`.

C. Move the rate value to a local variable and assign that variable to the same resource attribute.

D. Delete the description and leave the rate assignment as the only managed interface setting.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 1.2

Source: [A069](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Correct.** The optional description remains configurable. The rate is computed-only, so Terraform reads a value provided at runtime and can expose that value through an output.
- **B. Incorrect.** `ignore_changes` affects which differences drive updates. It cannot make a computed-only argument writable.
- **C. Incorrect.** A computed-only argument remains invalid even if the assigned number comes from a local expression.
- **D. Incorrect.** Removing the description forfeits the requested intent and leaves the invalid argument in place.

Official references

- [Terraform provider schema JSON representation](https://developer.hashicorp.com/terraform/cli/commands/providers/schema)
- [Terraform Plugin Framework, computed attributes](https://developer.hashicorp.com/terraform/plugin/framework/handling-data/attributes#computed)
- [Terraform output values](https://developer.hashicorp.com/terraform/language/values/outputs)

</details>

---

## Z072

Refer to the exhibit. An RFC 8040 RESTCONF server advertises the fictional YANG 1.1 module below. The auditor must retrieve configured intent and operational adjacency evidence in separate requests without changing either. The server implements the standard `content` query parameter and each request targets the `ospf` container.

```yang
module branch-routing {
  yang-version 1.1;
  namespace "urn:example:branch-routing";
  prefix br;
  container ospf {
    leaf enabled { type boolean; }
    leaf router-id { type string; }
    container adjacency {
      config false;
      leaf neighbor-id { type string; }
      leaf state { type string; }
    }
  }
}
```

```http
GET /restconf/data/branch-routing:ospf?content=config HTTP/1.1
Host: router.example.net
Accept: application/yang-data+json

HTTP/1.1 200 OK
Content-Type: application/yang-data+json
Content-Length: 64

{"branch-routing:ospf":{"enabled":true,"router-id":"192.0.2.1"}}
```

Which two statements describe how to collect and interpret the separate observations? (Choose two.)

A. The returned `enabled: true` establishes that the adjacency reached FULL.

B. Use the existing configuration request to capture enabled intent, and issue a second GET with `content=nonconfig` to observe adjacency state.

C. A `config=false` adjacency is excluded from the configuration response and cannot be made writable by selecting it with a query parameter.

D. Add `fields=adjacency` to the existing `content=config` request to include operational adjacency data.

E. Change the first method to PATCH so the response includes both kinds of data.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B, C** · Objectives 1.3

Source: [A071](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** `enabled` is configuration intent. The response contains no neighbor identifier or observed state.
- **B. Correct.** Configuration and operational nodes serve distinct checks. The second GET selects nonconfiguration data and can return the modeled adjacency with its observed state.
- **C. Correct.** The `config false` declaration marks the container and its children as state data. RESTCONF query parameters select returned data and do not make it eligible for modification.
- **D. Incorrect.** A projection can further narrow the result set. It cannot include a subtree filtered out by `content=config`.
- **E. Incorrect.** PATCH requests modify configuration. The two read-only observations require no writes.

Official references

- [RFC 8040 §4.3, RESTCONF GET](https://www.rfc-editor.org/rfc/rfc8040.html#section-4.3)
- [RFC 8040 §4.8.1, content query parameter](https://www.rfc-editor.org/rfc/rfc8040.html#section-4.8.1)
- [RFC 7950 §7.21.1, YANG config statement](https://www.rfc-editor.org/rfc/rfc7950.html#section-7.21.1)

</details>

---

## Z073

Refer to the exhibit. A client collects only interface descriptions from an RFC 8040 server. For this device the response from the RESTCONF monitoring capabilities resource lists `depth` as its only optional query parameter. The device returns 400 for unsupported query parameters. The client must keep the documented `content=config` filter and produce the same description dataset on every device.

```http
GET /restconf/data/ietf-restconf-monitoring:restconf-state/capabilities HTTP/1.1
Host: router.example.net
Accept: application/yang-data+json

HTTP/1.1 200 OK
Content-Type: application/yang-data+json
Content-Length: 110

{"ietf-restconf-monitoring:capabilities":{
  "capability":["urn:ietf:params:restconf:capability:depth:1.0"]
}}
```

The optional fast path uses `GET /restconf/data/ietf-interfaces:interfaces?content=config&fields=interface(name;description)`. Which fallback gives the same projection when serving this device? (Choose one.)

A. Continue sending the fast-path URL and treat HTTP 400 as an empty interface inventory.

B. Replace `fields` with `depth=2` and use the returned bodies without local projection.

C. Run the same request with `content=config` alone, then extract the interface names and available descriptions from the validated response.

D. Use `content=nonconfig` and keep the same `fields` expression.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 1.3

Source: [A075](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** A rejected request supplies no inventory evidence. Reporting an empty result would misstate completeness.
- **B. Incorrect.** Depth controls how far descendants are returned. It cannot select only the requested leaf names and can omit the leaves at the required level.
- **C. Correct.** This uses the supported content selection and performs the optional field projection locally on the validated configuration response.
- **D. Incorrect.** The device still rejects the unsupported field projection. Nonconfiguration data also has the wrong scope for the requested descriptions.

Official references

- [RFC 8040 §4.8.1, content query parameter](https://www.rfc-editor.org/rfc/rfc8040.html#section-4.8.1)
- [RFC 8040 §4.8.2 and §4.8.3, depth and fields query parameters](https://www.rfc-editor.org/rfc/rfc8040.html#section-4.8.2)
- [RFC 8040 §9.1, RESTCONF query parameter capability URIs](https://www.rfc-editor.org/rfc/rfc8040.html#section-9.1)

</details>

---

## Z074

Refer to the exhibit. Python 3.12 and standalone Jinja 3.1. The deployment stage accepts a rendered command list only after the build succeeds. The intent contract requires an ingress ACL name for every WAN interface, but this record uses the wrong key. The command renderer currently uses Jinja's default undefined handling.

```python
from jinja2 import Environment

template_text = """interface {{ interface }}
 ip access-group {{ ingress_acl }} in
"""
record = {"interface": "GigabitEthernet0/1", "inbound_acl": "EDGE-IN"}
commands = Environment().from_string(template_text).render(record)
print(commands)
```

Which change rejects this input during build while preserving the required meaning of valid intent? (Choose one.)

A. Render with `Environment(undefined=StrictUndefined)` after importing that class. Let a render error fail the build.

B. Apply `default('EDGE-IN')` to `ingress_acl` in the template.

C. Change to `Environment(autoescape=True)` and keep the other behavior.

D. Apply `default('')` to `ingress_acl` and strip blank lines from the rendered file.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 1.4

Source: [A080](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Correct.** Strict undefined handling raises a render error when the template tries to print the missing value. Fixing the key in valid intent allows the approved name to render normally.
- **B. Incorrect.** A placeholder ACL name could let unvalidated intent through the build. It ignores the contract requiring the author to supply the name.
- **C. Incorrect.** Autoescaping controls escaping of special characters. It does not make an undefined variable fail rendering.
- **D. Incorrect.** Empty text still leaves a malformed nonblank access-group command. Removing blank lines does not validate the missing ACL name.

Official reference

- [Jinja 3.1 API, undefined types and StrictUndefined](https://jinja.palletsprojects.com/en/3.1.x/api/#undefined-types)

</details>

---

## Z075

Refer to the exhibit. Python 3.12. An inventory service supplies both a device ID and reported MTU. Approved devices use integer intent values. The service contract permits an integer or a string containing only ASCII decimal digits for the reported value. Reject booleans, floats and malformed strings as invalid data. An invalid observation must be recorded separately from MTU drift.

```python
desired_mtu = {"edge01": 1500, "edge02": 1500, "edge03": 1500}
observations = [
    {"id": "edge01", "mtu": "1500"},
    {"id": "edge02", "mtu": 1492},
    {"id": "edge03", "mtu": 1500.9},
]
```

Which normalization and result meet the contract for this batch? (Choose one.)

A. Compare raw values directly. Report edge01, edge02 and edge03 as drift.

B. Call `int()` on each observation before comparing. Report only edge02 as drift and record every observation as valid.

C. Compare the string form of each reported value against the string form of the desired value. Report edge02 and edge03 as drift.

D. Accept exact integers or ASCII decimal strings before conversion. Report edge01 as compliant, edge02 as drift and edge03 as invalid.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 1.4

Source: [A077](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** An integer and its decimal string representation compare unequal. The method also treats invalid observations as drift.
- **B. Incorrect.** `int(1500.9)` truncates the float to 1500. Converting before validation falsely marks edge03 compliant.
- **C. Incorrect.** The string comparison handles the first pair but treats the malformed numeric type as drift instead of rejecting it.
- **D. Correct.** Use an exact integer type check or a string predicate such as `value.isascii() and value.isdecimal()` after checking for `str`. This rejects float truncation and Python's integer subclass `bool`. Convert the permitted string before comparing values.

Official references

- [Python 3.12 int conversion](https://docs.python.org/3.12/library/functions.html#int)
- [Python 3.12 numeric types and bool behavior](https://docs.python.org/3.12/library/stdtypes.html#numeric-types-int-float-complex)
- [Python 3.12 ASCII and decimal string predicates](https://docs.python.org/3.12/library/stdtypes.html#str.isascii)

</details>

---

## Z076

Refer to the exhibit. The approved low-code platform has a scheduled trigger, managed credentials, run-level auditing, and documented export/import of workflow definitions. Its Cisco Meraki Dashboard v1 connector can follow all result pages and surface any request failure. The operations team already maintains this platform and wants the lowest ongoing maintenance for this read-only report.

```yaml
# Daily report acceptance fixture
schedule: "15 06 * * *"
source:
  operation: getOrganizationDevices
  organization_scope: branch-operations
  require_all_pages: true
publish:
  destination: inventory-reports
  on_incomplete_discovery: fail_run
audit:
  retain_run_status: true
```

Which approach meets the acceptance fixture with the stated operational constraints? (Choose one.)

A. Build and operate a new Terraform provider that models each report row as a managed resource.

B. Configure the approved connector workflow with its managed credential, test pagination and failure behavior, and export the versioned workflow definition.

C. Schedule a custom collector on each branch switch and aggregate local output at a central server.

D. Publish every returned page immediately and rely on an operator to recognize partial reports.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 1.5

Source: [A051](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Incorrect.** Managed resources introduce unnecessary lifecycle handling for a read-only report, plus a new provider to build and maintain.
- **B. Correct.** The existing connector meets scheduling, managed credentials, pagination, failure, audit and portability requirements. Exercising those behaviors before publishing tests the assumptions on which that selection depends.
- **C. Incorrect.** Per-switch jobs add operating and collection overhead and replace the available authoritative organization inventory with distributed outputs.
- **D. Incorrect.** Publishing individual pages violates the completeness check. Automatic failure handling must happen before release of the report.

Official references

- [Cisco Meraki Dashboard API v1, organization device inventory](https://developer.cisco.com/meraki/api-v1/get-organization-devices/)
- [Cisco Meraki Dashboard API v1, pagination](https://developer.cisco.com/meraki/api-v1/pagination/)

</details>

---

## Z077

Refer to the exhibit. The available low-code connector can retrieve a complete paginated result, but cannot persist retry checkpoints or compare records from separate systems. The managed Python 3.12 job platform provides a durable datastore and credential injection. A resumed job must never publish an unvalidated partial reconciliation. The illustrative record shows a controller identity that no longer maps to the same asset.

```json
{
  "run_id": "branch-17-20261211",
  "source_of_truth": {"asset_id": 408, "site": "branch-17", "controller_uuid": "dev-a1"},
  "controller_inventory": {"asset_id": 408, "site": "branch-17", "controller_uuid": "dev-b2"},
  "last_successful_page": 3,
  "next_page_status": 503
}
```

Which design supports recovery and the identity invariant? (Choose one.)

A. Use the available low-code connector and publish after each successful page to preserve completed work.

B. Run an unmanaged shell script on a workstation and use its process memory for both pagination and identity comparisons.

C. Use the managed job to stage results and checkpoint run state durably. Resume only with a valid continuation for that snapshot, validate the asset-to-controller identity mapping after complete discovery, and publish only after validation succeeds.

D. Model the live inventory rows as Terraform resources and use apply to align differing UUIDs without separate validation.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 1.5

Source: [A022](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Incorrect.** The connector cannot hold the required recovery state or reconcile the IDs. Partial publishing would expose unvalidated output.
- **B. Incorrect.** Process memory disappears on failure. An unmanaged execution location also fails the stated managed-runtime and credential assumptions.
- **C. Correct.** The managed runtime can enforce both gates, with persisted recovery data and cross-source validation. A changed or expired continuation requires a fresh coherent collection. The UUID mismatch is an identity conflict to report and resolve before publishing.
- **D. Incorrect.** The problem is data reconciliation and publishing a validated report. Applying changes to live UUIDs would exceed the workflow's scope.

Official references

- [Python 3.12 sqlite3 transaction and commit behavior, example durable checkpoint store](https://docs.python.org/3.12/library/sqlite3.html#transaction-control)
- [RFC 9110 §15.6.4, 503 Service Unavailable](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.6.4)

</details>

---

## Z078

Refer to the exhibit. The team is building an OSPF intent layer for IOS XE 17.15 and a second platform. The fictional adapter probe accurately describes the two deployed adapters. Devices at a site may use different adapters. The change is mandatory, so a rollout that silently omits the required protection is invalid.

```yaml
# intent and adapter probe fixture
intent:
  protocol: ospfv2
  area: "0.0.0.0"
  passive_by_default: true
  active_interfaces:
    - uplink-1
adapters:
  iosxe_17_15:
    supports_passive_default: true
    supports_per_interface_override: true
  legacy_branch:
    supports_passive_default: false
    supports_per_interface_override: false
```

Which architecture meets the requirement as the adapters evolve? (Choose one.)

A. Keep explicit intent in a common schema, validate required capabilities for each target, and use tested platform renderers. Block deployment to unsupported targets.

B. Implement a common renderer that emits the IOS XE commands on every target. Treat authentication to the target as proof of capability.

C. Keep the shared schema but omit any unsupported fields silently during rendering.

D. Model only the intersection of current adapter features and remove the passive policy from the approved change record.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 1.5

Source: [A052](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Correct.** The shared model retains the approved behavior. Capabilities and tested renderers determine whether a target can implement that behavior, so the unsupported combination fails explicitly.
- **B. Incorrect.** Authentication proves that access is available. It does not establish that another platform implements IOS XE syntax or passive-policy semantics.
- **C. Incorrect.** Silently dropping an unsupported field could make the rollout appear successful while leaving an interface exposed to unwanted OSPF adjacencies.
- **D. Incorrect.** An intersection of adapter features may be suitable for a separate reduced policy. It cannot author or deploy the approved protection in this change.

Official references

- [Ansible network resource module models and states](https://docs.ansible.com/ansible/latest/network/user_guide/network_resource_modules.html)
- [Cisco IOS collection 11.4.1 OSPFv2 platform-specific resource options](https://github.com/ansible-collections/cisco.ios/blob/v11.4.1/plugins/modules/ios_ospfv2.py)

</details>

---

## Z079

Refer to the exhibit. Cisco Meraki Dashboard API v1 is the approved control surface for template-bound branch switches. The deployment record below comes from the team's policy registry and is authoritative. The approved update should reach every network bound to this template and persist through subsequent reconciliation.

```json
{
  "policy_owner": "meraki-dashboard",
  "templateId": "N_121",
  "switchProfileId": "Q-sw17",
  "bound_networks": ["N_402", "N_403"],
  "ports": {"7": {"type": "access", "vlan": 210}},
  "approved_access_vlan": 220,
  "local_override_policy": "prohibited"
}
```

Which implementation preserves the source of truth and satisfies the rollout scope? (Choose one.)

A. Connect directly to each switch and modify access VLAN 220 locally. Leave the Dashboard template unchanged.

B. Add a direct switch maintenance job that reapplies VLAN 220 every time the template reconciles.

C. Change each network's local settings independently, then change the policy registry to mark both networks compliant.

D. Make the approved port change through the authoritative Dashboard template workflow and verify application on both bound networks.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 1.5

Source: [A082](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** A device-local change leaves the policy owner unchanged and may be unavailable for these switches.
- **B. Incorrect.** A competing local writer creates recurring drift and violates the registered override policy.
- **C. Incorrect.** Updating a compliance record cannot enforce a device change. Network-local intent also bypasses the designated template.
- **D. Correct.** Change the switch profile in the authoritative configuration template and then verify both bound networks. This aligns template intent and deployed state.

Official references

- [Cisco Meraki Dashboard API v1, update a switch profile port](https://developer.cisco.com/meraki/api-v1/update-network-switch-profile-port/)
- [Cisco Meraki Dashboard API v1, list organization networks and template information](https://developer.cisco.com/meraki/api-v1/get-organization-networks/)

</details>

---

## Z080

Refer to the exhibit. Cisco IOS XE 17.15 and cisco.ios 11.4.1. The interface is already routed. During a subnet migration, it must retain its existing primary address and forward both subnets. A DHCP relay on the interface must also remain configured. The existing configuration and candidate task are illustrative.

```text
interface GigabitEthernet0/1
 ip address 192.0.2.1 255.255.255.0
 ip helper-address 203.0.113.50
```

```yaml
# tasks/addressing.yml
- name: Add the migration subnet
  cisco.ios.ios_l3_interfaces:
    state: merged
    config:
      - name: GigabitEthernet0/1
        ipv4:
          - address: 198.51.100.1/24
```

Which edit meets the migration requirement? (Choose one.)

A. Add `secondary: true` to the existing IPv4 item under `ipv4`.

B. Change `state` to `replaced` while keeping only the new address in the task.

C. Keep the current task and add `secondary: true` to the interface mapping alongside `name`.

D. Change the address to `198.51.100.0/24` and retain the rest of the task.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 1.1

Source: original exhibit based on the documented cisco.ios 11.4.1 Layer 3 interface resource module.

- **A. Correct.** The IPv4 item explicitly marks the new address secondary. In merged state the module adds the secondary address and retains the omitted primary and helper settings.
- **B. Incorrect.** Replacing the managed interface Layer 3 configuration can remove omitted settings. The only supplied IPv4 item also requests a primary address.
- **C. Incorrect.** The module accepts `secondary` inside each IPv4 address item. It does not accept that attribute directly on the interface mapping.
- **D. Incorrect.** The subnet network address is not the router host address for the shown prefix. It also leaves the secondary address option unspecified.

Official reference

- [Cisco IOS collection 11.4.1 ios_l3_interfaces schema and merged secondary-address example](https://github.com/ansible-collections/cisco.ios/blob/v11.4.1/plugins/modules/ios_l3_interfaces.py)

</details>

---

## Z081

Refer to the exhibit. Terraform 1.9 and CiscoDevNet/iosxe 1.2.0 are pinned. The pipeline produces a plan to rename an existing VLAN. The approved, immutable deployment job can verify the exact SHA-256 of the binary plan against a trusted approval record. The production policy requires reviewers to approve the exact actions applied, and Terraform reports any stale plan at apply time.

```console
$ terraform plan -out=access.tfplan
  # iosxe_vlan.access will be updated in-place
  ~ resource "iosxe_vlan" "access" {
      ~ name    = "USERS" -> "STAFF"
        vlan_id = 210
    }
Plan: 0 to add, 1 to change, 0 to destroy.

$ sha256sum access.tfplan
8d5bd5409292f4d1859bb0e97c17abc9c7ced7fdaa18d3cfc75490caa5d31bf31  access.tfplan
```

Which two actions satisfy the plan-handling policy? (Choose two.)

A. Publish the binary plan to a public build-artifact URL because Terraform redacts sensitive CLI fields.
B. Restrict access to the binary plan and bind the approval to its digest.
C. Verify the approved digest in the deploy job, then run `terraform apply access.tfplan`; return for a fresh plan and approval if Terraform rejects it as stale.
D. Verify the original digest, generate a new binary plan, and immediately apply that new file under the original approval.
E. Run `terraform apply -auto-approve` without a filename because the working tree still contains the approved VLAN name.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B, C** · Objectives 1.2

Source: [A037](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Incorrect.** A saved plan can contain sensitive values that Terraform obscures when displaying them. Its storage needs access controls.
- **B. Correct.** The digest binds approval to immutable plan bytes, and restricting access limits who can inspect the plan artifact.
- **C. Correct.** The saved-plan apply mode applies that artifact's actions. A stale-plan rejection requires new evidence and a new approval under the stated policy.
- **D. Incorrect.** The new plan may differ because of state changes or refreshed values. Verifying the original digest only authorizes the original bytes.
- **E. Incorrect.** Apply without a filename creates a new plan. The working tree alone cannot establish that the resulting actions equal the reviewed plan.

Official references

- [Terraform saved plans and sensitive contents](https://developer.hashicorp.com/terraform/cli/commands/plan#out-filename)
- [Terraform saved-plan apply mode](https://developer.hashicorp.com/terraform/cli/commands/apply#saved-plan-mode)
- [Cisco IOS XE provider v1.2.0 VLAN resource](https://github.com/CiscoDevNet/terraform-provider-iosxe/blob/v1.2.0/docs/resources/vlan.md)

</details>

---

## Z082

Refer to the exhibit. Terraform 1.9, CiscoDevNet/iosxe 1.2.0, and IOS XE 17.15. The transit link is up and the addresses, network types, authentication, and hello/dead timers agree on both routers. OSPF process 40 exists on the Terraform-managed router. The peer's illustrated running configuration belongs to a separate team and must stay unchanged. Both sides currently use a normal area type with differing area IDs.

```hcl
# r01.tf
resource "iosxe_interface_ospf" "transit" {
  type = "GigabitEthernet"
  name = "0/0/0"

  process_ids = [{
    id    = 40
    areas = [{ area_id = "1" }]
  }]
}
```

```text
! r02 running-config excerpt
interface GigabitEthernet0/0/0
 ip address 192.0.2.2 255.255.255.252
 ip ospf 20 area 0
```

Terraform converged, but the adjacent routers do not form an OSPF neighbor relationship. Which proposed change addresses the mismatch shown while preserving the local process assignment? (Choose one.)

A. Set the local process ID to 20 and keep the local area at 1.
B. Change the local area's `area_id` to `"0"`, keep local process 40, and verify the adjacency after the approved apply.
C. Set `cost = 20` on r01 and retain area 1 so it agrees with the peer's process number.
D. Keep the Terraform configuration and mark the routing check successful because the resource converged.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 1.2

Source: Original scenario based on the documented provider schema and OSPF packet checks.

- **A. Incorrect.** IOS XE process numbers identify local processes. The area mismatch would persist even with identical local process numbers.
- **B. Correct.** OSPF packets include an area ID, and both ends of this normal transit link must use the same area. The local resource can select area 0 without changing process 40 or editing the peer.
- **C. Incorrect.** Cost influences routing calculations. It does not correct the area ID in the OSPF packet header.
- **D. Incorrect.** Terraform convergence confirms the configured value, which is the wrong area for this link. Adjacency is separate operational evidence.

Official references

- [Cisco IOS XE provider v1.2.0 interface OSPF resource](https://github.com/CiscoDevNet/terraform-provider-iosxe/blob/v1.2.0/docs/resources/interface_ospf.md)
- [RFC 2328 §8.2, OSPF area checks on received packets](https://www.rfc-editor.org/rfc/rfc2328.html#section-8.2)

</details>

---

## Z118

Refer to the exhibit. Assume Terraform 1.9. A provider upgrade is the only configuration change. The existing VLAN is production-critical and replacement is not approved. Provider output is illustrative.

```console
$ git diff .terraform.lock.hcl
- version = "1.4.0"
+ version = "2.0.0"
$ terraform plan
  # example_vlan.voice must be replaced
-/+ resource "example_vlan" "voice" {
        vlan_id = 210
      ~ allocation_mode = "legacy" -> "managed" # forces replacement
    }
Plan: 1 to add, 0 to change, 1 to destroy.
```

What should the engineer do before approving the upgrade? (Choose one.)

A. Apply because the VLAN ID is unchanged.
B. Inspect the provider migration notes, schema and state, and reproduce the plan against a controlled fixture before approving a non-destructive path.
C. Delete the state entry and apply.
D. Use -auto-approve to bypass the replacement prompt.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 1.2

Source: [A038](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Incorrect.** A replacement can disrupt the VLAN despite equal displayed IDs.
- **B. Correct.** The changed provider contract is the variable to isolate; the destructive plan requires review.
- **C. Incorrect.** Removing state does not adopt or preserve the existing resource.
- **D. Incorrect.** Skipping approval does not change the planned actions.

Official reference: https://developer.hashicorp.com/terraform/language/files/dependency-lock

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z119

Refer to the exhibit. Assume Terraform 1.9. An ordinary sensitive variable is used in a provider resource attribute that is persisted in state. There is no write-only or ephemeral mechanism in this example.

```hcl
variable "api_secret" {
  type      = string
  sensitive = true
}
output "secret_copy" {
  value     = var.api_secret
  sensitive = true
}
```

The backend stores the root output. Which protection remains necessary? (Choose one.)

A. None; sensitive automatically encrypts state.
B. Only restrict access to the terminal output.
C. Restrict and encrypt backend state and its backups, because sensitive redacts displays rather than removing persisted values.
D. Set the output description to confidential.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 1.2

Source: [A040](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Incorrect.** The sensitive flag is not encryption.
- **B. Incorrect.** Terminal redaction leaves persisted values accessible to state readers.
- **C. Correct.** Backend security must protect state contents independently of presentation.
- **D. Incorrect.** A description supplies metadata, not a security control.

Official reference: https://developer.hashicorp.com/terraform/language/manage-sensitive-data

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z120

Refer to the exhibit. Assume Python 3.12. The ACL renderer must process distinct positive integer sequence numbers in ascending numeric order. The input uses JSON string keys.

```python
rules = {"100": "deny ip any any", "20": "permit ip 192.0.2.0 0.0.0.255 any", "5": "remark approved"}
for seq in sorted(rules):
    print(seq, rules[seq])
```

Which change produces the intended order without changing the dictionary's key types? (Choose one.)

A. sorted(rules, reverse=True)
B. sorted(rules.values())
C. sorted(int(x) for x in rules), with the original rules[seq] lookup unchanged
D. sorted(rules, key=int)

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 1.4

Source: [A049](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Incorrect.** Descending lexical order is not ascending numeric order.
- **B. Incorrect.** Sorting rule text loses the sequence keys.
- **C. Incorrect.** The loop would use integers against string keys and raise KeyError.
- **D. Correct.** The sort compares numeric values but returns the original string keys: 5, 20, 100.

Official reference: https://docs.python.org/3.12/howto/sorting.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z121

Refer to the exhibit. Assume Python 3.12. Each inventory snapshot must be isolated. No other code mutates the returned dictionaries.

```python
def snapshot(device, cache={}):
    cache[device] = "up"
    return cache

first = snapshot("r1")
second = snapshot("r2")
```

Which change prevents the second call from modifying the first snapshot? (Choose one.)

A. Use cache=None and initialize cache = {} inside the function when cache is None.
B. Change the default to dict() in the function signature.
C. Return cache after sorting its keys.
D. Assign second = first before calling snapshot.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 1.4

Source: [A076](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Correct.** A fresh dictionary is allocated for each defaulted call.
- **B. Incorrect.** Default expressions are evaluated once at definition time, including dict().
- **C. Incorrect.** Sorting does not remove the shared mutable object.
- **D. Incorrect.** Aliasing first cannot isolate the subsequent result.

Official reference: https://docs.python.org/3.12/tutorial/controlflow.html#default-argument-values

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z122

Refer to the exhibit. Assume A platform evaluation in a network engineering organization. Policy mandates exportable workflow definitions, per-user audit trails and operation without the vendor's hosted control plane. The requirements are mandatory, not weighted preferences.

```text
Option        Build time   Export   Per-user audit  Offline operation
Hosted GUI    1 day        No       No              No
Git + Python  5 days       Yes      Yes             Yes
Both support the required controller API.
```

Which recommendation follows the stated constraints? (Choose one.)

A. Choose the GUI because initial implementation is faster.
B. Choose Git + Python and include the additional implementation effort in the delivery plan.
C. Choose the GUI and assume exports can be added later.
D. Choose based solely on number of controller API calls.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 1.5

Source: [A083](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** It fails all three mandatory governance requirements.
- **B. Correct.** It satisfies the stated requirements; longer implementation is an explicit tradeoff.
- **C. Incorrect.** Unverified future capabilities do not meet current mandatory requirements.
- **D. Incorrect.** API call count does not establish portability or audit compliance.

Official reference: https://csrc.nist.gov/publications/detail/sp/800-218/final

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z133

Refer to the exhibit. Assume Terraform 1.9; the provider treats device_id changes as replacement. Existing instances use count and the list is reordered, with no membership change.

```hcl
variable "devices" {
  default = ["r2", "r1"]
}
resource "example_device" "router" {
  count     = length(var.devices)
  device_id = var.devices[count.index]
}
# Prior state: router[0]=r1, router[1]=r2
# example_device is a hypothetical provider resource.
```

Which design avoids future order-dependent addressing, after an explicit migration of existing state? (Choose one.)

A. Sort only the plan output.
B. Use for_each = toset(var.devices) and device_id = each.key.
C. Use count = 2 and retain positional indexing.
D. Remove state before every reorder.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 1.2

Source: [A039](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Incorrect.** Output formatting does not change instance identity.
- **B. Correct.** Stable keys identify each device independent of list order; migrate existing addresses first.
- **C. Incorrect.** Positional indices still bind different IDs.
- **D. Incorrect.** Removing state risks duplicate creation.

Official reference: https://developer.hashicorp.com/terraform/language/meta-arguments/for_each

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z134

Refer to the exhibit. Assume RESTCONF RFC 8040; strong ETags, If-Match and If-None-Match are supported. The client cached revision 7. It must avoid downloading an unchanged representation, not perform a write.

```http
GET /restconf/data/lab:system HTTP/1.1
If-None-Match: "7"
Accept: application/yang-data+json

HTTP/1.1 304 Not Modified
ETag: "7"
```

Which action is correct? (Choose one.)

A. Decode a new JSON response body.
B. Interpret 304 as a missing resource.
C. Reuse the cached representation for this resource and validator.
D. Send an unconditional PATCH.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 1.3

Source: [A044](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Incorrect.** 304 carries no content.
- **B. Incorrect.** 304 is a conditional retrieval result, not 404.
- **C. Correct.** The conditional GET establishes that the cached representation can be reused.
- **D. Incorrect.** A write is neither required nor authorized.

Official reference: https://www.rfc-editor.org/rfc/rfc9110.html#section-15.4.5

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z135

Refer to the exhibit. Assume RESTCONF RFC 8040. The request replaces a list entry. The model declares id as the list key. The server receives the following PUT; there is no authorization to rename the entry.

```http
PUT /restconf/data/lab:vlans/vlan=40 HTTP/1.1
Content-Type: application/yang-data+json

{"lab:vlan":[{"id":41,"name":"VOICE"}]}
```

What must be corrected before replacement? (Choose one.)

A. Use id 40 in the representation to match the addressed list entry.
B. Remove id because PUT ignores list keys.
C. Use id 41 and rely on PUT to rename the key.
D. Change the content type to text/plain.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 1.3

Source: [A045](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Correct.** The key in the body must match the key in the target URI.
- **B. Incorrect.** A list entry representation must include its key.
- **C. Incorrect.** PUT does not change an existing resource's key.
- **D. Incorrect.** A different media type does not repair the mismatch.

Official reference: https://www.rfc-editor.org/rfc/rfc8040.html#section-4.5

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z136

Refer to the exhibit. Assume Python 3.12. Two IPv6 interface addresses must be compared by their network prefix, not by their text or host identifier.

```python
from ipaddress import ip_interface
a = ip_interface("2001:db8:1::a/64")
b = ip_interface("2001:0db8:0001::b/64")
print(a.ip == b.ip, a.network == b.network)
```

What is printed? (Choose one.)

A. True True
B. True False
C. False False
D. False True

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 1.4

Source: [A046](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Incorrect.** The host identifiers differ.
- **B. Incorrect.** The network prefixes are equal.
- **C. Incorrect.** The different spellings do not make the networks unequal.
- **D. Correct.** The hosts differ but the normalized /64 prefixes match.

Official reference: https://docs.python.org/3.12/library/ipaddress.html#interface-objects

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z137

Refer to the exhibit. Assume Python 3.12. The goal is to test intended command generation without opening any connection or using global device state.

```python
def deploy(conn, desired):
    observed = conn.get_vlan_ids()
    for vid in sorted(set(desired) - set(observed)):
        conn.send_config(f"vlan {vid}")
```

Which refactor best separates intent from transport? (Choose one.)

A. Move conn into a module-level variable.
B. Define plan(desired, observed) returning a list of commands; let deploy retrieve state and execute that list.
C. Mock print while leaving all network calls in plan.
D. Cache conn.get_vlan_ids() globally.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 1.4

Source: [A048](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Incorrect.** Global transport remains a dependency.
- **B. Correct.** The pure calculation is independently testable using fixtures.
- **C. Incorrect.** Mocking print does not remove I/O.
- **D. Incorrect.** Global caching introduces hidden state.

Official reference: https://docs.python.org/3.12/library/unittest.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z138

Refer to the exhibit. Assume Python 3.12; the API contract requires following opaque next links on the already validated origin. The server returns the same cursor due to a defect.

```json
{"pages":[{"url":"/devices?cursor=1","next":"/devices?cursor=2"},{"url":"/devices?cursor=2","next":"/devices?cursor=2"}]}
```

Which two safeguards are required to avoid treating this discovery as complete? (Choose two.)

A. Track canonical requested URLs and reject a repeated next URL.
B. Stop after page 2 and declare complete.
C. Increment the opaque cursor numerically.
D. Set a maximum page budget and mark any exhausted or cyclic collection incomplete.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A, D** · Objectives 1.6

Source: [A054](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Correct.** The repeated continuation is a cycle.
- **B. Incorrect.** A non-null continuation indicates incomplete data.
- **C. Incorrect.** The opaque cursor is not client-owned arithmetic.
- **D. Correct.** A hard budget bounds loops even with endlessly unique links.

Official reference: https://www.rfc-editor.org/rfc/rfc8288.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z139

Refer to the exhibit. Assume ansible-core 2.17. An IOS XE task changes an interface description, then an ordinary validation task fails and enters rescue. No rollback task is defined elsewhere.

```yaml
- block:
    - cisco.ios.ios_config:
        parents: interface GigabitEthernet1
        lines: [description NEW]
    - ansible.builtin.fail:
        msg: postcheck failed
  rescue:
    - ansible.builtin.debug:
        msg: recovery required
```

What is true after the rescue completes? (Choose one.)

A. The description is automatically reverted.
B. The successful rescue automatically restores the previous running configuration.
C. The applied description can remain; explicit recovery using prior state is required.
D. Ansible reboots the device to recover.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 1.1

Source: [A062](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** Blocks do not provide configuration transactions.
- **B. Incorrect.** A successful rescue affects control flow, not remote rollback.
- **C. Correct.** No task restores the prior description.
- **D. Incorrect.** No reboot task exists.

Official reference: https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_blocks.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z140

Refer to the exhibit. Assume Terraform 1.9. An existing managed object is moved into a child module without changing its remote identity or arguments. The provider and resource type are unchanged.

```hcl
# Old address: example_vlan.voice
# New address: module.campus.example_vlan.voice
# example_vlan is a hypothetical resource.
moved {
  from = example_vlan.voice
  to   = module.campus.example_vlan.voice
}
```

What is the intended effect? (Choose one.)

A. Rename the provider plugin.
B. Change the remote VLAN ID.
C. Import a second copy of the remote object.
D. Tell Terraform to associate the existing state binding with the new configuration address.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 1.2

Source: [A067](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** Providers are not renamed by moved blocks.
- **B. Incorrect.** The declaration changes an address, not the remote arguments.
- **C. Incorrect.** It is not an import of another object.
- **D. Correct.** Terraform recognizes the refactoring and can avoid address-driven destruction and recreation.

Official reference: https://developer.hashicorp.com/terraform/language/modules/develop/refactoring

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z141

Refer to the exhibit. Assume RESTCONF RFC 8040. A failed update must be diagnosed without logging Authorization headers or sensitive request bodies.

```json
{"ietf-restconf:errors":{"error":[{"error-type":"application","error-tag":"invalid-value","error-path":"/lab:interfaces/interface[name='eth0']/mtu"}]}}
```

Which record is most useful and consistent with the restriction? (Choose one.)

A. HTTP status, sanitized error-tag and error-path, and request correlation ID.
B. Only the response byte length.
C. The complete request including Authorization.
D. Only the fact that JSON parsing succeeded.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 1.3

Source: [A074](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Correct.** Preserves the protocol-specific validation location and correlation without credentials.
- **B. Incorrect.** Length does not identify the error.
- **C. Incorrect.** Logs a secret.
- **D. Incorrect.** Valid JSON is not evidence of success.

Official reference: https://www.rfc-editor.org/rfc/rfc8040.html#section-7.1

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z142

Refer to the exhibit. Assume Python 3.12. Futures are mapped to device IDs. A result can be cancelled, raise a TimeoutError from the worker, or return a record. Every target must receive a separate status.

```python
from concurrent.futures import as_completed
for f in as_completed(jobs):
    i = jobs[f]
    if f.cancelled():
        status[i] = "cancelled"
    else:
        try:
            status[i] = f.result()
        except TimeoutError:
            status[i] = "unknown"
```

A worker for ID 17 raises TimeoutError and ID 29 is cancelled before execution. What is recorded? (Choose one.)

A. Both are successful because as_completed yielded them.
B. 17: unknown; 29: cancelled.
C. 17: cancelled; 29: unknown.
D. Neither is recorded.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 1.4

Source: [A078](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** Completion does not mean success.
- **B. Correct.** The worker exception is re-raised by result(); cancellation is checked separately.
- **C. Incorrect.** The identities are not exchanged.
- **D. Incorrect.** Both paths explicitly record a status.

Official reference: https://docs.python.org/3.12/library/concurrent.futures.html#future-objects

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z143

Refer to the exhibit. Assume Python 3.12. Inventory IDs are unique, but router IDs may be misconfigured. Both records must remain available for diagnosis.

```json
[{"id":17,"router_id":"192.0.2.1"},{"id":29,"router_id":"192.0.2.1"}]
```

Which two actions preserve evidence and detect the routing identity conflict? (Choose two.)

A. Key device records by router_id and keep the last one.
B. Drop both records without reporting.
C. Index the devices by stable id.
D. Group router_id values and flag groups containing more than one distinct device ID.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C, D** · Objectives 1.4

Source: [A079](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** One record is silently overwritten.
- **B. Incorrect.** Evidence is lost.
- **C. Correct.** Unique asset keys preserve both records.
- **D. Correct.** The grouping detects duplicate routing identities explicitly.

Official reference: https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z144

Refer to the exhibit. Assume A network automation service has two identities. The policy requires continuous discovery and separate approval of every proposed write. Both services can use independent scoped credentials.

```yaml
detector:
  permissions: [read]
  output: drift_event
remediator:
  permissions: [read, write]
  input: approved_change
policy:
  unattended_writes: false
```

Which flow satisfies the policy? (Choose one.)

A. Give the detector the remediator token and apply fixes on every event.
B. Allow the event payload to grant write scope.
C. Disable discovery until change approval exists.
D. Create a proposed plan from the drift event, require approval of its target and intent, then invoke the scoped remediator.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 1.5

Source: [A081](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** Violates separation and unattended-write policy.
- **B. Incorrect.** Untrusted event data cannot grant authorization.
- **C. Incorrect.** Read-only detection is already permitted.
- **D. Correct.** Separates detection, approval and execution.

Official reference: https://csrc.nist.gov/publications/detail/sp/800-53/rev-5/final

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z145

Refer to the exhibit. Assume Requests 2.32.3. A client is authorized to communicate with the controller only over HTTPS. Redirects are disabled pending explicit validation.

```http
HTTP/1.1 307 Temporary Redirect
Location: http://controller.example.net/api/v1/devices
Content-Length: 0
```

What should the client do? (Choose one.)

A. Reject the scheme downgrade and investigate the documented HTTPS endpoint.
B. Follow because hostname matches.
C. Follow because 307 preserves the method.
D. Follow without credentials and accept the response as authenticated inventory.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 1.6

Source: [A088](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Correct.** The scheme is part of the security boundary.
- **B. Incorrect.** Matching hostname does not provide TLS.
- **C. Incorrect.** Method preservation does not authorize a downgrade.
- **D. Incorrect.** Plain HTTP lacks the required authenticated transport.

Official reference: https://www.rfc-editor.org/rfc/rfc9110.html#section-4.2.2

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z146

Refer to the exhibit. Assume ansible-core 2.17. The play targets two IOS XE devices. The task is delegated to the controller and uses default variable resolution. No delegation-specific facts are needed.

```yaml
- hosts: routers
  gather_facts: false
  tasks:
    - ansible.builtin.debug:
        msg: "{{ inventory_hostname }}"
      delegate_to: localhost
```

Which identity does inventory_hostname represent? (Choose one.)

A. localhost for both invocations.
B. The original inventory host for each invocation.
C. The first router for every invocation.
D. The controller operating-system hostname.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 1.1

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Delegation does not replace inventory_hostname.
- **B. Correct.** The magic variable identifies the current play host.
- **C. Incorrect.** Each host has its own value.
- **D. Incorrect.** It is not a discovered OS hostname.

Official reference: https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_delegation.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z147

Refer to the exhibit. Assume Terraform 1.9; the hypothetical provider defines the interface resource as shown. No dependencies other than the expression are involved.

```hcl
resource "example_vlan" "voice" {
  vlan_id = 40
}
resource "example_port" "access" {
  vlan_id = example_vlan.voice.vlan_id
}
```

What establishes the ordering constraint? (Choose one.)

A. Alphabetical ordering of resource labels.
B. The provider type prefix example.
C. The resource attribute reference creates an implicit dependency.
D. The file order alone.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 1.2

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Labels are not execution order.
- **B. Incorrect.** Provider namespace does not order these objects.
- **C. Correct.** Terraform infers a graph edge from the expression.
- **D. Incorrect.** Declaration order is not the dependency graph.

Official reference: https://developer.hashicorp.com/terraform/language/expressions/references#named-values-and-dependencies

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z148

Refer to the exhibit. Assume RESTCONF RFC 8040. The server supports the depth query parameter. The target is an existing modeled container, and only immediate child nodes are required.

```http
GET /restconf/data/lab:system?depth=2 HTTP/1.1
Accept: application/yang-data+json
```

What does depth=2 request? (Choose one.)

A. Two matching resources per page.
B. Two bytes of each value.
C. Only configuration nodes, regardless of model.
D. The target node plus its immediate child nodes, limited by subtree depth.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 1.3

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Depth is not pagination.
- **B. Incorrect.** It is not a value-length parameter.
- **C. Incorrect.** Content controls config versus state.
- **D. Correct.** The target is depth 1 and immediate children depth 2.

Official reference: https://www.rfc-editor.org/rfc/rfc8040.html#section-4.8.2

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z149

Refer to the exhibit. Assume Python 3.12. Interface status observations are keyed by stable ID. The desired set contains IDs 17 and 29. A missing observation must not count as down.

```python
desired = {17, 29}
observed = {17: "down", 31: "up"}
missing = desired - observed.keys()
down = {i for i in desired & observed.keys() if observed[i] == "down"}
```

Which values result? (Choose one.)

A. missing={29}; down={17}
B. missing={17,29}; down={17}
C. missing={31}; down={17,29}
D. missing=set(); down={17,31}

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 1.4

Source: Original scenario; not a legacy conversion.

- **A. Correct.** Only 29 lacks evidence and only 17 has a measured down value.
- **B. Incorrect.** 17 is present.
- **C. Incorrect.** 31 is not desired and 29 has no down observation.
- **D. Incorrect.** 29 is missing and 31 is outside scope.

Official reference: https://docs.python.org/3.12/library/stdtypes.html#set-types-set-frozenset

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z150

Refer to the exhibit. Assume HTTP RFC 9110 and an API supporting asynchronous export jobs. The documented Location is the status resource. Polling returned the following response, whose job-state field is authoritative.

```http
HTTP/1.1 200 OK
Content-Type: application/json

{"jobId":"export-17","state":"FAILED","error":"snapshot unavailable"}
```

How must the client report this outcome? (Choose one.)

A. Export successful because HTTP 200.
B. Status retrieval succeeded, but the export job failed.
C. Job still running because the error is a string.
D. Reissue the export POST automatically until HTTP 200.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 1.6

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** HTTP success applies to the status retrieval, not the job outcome.
- **B. Correct.** The status resource explicitly reports a failed export.
- **C. Incorrect.** FAILED is terminal under the stated contract.
- **D. Incorrect.** A successful status retrieval does not authorize repeating the creation.

Official reference: https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.1

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---
