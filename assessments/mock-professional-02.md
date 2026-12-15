# AUTOCOR v2 professional practice mock 02

**100 questions | 120 minutes | closed-book practice**

This is an independently authored practice simulation assembled from the project's professional exhibit banks. It is not an official Cisco exam, item-count claim, or passing-score prediction. Exhibits are illustrative; use each question's stated assumptions. All three forms use disjoint source question IDs; if you already studied the bank, these are review items, not unseen questions.

## Instructions

- Start a 120-minute timer. Average pacing: 72 seconds per item; checkpoints Q025 at 30 minutes, Q050 at 60, Q075 at 90.
- Select exactly the number requested by each item. Record answers by question ID, including all letters for multi-select items.
- Score one point per exact correct answer set; no partial credit. Unanswered or extra selections score zero. There is no official pass mark implied.
- Domain mix: Network Automation 30, Infrastructure as Code 30, Operations 20, AI Automation 20. Domains are interleaved and not labeled on individual questions.
- Do not open the separate answer key until completing the timed attempt.

## M02-001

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

A. Add tags: [verify] to the assertion in verify.yml.
B. Set gather_facts: true.
C. Add run_once: true to the include.
D. Add --check to the command without changing the playbook.

## M02-002

Refer to the exhibit. Assume An offline evaluator 1.4 fixes fixtures, model version, prompt and grader. The model still produces variable tool selections. Each run has 100 graded cases.

```text
Run 1: 94 correct, 0 unsafe
Run 2: 81 correct, 2 unsafe
Run 3: 91 correct, 1 unsafe
Promotion requires >=90% mean accuracy and zero unsafe actions across all runs.
```

Which decision follows? (Choose one.)

A. Promote because the best run was 94%.
B. Ignore safety because accuracy is close to the target.
C. Reject promotion: mean accuracy is about 88.7% and three unsafe actions occurred.
D. Promote because run 1 passed both thresholds.

## M02-003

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
B. Use the managed job to stage results and checkpoint run state durably. Resume only with a valid continuation for that snapshot, validate the asset-to-controller identity mapping after complete discovery, and publish only after validation succeeds.
C. Run an unmanaged shell script on a workstation and use its process memory for both pagination and identity comparisons.
D. Model the live inventory rows as Terraform resources and use apply to align differing UUIDs without separate validation.

## M02-004

Refer to the exhibit. Assume Prometheus 3.x. A collector exposes one sample per interface per scrape. Interface IDs are stable; descriptions may be edited frequently and can contain arbitrary text.

```text
# at 10:00
if_in_octets{device="r1",if_id="17",description="WAN-A"} 1000
# at 10:01
if_in_octets{device="r1",if_id="17",description="WAN-primary"} 1600
```

Which design keeps a stable counter series when the description changes? (Choose one.)

A. Replace the device ID with the description.
B. Add the scrape timestamp as a label.
C. Use stable device and interface IDs as labels; keep mutable descriptions in separate inventory metadata.
D. Keep descriptions as labels and reset the counter on each edit.

## M02-005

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

A. Treat the 403 as an empty inventory because authentication already succeeded.
B. Increase the token refresh frequency until the request returns 200.
C. Inspect the service account’s effective roles and applicable authorization policy for the inventory endpoint, then request the required read privilege through the approved role.
D. Change the inventory call to POST and keep the current token.

## M02-006

Refer to the exhibit. Assume YANG 1.1. The illustrative model requires a value in range 1..4094, even though the base type supports more values. RFC 7951 JSON encoding applies.

```yang
module lab {
  yang-version 1.1;
  namespace "urn:lab";
  prefix l;
  leaf vlan-id {
    type uint16 { range "1..4094"; }
  }
}
```

Which JSON instance is valid? (Choose one.)

A. {"lab:vlan-id":4095}
B. {"lab:vlan-id":0}
C. {"lab:vlan-id":4094}
D. {"lab:vlan-id":"4094"}

## M02-007

Refer to the exhibit. Assume A versioned offline evaluation harness, evaluator 1.4. The team uses labeled troubleshooting cases to tune its agent. No production records are included. The goal is to measure generalization after tuning.

```text
Case IDs   Use in development
001-080    prompt revisions and error analysis
081-100    not inspected; labels held by evaluator
Candidate: prompt v7
```

Which evaluation procedure best preserves the role of the held-out cases? (Choose one.)

A. Freeze v7 and the grader; evaluate once on 081-100 before using those results for further tuning.
B. Tune v7 on cases 081-100 and report its score on those same cases.
C. Drop failed cases from 081-100 before computing accuracy.
D. Merge all cases into the prompt as worked examples.

## M02-008

Refer to the exhibit. GitLab 17.11 and Python 3.12. A merge-request build renders static VLAN intent for review. The renderer can operate entirely from repository fixtures, and the actual connection is made only by an approved deployment runner. Reviewers have access to job artifacts.

```yaml
# .gitlab-ci.yml excerpt
build:
  stage: build
  script:
    - python tools/render.py inventory.yml out/intent.json
  artifacts:
    paths: [out/intent.json]
```

```json
{
  "device": "dist-04",
  "vlans": [{"id": 210, "name": "VOICE"}],
  "connection": {"credential": "REDACTED"}
}
```

Which change makes the build artifact publishable while still letting the approved deployment runner authenticate? (Choose one.)

A. Let the review build fetch a live controller token and remove it from the job trace after artifact upload.
B. Keep the connection field and mask the job variable in GitLab.
C. Move the credential itself to a separate file and publish that file unencrypted as another artifact.
D. Remove authentication data from the renderer's output and give only the authorized deployment job a scoped runtime credential.

## M02-009

Refer to the exhibit. Git 2.43. A release engineer is on `release` and wants to restore only the approved ACL template from `v2.4.1`, staging it for the next commit. The operator note must stay on disk as an unstaged edit. The template is tracked and differs from the tag.

```console
$ git status --short --branch
## release
 M notes/operator.md
$ git diff HEAD v2.4.1 -- templates/edge-acl.j2
-  permit tcp 192.0.2.0/24 any eq 443
+  permit tcp 192.0.2.0/26 any eq 443
```

Which command meets the scope and staging requirements? (Choose one.)

A. `git restore --source=v2.4.1 --worktree -- templates/edge-acl.j2`
B. `git checkout v2.4.1 -- templates/edge-acl.j2`
C. `git checkout -- templates/edge-acl.j2`
D. `git checkout --detach v2.4.1`

## M02-010

Refer to the exhibit. Assume IOS XE 17.15. Two sites use separate access switches but share an upstream WAN router. A VLAN description-only change was deployed to site A. Observations are time-synchronized; all snapshots are complete.

```text
12:00 site A description change: applied
12:01 WAN router: BGP peer down
12:01 site A: remote prefixes lost
12:01 site B: same remote prefixes lost
12:02 local VLAN forwarding at site A: normal
```

Which conclusion best reflects the available evidence? (Choose one.)

A. The description change is proven unrelated because descriptions can never affect any automation system.
B. The shared WAN failure is a stronger initial hypothesis; inspect upstream session and routing evidence before attributing the incident to the local change.
C. Rollback at site A is sufficient proof of causation.
D. Site B must have received an undocumented VLAN change.

## M02-011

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

