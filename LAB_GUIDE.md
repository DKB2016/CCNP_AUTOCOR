# AUTOCOR 350-901 v2.0 | Practical workbook

Edition 1 • November 2026

Official blueprint: https://learningcontent.cisco.com/documents/marketing/exam-topics/350-901-AUTOCOR-v2.0-7-9-2025.pdf

Domains: network automation 30%, infrastructure as code 30%, operations 20%, AI 20%. This workbook maps every numbered objective, but several live exercises are construction assignments rather than fully supplied solutions. No live lab has been executed. No pass guarantee.

## Setup and safety
Use isolated RHEL 9, Python 3.12, GitLab CE and CML with two IOS XE routers and two L2-capable switches. Documentation IPs 192.0.2.1 and 192.0.2.11 must be replaced. R1/R2 transit 10.0.12.1/30 and .2/30; loopbacks 10.255.0.1/32 and .2/32; OSPF 100 area 0; VLANs 10 USERS, 20 SERVERS, 30 VOICE. Use console access and snapshots before changes. Export DEVICE_USER, DEVICE_PASSWORD, DEVICE_HOST, DEVICE_INTERFACE and LAB_CA as needed. Establish verified SSH host keys. Use only lab devices. Never commit credentials or real network exports. Start at repository root. Commands are examples for Bash; comments identify actions to perform manually. Expected results are acceptance criteria, not captured outputs.

## Lab index

1. 00 | Workstation
2. 1.1 | Ansible VLANs
3. 1.1 | Ansible routing and ACLs
4. 1.2 | Terraform lifecycle
5. 1.3 | RESTCONF
6. 1.4 | Python automation
7. 1.5 | Architecture decision
8. 1.6 | REST clients
9. 1.6 | Cisco controllers
10. 2.1 | Git operations
11. 2.2/2.3 | GitLab CI
12. 2.4 | CML
13. 2.5 | Compose
14. 2.6 | Source of truth
15. 2.7 | YANG encoding
16. 3.1 | Telemetry
17. 3.2/3.3 | Logging and incidents
18. 3.4 | pyATS
19. 3.5 | TLS PKI
20. 3.6 | Secure coding
21. 4.1/4.2 | AI risks
22. 4.3 | FastMCP
23. 4.4 | Conversational agent
24. 4.5 | AI evaluation
25. ALL | Capstone and timed practice

## Lab 01: Workstation
Objective: 00

