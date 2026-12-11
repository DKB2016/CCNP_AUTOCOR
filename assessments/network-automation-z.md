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
Refer to the exhibit. Ansible core 2.19, cisco.ios 11.x. A compliance pipeline runs on a controller with no device connectivity. The archived file was captured before a subsequent VLAN rename.

```text
! artifacts/sw01-vlans.cfg
vlan 210
 name VOICE
```

```yaml
- hosts: localhost
  gather_facts: false
  tasks:
    - cisco.ios.ios_vlans:
        running_config: "{{ lookup('ansible.builtin.file', 'artifacts/sw01-vlans.cfg') }}"
        state: parsed
      register: audit
    - ansible.builtin.debug:
        var: audit.parsed
```

The current switch configuration is known independently to contain VLAN 210 named UC. The audit must certify current compliance, not historical compliance. Which two statements are correct? (Choose two.)

A. The parsed result reflects UC because the resource module automatically retrieves current configuration.
B. The parsed result reflects VOICE because the supplied file is the input.
C. Changing state to rendered retrieves the current VLAN name without connectivity.
D. A fresh authenticated collection is required before this evidence can certify current configuration.
E. Setting changed_when: false causes the parser to refresh the archived file.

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
Refer to the exhibit. A RESTCONF server supports strong ETags and conditional YANG Patch. Two automation clients manage different attributes of the same interface. The following HTTP exchanges are illustrative; the server uses a resource-wide validator.

```http
GET /restconf/data/ietf-interfaces:interfaces/interface=GigabitEthernet1 HTTP/1.1
Host: router.example
Accept: application/yang-data+json

HTTP/1.1 200 OK
ETag: "v7"
Content-Type: application/yang-data+json

{"ietf-interfaces:interface":[{"name":"GigabitEthernet1","description":"OLD","enabled":true}]}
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

The change authorization covers only the description. Which response preserves concurrent changes and the authorization boundary? (Choose one.)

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

Refer to the exhibit. Python 3.12. A source-of-truth export contains IPv4 interface assignments for two routed switch ports. The deployment gate must preserve each assigned host address, reject malformed input, and reject overlapping connected networks within the same VRF. Overlap across different VRFs is permitted.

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
C. Parse each CIDR with ip_interface(cidr), use its network attribute for the existing overlap check, and print the interface object instead of net.
D. Parse with ip_interface(cidr), but maintain a single global list of networks regardless of VRF.

## Z024

Refer to the exhibit. Python 3.12. An ACL preflight service accepts only canonical IPv4 network prefixes, not interface addresses. The approved allocation is 198.51.100.0/25. A requested prefix must be entirely contained within that allocation; malformed or noncanonical input must be rejected before any device operation.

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