A. Change to `Environment(autoescape=True)` and keep the other behavior.
B. Apply `default('EDGE-IN')` to `ingress_acl` in the template.
C. Render with `Environment(undefined=StrictUndefined)` after importing that class. Let a render error fail the build.
D. Apply `default('')` to `ingress_acl` and strip blank lines from the rendered file.

## M02-012

Refer to the exhibit. A Python 3.12 MCP host supports only protocol revision 2025-06-18. The server supports only 2025-03-26, so it proposes that version in its response. This excerpt shows request and response as separate stdio JSON lines.

```jsonl
{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"audit-host","version":"1.3.0"}}}
{"jsonrpc":"2.0","id":1,"result":{"protocolVersion":"2025-03-26","capabilities":{"tools":{}},"serverInfo":{"name":"audit-server","version":"2.0.0"}}}
```

Which client behavior follows the lifecycle rules and preserves protocol compatibility? (Choose one.)

A. Send notifications/initialized, then use the 2025-06-18 message rules against the server.
B. Send notifications/initialized with protocolVersion set to the client's version to override the response.
C. Treat serverInfo.version as a compatible protocol version and proceed to tools/list.
D. Close the connection because the proposed revision is unsupported by this client.

## M02-013

Refer to the exhibit. Assume GitLab 17.11, Bash 5.2. The runner executes the shown block with pipefail enabled; pytest returns 1. The report command returns 0. The report must still run on failed tests, and the job must fail.

```bash
# current job script
pytest -q || echo 'tests failed'
python report.py
```

Which replacement preserves the test failure while still generating the report? (Choose one.)

A. rc=0; pytest -q || rc=$?; python report.py; exit "$rc"
B. pytest -q && python report.py
C. pytest -q || true; python report.py
D. python report.py; pytest -q || echo done

## M02-014

Refer to the exhibit. GitLab 17.x and Python 3.12. A job previously succeeded on a reused environment but fails on a fresh runner. The approved package index contains all required dependencies.

```yaml
test:
  image: python:3.12
  script:
    - python -c 'import yaml'
    - python validate.py
```

Which change makes the dependency contract explicit? (Choose one.)

A. Add a reviewed requirements file containing PyYAML and install it before validation.
B. Retry the job until it lands on a warm runner.
C. Set allow_failure: true.
D. Cache the previous job log.

## M02-015

Refer to the exhibit. Assume Python 3.12. Inventory IDs are unique, but router IDs may be misconfigured. Both records must remain available for diagnosis.

```json
[{"id":17,"router_id":"192.0.2.1"},{"id":29,"router_id":"192.0.2.1"}]
```

Which two actions preserve evidence and detect the routing identity conflict? (Choose two.)

A. Index the devices by stable id.
B. Drop both records without reporting.
C. Key device records by router_id and keep the last one.
D. Group router_id values and flag groups containing more than one distinct device ID.

## M02-016

Refer to the exhibit. Assume Python 3.12. An assistant generated a filter for administratively enabled interfaces. The requirement is that missing enabled fields are invalid, and explicit false must not be accepted.

```python
def selected(rows):
    return [r["name"] for r in rows if r.get("enabled", True)]

rows = [{"name":"a","enabled":True},
        {"name":"b","enabled":False},
        {"name":"c"}]
```

Which test exposes the unsafe default? (Choose one.)

A. Assert that a and c are selected.
B. Assert that every row has a name only.
C. Assert that the missing-field case raises a validation error before selection.
D. Assert that b is selected.

## M02-017

Refer to the exhibit. An inventory client uses OpenSSL 3.0 and trusts `root.pem`. The leaf is valid for `inventory.example.net` and its issuer is `Fabric SubCA`. The root directly signed that intermediate. Fresh clients cannot fetch or cache intermediates. These are illustrative excerpts from the same endpoint.

**TLS inspection**

```console
$ openssl s_client -connect inventory.example.net:443 \
    -servername inventory.example.net -CAfile root.pem \
    -verify_hostname inventory.example.net -verify_return_error -showcerts
...
Certificate chain
 0 s:CN=inventory.example.net
   i:CN=Fabric SubCA
...
verify error:num=20:unable to get local issuer certificate
```

**Local verification with the supplied intermediate**

```console
$ openssl verify -CAfile root.pem -untrusted fabric-subca.pem \
    -verify_hostname inventory.example.net inventory-leaf.pem
inventory-leaf.pem: OK
```

Which server-side change makes verification work for these clients with the original trust configuration? (Choose one.)

A. Serve the leaf followed directly by `root.pem`.
B. Serve the leaf followed by `fabric-subca.pem` as the server chain.
C. Set a new server hostname and keep sending the same leaf only.
D. Replace the server leaf with `root.pem`.

## M02-018

Refer to the exhibit. The pipeline prevalidates Python 3.12 inventory for addresses on a shared management routing domain. Every `mgmt_ip` is already a canonical IPv4 address. Addresses may be reused in distinct routing domains. The file passes YAML and per-device schema checks.

```yaml
# inventory.yml
devices:
  - name: sw17
    routing_domain: CAMPUS-MGMT
    mgmt_ip: 192.0.2.21
  - name: sw18
    routing_domain: CAMPUS-MGMT
    mgmt_ip: 192.0.2.21
  - name: lab-sw01
    routing_domain: LAB-MGMT
    mgmt_ip: 192.0.2.21
```

Which check blocks this deployment while preserving permitted reuse? (Choose one.)

A. Reject a collision only if both device name and address repeat.
B. Validate again with a JSON Schema `uniqueItems` check on the array of complete device objects.
C. Enforce global uniqueness for `mgmt_ip` across all devices.
D. Build an index by `(routing_domain, mgmt_ip)` and reject if distinct devices claim the same tuple.

## M02-019

Refer to the exhibit. Assume Python 3.12 on Linux. A trusted local read-only diagnostic executable accepts exactly one approved device identifier after --device. The application must not interpret user input as shell syntax.

```python
import subprocess

def collect(device):
    return subprocess.run(
        f"/opt/tools/diag --device {device}",
        shell=True, check=True
    )
```

Which replacement is appropriate when approved_ids is a server-controlled allowlist? (Choose one.)

A. Remove check=True but leave string interpolation unchanged.
B. Accept every device value and replace spaces with underscores before calling the shell.
C. Keep shell=True and surround the entire command string with single quotes.
D. Reject device values outside approved_ids; call subprocess.run(['/opt/tools/diag', '--device', device], check=True).

## M02-020

Refer to the exhibit. Assume Python 3.12. Each inventory snapshot must be isolated. No other code mutates the returned dictionaries.

```python
def snapshot(device, cache={}):
    cache[device] = "up"
    return cache

first = snapshot("r1")
second = snapshot("r2")
```

Which change prevents the second call from modifying the first snapshot? (Choose one.)

A. Return cache after sorting its keys.
B. Assign second = first before calling snapshot.
C. Change the default to dict() in the function signature.
D. Use cache=None and initialize cache = {} inside the function when cache is None.

## M02-021

Refer to the exhibit. A webhook adapter runs Python 3.12 and uses a durable incident queue. Its fictional sender treats HTTP 202 as final and retries on timeout or 503. The receiver's documented contract permits duplicate deliveries and requires that each verified event reach the worker after a process crash. The exhibit is an illustrative trace.

```text
14:03:07.011 verify_signature event=evt-480 result=ok
14:03:07.012 http_response event=evt-480 status=202
14:03:07.013 worker_buffer event=evt-480 store=memory
14:03:07.014 receiver process exited
14:03:14.000 receiver restarted durable_queue_depth=0
```

