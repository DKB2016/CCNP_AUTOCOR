# Bank Z — exhibit-driven assessment pilot

Exhibit-driven AUTOCOR practice with illustrative inputs and output. Use the versions and assumptions in each question. [Open the answer key](network-automation-z-key.md) after answering.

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

## Z031

Refer to the exhibit. A collector in a Linux Docker Engine 27 environment must reach an HTTP gateway. Assume Docker Compose v2.32, the implicit default network, NGINX listening on port 80, and no custom DNS or host-gateway mapping. The host has other clients that still need the published port.

```yaml
# compose.yaml
services:
  gateway:
    image: nginx:1.27-alpine
    ports:
      - "8080:80"
  collector:
    image: curlimages/curl:8.11.1
    entrypoint: ["sleep", "3600"]
```

Which URL should `docker compose exec collector curl` request over the Compose network? (Choose one.)

A. `http://localhost:8080/`
B. `http://gateway:8080/`
C. `http://localhost:80/`
D. `http://gateway:80/`

## Z032

Refer to the exhibit. The gateway exports a decoded interface sample from the fictional YANG 1.1 module shown below. Its RFC 7951 validator must preserve the exact `rx-octets` value 9007199254740993 and encode `if-index` 12 according to its type. The object is a top-level module-qualified `port-sample`.

```yang
module link-stats {
  yang-version 1.1;
  namespace "urn:example:link-stats";
  prefix ls;
  container port-sample {
    config false;
    leaf if-index { type uint32; }
    leaf rx-octets { type uint64; }
  }
}
```

Which pair of JSON member values can the gateway emit inside that object? (Choose one.)

A. `"if-index": "12", "rx-octets": "9007199254740993"`
B. `"if-index": 12, "rx-octets": "9007199254740993"`
C. `"if-index": 12, "rx-octets": 9007199254740993`
D. `"if-index": "12", "rx-octets": 9007199254740993`

## Z033

Refer to the exhibit. A reviewer wants to commit the VLAN intent separately and keep the incident note on disk for later edits. Assume Git 2.43, a non-unborn branch, both files tracked in `HEAD`, and the following illustrative short status immediately after staging both edits.

```console
$ git status --short
M  intent/vlans.yml
M  notes/incident.md
```

Which command leaves only `intent/vlans.yml` staged while retaining the incident note edits? (Choose one.)

A. `git restore --worktree -- notes/incident.md`
B. `git reset --mixed HEAD`
C. `git restore --staged -- notes/incident.md`
D. `git restore --source=HEAD --staged --worktree -- notes/incident.md`

## Z034

Refer to the exhibit. Two pipelines in one GitLab 17.11 project can deploy to the same router at the same time. Assume every writer uses this job in the same project, with a canonical `TARGET_DEVICE` ID and a plan tied to the pre-state digest. Different device deployments should be able to overlap.

```yaml
# .gitlab-ci.yml excerpt
deploy:
  stage: deploy
  parallel:
    matrix:
      - TARGET_DEVICE: [edge01, edge02]
  script:
    - ./deploy-device "$TARGET_DEVICE" "plans/$TARGET_DEVICE.json"
```

Which two changes together prevent overlapping writes to one device and reject a plan that became stale while waiting? (Choose two.)

A. Set job-level `resource_group: "router-$TARGET_DEVICE"` on the deploy job.
B. Set `interruptible: false` on every matrix instance.
C. Refresh and verify the plan's pre-state digest in the deploy script before applying, after the job acquires its resource group.
D. Verify the live digest in a separate earlier job and pass along its result.
E. Add a single resource group called `routers` for every device deployment.

## Z035

Refer to the exhibit. A collector uses OpenConfig gNMI 0.10.0. It opens a `STREAM` subscription with `updates_only` omitted and a `SAMPLE` interval of 10 seconds. The illustrative protobuf text below shows two distinct SubscribeResponse messages for one fixed interface.

```text
# SubscribeResponse 1
update {
  timestamp: 1760000000000000000
  update {
    path {
      elem { name: "interfaces" }
      elem {
        name: "interface"
        key { key: "name" value: "Ethernet1" }
      }
      elem { name: "state" }
      elem { name: "counters" }
      elem { name: "out-octets" }
    }
    val { uint_val: 4000000 }
  }
}

# SubscribeResponse 2
sync_response: true
```

Which behavior should the collector implement when it receives the marker? (Choose one.)

A. Compute a zero rate, using the marker as a second sample with the same value.
B. Mark initial synchronization complete, keep the stream open, and wait for a second timestamped counter update to compute the rate.
C. Mark the subscriber permanently current and stop checking the age of its latest sample.
D. Close the RPC and create a new subscription for every subsequent sample.

## Z036

Refer to the exhibit. An inventory worker connects to a controller with Python 3.12 and OpenSSL 3.0. The private CA is trusted, the certificate is time-valid and otherwise valid for TLS server use, and DNS resolves the requested hostname. The exhibit combines the worker's connection code and a certificate inspection excerpt.

```python
# inventory_transport.py
import socket
import ssl

host = "inventory.example.net"
context = ssl.create_default_context(cafile="/etc/pki/company-ca.pem")
with socket.create_connection((host, 443), timeout=5) as tcp:
    with context.wrap_socket(tcp, server_hostname=host):
        print("TLS established")
```

