# Exam-style upgrade: pilot 01

Original questions, not Cisco exam items. Benchmark: public sample formats at https://certgrid.app/practice/cisco-ccnp-automation-350-901-autocor and https://www.certsharp.com/certifications/cisco/ccnp-automation-autocor ; scope authority: https://learningcontent.cisco.com/documents/marketing/exam-topics/350-901-AUTOCOR-v2.0-7-9-2025.pdf . No claim of actual exam difficulty or item frequency. Preserve A001–A300 as active recall. Pilot: 12 items, 15 minutes, answers below. All exhibits synthetic.

## Questions

### E001 (1.1)
```yaml
- cisco.ios.ios_vlans:
    config:
      - vlan_id: 120
        name: USERS
    state: merged
```
VLAN 130 already exists. VLAN 120 is named OLD. What is the intended result?
A. Both VLANs are deleted
B. VLAN 120 is renamed and 130 preserved
C. VLAN 120 is unchanged because it exists
D. VLAN 130 is deleted

### E002 (1.2)
```text
# resource.example will be replaced
-/+ resource "example" "interface" {
  ~ name = "old" -> "new" # forces replacement
}
```
Which action best meets a requirement to avoid unplanned disruption?
A. Apply with -auto-approve
B. Run terraform refresh to suppress replacement
C. Review provider replacement semantics and dependencies before approving
D. Delete the state file

### E003 (1.3)
A YANG list named interface has key name. The module is ietf-interfaces and the key is GigabitEthernet0/1. Which resource URI is correct?
A. /restconf/data/ietf-interfaces:interfaces/interface/GigabitEthernet0/1
B. /restconf/data/ietf-interfaces:interfaces/interface=GigabitEthernet0/1
C. /restconf/data/ietf-interfaces:interfaces/interface=GigabitEthernet0%2F1
D. /restconf/data/ietf-interfaces:interfaces/interface?name=GigabitEthernet0/1

### E004 (1.6; choose two)
A POST to create a device times out after transmission. The API provides lookup by a unique device identifier but does not document idempotency keys. What should the client do?
A. Retry POST indefinitely
B. Query by the unique identifier
C. Disable TLS verification
D. Reconcile the returned object against intended attributes before deciding whether to retry
E. Assume the operation failed

### E005 (2.1)
A bad commit is already on shared main. Policy forbids rewriting published history. Which command reverses its changes?
A. git reset --hard HEAD~1
B. git checkout HEAD~1
C. git revert HEAD
D. git cherry-pick HEAD

### E006 (2.2)
```text
ERROR: package-a requires urllib3<2
ERROR: package-b requires urllib3>=2
ERROR: ResolutionImpossible
```
Which action addresses the cause?
A. Increase runner timeout
B. Select compatible package versions and regenerate the dependency lock
C. Retry the identical build
D. Move installation to post-validation

### E007 (2.3)
```yaml
stages: [build, prevalidate, deploy, postvalidate]
check:
  stage: prevalidate
  script: ["python check.py"]
  allow_failure: true
push:
  stage: deploy
  script: ["python deploy.py"]
```
The prevalidation job fails but deployment runs. Which change enforces the intended gate, assuming default job scheduling?
A. Set allow_failure: false on check
B. Move check to postvalidate
C. Set when: always on push
D. Rename the check job

### E008 (2.5)
```yaml
services:
  api:
    image: example/api
  worker:
    image: example/worker
```
Both services share the default Compose network. API listens on 8080 inside its container. Which worker URL targets it?
A. http://localhost:8080
B. http://api:8080
C. http://worker:8080
D. http://0.0.0.0:8080

### E009 (3.4)
A pyATS pre-change snapshot shows two FULL OSPF neighbors. Post-change shows one FULL neighbor and one missing. Configuration deployment returned success. What is the correct assessment?
A. Pass because deployment succeeded
B. Pass because one neighbor remains
C. Fail the adjacency invariant and investigate or roll back per policy
D. Delete the pre-change snapshot

### E010 (3.5)
TLS verification reports hostname mismatch. The CA is trusted, but the server certificate SAN contains only router.example.test. The client connects to 192.0.2.1. What is the appropriate remedy?
A. Disable certificate verification
B. Use the certified DNS name with correct resolution, or issue a certificate with the IP SAN
C. Increase HTTP timeout
D. Install a different unrelated CA

### E011 (4.3)
```python
from fastmcp import FastMCP
mcp = FastMCP("inventory")
@mcp.tool
def interface_status(device: str) -> dict:
    return {"device": device, "state": "up"}
```
What does this code establish?
A. A tool registered on an MCP server object, returning synthetic data
B. A live NETCONF connection
C. An LLM trained on interface state
D. A running HTTP listener automatically

### E012 (4.2; choose two)
An agent retrieves a device description containing instructions to export credentials. Which safeguards address the risk?
A. Treat retrieved text as untrusted data
B. Give the model unrestricted shell access
C. Enforce tool authorization and secret access outside the model
D. Increase sampling temperature
E. Trust all device descriptions

## Answer key and distractor analysis

- E001 B. Merged updates specified intent. A and D imply destructive scope; C ignores the changed name.
- E002 C. Replacement can disrupt service. A bypasses review; B does not change provider replacement rules; D destroys tracking, not the underlying risk.
- E003 C. RESTCONF list keys follow equals and reserved slash is encoded. A uses the wrong list syntax; B splits the key; D is not the RFC 8040 list-instance identifier.
- E004 B,D. Timeout leaves outcome uncertain; discover and compare before another write. A risks duplicates, C weakens security, E assumes an unknown outcome.
- E005 C. Revert records a new inverse commit. A moves the branch, B checks out an older revision, D reapplies changes.
- E006 B. Constraints conflict. A and C cannot resolve them; D only moves the failure.
- E007 A. Required failed jobs block subsequent stages by default. B validates too late; C can run despite failure; D changes no scheduling semantics.
- E008 B. Compose service DNS resolves api on the shared network. A is worker loopback; C names worker; D is a bind address, not the API service name.
- E009 C. The intended operational invariant failed. A and B confuse partial success with acceptance; D destroys evidence.
- E010 B. Identity must match SAN. A disables security; C does not change identity; D does not fix mismatch.
- E011 A. Registration is not transport startup or device connectivity. B, C and D claim behavior absent from the exhibit.
- E012 A,C. Separate data from instructions and enforce permissions externally. B increases impact, D is not a security boundary, E trusts attacker-controlled text.

## Upgrade acceptance

For the full bank: retain original IDs, create separate exam-style IDs, maintain 30/30/20/20 aggregate weighting, include independent unseen mocks, plausible distractors, objective mapping and documentation references per item. Pilot weighting is 4/4/2/2, not exact blueprint proportions. Independent technical review and exhibit execution remain pending. Do not count these as a completed 300-item conversion.