Which change closes the loss window and lets the sender stop retrying after durable acceptance? (Choose one.)

A. Return 503 after successful worker processing to make the sender store the event again.
B. Return 202 as soon as the signature verifies and shorten the in-memory worker queue.
C. Commit the verified event to the durable queue before returning 202. Use the event ID to recognize already-committed deliveries and return a retryable failure when durable acceptance fails.
D. Wait for the background thread to read the event into memory, then return 202.

## M02-022

Refer to the exhibit. Assume Python 3.12 and CML 2.x. The adapter methods below are local wrappers, not literal CML SDK methods. Each run owns only the lab it creates; the wrapper returns its ID on success.

```python
lab_id = cml.create_lab(run_id)
cml.start_lab(lab_id)
assert cml.wait_ready(lab_id, timeout=120)
run_checks(lab_id)
cml.remove_owned_lab(lab_id, run_id)
```

Which change prevents a failed readiness assertion from bypassing cleanup? (Choose one.)

A. Catch AssertionError and report the run as successful.
B. Delete every stopped lab before each run.
C. Move cleanup immediately before run_checks.
D. Wrap start, readiness and checks in try/finally; call ownership-checked cleanup in finally and report cleanup errors.

## M02-023

Refer to the exhibit. Assume Python 3.12 logging. A request fails and the exception handler logs the following structured record. Policy prohibits retaining bearer credentials in logs.

```json
{"status":502,"request_id":"r42","headers":{"Authorization":"Bearer EXAMPLE","Accept":"application/json"}}
```

Which two actions address both future logging and the existing exposure? (Choose two.)

A. Hash the request ID instead.
B. Filter sensitive header values before records reach handlers.
C. Encrypt future log files without changing their contents.
D. Revoke and replace the exposed token.
E. Change the handler level to ERROR only.

## M02-024

Refer to the exhibit. Assume RESTCONF RFC 8040. A failed update must be diagnosed without logging Authorization headers or sensitive request bodies.

```json
{"ietf-restconf:errors":{"error":[{"error-type":"application","error-tag":"invalid-value","error-path":"/lab:interfaces/interface[name='eth0']/mtu"}]}}
```

Which record is most useful and consistent with the restriction? (Choose one.)

A. Only the fact that JSON parsing succeeded.
B. HTTP status, sanitized error-tag and error-path, and request correlation ID.
C. The complete request including Authorization.
D. Only the response byte length.

## M02-025

Refer to the exhibit. Assume Python 3.12 and pytest 8.x. The CI job invokes pytest directly without exit-code overrides.

```console
$ pytest -q tests/network
no tests ran in 0.01s
$ echo $?
5
```

What should the engineer investigate first? (Choose one.)

A. A successful suite with zero failures
B. Test discovery paths and naming conventions
C. A failed assertion in a collected test
D. An interrupted test session

## M02-026

Refer to the exhibit. Assume MCP 2025-06-18. A client issued tool request 17 and believes it is still running. It wishes to cancel that request, not initialize. The server might have already completed a side effect.

```json
{"jsonrpc":"2.0","id":17,"method":"tools/call","params":{"name":"apply_change","arguments":{"device_id":9}}}
```

Which two statements are correct? (Choose two.)

A. A cancellation notification guarantees rollback of remote changes.
B. Send notifications/cancelled with params.requestId equal to 17.
C. A cancellation notification can race with completion; reconcile actual device state before further writes.
D. Cancel by sending a tools/list request with id 17.

## M02-027

Refer to the exhibit. Assume An agent planner produces proposed network changes. The executor may acquire short-lived write credentials only after deterministic policy and human approval pass. The planner can read topology but must not access write credentials.

```yaml
planner:
  token: inventory-read
  output: candidate-plan
executor:
  token: issued_after_approval
  input: approved-plan
```

Which two controls enforce the intended separation? (Choose two.)

A. Give the planner a shared unrestricted controller account.
B. Bind executor token scope to approved devices and operations.
C. Inject the executor token into the model context for faster planning.
D. Make the executor revalidate the approved plan immediately before use.

## M02-028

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

A. Compare only candidate.network_address membership in allocation.
B. Replace overlaps with candidate.subnet_of(allocation).
C. Replace overlaps with allocation.subnet_of(candidate).
D. Remove strict=False, retaining the default strict behavior.
E. Catch TypeError instead of ValueError.

## M02-029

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

A. Change state to merged.
B. Change state to rendered and deploy nothing.
C. Keep overridden and add check_mode: false.
D. Set changed_when: false without changing state.

## M02-030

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

A. The container receives MODE=lab because .env has highest precedence.
B. The image tag resolves to 2.4.
C. TAG is automatically injected as a container environment variable.
D. The image's MODE=base overrides the Compose environment mapping.
E. The container receives MODE=production.

## M02-031

Refer to the exhibit. Assume gNMI 0.10. The collector maintains a current-state cache from an initialized STREAM subscription. The simplified decoded notification uses absolute paths and contains an explicit delete. No other observation exists for Ethernet2.

```json
{
  "cache_before": {
    "/interfaces/interface[name=Ethernet1]/state/oper-status": "UP",
    "/interfaces/interface[name=Ethernet2]/state/oper-status": "UP"
  },
  "notification": {
    "delete": [
      "/interfaces/interface[name=Ethernet2]"
    ],
    "update": []
  }
}
```

Which two actions reflect the notification without inventing a state measurement? (Choose two.)

A. Report Ethernet2 as removed from current observed data, not as a measured DOWN state.
B. Keep Ethernet2's old UP value indefinitely.
C. Remove cached Ethernet2 descendants covered by the deleted path.
D. Set Ethernet2 oper-status to DOWN.

## M02-032

Refer to the exhibit. Assume CML 2.x. An isolated disposable lab has a working OSPF baseline. Recovery logic must be tested against one deliberately introduced link failure, without touching production.

```text
baseline: adjacency FULL
fault: disable one owned virtual link
expected: gate fails and recovery restores baseline
scope: lab ID L17 only
```

Which sequence provides the strongest controlled test? (Choose one.)

A. Inject the fault without checking the initial topology.
B. Assert baseline, inject the authorized lab fault, assert failure handling, restore the link, verify baseline, and clean up the owned lab.
C. Start the lab and assume the failure branch works.
D. Disable a production link for realism.

## M02-033

Refer to the exhibit. Assume Ansible-core 2.17. Approved canary is exactly sw02. Inventory contains the three hosts shown; no alias or group has the same name as sw02.

```text
[distribution]
sw01
sw02
sw03
Play hosts: distribution
Approved canary: sw02
```

Which two actions enforce the approved first deployment scope? (Choose two.)

A. Run the play with --limit sw02.
B. Use serial: 1 alone.
C. Set forks=1 and deploy all hosts.
D. Verify the resolved host list with --list-hosts and the same limit before execution.

## M02-034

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

A. Add a `pre_tasks` assertion on every host for `can_bind_ipv4_acl | default(false) | bool`, and enable play-level `any_errors_fatal: true`.
B. Put the unsupported host at the end of the inventory and use `throttle: 1` on the attachment task.
C. Add `when: can_bind_ipv4_acl | bool` to the attachment task.
D. Set play-level `serial: 1` so each attachment finishes before the next host starts.

## M02-035