```text
X509v3 Subject Alternative Name:
    DNS:provisioning.example.net
```

Which result should the worker expect? (Choose one.)

A. The connection succeeds because the CA chain alone authenticates the requested hostname.
B. The connection succeeds if the two DNS names resolve to the same IP address.
C. The connection succeeds if the certificate common name is `inventory.example.net`, even with the displayed DNS SAN.
D. The handshake raises `ssl.SSLCertVerificationError` because the leaf does not identify `inventory.example.net`.

## Z037

Refer to the exhibit. A Python 3.12 postcheck consumes normalized Genie snapshots containing only the IPv4 prefixes of one routing table. The change request allows withdrawal of the listed test prefix and allows new routes. Every other pre-change prefix must remain.

```python
before = {"10.10.0.0/24", "10.20.0.0/24", "10.99.0.0/24"}
after = {"10.10.0.0/24", "10.30.0.0/24"}
approved_withdrawals = {"10.99.0.0/24"}
```

Which gate enforces the policy and fails on the displayed post-state? (Choose one.)

A. `assert (before - approved_withdrawals) <= after`
B. `assert len(after) >= len(before - approved_withdrawals)`
C. `assert after <= (before - approved_withdrawals)`
D. `assert after ^ before == approved_withdrawals`

## Z038

Refer to the exhibit. A webhook adapter runs Python 3.12 and uses a durable incident queue. Its fictional sender treats HTTP 202 as final and retries on timeout or 503. The receiver's documented contract permits duplicate deliveries and requires that each verified event reach the worker after a process crash. The exhibit is an illustrative trace.

```text
14:03:07.011 verify_signature event=evt-480 result=ok
14:03:07.012 http_response event=evt-480 status=202
14:03:07.013 worker_buffer event=evt-480 store=memory
14:03:07.014 receiver process exited
14:03:14.000 receiver restarted durable_queue_depth=0
```

Which change closes the loss window and lets the sender stop retrying after durable acceptance? (Choose one.)

A. Return 202 as soon as the signature verifies and shorten the in-memory worker queue.
B. Wait for the background thread to read the event into memory, then return 202.
C. Commit the verified event to the durable queue before returning 202. Use the event ID to recognize already-committed deliveries and return a retryable failure when durable acceptance fails.
D. Return 503 after successful worker processing to make the sender store the event again.

## Z039

Refer to the exhibit. An isolated build runner uses Python 3.12 and pip 24.3 to install approved artifacts for an inventory tool. The requirements below are the complete set for this runner. Assume the first artifact matches its approved SHA-256, `certifi` is available for the selected version, and the illustrated digest is a stand-in for a real approved digest.

```text
# requirements.txt
idna==3.10 --hash=sha256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
certifi==2024.8.30

# runner command
python -m pip install --require-hashes -r requirements.txt
```

Which change meets the integrity requirement and lets the installation proceed? (Choose one.)

A. Drop `--require-hashes` while leaving the hash on `idna`.
B. Add a SHA-256 hash for the approved `certifi` distribution and keep both requirements pinned and hash-checked.
C. Replace the `certifi` requirement with `certifi>=2024.8.30` and put its version in a build log.
D. Use `--no-deps` while keeping the explicit unhashed `certifi` requirement.

## Z040

Refer to the exhibit. A Python 3.12 collector displays decimal megabits per second for an egress interface. The fixture contains two RFC 2863 `ifHCOutOctets` readings for one interface, with source timestamps in nanoseconds. Assume neither rollover nor discontinuity occurred and both readings are valid.

```python
first = {"ts_ns": 1760000000000000000, "ifHCOutOctets": 900000000}
second = {"ts_ns": 1760000010000000000, "ifHCOutOctets": 1025000000}
```

Which calculation and display value should the release check expect? (Choose one.)

A. Divide the octet delta by elapsed seconds and display `12.5 Mb/s`.
B. Convert the octet delta to bits but divide by the raw nanosecond delta, displaying `0.0000001 Mb/s`.
C. Use the second counter reading, convert to bits, divide by elapsed seconds and display `820 Mb/s`.
D. Convert the octet delta to bits, divide by elapsed seconds and by 1,000,000, and display `100 Mb/s`.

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

## Z049

Refer to the exhibit. Git 2.43. Clean working tree; feature has three commits not present on main, with no merge conflicts. The team wants one reviewed commit on main without recording the feature branch as a merge parent.

```text
$ git switch main
$ git log --oneline --graph --all
* c3c3333 (feature) fix VLAN schema
* b2b2222 add VLAN validation
* a1a1111 add VLAN intent
* 1111111 (HEAD -> main) baseline
```

Which operation produces the desired history? (Choose one.)

A. git merge --no-ff feature

B. git cherry-pick a1a1111 b2b2222 c3c3333

C. git merge --squash feature; review the staged diff, then git commit

D. git merge --ff-only feature

## Z050

Refer to the exhibit. Git 2.43. The fix commit is independent of the preceding development changes and applies cleanly to release. Both branches have a common baseline. The current branch is release with a clean tree.

