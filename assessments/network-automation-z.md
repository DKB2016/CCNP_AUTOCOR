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

Which change closes the loss window in the trace? (Choose one.)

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

Refer to the exhibit. Python 3.12, Requests 2.32. An authorized HTTPS inventory endpoint returns complete non-streaming responses. No custom auth adapter, retry handler or token refresh callback is installed.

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

B. Resolve relative links against the approved origin, parse the URL, reject userinfo and compare HTTPS scheme, normalized host and effective port against the approved origin before each request.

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