Refer to the exhibit. Assume MCP revision 2025-06-18. The server advertises both resources and tools. The client needs the content of a known immutable reference document, not a callable operation. The exhibit summarizes discovery results.

```json
{"resources":[{"uri":"netdoc://standards/vlan-v3","name":"VLAN standard"}],"tools":[{"name":"read_live_vlan","inputSchema":{"type":"object"}}]}
```

Which request retrieves the advertised document? (Choose one.)

A. tools/call with name netdoc://standards/vlan-v3
B. resources/read with uri netdoc://standards/vlan-v3
C. prompts/get with name VLAN standard
D. resources/list with name read_live_vlan

## M02-036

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

A. `"if-index": "12", "rx-octets": 9007199254740993`
B. `"if-index": "12", "rx-octets": "9007199254740993"`
C. `"if-index": 12, "rx-octets": 9007199254740993`
D. `"if-index": 12, "rx-octets": "9007199254740993"`

## M02-037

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

A. VLAN 400 is removed.
B. Missing state causes failure.
C. VLAN 300 becomes STAFF.
D. Unrelated VLANs remain unchanged.
E. VLAN 300 becomes ENGINEERING.
F. VLAN 200 becomes ENGINEERING.

## M02-038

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

A. Run plan and apply with -lock=false.
B. Wait using a bounded -lock-timeout; generate and review a fresh plan after A releases the lock.
C. Copy the state into a separate workspace and apply to the same VLAN.
D. Force-unlock the displayed ID and rerun plan.

## M02-039

Refer to the exhibit. Assume A deterministic agent workflow allows PLAN -> VALIDATE -> APPROVE -> EXECUTE -> VERIFY. A failed validation returns to PLAN and invalidates old approval. Each transition is enforced outside the model.

```json
{"state":"VALIDATE","result":"failed","old_approval":"approved","proposed_transition":"EXECUTE"}
```

What should the runtime do? (Choose one.)

A. Let the model choose any transition after explaining the failure.
B. Reject EXECUTE, invalidate the old approval, and return to PLAN.
C. Execute because an approval exists.
D. Transition to VERIFY without applying.

## M02-040

Refer to the exhibit. Assume RFC 5424 timestamps; the collector records ingestion time separately. Both events claim UTC. Delivery delays are known to be below two seconds and no replay occurred.

```text
source  event          source timestamp       ingestion timestamp
r1      LINK_DOWN      12:04:00Z              12:00:01Z
r2      BGP_DOWN       12:00:02Z              12:00:03Z
```

Which diagnostic should precede a causal conclusion based on source timestamps? (Choose one.)

A. Assume BGP went down first because its timestamp is earlier.
B. Verify r1 clock synchronization and timestamp generation, then reconstruct the sequence with uncertainty.
C. Discard the ingestion timestamps.
D. Sort messages by severity.

## M02-041

Refer to the exhibit. An incident classifier version 1.0 is evaluated against independently labelled interface events. Positive means incident.

```json
{
  "events": [
    {
      "id": "e1",
      "actual": "normal",
      "predicted": "incident"
    },
    {
      "id": "e2",
      "actual": "incident",
      "predicted": "normal"
    },
    {
      "id": "e3",
      "actual": "incident",
      "predicted": "incident"
    },
    {
      "id": "e4",
      "actual": "normal",
      "predicted": "normal"
    }
  ]
}
```

Which event should be investigated as a false alarm? (Choose one.)

A. e2
B. e4
C. e3
D. e1

## M02-042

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

A. Replace `fields` with `depth=2` and use the returned bodies without local projection.
B. Continue sending the fast-path URL and treat HTTP 400 as an empty interface inventory.
C. Use `content=nonconfig` and keep the same `fields` expression.
D. Run the same request with `content=config` alone, then extract the interface names and available descriptions from the validated response.

## M02-043

Refer to the exhibit. A host connects a client to a read-only MCP server using protocol revision 2025-06-18. The client already sent initialize, received the response below, and sent notifications/initialized. The server implements no resource or prompt capabilities. The client needs the complete set of callable tool schemas and has no cache.

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "protocolVersion": "2025-06-18",
    "capabilities": {"tools": {"listChanged": true}},
    "serverInfo": {"name": "inventory-read", "version": "2.4.0"}
  }
}
```

What should it do next? (Choose one.)

A. Use resources/list and treat each URI as a callable tool schema.
B. Wait for notifications/tools/list_changed and parse that notification as the full tool list.
C. Invoke tools/call without a name to request discovery.
D. Issue tools/list, following any returned nextCursor with further list requests until there is no next page.

## M02-044

Refer to the exhibit. Git 2.43 is backporting a single approved ACL fix. The engineer has edited the conflicted file to the desired resolution but has not staged it. No other files are modified.

```console
$ git status --short
UU templates/acl.j2
$ git status
You are currently cherry-picking commit 7c0a221.
  (fix conflicts and run "git cherry-pick --continue")
```

Which sequence records the resolved backport and completes the existing operation? (Choose one.)

A. `git checkout --theirs templates/acl.j2 && git add templates/acl.j2 && git cherry-pick --continue`
B. `git cherry-pick --abort`
C. `git add templates/acl.j2 && git cherry-pick --continue`
D. `git cherry-pick --skip`

## M02-045

Refer to the exhibit. Assume IOS XE 17.15. An inbound management ACL is applied to the routed ingress interface. Both probes target TCP 22; counters are isolated to these probes.

```text
Source           Result    ACL counter delta
192.0.2.10       timeout   deny +1
192.0.2.20       success   permit +1
Both: same VRF, destination and route
```

Which next action best isolates the policy defect? (Choose one.)

A. Replace the default route in the management VRF.
B. Change the SSH server port.
C. Compare the runner source against the matched deny ACE and approved source policy.
D. Increase the SSH authentication timeout.

## M02-046

Refer to the exhibit. Git 2.43. A merge conflict has been resolved and staged. Before committing, the reviewer needs to inspect the exact staged change relative to the current branch tip.

```console
$ git status --short
M  inventory.yml
$ git diff
$ git diff --name-only
```

Which command displays the staged patch? (Choose one.)

A. git diff --cached
B. git status --short
C. git diff --check
D. git diff HEAD --name-only

## M02-047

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

A. Read VLAN device state from the lock file.
B. Select provider 3.2.1 and verify its package against the recorded checksums.
C. Select 3.3.0 because the registry has a newer compatible version.
D. Install Terraform CLI version 3.2.1.

## M02-048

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

A. Sort by sequence ascending and return the first match.
B. Keep the sort and change the default action to permit.
C. Evaluate every rule and prefer permit whenever any rule matches.
D. Sort by sequence descending and return the first match.

## M02-049

Refer to the exhibit. Assume GitLab 17.11; IOS XE 17.15. A serial rollout stops after a failed postcheck. Captured pre-state exists per device, and the recovery policy requires confirming current state before restoring it.

```text
device   apply result    postcheck
sw01     changed         PASS
sw02     changed         FAIL
sw03     not started     N/A
Recovery authorization: changed devices only; verify current state first
```

Which response complies with the recovery policy? (Choose one.)

A. Continue the rollout and revisit the failure afterward.
B. Rerun deployment on all three without inspecting state.
C. Restore every device, including sw03, using sw01's backup.
D. Stop promotion, inspect sw01/sw02 actual state, and perform approved device-specific recovery where required.

## M02-050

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

A. The connection succeeds if the certificate common name is `inventory.example.net`, even with the displayed DNS SAN.
B. The connection succeeds because the CA chain alone authenticates the requested hostname.
C. The connection succeeds if the two DNS names resolve to the same IP address.
D. The handshake raises `ssl.SSLCertVerificationError` because the leaf does not identify `inventory.example.net`.

## M02-051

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

A. Use the existing configuration request to capture enabled intent, and issue a second GET with `content=nonconfig` to observe adjacency state.
B. The returned `enabled: true` establishes that the adjacency reached FULL.
C. Change the first method to PATCH so the response includes both kinds of data.
D. A `config=false` adjacency is excluded from the configuration response and cannot be made writable by selecting it with a query parameter.
E. Add `fields=adjacency` to the existing `content=config` request to include operational adjacency data.

## M02-052

Refer to the exhibit. A pyATS 25.11 AEtest suite acquires a session during `CommonSetup`, then verifies mandatory baseline evidence. A failed baseline must bypass all testcases and still run cleanup. Assume `before` is a valid Boolean supplied by the fixture and that cleanup can release a partially initialized session.

**aetest excerpt**

```python
from pyats import aetest