```text
$ git log --oneline development
f00d123 fix inventory timeout
ab12000 add experimental controller
e120000 baseline
$ git log --oneline release
c120000 release metadata
e120000 baseline
```

Which action brings only the timeout fix onto release as a new commit? (Choose one.)

A. git merge development

B. git reset --hard development

C. git checkout development

D. git cherry-pick f00d123

## Z051

Refer to the exhibit. Git 2.43. Local feature branch, no push and no uncommitted changes. The last commit modifies only vlans.yml. The engineer wants to amend the contents before creating a replacement commit, retaining the changes staged.

```text
$ git log --oneline -2
a120001 (HEAD -> vlan-intent) add VLAN 210
a120000 baseline
$ git status --short
# no output
$ git show --stat HEAD
 vlans.yml | 2 ++
```

Which command moves HEAD to the baseline while leaving the last commit's changes staged? (Choose one.)

A. git reset --soft HEAD~1

B. git reset --mixed HEAD~1

C. git reset --hard HEAD~1

D. git revert --no-edit HEAD

## Z052

Refer to the exhibit. Git 2.43. Main has already been pushed and colleagues have based work on it. The tip introduces an incorrect VLAN intent. No later commit depends on that change. The team prohibits rewriting shared history.

```text
$ git log --oneline -2
b120001 (HEAD -> main, origin/main) change voice VLAN to 999
b120000 approved voice VLAN 30
$ git status --short
# no output
```

Which action restores the prior intent while preserving the shared commit history? (Choose one.)

A. git reset --hard HEAD~1; git push --force

B. git reset --soft HEAD~1; git push

C. git revert --no-edit b120001; review and push the new commit

D. git checkout b120000; git push origin main

## Z053

Refer to the exhibit. Docker Compose v2.30. The API exits if Redis is not ready at startup. Both services use the default Compose network. Redis can take several seconds to accept commands; the redis image includes redis-cli.

```yaml
services:
  cache:
    image: redis:7.4-alpine
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 2s
      timeout: 1s
      retries: 15
  api:
    image: lab-api:1.0
    environment:
      REDIS_HOST: cache
    depends_on:
      - cache
```

Which replacement of the API depends_on field requires Compose to wait for the cache health check before starting the API? (Choose one.)

A. depends_on: {cache: {condition: service_started}}

B. depends_on: {cache: {condition: service_healthy}}

C. depends_on: {cache: {condition: service_completed_successfully}}

D. Remove depends_on and add restart: unless-stopped to cache.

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

## Z083

Refer to the exhibit. Git 2.43 uses default merge settings. The release policy requires a two-parent integration commit even when the branch can fast-forward. The worktree is clean.

```console
$ git log --all --graph --oneline --decorate
* 7c0a221 (feature) Add VLAN validation
* 8f2b123 Add VLAN intent
* 9a3c456 (HEAD -> main) Baseline
```

Which command integrates both feature commits and satisfies the policy? (Choose one.)

A. `git merge --ff-only feature`
B. `git merge --no-ff feature`
C. `git merge --squash feature && git commit -m integration`
D. `git reset --hard feature`

## Z084

Refer to the exhibit. Git 2.43 is backporting a single approved ACL fix. The engineer has edited the conflicted file to the desired resolution but has not staged it. No other files are modified.

```console
$ git status --short
UU templates/acl.j2
$ git status
You are currently cherry-picking commit 7c0a221.
  (fix conflicts and run "git cherry-pick --continue")
```

Which sequence records the resolved backport and completes the existing operation? (Choose one.)

A. `git cherry-pick --skip`
B. `git cherry-pick --abort`
C. `git add templates/acl.j2 && git cherry-pick --continue`
D. `git checkout --theirs templates/acl.j2 && git add templates/acl.j2 && git cherry-pick --continue`

## Z085

Refer to the exhibit. Docker Engine 27 and Compose v2 run a renderer. The image contains /app/templates/base.j2. The host directory ./overrides exists but is empty. The renderer must retain the image templates and read optional overrides from /app/overrides.

```yaml
services:
  renderer:
    image: local/renderer:1.0
    volumes:
      - ./overrides:/app/templates:ro
```

```console
$ docker compose run --rm renderer ls -A /app/templates
```

The illustrated command produces no entries. Which change meets the requirement? (Choose one.)

A. Remove the :ro suffix.
B. Add a depends_on entry for the renderer.
C. Rebuild the image with the same template files and retain the mount.
D. Change the mount target to /app/overrides and recreate the container.

## Z086

Refer to the exhibit. Docker Engine 27 builds an image from python:3.12-slim. collector.py is a long-running foreground service with no daemonization. It starts successfully when run directly. The container must remain running while the collector runs and expose its exit status.

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY collector.py .
CMD ["sh", "-c", "python collector.py &"]
```

Which replacement CMD meets the requirement? (Choose one.)

A. `CMD ["python", "collector.py"]`
B. `CMD ["sh", "-c", "python collector.py & exit 0"]`
C. `CMD ["sh", "-c", "python collector.py & sleep 5"]`
D. `CMD ["sh", "-c", "python collector.py & tail -f /dev/null"]`

## Z087

Refer to the exhibit. Compose v2 runs two independent projects on one Docker Engine. An administrator has already created the bridge network shared-telemetry. Only the collector and dashboard should join it; each project's other services must remain on its default network.

```yaml
# collector project's compose.yaml
services:
  collector:
    image: local/collector:1.0
  database:
    image: postgres:16
