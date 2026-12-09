# Practice bank A: Network automation (30 original questions; scenario-based overhaul)
Closed-book first, then explain your reasoning aloud. One point per correct answer; no partial credit unless stated. These are original study questions, not actual Cisco exam items.

## Ansible scenario assessment (A001–A005)

Choose one answer per question. Assume a supported cisco.ios release and successful connectivity for online operations. Answers follow the questions.

### A001 (1.1)
Existing VLANs: 10 SERVERS and 20 DATA.
```yaml
- cisco.ios.ios_vlans:
    config:
      - vlan_id: 20
        name: USERS
```
What happens?
A. VLAN 10 is removed and 20 renamed.
B. VLAN 10 is preserved and 20 renamed.
C. Missing state causes failure.
D. Existing VLAN 20 cannot change.

### A002 (1.1)
CI must convert structured VLAN intent into IOS commands without connecting to a device. Which state?
A. gathered
B. parsed
C. merged
D. rendered

### A003 (1.1)
A shared switch contains user VLANs 20 and 30. An overridden task supplies only VLAN 20. What risk exists?
A. VLAN 30 may be removed.
B. Only VLAN 20 can change.
C. The operation is read-only.
D. Omitted VLANs are automatically restored.

### A004 (1.1)
Two consecutive identical configuration runs report changed=true, although the desired VLAN name is present. What should the engineer do?
A. Set changed_when: false.
B. Disable comparison.
C. Inspect generated commands and actual configuration, correct matching or normalization, and retest.
D. Declare convergence because the name matches.

### A005 (1.1)
Yesterday's running configuration is available, but the device is unreachable today. Which state converts the supplied CLI snapshot to structured VLAN data?
A. gathered
B. rendered
C. replaced
D. parsed

## Explained key

- **A001 B.** A is broad replacement behavior, not merge. B follows the default merged state. C is incorrect because state has a default. D confuses resource identity with matching attributes.
- **A002 D.** A retrieves live state; B consumes CLI text; C applies intent; D generates CLI from structured intent offline.
- **A003 A.** A identifies the destructive scope of overridden. B incorrectly narrows its scope; C is false because overridden configures the device; D invents automatic recovery. Reserved VLANs are outside this scenario.
- **A004 C.** A masks reporting; B removes comparison; C diagnoses the actual convergence failure; D ignores repeated changes. Independently verify resulting state.
- **A005 D.** A retrieves live data; B converts structured intent to CLI; C changes configuration; D parses supplied running_config. The snapshot cannot establish current device state.

Reference: https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_vlans_module.html

Status: authored rewrite; independent review pending.

## Terraform scenario assessment (A006–A010)

Choose one answer unless indicated. Assume Terraform CLI 1.7+ and a provider that supports import and refresh for the resource in question. Plan excerpts are illustrative, not captured output.

### A006 (1.2)
An engineer renames the HCL resource label from `edge` to `branch` without changing its arguments. The plan shows one create and one destroy. Which change preserves the existing resource association?
A. Delete the lock file.
B. Add a moved block mapping the old resource address to the new one.
C. Run apply with refresh disabled.
D. Add depends_on to the renamed resource.

### A007 (1.2)
A provider reports:
```text
-/+ resource "example_interface" "uplink" {
      ~ name = "Gi1" -> "Gi2" # forces replacement
    }
Plan: 1 to add, 0 to change, 1 to destroy.
```
The resource type is fictional; interpret Terraform's plan notation. Which conclusion is justified?
A. The provider will perform an in-place rename.
B. The plan has already deleted Gi1.
C. The replacement is guaranteed to preserve traffic.
D. Applying the plan proposes destruction followed by creation; assess disruption before approval.

### A008 (1.2)
A VLAN already exists on a lab switch. An engineer writes a matching resource block but has never imported the object. Which TWO actions are appropriate before the first apply?
A. Import the existing object using the provider-documented ID.
B. Delete the VLAN to ensure a clean state.
C. Inspect the subsequent plan and reconcile differences before applying.
D. Disable refresh to prevent discovery.
E. Copy the VLAN name into the provider lock file.

### A009 (1.2)
Two pipelines share a backend that supports locking. Pipeline B receives an error acquiring the state lock while pipeline A is applying. What should B do?
A. Retry after A completes, with a bounded lock timeout and a fresh plan.
B. Force-unlock A immediately.
C. Set -lock=false to allow parallel writes.
D. Copy the state to a new file and apply independently to the same device.

