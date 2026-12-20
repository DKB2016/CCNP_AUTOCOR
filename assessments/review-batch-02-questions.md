# Network Automation — closed-book review batch 02

Existing canonical items Z013–Z024. Choose the stated number. Illustrative exhibits; separate key.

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

---