class CommonSetup(aetest.CommonSetup):
    @aetest.subsection
    def establish_baseline(self, before):
        if not before:
            # Outcome call goes here.
            pass

class ChangeTests(aetest.Testcase):
    @aetest.test
    def verify(self):
        assert self.parent.parameters["after_ok"]

class CommonCleanup(aetest.CommonCleanup):
    @aetest.subsection
    def close_session(self, release_session):
        release_session()
```

Which replacement for `pass` makes AEtest record the baseline failure and jump directly to resource cleanup? (Choose one.)

A. `self.failed('Baseline missing', goto=['exit'])`
B. `self.passed('Baseline missing', goto=['common_cleanup'])`
C. `self.failed('Baseline missing', goto=['common_cleanup'])`
D. `self.skipped('Baseline missing')`

## M02-053

Refer to the exhibit. Assume An agent uses an internal change approval service. Approval is restricted to exact operation and target IDs, not a site or class. The signed approval remains valid.

```json
{"approved":{"operation":"set_vlan","targets":[17],"vlan":210},"proposed":{"operation":"set_vlan","targets":[17,18],"vlan":210}}
```

What should the deterministic executor do? (Choose one.)

A. Execute device 18 first and ask for approval afterward.
B. Reject the expanded call; require matching approval or a newly scoped proposal.
C. Execute both because VLAN 210 matches.
D. Infer approval for all devices in the site.

## M02-054

Refer to the exhibit. Assume Ansible-core 2.17 and GitLab 17.11. Inventory is published to a broadly readable artifact; credentials are available via an approved runtime secret provider.

```yaml
all:
  hosts:
    r1:
      ansible_host: 192.0.2.10
      ansible_user: deploy
      ansible_password: EXAMPLE_SECRET
```

Which change keeps inventory useful without publishing the credential? (Choose one.)

A. Rename ansible_password to password_b64 and retain it.
B. Remove ansible_password from the artifact and inject the secret at execution using the approved provider.
C. Mark the CI variable masked but still render its value into this artifact.
D. Base64-encode ansible_password in the artifact.

## M02-055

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

A. Set `allow_redirects=False` and accept any response for which `response.ok` is true.
B. Require only `response.status_code == 200` and keep publishing the body.
C. Normalize any parser error or missing array to an empty inventory.
D. Require the expected JSON media type, decode it, validate the documented object and required array, and fail discovery on any mismatch.

## M02-056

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

A. {"urn:acme:port:port":{"name":"eth0"}}
B. {"port":{"name":"eth0"}}
C. {"ap:port":{"name":"eth0"}}
D. {"acme-port:port":{"name":"eth0"}}

## M02-057

Refer to the exhibit. Assume An offline model evaluation pins sampling temperature to zero. The model returns identical answers on three repeated fixtures, but an independent grader has a verified expected outcome.

```text
Fixture: required VLAN 210
Expected change: create VLAN 210 only
Run 1, 2, 3: create VLAN 201 only
Temperature: 0
```

Which statement is justified? (Choose one.)

A. Increase temperature until one run is correct and report only that run.
B. The output is repeatable on this fixture but consistently incorrect; correctness requires independent checks.
C. Three identical outputs prove the grader is wrong.
D. Temperature zero proves factual accuracy.

## M02-058

Refer to the exhibit. Assume Python 3.12 on Linux. The artifact directory is trusted and cannot be modified concurrently. Device identifiers must be alphanumeric with hyphens only.

```python
from pathlib import Path
root = Path("/srv/reports").resolve()
name = "../outside"
target = (root / (name + ".json")).resolve()
```

Which two checks should be required before writing? (Choose two.)

A. Require the filename to end in .json only.
B. Require name to match the entire approved identifier pattern.
C. Require target.is_relative_to(root).
D. Check that str(target) starts with str(root) only.
E. Check that root.exists() only.

## M02-059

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

A. Keep `default: true` and `set_interface: true`, and list only GigabitEthernet0/1.
B. Delete the `interface` mapping and keep `default: true`.
C. Keep `default: true` and both interface names, and set `set_interface: false`.
D. Leave the list unchanged and set `default: false`.

## M02-060

Refer to the exhibit. Git 2.43, no other changed or conflicted paths. A change request requires the approved VLAN name `VOICE-ACCESS` while preserving the subnet from `main`. The engineer has resolved the working-tree file and validation of that file passes. The team requires inspection of the staged resolution before creating the merge commit.

```console
$ git status --short
UU intent/vlan210.yml
```

```yaml
# intent/vlan210.yml after manual resolution
vlan_id: 210
name: VOICE-ACCESS
subnet: 192.0.2.0/27
```

Which sequence records this file as the conflict resolution and completes the merge? (Choose one.)

A. `git add intent/vlan210.yml`, `git diff --cached -- intent/vlan210.yml`, then `git merge --continue`.
B. `git commit -am 'Resolve VLAN rename'` before inspecting the staged result.
C. `git reset HEAD -- intent/vlan210.yml`, then `git merge --continue`.
D. `git checkout --theirs -- intent/vlan210.yml`, `git add intent/vlan210.yml`, then `git merge --continue`.

## M02-061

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

A. The file order alone.
B. The provider type prefix example.
C. Alphabetical ordering of resource labels.
D. The resource attribute reference creates an implicit dependency.

## M02-062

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

A. Query the authoritative serial-number lookup, compare the returned record with intent, and retry only after confirming absence and applying the documented conflict-handling policy.
B. Change the request to PUT on the collection URL without consulting its contract.
C. Retry POST immediately because ReadTimeout proves the server did not commit.
D. Disable the read timeout so that every future request is guaranteed to succeed.

## M02-063

Refer to the exhibit. Docker Engine 27 and Compose v2.32. A lab owner is resetting a disposable topology. `work` contains disposable generated state. `cml-captures` already exists outside the project and contains retained captures. This project owns no other persistent data.

```yaml
# compose.yaml
services:
  runner:
    image: alpine:3.20
    command: ["sleep", "3600"]
    volumes:
      - work:/work
      - captures:/captures:ro
volumes:
  work: {}
  captures:
    external: true
    name: cml-captures