# dashboard project has dashboard and cache services
```

Which configuration strategy satisfies the requirement? (Choose one.)

A. Declare a nonexternal network called shared-telemetry in both projects and attach every service.
B. In both projects declare a network with external: true and name: shared-telemetry; attach only collector or dashboard to it in addition to default.
C. Publish all service ports on the host and leave both projects on their default networks.
D. Set network_mode: host on both projects' services.

## Z088

Refer to the exhibit. A YANG 1.1 validator checks a complete configuration datastore encoded according to RFC 7951. No other constraints or defaults apply. The presence container is explicitly instantiated.

```yang
module edge-intent {
  yang-version 1.1;
  namespace "urn:example:edge-intent";
  prefix ei;
  container routing {
    presence "Enable routing";
    leaf router-id {
      type string;
      mandatory true;
    }
  }
}
```

```json
{"edge-intent:routing": {}}
```

Which change preserves the enabled routing intent and passes the shown schema? (Choose one.)

A. Replace the empty object with null.
B. Remove the routing container.
C. Add "router-id": "192.0.2.1" inside the routing object.
D. Add "ei:router-id": "192.0.2.1" at the JSON root.

## Z089

Refer to the exhibit. Git 2.43. The release branch and main are public. The selected fix applies without conflicts. The release audit requires the original commit ID in the new commit message, without merging unrelated main changes.

```console
$ git switch release/17.15
$ git log main -1 --oneline
8f1a2b3 Fix VLAN validation
```

Which command meets the audit requirement? (Choose one.)

A. git cherry-pick -x 8f1a2b3
B. git cherry-pick --no-commit 8f1a2b3
C. git merge main
D. git cherry-pick --signoff 8f1a2b3

## Z090

Refer to the exhibit. GitLab 17.x. The project has only the two eligible project runners shown below; both are online, accept this unprotected branch, and have free capacity. The job requires both tags because it needs the RHEL network environment.

```text
Job tags: [rhel9, network]
Runner A tags: [rhel9, docker]
Runner B tags: [network, ubuntu]
Job status: pending (no matching runner)
```

Which change allows the job to run while preserving the environment requirement? (Choose one.)

A. Increase the pip timeout.
B. Remove the network tag from the job.
C. Register an eligible RHEL 9 runner with network access and both required tags.
D. Set allow_failure: true.

## Z091

Refer to the exhibit. Docker Compose v2, Linux Docker Engine 27, bridge networks. No host networking or proxy is configured. The worker needs external connectivity; the database must have only the isolated network.

```yaml
services:
  worker:
    image: example/worker:1
    networks: [backend, uplink]
  db:
    image: postgres:16
    networks: [backend]
networks:
  backend:
    internal: true
  uplink: {}
```

Which connectivity conclusion follows from the network configuration? (Choose one.)

A. Neither service can communicate with the other.
B. The database gains external connectivity because the worker has two networks.
C. The worker loses external connectivity on every network.
D. The worker can reach the database over backend and can use uplink for external connectivity.

## Z092

Refer to the exhibit. YANG 1.1, RFC 7951 JSON. A complete configuration datastore is validated against the following module. The operator wants DHCP only.

```yang
module edge-address {
  yang-version 1.1;
  namespace "urn:example:edge-address";
  prefix ea;
  container interface {
    choice addressing {
      mandatory true;
      case dynamic {
        leaf dhcp { type empty; }
      }
      case fixed {
        leaf static-ip { type string; }
      }
    }
  }
}
```

Which JSON instance satisfies the schema and the operator's intent? (Choose one.)

A. {"edge-address:interface":{"dhcp":[null],"static-ip":"192.0.2.10"}}
B. {"edge-address:interface":{"dhcp":[null]}}
C. {"edge-address:interface":{}}
D. {"edge-address:interface":{"static-ip":"192.0.2.10"}}

## Z093

Refer to the exhibit. Git 2.43. A merge conflict has been resolved and staged. Before committing, the reviewer needs to inspect the exact staged change relative to the current branch tip.

```console
$ git status --short
M  inventory.yml
$ git diff
$ git diff --name-only
```

Which command displays the staged patch? (Choose one.)

A. git diff --cached
B. git diff HEAD --name-only
C. git diff --check
D. git status --short


## Z094

Refer to the exhibit. Git 2.43. The working tree is clean. An engineer must inspect the old release without moving the main branch or creating a new branch.

```console
$ git branch --show-current
main
$ git tag --list
v1.0
v2.0
```

Which command meets the requirement? (Choose one.)

A. git reset --hard v1.0
B. git switch --detach v1.0
C. git switch -c audit v1.0
D. git revert v1.0


## Z095

Refer to the exhibit. Git 2.43. All commits are published on main. The rollback was erroneous and the original change must be restored without rewriting history. Assume no conflicts.

```console
$ git log -3 --oneline
c3c3c3c Update documentation
b2b2b2b Revert VLAN audit
 a1a1a1a Add VLAN audit