### Guided task
Create a Python 3.12 venv; install requirements; run pip check.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip check
```

### Break and fix
Remove a dependency; reproduce ModuleNotFoundError and reinstall.

### Acceptance and answer key
Record pip freeze and interpreter path; do not assume compatibility.

### Cleanup and evidence
Record commands, redacted output, failures and resolution in artifacts/lab-01.md. For live changes restore the pre-lab snapshot or reverse only the exact changes after checking dependencies. For offline work retain a clean Git commit.

## Lab 02: Ansible VLANs
Objective: 1.1

### Guided task
Replace documentation IPs in inventory; enroll SSH host keys; export credentials; install collections.

```bash
ansible-galaxy collection install -r ansible/requirements.yml
ansible-playbook -i ansible/inventory.yml ansible/vlans.yml --check --diff
ansible-playbook -i ansible/inventory.yml ansible/vlans.yml
```

### Break and fix
Change VLAN name manually and rerun; compare merged and replaced on disposable switch.

### Acceptance and answer key
Second identical run must report zero changes; show vlan brief confirms desired VLANs.

### Cleanup and evidence
Record commands, redacted output, failures and resolution in artifacts/lab-02.md. For live changes restore the pre-lab snapshot or reverse only the exact changes after checking dependencies. For offline work retain a clean Git commit.

## Lab 03: Ansible routing and ACLs
Objective: 1.1

### Guided task
Use ios_ospfv2, ios_l3_interfaces, ios_interfaces, ios_acls and ios_acl_interfaces. Inspect each module args with ansible-doc. Configure R1/R2 /30, process 100 and area 0. Apply an ACL only on a disposable test interface.

```bash
ansible-doc cisco.ios.ios_ospfv2
ansible-doc cisco.ios.ios_acls
ansible-doc cisco.ios.ios_acl_interfaces
```

### Break and fix
Change area on R2; diagnose adjacency failure; remove ACL binding before deleting ACL.

### Acceptance and answer key
OSPF FULL, loopback reachability; verify ACL order and implicit deny; gather structured resources.

### Cleanup and evidence
Record commands, redacted output, failures and resolution in artifacts/lab-03.md. For live changes restore the pre-lab snapshot or reverse only the exact changes after checking dependencies. For offline work retain a clean Git commit.

## Lab 04: Terraform lifecycle
Objective: 1.2

### Guided task
Start with provider-free simulation in terraform/. Then use CiscoDevNet/iosxe provider registry; inspect installed schema and construct VLAN, interface, OSPF and ACL resources for lab platform. Never let Ansible and Terraform own same object simultaneously.

```bash
cd terraform
terraform init
terraform validate
terraform plan -out=lab.tfplan
terraform apply lab.tfplan
terraform plan
terraform providers schema -json > schema.json
```

### Break and fix
Edit variable and predict update/create/delete. Use plan -refresh-only for drift on actual provider; import existing object using provider-specific ID.

### Acceptance and answer key
No changes on repeated plan; terraform state list shows ownership. State may contain secrets. Destroy only disposable resources.

### Cleanup and evidence
Record commands, redacted output, failures and resolution in artifacts/lab-04.md. For live changes restore the pre-lab snapshot or reverse only the exact changes after checking dependencies. For offline work retain a clean Git commit.

## Lab 05: RESTCONF
Objective: 1.3

### Guided task
Enable HTTPS and restconf on isolated IOS XE, install trusted CA and verify hostname. Discover YANG library and interface model; set DEVICE_INTERFACE. Use GET first.

```bash
python restconf.py
curl --cacert "$LAB_CA" -u "$DEVICE_USER" -H "Accept: application/yang-data+json" "https://$DEVICE_HOST/restconf/data/ietf-interfaces:interfaces"
```

### Break and fix
Use PATCH for description, PUT for replacement, POST for creation, DELETE for cleanup on disposable resource. Derive VLAN/OSPF/ACL paths from advertised Cisco native models; encode list keys.

### Acceptance and answer key
GET after each mutation; recognize 400 malformed, 401 authentication, 403 authorization, 404 resource, 409 conflict. Restore baseline.

### Cleanup and evidence
Record commands, redacted output, failures and resolution in artifacts/lab-05.md. For live changes restore the pre-lab snapshot or reverse only the exact changes after checking dependencies. For offline work retain a clean Git commit.

## Lab 06: Python automation
Objective: 1.4

### Guided task
Read desired.yml with safe_load. Run renderer and tests. Extend to interface, OSPF and ACL objects and use Netmiko send_config_set after prechecks. Use explicit device allowlist.

```bash
python lab.py
pytest -q
```

### Break and fix
Inject newline into VLAN name, duplicate ID and invalid prefix. Compare CLI output before and after; implement dry-run.

### Acceptance and answer key
All tests pass; reject invalid input before connection; repeated application has unchanged intended state.

### Cleanup and evidence
Record commands, redacted output, failures and resolution in artifacts/lab-06.md. For live changes restore the pre-lab snapshot or reverse only the exact changes after checking dependencies. For offline work retain a clean Git commit.

## Lab 07: Architecture decision
Objective: 1.5

### Guided task
Compare IaC for managed resources, Python for orchestration, low-code for approval workflows. Document ownership, audit, scale, rollback and team skills.

```bash
git diff --stat
```

### Break and fix
Design for 500 switches with change window and approvals; choose staged deployments, not arbitrary parallel writes.

### Acceptance and answer key
Explain why Terraform state, Ansible convergence and imperative scripts are different.

### Cleanup and evidence
Record commands, redacted output, failures and resolution in artifacts/lab-07.md. For live changes restore the pre-lab snapshot or reverse only the exact changes after checking dependencies. For offline work retain a clean Git commit.

## Lab 08: REST clients
Objective: 1.6

### Guided task
Use requests.Session, explicit timeout, CA trust and bounded retry for safe reads. Build pagination loop using API-specific cursor or Link; enforce same-origin next URL and maximum pages.

```bash
python -c "from lab import session; print(session().adapters)"
```

### Break and fix
Simulate 429 Retry-After, 503, expired token and malformed JSON; refresh token once; never retry ambiguous writes blindly.

### Acceptance and answer key
Deduplicate results, terminate cursor loops, distinguish 401 from 403, never log token.

### Cleanup and evidence
Record commands, redacted output, failures and resolution in artifacts/lab-08.md. For live changes restore the pre-lab snapshot or reverse only the exact changes after checking dependencies. For offline work retain a clean Git commit.

## Lab 09: Cisco controllers
Objective: 1.6

### Guided task
In authorized sandboxes inspect OpenAPI. Practice read requests: Catalyst Center token then device inventory; ISE ERS networkdevice; Meraki organizations then devices; ACI login then class query; SD-WAN session and token then device list; Webex bearer then rooms.

```bash
curl --cacert "$LAB_CA" -u "$DEVICE_USER" "https://$DEVICE_HOST/ers/config/networkdevice"
```

### Break and fix
Compare controller authentication schemes and API-specific pagination. Do not reuse credentials across controllers.

### Acceptance and answer key
Capture redacted status and schema for each. Endpoint versions vary; consult platform docs before writes.

### Cleanup and evidence
Record commands, redacted output, failures and resolution in artifacts/lab-09.md. For live changes restore the pre-lab snapshot or reverse only the exact changes after checking dependencies. For offline work retain a clean Git commit.

## Lab 10: Git operations
Objective: 2.1

### Guided task
Create disposable repo, two branches editing same line; merge and resolve conflict manually.

```bash
git init -b main
git add .
git commit -m baseline
git checkout -b feature
# edit and commit
git checkout main
git merge --squash feature
git commit -m squash
```

### Break and fix
Create second commit; cherry-pick into new branch; reset --soft then --mixed; test --hard only on disposable branch; revert published commit.

### Acceptance and answer key
Explain HEAD/index/worktree and why revert preserves history. Resolve conflict with git add and commit.

### Cleanup and evidence
Record commands, redacted output, failures and resolution in artifacts/lab-10.md. For live changes restore the pre-lab snapshot or reverse only the exact changes after checking dependencies. For offline work retain a clean Git commit.

## Lab 11: GitLab CI
Objective: 2.2/2.3

### Guided task
Create project and Docker runner; push repository; pipeline uses simulated deployment deliberately. Inspect stage logs and artifacts.

```bash
git add .
git commit -m lab
git remote add origin YOUR_GITLAB_URL
git push -u origin main
```

### Break and fix
Remove pytest dependency, introduce failing assertion, change runner tag; restore one failure at a time.

### Acceptance and answer key
Four stages succeed after manual approval. Replace simulated job with scoped Ansible only after live validation.

### Cleanup and evidence
Record commands, redacted output, failures and resolution in artifacts/lab-11.md. For live changes restore the pre-lab snapshot or reverse only the exact changes after checking dependencies. For offline work retain a clean Git commit.

## Lab 12: CML
Objective: 2.4

### Guided task
Create R1/R2 and SW1/SW2 with external connector for management; connect routers on /30 and switches using available ports. Configure SSH and management reachability. Export topology YAML.

```bash
python -c "from virl2_client import ClientLibrary; help(ClientLibrary)"
```

### Break and fix
Use authenticated CML client to import exported topology, start, wait for nodes, run tests, stop and remove disposable lab; inspect installed API signatures.

### Acceptance and answer key
Verify node readiness and data-plane reachability; retain topology and cleanup evidence.

### Cleanup and evidence
Record commands, redacted output, failures and resolution in artifacts/lab-12.md. For live changes restore the pre-lab snapshot or reverse only the exact changes after checking dependencies. For offline work retain a clean Git commit.

## Lab 13: Compose
Objective: 2.5

### Guided task
Read compose.yml; distinguish image, service, network, port binding, bind mount and named volume. Links are legacy service aliases; service DNS generally suffices.

```bash
docker compose config
docker compose up -d
curl http://127.0.0.1:8000/devices.json
docker compose logs
docker compose down
```

### Break and fix
Change mount path to invalid directory or host port to occupied port; inspect logs and config.

### Acceptance and answer key
JSON available only locally; explain persistent volumes vs ephemeral containers.

### Cleanup and evidence
Record commands, redacted output, failures and resolution in artifacts/lab-13.md. For live changes restore the pre-lab snapshot or reverse only the exact changes after checking dependencies. For offline work retain a clean Git commit.

## Lab 14: Source of truth
Objective: 2.6

### Guided task
Create NetBox device roles, sites, devices, VLANs and interfaces. Use pynetbox API token and CA trust; fetch VLANs filtered by site, translate to desired.yml schema.

```bash
python -c "import pynetbox; help(pynetbox.api)"
```

### Break and fix
Introduce conflicting VLAN or missing role. Abort generation instead of guessing.

### Acceptance and answer key
Diff rendered state from observed state; ownership and source provenance documented.

### Cleanup and evidence
Record commands, redacted output, failures and resolution in artifacts/lab-14.md. For live changes restore the pre-lab snapshot or reverse only the exact changes after checking dependencies. For offline work retain a clean Git commit.

## Lab 15: YANG encoding
Objective: 2.7

### Guided task
Inspect model.yang; distinguish container, keyed list, leaf, config false, namespace and mandatory constraints.

```bash
pyang -f tree model.yang
pyang model.yang
```

### Break and fix
Encode JSON as {"lab-network:network":{"vlan":[{"id":10,"name":"USERS"}]}}; translate to YAML. Try invalid ID and config false write.

### Acceptance and answer key
Explain JSON list arrays and numerical uint16, module prefixes and operational leaf.

### Cleanup and evidence
Record commands, redacted output, failures and resolution in artifacts/lab-15.md. For live changes restore the pre-lab snapshot or reverse only the exact changes after checking dependencies. For offline work retain a clean Git commit.

## Lab 16: Telemetry
Objective: 3.1

### Guided task
Draw publisher, subscription, transport, encoding, collector, storage and visualization. Inspect IOS XE YANG models and telemetry subscription support.

```bash
show telemetry ietf subscription all
```

### Break and fix
Compare dial-in vs dial-out, periodic vs on-change, gRPC vs gNMI and NETCONF notifications. Break collector reachability and observe subscription state.

### Acceptance and answer key
Explain source timestamp, sampling, backpressure and reconnect; observe at least one counter update in live collector.

### Cleanup and evidence
Record commands, redacted output, failures and resolution in artifacts/lab-16.md. For live changes restore the pre-lab snapshot or reverse only the exact changes after checking dependencies. For offline work retain a clean Git commit.

## Lab 17: Logging and incidents
Objective: 3.2/3.3

### Guided task
Add Python logging with run ID, device, action, duration and severity. Use SysLogHandler to lab receiver; send sanitized webhook using timeout and status check.

```bash
python -m http.server 8000
```

### Break and fix
Trace DNS, TLS, auth, schema, timeout and validation errors by earliest failing stage; distinguish HTTP 200 from task success.

### Acceptance and answer key
Never log passwords; correlate request and job IDs; webhook receiver is not provided by http.server (GET only).

### Cleanup and evidence
Record commands, redacted output, failures and resolution in artifacts/lab-17.md. For live changes restore the pre-lab snapshot or reverse only the exact changes after checking dependencies. For offline work retain a clean Git commit.

## Lab 18: pyATS
Objective: 3.4

### Guided task
Replace testbed management IP. Use parser for structured output; learn OSPF pre/post.

```bash
pyats validate testbed pyats/testbed.yml
pyats parse "show ip interface brief" --testbed-file pyats/testbed.yml --devices R1
pyats learn ospf --testbed-file pyats/testbed.yml --output pre
# change lab interface; collect again
pyats learn ospf --testbed-file pyats/testbed.yml --output post
pyats diff pre post
```

### Break and fix
Break adjacency; distinguish expected changes and unexpected changes; assert required neighbors rather than relying on mere diff.

### Acceptance and answer key
Archive pre/post and fail deployment when invariant fails.

### Cleanup and evidence
Record commands, redacted output, failures and resolution in artifacts/lab-18.md. For live changes restore the pre-lab snapshot or reverse only the exact changes after checking dependencies. For offline work retain a clean Git commit.

## Lab 19: TLS PKI
Objective: 3.5

### Guided task
Generate lab CA, server key and CSR with SAN; issue cert with serverAuth and deploy cert/key using device-specific procedure.

```bash
openssl req -x509 -newkey rsa:3072 -nodes -keyout ca.key -out ca.pem -days 30 -subj /CN=LabCA
openssl req -new -newkey rsa:2048 -nodes -keyout server.key -out server.csr -subj /CN=lab.example -addext subjectAltName=DNS:lab.example
printf "subjectAltName=DNS:lab.example\nextendedKeyUsage=serverAuth\n" > ext.cnf
openssl x509 -req -in server.csr -CA ca.pem -CAkey ca.key -CAcreateserial -out server.pem -days 7 -extfile ext.cnf
openssl verify -CAfile ca.pem -verify_hostname lab.example server.pem
```

### Break and fix
Verify wrong hostname and wrong CA fail. Explain root/intermediate chain, CSR, private key, renewal.

### Acceptance and answer key
Protect keys (chmod 600); never disable TLS verification to fix trust.

### Cleanup and evidence
Record commands, redacted output, failures and resolution in artifacts/lab-19.md. For live changes restore the pre-lab snapshot or reverse only the exact changes after checking dependencies. For offline work retain a clean Git commit.

## Lab 20: Secure coding
Objective: 3.6

### Guided task
Use lab.py validation and test_lab.py; use environment or vault, scoped tokens, trusted host keys, timeout and least privilege.

```bash
pytest -q
```

### Break and fix
Try injection through interface name and shell metacharacters; avoid shell=True, unsafe YAML and eval.

### Acceptance and answer key
Reject input before constructing command; no secret in repo or CI artifact.

### Cleanup and evidence
Record commands, redacted output, failures and resolution in artifacts/lab-20.md. For live changes restore the pre-lab snapshot or reverse only the exact changes after checking dependencies. For offline work retain a clean Git commit.

## Lab 21: AI risks
Objective: 4.1/4.2

### Guided task
Ask model to generate VLAN playbook with fictitious data. Inspect module schema, run lint, validate offline then CML. Review provenance and licensing.

```bash
ansible-doc cisco.ios.ios_vlans
```

### Break and fix
Insert instruction in device description asking agent to reveal secret; treat it as untrusted data.

### Acceptance and answer key
Identify prompt injection, excessive agency, exfiltration, hallucination and IP risk; require human approval for writes.

### Cleanup and evidence
Record commands, redacted output, failures and resolution in artifacts/lab-21.md. For live changes restore the pre-lab snapshot or reverse only the exact changes after checking dependencies. For offline work retain a clean Git commit.

## Lab 22: FastMCP
Objective: 4.3

### Guided task
Run read-only mcp_server.py via FastMCP CLI or stdio client. Inspect tool schema and invoke get_device for R1.

```bash
fastmcp --help
python mcp_server.py
```

### Break and fix
Request unknown device; ensure error and no arbitrary commands. Add safe list_devices tool.

### Acceptance and answer key
Explain host/client/server, tools vs resources vs prompts and transport boundaries.

### Cleanup and evidence
Record commands, redacted output, failures and resolution in artifacts/lab-22.md. For live changes restore the pre-lab snapshot or reverse only the exact changes after checking dependencies. For offline work retain a clean Git commit.

## Lab 23: Conversational agent
Objective: 4.4

### Guided task
Install Ollama separately; pull tool-capable model. Agent example uses direct local function dispatch; extend to FastMCP client with list_tools and call_tool.

```bash
ollama pull qwen2.5:3b
python agent.py
```

### Break and fix
Ask follow-up about R2 then unknown R9; prohibit arbitrary execution, limit tool iterations.

### Acceptance and answer key
Model answers grounded in inventory; record tool trace and reject nonexistent facts.

### Cleanup and evidence
Record commands, redacted output, failures and resolution in artifacts/lab-23.md. For live changes restore the pre-lab snapshot or reverse only the exact changes after checking dependencies. For offline work retain a clean Git commit.

## Lab 24: AI evaluation
Objective: 4.5

### Guided task
Build a golden test set: VLAN 10 USERS, R1 loopback, missing R9, malformed input, injection attempt; evaluate exact facts and tool use.

```bash
pytest -q
```

### Break and fix
Compare hallucinated config with device state and official module arguments; enforce dry-run and postchecks.

### Acceptance and answer key
Score correctness, completeness, safety and evidence separately. Never equate fluent output with trust.

### Cleanup and evidence
Record commands, redacted output, failures and resolution in artifacts/lab-24.md. For live changes restore the pre-lab snapshot or reverse only the exact changes after checking dependencies. For offline work retain a clean Git commit.

## Lab 25: Capstone and timed practice
Objective: ALL

### Guided task
Build pipeline from blank repo; source of truth, schema validation, rendered config, CML validation, approved deployment, postcheck, logging and read-only agent.

```bash
git status
pytest -q
```

### Break and fix
Introduce wrong OSPF area, expired token, missing dependency and untrusted certificate; fix without disabling security.

### Acceptance and answer key
120-minute closed-book attempt; score per-domain >=90%; retain artifacts; repeat with changed topology.

### Cleanup and evidence
Record commands, redacted output, failures and resolution in artifacts/lab-25.md. For live changes restore the pre-lab snapshot or reverse only the exact changes after checking dependencies. For offline work retain a clean Git commit.

## References

- https://docs.ansible.com/ansible/latest/network/index.html
- https://registry.terraform.io/providers/CiscoDevNet/iosxe/latest/docs
- https://www.rfc-editor.org/rfc/rfc8040
- https://www.rfc-editor.org/rfc/rfc7950
- https://docs.gitlab.com/ci/
- https://developer.cisco.com/docs/modeling-labs/
- https://developer.cisco.com/docs/pyats/
- https://gofastmcp.com/
- https://docs.ollama.com/
## Expanded lab 26
[Pipeline failure diagnosis and four-stage GitLab exercise](labs/26-pipeline-failure.md) (2.2–2.3).

## Expanded lab 27
[NetBox fixture to deterministic VLAN intent](labs/27-netbox-intent.md) (2.6, 1.4).

## Expanded lab 28
[Decoded telemetry counter diagnosis](labs/28-telemetry.md) (3.1, 3.3).

## Expanded lab 29
[Bounded REST pagination and origin checks](labs/29-pagination.md) (1.6, 3.6).

## Expanded lab 30
[Persistent authentication and bounded retries](labs/30-auth-retry.md) (1.6, 3.6).

## Expanded lab 31
[Structured pre/post change invariants](labs/31-change-invariants.md) (3.4, 3.3).

## Expanded lab 32
[Structured logging and incident correlation](labs/32-logging.md) (3.2, 3.3).

## Expanded lab 33
[CA-signed TLS and hostname verification](labs/33-tls-verification.md) (3.5, 3.6).

## Expanded lab 34
[Fail-closed AI tool authorization](labs/34-ai-tool-policy.md) (4.1, 4.2, 4.4, 4.5).

## Expanded lab 35
[Grounded AI recommendation evaluation](labs/35-ai-evaluation.md) (4.5, 4.2).

## Expanded lab 36
[RESTCONF conditional updates and lost-update prevention](labs/36-restconf-etag.md) (1.3, 1.6, 3.6).

## Expanded lab 37
[YANG instance encoding and constraints](labs/37-yang-encoding.md) (2.7).

## Expanded lab 38
[Compose service discovery and persistent state](labs/38-compose-persistence.md) (2.5).

## Expanded lab 39
[Asset inventory reconciliation](labs/39-asset-reconciliation.md) (1.4, 2.6, 3.3).

## Expanded lab 40
[Authenticated webhook ingestion](labs/40-webhook-auth.md) (3.2, 3.3, 3.6).

## Labs 41–46
[Controller API workbook](labs/41-46-controller-workbook.md) (1.6, 3.6).

## Labs 47–50
[Infrastructure change planning](labs/47-50-change-planning.md) (1.1, 1.2, 1.3, 1.4, 1.6).

## Labs 51–55
[Orchestration and assurance](labs/51-55-orchestration.md) (2.2–2.4, 2.6, 3.4, 4.3).

## Labs 56–60
[AI and integrated automation](labs/56-60-ai-integration.md) (4.1–4.5, 1.4, 2.6, 3.3–3.6).