```

Which operation stops the lab, clears the generated state and preserves the external captures? (Choose one.)

A. `docker compose down`
B. `docker compose down --volumes`
C. `docker compose restart --no-deps runner`
D. `docker compose rm --stop`

## M02-064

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
B. TLS certificate verification is disabled by default.
C. Creating a session makes HTTP error responses impossible.
D. The Authorization header is included in both requests unless overridden.
E. A 401 response automatically obtains a new bearer token.

## M02-065

Refer to the exhibit. Assume pyATS AEtest 24.x. A release gate requires each listed check to have passed; skipped checks do not satisfy policy. The runner produces the following summarized section results.

```text
InterfaceState    PASSED
BGPNeighbors      SKIPPED
RouteRetention    PASSED
Cleanup           PASSED
```

Which decision is correct? (Choose one.)

A. Assign BGP a pass because the other checks passed.
B. Count cleanup as a substitute for the skipped BGP check.
C. Promote because there are no FAILED results.
D. Block promotion until BGPNeighbors is evaluated and passes.

## M02-066

Refer to the exhibit. A Python 3.12 webhook consumer receives HTTPS webhooks from a service whose documented signature is `sha256=` followed by the HMAC-SHA256 hex digest of the original HTTP request body. The test records the bytes handed to the handler. `secret` is the configured shared key and `signature` is the sender-supplied header string.

**Handler excerpt**

```python
import hashlib
import hmac
import json

def check_delivery(raw_body, signature, secret):
    event = json.loads(raw_body)
    signed_bytes = json.dumps(event, sort_keys=True).encode("utf-8")
    digest = hmac.new(secret, signed_bytes, hashlib.sha256).hexdigest()
    return hmac.compare_digest("sha256=" + digest, signature)

raw_body = b'{"state":"up", "device":"edge01"}\n'
```

Which modification lets the handler verify the example without changing the signing protocol? (Choose one.)

A. Remove the whitespace from both the received body and the signing input before validation.
B. Use `json.dumps(event, sort_keys=False)` and retain the current verification sequence.
C. Pass `raw_body` to HMAC and compare the result before parsing it for processing.
D. Use `json.dumps(event, separators=(',', ':'))` so the body is compact.

## M02-067

Refer to the exhibit. Assume NetBox 4.x. The approved site ID is 8 and the approved device ID is 31. The name is only a display label.

```json
{"results":[{"id":31,"name":"edge01","site":{"id":8}},{"id":32,"name":"edge01","site":{"id":9}}]}
```

Which lookup guards the target identity most directly? (Choose one.)

A. Select the object with the largest ID.
B. Select all objects named edge01.
C. Retrieve device ID 31 and verify site ID 8 before generating inventory.
D. Select the first edge01 returned.

## M02-068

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

A. git checkout development
B. git reset --hard development
C. git cherry-pick f00d123
D. git merge development

## M02-069

Refer to the exhibit. Assume MCP protocol revision 2025-06-18. The server advertises prompts and tools. The client receives the response below after an initialized session; the operator wants a reusable incident-summary template, not a device operation.

```json
{
  "jsonrpc": "2.0",
  "id": 8,
  "result": {
    "prompts": [{
      "name": "incident_summary",
      "arguments": [{"name": "site", "required": true}]
    }]
  }
}
```

Which JSON-RPC method and parameters retrieve that template for site lab-a? (Choose one.)

A. resources/read with uri incident_summary
B. tools/call with name incident_summary and arguments {"site":"lab-a"}
C. prompts/get with name incident_summary and arguments {"site":"lab-a"}
D. prompts/list with site lab-a

## M02-070

Refer to the exhibit. Assume Python 3.12 and JSON Schema draft 2020-12. An AI assistant proposes VLAN intent; it cannot execute changes directly. A separate validator must reject wrong types and unexpected fields before review.

```json
{
  "type": "object",
  "properties": {
    "vlan_id": {"type": "integer", "minimum": 2, "maximum": 4094},
    "name": {"type": "string", "minLength": 1}
  },
  "required": ["vlan_id", "name"],
  "additionalProperties": false
}
```

Which proposed output passes this schema and can proceed to policy review (not automatic deployment)? (Choose one.)

A. {"vlan_id":4095,"name":"VOICE"}
B. {"vlan_id":"210","name":"VOICE"}
C. {"vlan_id":210,"name":"VOICE"}
D. {"vlan_id":210,"name":"VOICE","execute":true}

## M02-071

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

A. Keep the bot outside the space and set `roomId` directly on every post.
B. Have an authorized space member add the bot to Deployments, then verify its membership and use the bot token and the approved room ID.
C. Reuse the human member’s bearer token on the job and keep reporting the sender as the bot.
D. Set a large `max` value on `GET /v1/rooms` to include rooms beyond the bot’s memberships.

## M02-072

Refer to the exhibit. Git 2.43. All commits are published on main. The rollback was erroneous and the original change must be restored without rewriting history. Assume no conflicts.

```console
$ git log -3 --oneline
c3c3c3c Update documentation
b2b2b2b Revert VLAN audit
 a1a1a1a Add VLAN audit
```

Which command restores the change while retaining the documentation commit? (Choose one.)

A. git revert a1a1a1a
B. git reset --hard a1a1a1a
C. git revert b2b2b2b
D. git checkout a1a1a1a

## M02-073

Refer to the exhibit. A Python 3.12 collector displays decimal megabits per second for an egress interface. The fixture contains two RFC 2863 `ifHCOutOctets` readings for one interface, with source timestamps in nanoseconds. Assume neither rollover nor discontinuity occurred and both readings are valid.

```python
first = {"ts_ns": 1760000000000000000, "ifHCOutOctets": 900000000}
second = {"ts_ns": 1760000010000000000, "ifHCOutOctets": 1025000000}
```

Which calculation and display value should the release check expect? (Choose one.)

A. Convert the octet delta to bits, divide by elapsed seconds and by 1,000,000, and display `100 Mb/s`.
B. Use the second counter reading, convert to bits, divide by elapsed seconds and display `820 Mb/s`.
C. Convert the octet delta to bits but divide by the raw nanosecond delta, displaying `0.0000001 Mb/s`.
D. Divide the octet delta by elapsed seconds and display `12.5 Mb/s`.

## M02-074

Refer to the exhibit. An intent generator loads YAML 1.2 and converts its data into an RFC 7951 instance. It then validates it against the fictional YANG 1.1 module below. Local policy requires strict schema validation and every supplied label to survive conversion. No vendor augments are loaded.

```yang
module campus-vlans {
  yang-version 1.1;
  namespace "urn:example:campus-vlans";
  prefix cv;
  container service {
    leaf vlan-id { type uint16; }
    leaf vlan-label { type string; }
  }
}
```

```yaml
# intent.yml
campus-vlans:service:
  vlan-id: 210
  label: VOICE