### A010 (1.2)
A colleague runs terraform init on a clean checkout containing a committed .terraform.lock.hcl. Which statement is correct?
A. The lock file pins the Terraform CLI executable.
B. The lock file prevents all device-side configuration drift.
C. Terraform normally selects the recorded provider versions subject to configuration constraints and verifies package checksums.
D. The lock file contains the current remote resource state.

## Explained key: A006–A010

- **A006 B.** A changes provider selection metadata, not resource identity. B records an address migration. C does not resolve address mismatch. D changes dependency ordering, not state identity. Review the resulting plan before applying.
- **A007 D.** A contradicts the replacement marker. B confuses plan with apply. C assumes operational continuity without evidence. D correctly interprets -/+ as destroy then create. The opposite +/− ordering may appear with create-before-destroy.
- **A008 A and C.** A associates the remote object with the declared address. B needlessly disrupts the network. C checks whether configuration matches the imported object. D hides observations rather than reconciling them. E confuses dependency metadata with resource state. Import support and ID format depend on the provider.
- **A009 A.** A preserves serialization and accounts for state changes. B is unsafe while the lock owner is active. C disables protection. D creates competing state ownership. Locking does not prevent manual device changes.
- **A010 C.** A requires separate CLI version constraints and installation controls. B is unrelated to dependency selection. C describes normal initialization; incompatible constraints or explicit upgrades require resolution. D belongs to state, not the dependency lock.

References: https://developer.hashicorp.com/terraform/language/modules/develop/refactoring ; https://developer.hashicorp.com/terraform/language/import ; https://developer.hashicorp.com/terraform/language/state/locking ; https://developer.hashicorp.com/terraform/language/files/dependency-lock

Review status: authored and editorially checked; independent technical review pending. No provider execution claimed.

## RESTCONF scenario assessment (A011–A015)

Assume RFC 8040 RESTCONF, JSON encoding per RFC 7951, and a server advertising the relevant model. HTTP exchanges are illustrative. Choose one answer unless specified.

### A011 (1.3)
A read-only inventory script must retrieve interface configuration without changing it. Which request is appropriate?
- A. POST /restconf/data/ietf-interfaces:interfaces
- B. PUT /restconf/data/ietf-interfaces:interfaces
- C. GET /restconf/data/ietf-interfaces:interfaces
- D. DELETE /restconf/data/ietf-interfaces:interfaces

### A012 (1.3)
A GET returns 406 Not Acceptable when the client sends Accept: application/xml. The server supports YANG JSON. Which header should the engineer change?
- A. Accept: application/yang-data+json
- B. Content-Type: application/yang-data+json
- C. Authorization: application/json
- D. Accept-Encoding: application/yang-data+json

### A013 (1.3)
The interface list key is GigabitEthernet1/0/2. Which resource path correctly identifies this single list entry?
- A. /restconf/data/ietf-interfaces:interfaces/interface/GigabitEthernet1/0/2
- B. /restconf/data/ietf-interfaces:interfaces/interface=GigabitEthernet1/0/2
- C. /restconf/data/ietf-interfaces:interfaces/interface=GigabitEthernet1%252F0%252F2
- D. /restconf/data/ietf-interfaces:interfaces/interface=GigabitEthernet1%2F0%2F2

### A014 (1.3)
A configured interface has a description, enabled flag and IPv4 address. The engineer wants to change only the description. Which TWO approaches avoid replacing the entire interface entry? Assume the description leaf exists and is writable.
- A. PUT the interface entry with only its name and description.
- B. PATCH the interface entry with a correctly encoded partial representation containing the key and new description.
- C. PUT the description leaf resource with its correctly encoded new value.
- D. DELETE the interface entry and POST a new entry containing only its description.
- E. GET the interface with the desired description in the request body.

### A015 (1.3)
A server supporting strong ETags returns ETag: "v7" on GET. An approved PATCH uses If-Match: "v7" but receives 412 Precondition Failed. What should happen next?
- A. Remove If-Match and repeat the same write.
- B. Retrieve current state, reconcile the concurrent change, and obtain approval for a revised conditional write.
- C. Replace If-Match with If-None-Match: "v7" and retry blindly.
- D. Treat 412 as success because the server received the request.

## Explained key: A011–A015

- **A011 C.** A creates data; B replaces or creates the target; C retrieves data; D removes data. GET is the appropriate safe method.
- **A012 A.** A negotiates the response representation. B describes a request body and does not fix response negotiation. C is not a credential. D negotiates content codings such as gzip, not media types.
- **A013 D.** A uses the wrong list addressing syntax. B leaves reserved slashes unescaped. C double-encodes percent signs, changing the decoded key. D uses the list name, equals delimiter and individually percent-encoded key value.
- **A014 B and C.** A replaces the entry and risks losing omitted configuration. B uses plain RESTCONF PATCH merge semantics. C replaces only the addressed leaf. D unnecessarily destroys configuration. E is not a configuration operation. Validate the actual model and read back all preserved attributes.
- **A015 B.** A discards the concurrency guard. B preserves it while accounting for changed state. C reverses the condition without reconciliation. D misinterprets a failed precondition as success. ETag availability and granularity must be checked on the target server.