```

Which command restores the change while retaining the documentation commit? (Choose one.)

A. git reset --hard a1a1a1a
B. git revert a1a1a1a
C. git revert b2b2b2b
D. git checkout a1a1a1a


## Z096

Refer to the exhibit. YAML 1.2.2 and RFC 7951. An intent converter must reject ambiguous input before converting it to JSON. The two values below represent competing VLAN requests.

```yaml
interface:
  name: Ethernet1/1
  vlan: 120
  vlan: 220
```

Which preprocessing policy preserves the integrity of the intent? (Choose one.)

A. Always keep the first value.
B. Always keep the last value.
C. Convert both values into an array automatically.
D. Reject duplicate mapping keys before schema validation.


## Z097

Refer to the exhibit. YANG 1.1 and RFC 7951. The operator needs two VLAN records with the same VLAN ID at different sites. Validate the complete configuration against this module.

```yang
module site-vlan {
  yang-version 1.1;
  namespace "urn:example:site-vlan";
  prefix sv;
  list vlan {
    key "site id";
    leaf site { type string; }
    leaf id { type uint16; }
  }
}
```

Which pair of list entries is valid and meets the requirement? (Choose one.)

A. {"site":"east","id":120}, {"site":"west","id":120}
B. {"site":"east","id":120}, {"site":"east","id":120}
C. {"site":"east","id":120}, {"id":120}
D. {"site":"east","id":120}, {"site":"west","id":"120"}


## Z098

Refer to the exhibit. GitLab 17.x and Python 3.12. A job previously succeeded on a reused environment but fails on a fresh runner. The approved package index contains all required dependencies.

```yaml
test:
  image: python:3.12
  script:
    - python -c 'import yaml'
    - python validate.py
```

Which change makes the dependency contract explicit? (Choose one.)

A. Retry the job until it lands on a warm runner.
B. Add a reviewed requirements file containing PyYAML and install it before validation.
C. Set allow_failure: true.
D. Cache the previous job log.

## Z099

Refer to the exhibit. Assume Git 2.43. The branch is private, initially clean, and the last commit modified only inventory.yml. The engineer wants to undo the commit while keeping its changes unstaged.

```console
$ git log -2 --oneline
b123456 Update inventory
a123456 Baseline
$ git status --short
```

Which command meets the requirement? (Choose one.)

A. git reset --soft HEAD~1
B. git reset --mixed HEAD~1
C. git reset --hard HEAD~1
D. git revert HEAD

## Z100

Refer to the exhibit. Assume Git 2.43. The index contains the reviewed VLAN change; a later unstaged edit is unwanted. No other files need modification.

```console
$ git status --short
MM vlans.yml
$ git diff --cached -- vlans.yml
-  name: OLD
+  name: USERS
$ git diff -- vlans.yml
-  name: USERS
+  name: TEMP
```

Which command restores the reviewed working-tree version without changing the index? (Choose one.)

A. git checkout HEAD -- vlans.yml
B. git reset HEAD -- vlans.yml
C. git checkout -- vlans.yml
D. git checkout --ours -- vlans.yml

## Z101

Refer to the exhibit. Assume Python 3.12 and pytest 8.x. The CI job invokes pytest directly without exit-code overrides.

```console
$ pytest -q tests/network
no tests ran in 0.01s
$ echo $?
5
```

What should the engineer investigate first? (Choose one.)

A. A failed assertion in a collected test
B. An interrupted test session
C. A successful suite with zero failures
D. Test discovery paths and naming conventions

## Z102

Refer to the exhibit. Assume Python 3.12 and CML 2.x. The adapter methods below are local wrappers, not literal CML SDK methods. Each run owns only the lab it creates; the wrapper returns its ID on success.

```python
lab_id = cml.create_lab(run_id)
cml.start_lab(lab_id)
assert cml.wait_ready(lab_id, timeout=120)
run_checks(lab_id)
cml.remove_owned_lab(lab_id, run_id)
```

Which change prevents a failed readiness assertion from bypassing cleanup? (Choose one.)

A. Wrap start, readiness and checks in try/finally; call ownership-checked cleanup in finally and report cleanup errors.
B. Delete every stopped lab before each run.
C. Catch AssertionError and report the run as successful.
D. Move cleanup immediately before run_checks.

## Z103

Refer to the exhibit. Assume Git 2.43. A clean detached HEAD contains a new commit that must remain reachable before switching to main.

```console
$ git status --short --branch
## HEAD (no branch)
$ git log -1 --oneline
abc1234 Fix inventory
```

Which command creates a named reference to the current commit? (Choose one.)

A. git branch rescue HEAD
B. git branch rescue main
C. git checkout main
D. git reset --hard main

## Z104

Refer to the exhibit. Assume GitLab 17.11. The only online runner accepts untagged jobs and has tag linux; no other runners exist.

```yaml
validate:
  tags: [network]
  script:
    - pytest