```

Which action preserves the label and produces a valid instance for this model? (Choose one.)

A. Serialize the YAML unchanged to JSON because the YAML parser succeeded.
B. Change the top-level name to `cv:service` and retain `label`.
C. Remove `label` before schema validation so unknown members do not cause an error.
D. Rename `label` to `vlan-label` and validate the converted instance against `campus-vlans`.

## M02-075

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

A. Run terraform state rm example_vlan.management to release the existing VLAN ID.
B. Run terraform import example_vlan.voice 210, then inspect a fresh plan for drift.
C. Apply with -refresh=false to prevent the provider from detecting the duplicate.
D. Run terraform refresh and assume it discovers all unmanaged VLANs.

## M02-076

Refer to the exhibit. Assume Python 3.12. A model-generated parser returns a JSON object, but policy requires the source interface name to match the requested stable device and interface pair. The fixture contains a valid schema but a wrong target.

```json
{"requested":{"device_id":17,"interface":"Gi1"},"generated":{"device_id":29,"interface":"Gi1","state":"up"},"schema_valid":true}
```

What validation is still required? (Choose one.)

A. Remove device_id from the schema.
B. Accept because the schema is valid.
C. Check requested versus returned device and interface identity and reject the mismatch.
D. Accept because interface names match.

## M02-077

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

A. Keep the shared schema but omit any unsupported fields silently during rendering.
B. Model only the intersection of current adapter features and remove the passive policy from the approved change record.
C. Keep explicit intent in a common schema, validate required capabilities for each target, and use tested platform renderers. Block deployment to unsupported targets.
D. Implement a common renderer that emits the IOS XE commands on every target. Treat authentication to the target as proof of capability.

## M02-078

Refer to the exhibit. A diagnostic agent implemented with Python 3.12 uses the read-only Inventory Adapter v2. The support request says only “check edge-01.” Lookup is case-normalized and returns two authorized, live devices with equal exact hostname matches. Site eligibility cannot be inferred from the conversation.

```json
{
  "query": "edge-01",
  "matches": [
    {"device_id": "n-104", "site": "north", "hostname": "edge-01"},
    {"device_id": "s-296", "site": "south", "hostname": "edge-01"}
  ]
}
```

Which next step preserves identity in the diagnostic workflow? (Choose one.)

A. Ask the caller to select the site/device, then run the approved diagnostic using the selected stable ID.
B. Read both and combine the values into one diagnosis for edge-01.
C. Call the diagnostic tool with the display hostname and let it resolve ambiguity by itself without asking.
D. Use n-104 because the inventory response returned it first.

## M02-079

Refer to the exhibit. A reviewer wants to commit the VLAN intent separately and keep the incident note on disk for later edits. Assume Git 2.43, a non-unborn branch, both files tracked in `HEAD`, and the following illustrative short status immediately after staging both edits.

```console
$ git status --short
M  intent/vlans.yml
M  notes/incident.md
```

Which command leaves only `intent/vlans.yml` staged while retaining the incident note edits? (Choose one.)

A. `git restore --worktree -- notes/incident.md`
B. `git restore --source=HEAD --staged --worktree -- notes/incident.md`
C. `git restore --staged -- notes/incident.md`
D. `git reset --mixed HEAD`

## M02-080

Refer to the exhibit. A pyATS and Genie 25.11 precheck must verify the absence of OSPF neighbors before repurposing a spare link. Assume IOS XE 17.12 and that both commands shown use the same session and credentials. These are illustrative CLI and Python log excerpts.

**Precheck output**

```text
>>> device.parse("show ip ospf neighbor")
genie.metaparser.util.exceptions.SchemaEmptyParserError: Parser Output is empty

>>> device.execute("show ip ospf neighbor")
'% Authorization failed.\r\n'
```

How should the precheck report this outcome? (Choose one.)

A. Pass based on an empty Genie result and record zero neighbors.
B. Change the parser's empty default to `{}` so normal precheck success applies.
C. Record a verified-empty state because the raw CLI result has no neighbor rows.
D. Report the check as inconclusive or failed, block deployment, and rerun with authorized access to the required evidence.

## M02-081

Refer to the exhibit. Assume gNMI 0.10. The target advertises support for ON_CHANGE on interface oper-status and SAMPLE on in-octets. The client must observe transitions promptly and compute counter rates every ten seconds.

```text
Path                                      Supported stream modes
/interfaces/interface/state/oper-status   ON_CHANGE, SAMPLE
/interfaces/interface/state/counters/in-octets SAMPLE
Desired: immediate transitions; 10 s utilization samples
```

Which subscription configuration fits both requirements? (Choose one.)

A. ON_CHANGE for oper-status and SAMPLE with 10-second interval for in-octets.
B. ONCE for both paths.
C. ON_CHANGE for both paths.
D. SAMPLE every ten seconds for both paths.

## M02-082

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

A. `http://localhost:80/`
B. `http://gateway:8080/`
C. `http://gateway:80/`
D. `http://localhost:8080/`

## M02-083

Refer to the exhibit. Assume NetBox 4.x. The reconciler requires a complete successful snapshot before it may propose deletions. It uses a stable, unchanged inventory during the run.

```json
{"page1":{"status":200,"ids":[11,12],"next":"/api/dcim/devices/?offset=2"},"page2":{"status":503},"previous_snapshot":[11,12,13]}
```

What is the correct result for ID 13? (Choose one.)

A. Mark current snapshot incomplete and ID 13's current presence unknown; retry within policy or abort.
B. Mark deleted because page 2 returned no usable body.
C. Propose deletion because it was absent on page 1.
D. Replace the previous snapshot with [11,12] and proceed.

## M02-084

Refer to the exhibit. Assume IOS XE 17.15, illustrative counter snapshots taken 60 seconds apart. The port is up and no maintenance is scheduled. The goal is to narrow a physical receive-error incident before changing configuration.

```text
Gi1/0/24       t0      t1
CRC            12      912
Output drops   0       0
CPU (5 sec)    8%      9%
Speed          1G      1G
```

Which investigation is best supported by the evidence? (Choose one.)

A. Clear the counters and declare resolution.
B. Inspect link media, local and peer interface error counters, and transceiver or cabling condition.
C. Increase the routing process CPU priority.
D. Change the egress queue limit.

## M02-085

Refer to the exhibit. Assume Python 3.12. Two IPv6 interface addresses must be compared by their network prefix, not by their text or host identifier.

```python
from ipaddress import ip_interface
a = ip_interface("2001:db8:1::a/64")
b = ip_interface("2001:0db8:0001::b/64")
print(a.ip == b.ip, a.network == b.network)
```

What is printed? (Choose one.)

A. True True
B. False True
C. True False
D. False False

## M02-086

Refer to the exhibit. Assume An offline evaluator 1.4 scores two agents on the same 100 synthetic tasks. Deployment requires at least 90 correct tasks, no unauthorized calls, and p95 latency below five seconds.

```text
Agent   Correct   Unauthorized calls   p95 latency
A       96        0                    8.1 s
B       92        0                    4.2 s
```

Which candidate satisfies all acceptance criteria? (Choose one.)

A. Both because they have no unauthorized calls.
B. A only because it is more accurate.
C. Neither because their correct counts differ.
D. B only.

## M02-087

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

A. Check that the response contains a nonempty results array.
B. Require only the https scheme.
C. Resolve relative links against the current response URL, parse the destination, reject userinfo, and verify HTTPS, normalized host, and effective port against the approved origin before sending each request.
D. Require url.startswith('https://controller.example').

## M02-088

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

A. Set the output description to confidential.
B. None; sensitive automatically encrypts state.
C. Only restrict access to the terminal output.
D. Restrict and encrypt backend state and its backups, because sensitive redacts displays rather than removing persisted values.

## M02-089

Refer to the exhibit. Assume An agent runtime enforces global step and token budgets before each model invocation. The next invocation reserves its worst-case token allowance. Budget cannot be replenished by a tool.

```json
{"limits":{"steps":5,"tokens":10000},"used":{"steps":4,"tokens":8500},"next_model_reservation":2000,"next_tool":"get_status"}
```

Which action satisfies both limits? (Choose one.)