References: RFC 8040 sections 3.5.3, 3.4.1, 4.3–4.6 and 5.2 (https://www.rfc-editor.org/rfc/rfc8040); RFC 7951 (https://www.rfc-editor.org/rfc/rfc7951); RFC 9110 conditional requests (https://www.rfc-editor.org/rfc/rfc9110).

Review status: authored and editorially checked; independent technical review and live server verification pending.

## Python, automation design and controller API scenarios (A016–A030)

Assume Python 3.9+ and requests 2.x; controller examples are illustrative and release-specific permissions must be checked. Choose one answer unless TWO is specified.

### A016 (1.4)
A reconciliation job runs the following code. The inventory API times out. What is the safest correction?
```python
try:
    observed = discover()
except TimeoutError:
    observed = []
remove = intended - set(observed)
```
- A. Return an empty set instead.
- B. Abort reconciliation on discovery failure and report incomplete evidence.
- C. Retry deletion until successful.
- D. Catch Exception instead.

### A017 (1.4)
Predict the output under Python 3.9+.
```python
from ipaddress import ip_address, ip_network
n = ip_network('192.0.2.0/25')
print(ip_address('192.0.2.127') in n, ip_address('192.0.2.128') in n)
```
- A. False False
- B. True True
- C. False True
- D. True False

### A018 (1.4)
An ACL evaluator sorts rules by descending prefix length before matching. The configured order is deny 192.0.2.0/24, then permit 192.0.2.10/32. What correction models IOS ACL behavior for source 192.0.2.10?
- A. Preserve configured sequence and stop at the first matching rule.
- B. Sort by longest prefix and permit.
- C. Evaluate all matches and prefer permit.
- D. Ignore the deny because it overlaps a host rule.

### A019 (1.4)
What does this Python code print?
```python
ports = [{'name':'Gi1','up':True}, {'name':'Gi2','up':False}]
print([p['name'] for p in ports if p.get('up', False)])
```
- A. ['Gi1', 'Gi2']
- B. [True]
- C. ['Gi1']
- D. []

### A020 (1.4)
Before an OSPF change, the expected neighbor set is {'R2','R3'}. The configuration API returns success; a post-check reports {'R2','R4'}, both FULL. Which check detects the regression?
- A. Compare only neighbor counts.
- B. Compare only HTTP status.
- C. Check whether any neighbor is FULL.
- D. Compare expected and observed neighbor identities and required adjacency states.

### A021 (1.5)
A team manages 400 IOS XE switches with per-site VLAN intent. It requires repeatable changes and preservation of unrelated VLANs. Which approach best fits?
- A. Ansible inventory and ios_vlans merged with independent post-checks.
- B. Send a fixed full configuration to every device.
- C. Use overridden with a partial VLAN list.
- D. Run CLI commands manually on each switch.

### A022 (1.5)
A workflow must reconcile multiple paginated APIs, validate cross-system invariants and persist resumable transaction state. The available low-code platform cannot implement these requirements. What is the best design?
- A. Ignore incomplete pages.
- B. Use a custom tested service for reconciliation, optionally orchestrated by the workflow platform.
- C. Replace all APIs with screen scraping.
- D. Assume retries provide transaction atomicity.

### A023 (1.5)
A pipeline renders a change plan, receives approval, then renders again using a mutable inventory. Which control closes the approval gap?
- A. Approve the branch name only.
- B. Disable post-validation.
- C. Store the approved artifact and digest, verify identity at deployment and recheck preconditions.
- D. Always deploy the newest render without review.

### A024 (1.6)
A Python requests 2.x client uses Session, sets an Authorization header, then issues two GETs to the same HTTPS origin. Which TWO statements are correct?
- A. The session can reuse pooled connections.
- B. The session automatically refreshes expired OAuth tokens.
- C. Session-level headers apply to requests unless overridden.
- D. The session guarantees every GET returns 200.
- E. The session disables TLS verification by default.

### A025 (1.6)
An authenticated inventory response contains next=https://other.example/page2. The approved controller origin is https://controller.example. The client explicitly attaches a bearer token to each request. What should it do?
- A. Follow any HTTPS URL.
- B. Strip TLS verification.
- C. Send the token because the link came from JSON.
- D. Reject the unexpected origin before issuing the request.

### A026 (1.6)
A read-only GET returns 429 with Retry-After: 15. The overall deadline has 40 seconds remaining. Which policy is appropriate?
- A. Retry in a tight loop.
- B. Wait at least 15 seconds, then retry within bounded attempts and the remaining deadline.
- C. Treat the response as an empty inventory.
- D. Immediately issue parallel requests.

### A027 (1.6)
A Catalyst Center token request succeeds. An inventory GET with that token returns 403. What should the engineer investigate first?
- A. Authorization roles and endpoint permissions, including the error body.
- B. Assume the controller is unreachable.
- C. Disable certificate verification.
- D. Repeatedly create tokens without inspecting permissions.

### A028 (1.6)
A POST creating a network device times out after the request was transmitted. The API does not document idempotency keys. What is the safest next step?
- A. Retry indefinitely.
- B. Assume creation failed.
- C. Query by a documented unique identifier and reconcile before deciding whether to retry.
- D. Send DELETE against every matching name.

### A029 (1.6)
An ACI APIC client needs the tenant named LAB, whose DN is uni/tn-LAB. Which request targets that managed object directly?
- A. GET /api/class/fvTenant.json
- B. GET /api/mo/uni/tn-LAB.json
- C. POST /api/mo/uni/tn-LAB.json
- D. GET /api/class/uni/tn-LAB.json

### A030 (1.6)
An inventory GET returns HTTP 200, Content-Type: text/html and a login form. The client expects JSON. Which TWO checks prevent treating this as successful discovery?
- A. Check only status_code == 200.
- B. Disable redirects and accept any body.
- C. Validate the expected response media type and parse JSON safely.
- D. Return [] on parsing failure.
- E. Validate required schema fields and fail closed on mismatch.

## Explained key: A016–A030

- **A016: B.** A still represents failure as absence. B prevents an invalid change plan. C acts on unreliable data. D broadens the failure masking.
- **A017: D.** A excludes a valid member; membership includes the broadcast address. B ignores the /25 boundary. C reverses the boundary. D matches the network range.
- **A018: A.** A models ordered first-match evaluation. B confuses routing with ACLs. C invents permit precedence. D incorrectly discards an applicable rule.
- **A019: C.** A ignores the filter. B returns the condition rather than the selected expression. C selects the name of the sole up port. D incorrectly rejects a true value.
- **A020: D.** A misses substitutions. B proves only request success. C misses loss of R3. D detects missing and unexpected peers; use stable router IDs in production.
- **A021: A.** A supports scoped declarative convergence. B ignores site differences. C risks deleting omitted VLANs. D does not meet repeatability at scale.
- **A022: B.** A loses evidence. B addresses the stated capability gap while preserving orchestration. C introduces brittle interfaces. D confuses retries with transactions.
- **A023: C.** A does not identify exact content. B removes evidence. C binds approval to the artifact and guards against stale state. D bypasses approval.
- **A024: A and C.** A is a Session feature. B requires explicit token handling. C describes merged session defaults. D is not guaranteed. E is false; verification defaults to enabled.
- **A025: D.** A ignores credential scope. B weakens authentication. C trusts unvalidated response data. D prevents cross-origin credential disclosure; validate scheme, host and effective port.
- **A026: B.** A worsens throttling. B respects server guidance and the client budget. C confuses error with data. D increases load.
- **A027: A.** A addresses a likely authorization failure without assuming the exact cause. B contradicts receipt of an HTTP response. C does not resolve permissions. D may not change authorization.
- **A028: C.** A risks duplicate creation. B ignores ambiguous completion. C establishes observed state before retry. D risks deleting unrelated resources.
- **A029: B.** A queries instances of a class. B addresses the known DN. C is a write-oriented request, not the required GET. D uses a DN where a class name is expected.
- **A030: C and E.** A misses application errors. B does not validate the body. C checks representation. D hides failure. E checks semantic structure and prevents false empty inventory.

References: https://docs.python.org/3/library/ipaddress.html ; https://docs.python.org/3/tutorial/datastructures.html ; https://requests.readthedocs.io/en/latest/user/advanced/ ; https://www.rfc-editor.org/rfc/rfc9110 ; https://developer.cisco.com/docs/apic-rest-api-configuration-guide/ ; https://developer.cisco.com/docs/dna-center/ ; https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_vlans_module.html

Status: authored rewrite; independent technical review and execution pending.

Review target: 27/30 is a study benchmark only, not a predicted exam score. For every missed question, reproduce the relevant lab and write a counterexample. References: official AUTOCOR v2 blueprint; RFC 8040; Ansible network resource module documentation; Terraform state and dependency lock documentation.