```

The job is pending with no trace. Which change addresses the demonstrated scheduling mismatch? (Choose one.)

A. Change pytest assertions.
B. Set artifacts:when to always.
C. Register an eligible runner with the network tag.
D. Increase Python recursion limit.

## Z105

Refer to the exhibit. Assume CML 2.x. A disposable IOS XE node has been stopped after a test. Its saved configuration must be removed before the next test; evidence has already been exported.

```text
Node: r1
State: STOPPED
Saved configuration: present
Next run: clean node state
```

Which lifecycle action is appropriate? (Choose one.)

A. Start the node again.
B. Wipe the stopped node before restarting.
C. Stop the already stopped node again.
D. Rename the node.

## Z106

Refer to the exhibit. Assume YANG 1.1 and RFC 7951. The server accepts configuration writes only. Both leaves are implemented.

```yang
container port {
  leaf description { type string; }
  leaf oper-up { config false; type boolean; }
}
```

Which member may be included in a configuration write to port? (Choose one.)

A. oper-up only
B. Both leaves
C. Neither leaf
D. description only

## Z107

Refer to the exhibit. Assume RFC 7951. Module acme-port defines the top-level container below. Its YANG prefix is ap.

```yang
module acme-port {
  namespace "urn:acme:port";
  prefix ap;
  container port {
    leaf name { type string; }
  }
}
```

Which JSON object correctly encodes the top-level container? (Choose one.)

A. {"ap:port":{"name":"eth0"}}
B. {"port":{"name":"eth0"}}
C. {"acme-port:port":{"name":"eth0"}}
D. {"urn:acme:port:port":{"name":"eth0"}}

## Z108

Refer to the exhibit. Assume Git 2.43. The repository was clean before an ordinary merge. The engineer has decided not to integrate the feature; no merge commit has been created.

```console
$ git merge feature/ospf
Auto-merging intent.yml
CONFLICT (content): Merge conflict in intent.yml
Automatic merge failed; fix conflicts and then commit the result.
$ git status --short
UU intent.yml
```

Which command restores the pre-merge state without discarding any preexisting work (none exists)? (Choose one.)

A. git merge --continue
B. git merge --abort
C. git revert HEAD
D. git reset --soft HEAD


## Z109

Refer to the exhibit. Assume ansible-core 2.19 and GitLab 17.11. Two clean jobs use the same playbook and Python interpreter. Collection versions below are illustrative; the internal module example is not a Cisco module.

```text
Known-good job: acme.network 2.4.0
Failing job:    acme.network 3.0.0
Task: acme.network.device_apply
Error: Unsupported parameters: commit_mode
requirements.yml: version not constrained
```

Which action best establishes the cause before changing production automation? (Choose one.)

A. Increase the SSH timeout.
B. Replace commit_mode with an arbitrary new parameter.
C. Compare the installed module argument specifications and release notes, then reproduce using the known-good collection version.
D. Clear the device startup configuration.


## Z110

Refer to the exhibit. Assume GitLab 17.11, Bash 5.2. The runner executes the shown block with pipefail enabled; pytest returns 1. The report command returns 0. The report must still run on failed tests, and the job must fail.

```bash
# current job script
pytest -q || echo 'tests failed'
python report.py
```

Which replacement preserves the test failure while still generating the report? (Choose one.)

A. pytest -q || true; python report.py
B. pytest -q && python report.py
C. python report.py; pytest -q || echo done
D. rc=0; pytest -q || rc=$?; python report.py; exit "$rc"


## Z111

Refer to the exhibit. Assume Cisco Modeling Labs 2.x. A disposable routing test uses synthetic addresses and must never form an adjacency with the campus. The management path is separately provided. The shown topology is a conceptual inventory, not CML import syntax.

```text
r1 Gi0/1 ---- r2 Gi0/1
r2 Gi0/2 ---- external connector (bridged campus VLAN 40)
OSPF enabled on r2 Gi0/1 and Gi0/2
Test requirement: r1/r2 adjacency only
```

Which topology change directly removes the demonstrated unintended production adjacency path? (Choose one.)

A. Remove the external connector link; retain only isolated virtual test links.
B. Increase the OSPF hello interval on Gi0/2.
C. Change the CML lab title.
D. Leave the bridge and configure a higher OSPF cost on Gi0/2.


## Z112

Refer to the exhibit. Assume GitLab 17.11. A masked credential was transformed by a debug helper and appeared in a trace. Assume the credential is still valid and the trace was visible to other project users. The values below are synthetic placeholders.

```text
job: deploy
DEBUG: encoded_token=<reversible credential representation>
Credential status: active
Trace visibility: project members
```

Which immediate response addresses both the exposure and the remaining credential risk? (Choose one.)

A. Enable masking again and leave the existing token active.
B. Restrict access to the exposed trace, revoke or rotate the token, and remove the unsafe debug output.
C. Delete the local checkout only.
D. Move the same token to a different variable name.


## Z113

Refer to the exhibit. Assume GitLab 17.11; IOS XE 17.15. A serial rollout stops after a failed postcheck. Captured pre-state exists per device, and the recovery policy requires confirming current state before restoring it.

```text
device   apply result    postcheck
sw01     changed         PASS
sw02     changed         FAIL
sw03     not started     N/A
Recovery authorization: changed devices only; verify current state first
```

Which response complies with the recovery policy? (Choose one.)

A. Restore every device, including sw03, using sw01's backup.
B. Continue the rollout and revisit the failure afterward.
C. Stop promotion, inspect sw01/sw02 actual state, and perform approved device-specific recovery where required.
D. Rerun deployment on all three without inspecting state.


## Z114

Refer to the exhibit. Assume IOS XE 17.15. An automation controller uses SSH from 192.0.2.10 to a router's dedicated management interface. The candidate ACL would be applied inbound there. Assume normal ordered IPv4 ACL evaluation and no other management route.

```text
ip access-list extended MGMT-IN
 10 deny tcp host 192.0.2.10 any eq 22
 20 permit ip any any
