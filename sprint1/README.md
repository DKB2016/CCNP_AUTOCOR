# Sprint 1 — Network automation deep dive

Use only disposable lab nodes. Before each write, capture running configuration and operational state, confirm console access, and restore snapshot afterward. Never use production credentials. All expected outputs below are acceptance criteria, not captured results.

## 1.1 — Ansible resource modules
Install collections with ansible-galaxy collection install -r ansible/requirements.yml. Inspect ansible-doc cisco.ios.ios_vlans and ios_interfaces. Use the supplied sprint1/ansible/resource.yml with -e mode=rendered for offline rendering; use -e mode=merged with the existing inventory for live convergence. First use --check --diff. Run twice and expect changed=0 on the second real run. For gathered, inspect gathered output; for parsed, pass a saved show running-config VLAN section as running_config. Compare replaced (specified resources) with overridden (entire managed collection); never use overridden on shared switches. Deleted removes selected resources. Break: manually rename VLAN 20; gathered should show drift, merged repairs it. Challenge: preserve VLAN 99 while changing VLAN 20. Solution: merged with only VLAN 20. Verify show vlan brief and restore snapshot.

### Routing and ACL
Use sprint1/ansible/router.yml on a disposable R1, overriding transit interface name and peer addressing as necessary. R2 must have matching subnet and area. Verify show ip ospf neighbor (FULL), show ip route ospf, ping remote loopback sourced from Loopback0. ACL is created but not bound: inspect show ip access-lists AUTOCOR-LAB. To test binding, use ios_acl_interfaces only on a disposable traffic-facing interface, not management. Break: mismatch OSPF area; fix both endpoints to area 0. Challenge: allow ICMP only from 10.255.0.0/24; solution is the supplied ACL with implicit deny. Remove binding before ACL deletion.

## 1.2 — Terraform
Start with terraform/main.tf. Run init, fmt -check, validate, plan -out=lab.tfplan, apply lab.tfplan, plan -detailed-exitcode (0 no changes, 1 error, 2 changes). Change one map key; predict destroy/create. Inspect state list and state show. Never commit state or plans. Then use sprint1/terraform with the CiscoDevNet/iosxe provider. Inspect provider schema before apply; resource schema varies by release. Export TF_VAR_url, TF_VAR_username, TF_VAR_password; ensure trusted device TLS. Run plan before apply, and use only a disposable loopback. Import ID is provider-specific; consult registry rather than guessing. Break: manually change description, then plan to detect drift. Challenge: explain why refresh-only does not repair remote config; normal apply reconciles. Cleanup: destroy only owned disposable resource, or restore snapshot and reconcile state.

## 1.3 — RESTCONF and YANG
On IOS XE lab enable ip http secure-server and restconf with authorized AAA; configure trusted certificate first. GET /restconf/data/ietf-yang-library:modules-state or /restconf/data/ietf-yang-library:yang-library depending on revision. Inspect advertised model. Run sprint1/restconf_lab.py with DEVICE_HOST, DEVICE_USER, DEVICE_PASSWORD, DEVICE_INTERFACE, LAB_CA. Default GET; --description explicitly PATCHes description and verifies. Use a disposable interface; record previous description. PUT replaces target, PATCH merges, POST creates child, DELETE removes target. For a list key containing slash use percent encoding; module prefix is not XML namespace URI. Content-Type and Accept application/yang-data+json. Challenge: predict 404 for nonexistent list entry, 401 for bad credentials, 403 for insufficient authorization, 409 for conflict (implementation may vary). Never retry ambiguous writes; GET to reconcile. Restore description or snapshot.

## 1.4 — Python
Run python lab.py and pytest -q. Use sprint1/netmiko_lab.py for show-only SSH by default, --apply to create lab VLANs. Enroll known host keys first; use a dedicated lab switch and credentials. Compare CLI before/after, check errors and verify each VLAN. Imperative send_config_set is not inherently idempotent; compare actual state before sending changes. Challenge: reject VLAN ID bool, duplicates and newline injection. Existing tests demonstrate these. Add invalid IPv4 prefix tests using ipaddress.ip_interface. Use context managers, exceptions, explicit timeouts, and no shell interpolation. Restore snapshot.

## 1.5 — Architecture selection
Scenario A: 500 switches, standard VLAN changes: Ansible resource modules, inventory groups, serial rollout, pre/post checks. Scenario B: managed cloud/controller resources with lifecycle dependencies: Terraform, remote state locking and reviewed plan. Scenario C: multi-controller pagination and custom business logic: Python orchestration. Scenario D: approval notification: low-code workflow with scoped credentials and audit. Challenge: combine all four without overlapping resource ownership. Solution: define ownership by resource, source of truth, pipeline gates and rollback boundaries.

## 1.6 — Advanced REST and Cisco platforms
Run sprint1/api_client.py tests using fake responses (no controller needed). Same-origin pagination, bounded pages, repeated cursor detection, explicit timeout, safe read retries, no redirect to foreign origin. Authentication patterns:
| Platform | Auth | Example read path (verify release) |
|---|---|---|
| Catalyst Center | POST /dna/system/api/v1/auth/token Basic, then X-Auth-Token | /dna/intent/api/v1/network-device |
| ISE | Basic ERS | /ers/config/networkdevice |
| Meraki | Bearer API key | /api/v1/organizations |
| ACI | POST /api/aaaLogin.json, cookie | /api/node/class/fvTenant.json |
| SD-WAN | POST /j_security_check form, session cookie, GET /dataservice/client/token | /dataservice/device |
| Webex | Bearer access token | /v1/rooms |

For each use authorized sandbox, inspect response shape, pagination mechanism and rate limits. Meraki/Webex may use Link; ISE SearchResult.nextPage.href; Catalyst Center offset/limit. Do not assume universal pagination. 202 means accepted, not complete: poll documented task endpoint until terminal state, bounded deadline. 429 respect Retry-After; 401 refresh token once if supported; 403 stop; 5xx retry safe reads only. Challenge: malicious next URL points to another host; reject before sending credentials. Break: repeated next URL; fail rather than loop. Record redacted status, item count and schema. No live controller tests yet.

## Mastery gate
Without notes: render and apply VLANs; explain every module state; configure routing and verify adjacency; explain Terraform plan/state/import; derive RESTCONF URI from YANG; write a safe paginated client; choose automation architecture and identify each platform authentication. Score 1 point per task, require all seven and live evidence before marking sprint complete.