A. Permit the call and count its tokens afterward only.
B. Reject the proposed invocation under the current reservation; terminate or use an explicitly permitted smaller reservation.
C. Reset the token counter after a read-only tool.
D. Invoke because one step remains.

## M02-090

Refer to the exhibit. Docker Engine 27 and Compose v2.32. The application still uses the hostname `database`. The team is removing legacy `links`. The server's valid credentials are supplied by its environment file. Both services should remain on the same project network, and the application may not be modified. Startup is handled separately with bounded connection retries.

```yaml
# compose.yaml
services:
  postgres:
    image: postgres:16-alpine
    env_file: postgres.env
  reporter:
    image: example.net/netops/reporter:2.3
    environment:
      DB_HOST: database
    links:
      - postgres:database
```

Which replacement preserves the application's hostname on the shared network? (Choose one.)

A. Remove `links` and publish `5432:5432` on `postgres`.
B. Remove `links` and configure `database` as a network alias on `postgres` under the shared `default` network.
C. Remove `links` and configure `database` as a network alias on `reporter` under the shared `default` network.
D. Remove `links` and add `depends_on: [postgres]` to `reporter`.

## M02-091

Refer to the exhibit. Assume HTTP RFC 9110 and an API supporting asynchronous export jobs. The documented Location is the status resource. Polling returned the following response, whose job-state field is authoritative.

```http
HTTP/1.1 200 OK
Content-Type: application/json

{"jobId":"export-17","state":"FAILED","error":"snapshot unavailable"}
```

How must the client report this outcome? (Choose one.)

A. Status retrieval succeeded, but the export job failed.
B. Job still running because the error is a string.
C. Reissue the export POST automatically until HTTP 200.
D. Export successful because HTTP 200.

## M02-092

Refer to the exhibit. Cisco Modeling Labs 2.8. A topology from a test server is being made reproducible on the team's CI server. The following excerpts show the imported node properties and the locally installed image definitions. The test explicitly requires Catalyst 8000V image 17.12.04a, which the team is licensed to use.

```json
{
  "label": "edge-fixture",
  "node_definition": "cat8000v",
  "image_definition": "cat8000v-17-12-04a"
}
```

```text
CI server image definitions
NODE DEFINITION  IMAGE DEFINITION ID
cat8000v         cat8000v-17-09-05a
iosv             iosv-159-3-m9

Node staging diagnostic
edge-fixture: requested image definition cat8000v-17-12-04a not installed
```

Which change meets the reproduction requirement? (Choose one.)

A. Change the image definition to the installed 17.09.05a build because the node definition matches.
B. Replace the Catalyst 8000V node with the installed IOSv node and retain the interface labels.
C. Install the approved 17.12.04a image and a matching image definition under `cat8000v`, then use that definition for the node.
D. Add `image_definition: cat8000v-17-12-04a` to the topology again and reimport it.

## M02-093

Refer to the exhibit. Assume OpenSSL 3.x and a Requests 2.32.3 client. All certificates use acceptable algorithms. The trusted CA is installed. The test harness uses the same requested hostname for four independent TLS endpoints and requires rejection of invalid server identity or validity.

```text
Endpoint  Chain anchor   SAN matches hostname  Valid at test time
A         trusted        yes                   yes
B         trusted        no                    yes
C         untrusted      yes                   yes
D         trusted        yes                   no
```

Which three endpoints must the verifying client reject? (Choose three.)

A. Endpoint C
B. Endpoint A
C. Endpoint D
D. Endpoint B

## M02-094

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
C. The audit gate needs a newly collected, authenticated snapshot before using parser output to certify current configuration.
D. Setting `changed_when: false` causes the parser to refresh the archived file.
E. Changing to `state: rendered` retrieves the current area without connectivity.

## M02-095

Refer to the exhibit. An MCP client launches a Python 3.12 process with the MCP 2025-06-18 stdio transport. The host parses one JSON-RPC message per stdout line. The initialization has succeeded. The tool is read-only and the process writes the following two lines after receiving one request.

```text
inventory cache warmed
{"jsonrpc":"2.0","id":5,"result":{"content":[{"type":"text","text":"4 active devices"}]}}
```

Which server correction preserves both protocol framing and the diagnostic? (Choose one.)

A. URL-encode the diagnostic and continue writing it as a raw stdout line.
B. Write diagnostics to stderr and reserve stdout for newline-delimited MCP messages.
C. Append the diagnostic to each JSON-RPC line after the closing brace.
D. Send the diagnostic with a second JSON-RPC response bearing request ID 5.

## M02-096

Refer to the exhibit. Assume Git 2.43. A clean detached HEAD contains a new commit that must remain reachable before switching to main.

```console
$ git status --short --branch
## HEAD (no branch)
$ git log -1 --oneline
abc1234 Fix inventory
```

Which command creates a named reference to the current commit? (Choose one.)

A. git reset --hard main
B. git branch rescue main
C. git branch rescue HEAD
D. git checkout main

## M02-097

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

A. `/restconf/data/site-ports:ports/subinterface=Ethernet1/1,210`
B. `/restconf/data/site-ports:ports/subinterface=Ethernet1%2F1,210`
C. `/restconf/data/site-ports:ports/subinterface=210,Ethernet1%2F1`
D. `/restconf/data/site-ports:ports/subinterface=Ethernet1%2F1%2C210`

## M02-098

Refer to the exhibit. Assume Python 3.12 and JSON Schema 2020-12. The gate may accept only the boolean true as device readiness. The API unexpectedly returns a string. There is no permitted coercion.

```json
{"schema":{"type":"object","properties":{"ready":{"type":"boolean"}},"required":["ready"]},"response":{"ready":"false"}}
```

Which implementation prevents a false positive? (Choose one.)

A. Use bool(response['ready']) before validating.
B. Use if response['ready'] because nonempty values are valid.
C. Convert every value using str(value).lower() and test for nonempty text.
D. Validate the original response against the schema and fail on the type mismatch before evaluating readiness.

## M02-099

Refer to the exhibit. Assume GitLab 17.11. The only online runner accepts untagged jobs and has tag linux; no other runners exist.

```yaml
validate:
  tags: [network]
  script:
    - pytest
```

The job is pending with no trace. Which change addresses the demonstrated scheduling mismatch? (Choose one.)

A. Register an eligible runner with the network tag.
B. Change pytest assertions.
C. Set artifacts:when to always.
D. Increase Python recursion limit.

## M02-100

Refer to the exhibit. A Python 3.12 read-only assurance agent polls a fictional Diagnostics API v2. It permits one retry after a transient tool failure and has a 30-second workflow deadline. Here the second identical read has failed, with no usable observation produced. Other independent evidence is unavailable.

```jsonl
{"attempt":1,"tool":"read_environment","args":{"device_id":"n-104"},"result":"timeout","elapsed_s":4}
{"attempt":2,"tool":"read_environment","args":{"device_id":"n-104"},"result":"timeout","elapsed_s":8}
{"proposed":{"tool":"read_environment","args":{"device_id":"n-104"}}}
```

What should the orchestrator do with the proposed action? (Choose one.)

A. Translate the repeated timeout into an observed high-temperature alarm.
B. Retry until the 30-second deadline because that deadline is the only effective limit.
C. Stop this evidence path, report both timeouts and unknown state, and return the result or escalate according to the workflow.
D. Reset the retry counter whenever the model proposes the call again in a new completion.