!
interface GigabitEthernet0
 ip access-group MGMT-IN in
```

Which prevalidation decision is justified? (Choose one.)

A. Approve because line 20 permits all IP.
B. Approve because SSH encrypts traffic.
C. Apply now and depend on the same SSH path for rollback.
D. Reject the candidate as written; correct the management permit and verify an independent recovery path before deployment.


## Z115

Refer to the exhibit. Assume CML 2.x. The deployment target is a virtual IOS XE router. The engineer reused interface intent from a physical platform; the test topology's link labels and authenticated device output are shown.

```text
Approved virtual link: r1 GigabitEthernet2 <-> r2 GigabitEthernet2
Physical intent: GigabitEthernet1/0/48
r1# show ip interface brief
Interface              IP-Address      Status  Protocol
GigabitEthernet1       192.0.2.11      up      up
GigabitEthernet2       unassigned      up      up
```

Which action preserves the test intent without assuming physical interface numbering? (Choose one.)

A. Map the approved virtual link to GigabitEthernet2 and regenerate/validate the candidate.
B. Use GigabitEthernet1 because it appears first.
C. Keep GigabitEthernet1/0/48 because the operating-system family is the same.
D. Configure every discovered interface with the same point-to-point address.


## Z116

Refer to the exhibit. Assume NetBox 4.x and Python 3.12. The pipeline deploys only an approved source-of-truth snapshot. Both digests are computed from the same deterministic serialization of relevant intent; the deployment has not started.

```text
Approval record:
  device_id: 57
  intent_digest: sha256:111...111
Fresh NetBox read:
  device_id: 57
  intent_digest: sha256:222...222
Policy: deploy only reviewed snapshot; changed intent requires reapproval
```

Which action enforces the approval boundary? (Choose one.)

A. Deploy the old payload because the device ID matches.
B. Abort before writing, regenerate the candidate and obtain approval for the new digest.
C. Replace the approval digest automatically.
D. Deploy the fresh payload because NetBox is authoritative.


## Z117

Refer to the exhibit. Assume Git 2.43. Main received a squash merge of feature. The feature branch was not rebased, and both branches have since changed. Commit IDs and graph are illustrative.

```text
          F1---F2---F3  feature
         /
B-------+---S----M     main
S: squash of F1 and F2; single parent B
F3 and M: later edits
```

Why can a subsequent ordinary merge of feature revisit earlier changes? (Choose one.)

A. Squash commits have no parent.
B. Git automatically rewrites F1 and F2 as ancestors of S.
C. The squash copied content but did not record F1/F2 as merge ancestry, so the merge base remains B.
D. Every merge always uses the tip of main as the merge base.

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

## Z123

Refer to the exhibit. Assume Git 2.43. The repository has no unmerged entries. The engineer has explicitly authorized discarding tracked edits. notes.txt is untracked and does not obstruct a tracked path.

```console
$ git status --short
MM intent.yml
 M inventory.yml
?? notes.txt
$ git reset --hard HEAD
```

Which two outcomes follow? (Choose two.)

A. Both staged and unstaged modifications to intent.yml are discarded.
B. notes.txt is necessarily removed.
C. inventory.yml returns to its HEAD version.
D. HEAD moves to its parent.
E. The staged version of intent.yml survives in the index.


## Z124

Refer to the exhibit. Assume IOS XE 17.15 and a deterministic prevalidation policy. VLAN IDs 220 and 221 are reserved for a new tenant. No automatic adoption or renaming of existing VLANs is permitted.

```yaml
approved:
  vlans:
    - {id: 220, name: TENANT-A}
    - {id: 221, name: TENANT-B}
observed:
  vlans:
    - {id: 220, name: SECURITY}
policy:
  allow_existing_id_reuse: false
```

Which prevalidation result is correct? (Choose one.)

A. Pass because VLAN 221 is available.
B. Fail because VLAN 220 conflicts with the approved exclusive allocation; reconcile the intent before deployment.
C. Pass if the module uses merged rather than overridden.
D. Pass if the existing name is excluded from validation.


## Z125

Refer to the exhibit. Assume NetBox 4.x. The discovery contract requires a complete inventory before detecting absent devices. The fixture represents the first successful API response; there are no filters beyond the site.

```json
{"count":3,"next":"https://netbox.example/api/dcim/devices/?site=lab&limit=2&offset=2","previous":null,"results":[{"id":11,"name":"r1"},{"id":12,"name":"r2"}]}
```

Which two conclusions are supported? (Choose two.)

A. Device ID 13 is absent from the site's inventory.
B. Two device records have been retrieved successfully.
C. The snapshot is incomplete; follow the authorized next URL and require successful completion before reporting absence.
D. A null previous field means the last page was reached.
E. The count field proves all three device records are already present in results.


## Z126

Refer to the exhibit. Assume CML 2.x. Two concurrent CI jobs require independent router configuration and lifecycle ownership. Lab names are display labels; each created lab receives its own unique ID. Both jobs are authorized to create disposable labs.

```text
Pipeline 501: lab_id=L501, label=ospf-test
Pipeline 502: lab_id=L502, label=ospf-test
Cleanup input currently uses label=ospf-test
Policy: a job may remove only its own lab
```

Which change satisfies the isolation and cleanup requirement? (Choose one.)

A. Select the first lab with label ospf-test.
B. Share L501 and reset its routers before each job.
C. Have each job persist its returned lab ID and use that ID for all lifecycle actions, including cleanup.
D. Delete every lab labelled ospf-test after either job finishes.


## Z127

Refer to the exhibit. Assume NetBox 4.x and an IOS XE 17.15 reconciliation pipeline. Only interfaces explicitly marked managed by this application can be removed, and deletion requires complete observation plus approval.

```json
{"intent":[{"id":17,"name":"Loopback17","managed":true}],"observed":[{"name":"Loopback17"},{"name":"Loopback99"}],"observation_complete":true,"ownership":{"Loopback99":"unknown"},"deletion_approved":false}
```

What should the reconciler do with Loopback99? (Choose one.)

A. Remove it because observation is complete.
B. Add it automatically to approved intent.
C. Remove it after a second successful discovery.
D. Report an unexpected interface and require ownership and deletion authorization before removal.


## Z128

Refer to the exhibit. Assume Python 3.12 and pip 24.x. Both Linux runners install into fresh virtual environments from the same approved index. The application package is fictional; the resolved dependencies below are illustrative.

```text
requirements.in: network-client==2.0
network-client metadata: Requires-Dist: http-lib>=1.0,<3.0
Runner A resolved http-lib==1.8
Runner B resolved http-lib==2.1
Compatibility tests passed only with 1.8
```

Which two actions improve reproducibility? (Choose two.)

A. Add a tested constraint pinning http-lib==1.8 and apply it during installation.
B. Use pip install --upgrade on every build.
C. Record and test the resolved dependency set on the intended Python/platform before promotion.
D. Pin only network-client==2.0 again.
E. Disable dependency resolution without provisioning its dependencies.


## Z129

Refer to the exhibit. Assume GitLab 17.11. A failed postcheck produces a sanitized report. Compliance requires the report to remain available for at least 48 hours after upload. Instance policy allows the requested retention; automatic retention of latest successful artifacts does not apply to this failed job.

```yaml
postcheck:
  stage: verify
  script: [python verify.py]
  artifacts:
    when: always
    expire_in: 1 hour
    paths: [reports/post.json]
```

Which change satisfies the retention requirement without allowing the failed job to pass? (Choose one.)

A. Set artifacts:when to on_success.
B. Set artifacts:expire_in to 3 days and keep when: always.
C. Set allow_failure to true and leave the expiration unchanged.
D. Set the job timeout to 3 days and leave the expiration unchanged.

## Z130

Refer to the exhibit. Assume YANG 1.1 and RFC 7951. The complete intended configuration has no VLAN other than the one shown. The model is an illustrative complete module.

```yang
module lab {
  yang-version 1.1;
  namespace "urn:lab";
  prefix l;
  list vlan {
    key "id";
    leaf id { type uint16; }
  }
  leaf access-vlan {
    type leafref { path "/l:vlan/l:id"; }
  }
}
```

Which JSON configuration satisfies both type and referential constraints? (Choose one.)

A. {"lab:vlan":[{"id":10}],"lab:access-vlan":"10"}
B. {"lab:vlan":[{"id":10}],"lab:access-vlan":20}
C. {"lab:vlan":[{"id":10}],"lab:access-vlan":10}
D. {"lab:vlan":[{"id":"10"}],"lab:access-vlan":10}


## Z131

Refer to the exhibit. Assume Docker Compose v2.27. The shell exports no TAG or MODE. The project .env and compose.yaml are as shown; the image supplies MODE=base. No CLI environment override or other env file is used.

**Project .env**

```dotenv
TAG=2.4
MODE=lab
```

**compose.yaml**

```yaml
services:
  worker:
    image: example/worker:${TAG}
    environment:
      MODE: production
```

Which two outcomes occur when the service is created? (Choose two.)

A. The image tag resolves to 2.4.
B. The container receives MODE=lab because .env has highest precedence.
C. The container receives MODE=production.
D. TAG is automatically injected as a container environment variable.
E. The image's MODE=base overrides the Compose environment mapping.


## Z132

Refer to the exhibit. Assume GitLab 17.11. A successful build is followed by the approval stage and then deployment. No needs dependencies bypass stages. The manual job is defined outside rules. Deployment must wait for successful human approval.

```yaml
stages: [build, approve, deploy]
build:
  stage: build
  script: [python build.py]
approve:
  stage: approve
  when: manual
  script: [python validate_approval.py]
deploy:
  stage: deploy
  script: [python deploy.py]
```

Which edit makes the manual approval a blocking gate? (Choose one.)

A. Set approve allow_failure: true.
B. Set deploy when: always.
C. Set approve interruptible: true.
D. Set approve allow_failure: false.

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

