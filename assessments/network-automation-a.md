# Practice bank A: Network automation (30 original questions; mixed format during overhaul)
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

## Legacy questions A016–A030

| ID | Objective | Question | Answer and explanation |
|---|---|---|---|
| A016 | 1.4 | A Python inventory loop silently catches every exception and returns an empty list. What is the risk? | Failed discovery is indistinguishable from zero devices, potentially causing destructive reconciliation. Fail closed. |
| A017 | 1.4 | How can Python test whether 192.0.2.10 belongs to 192.0.2.0/24? | Use ip_address and ip_network from ipaddress with membership testing; avoid string-prefix matching. |
| A018 | 1.4 | An ACL has a /24 deny before a /32 permit within that subnet. Which rule wins? | The earlier deny for matching traffic; ACL processing is first-match, not longest-prefix routing. |
| A019 | 1.4 | Why normalize interface names before comparing inventory? | Different representations may identify the same interface. Use platform-aware normalization, not arbitrary string truncation. |
| A020 | 1.4 | How should a script verify an OSPF change? | Compare expected neighbors, state and routes against independent post-change observations; command success alone is insufficient. |
| A021 | 1.5 | A team needs repeatable declarative changes across hundreds of switches. Why consider Ansible resource modules? | Structured intent, reusable inventory and convergence reduce custom orchestration burden; verify platform support first. |
| A022 | 1.5 | When might a custom application be preferable to a low-code workflow? | When complex state, specialized validation or integration requirements exceed the workflow platform; weigh maintenance cost. |
| A023 | 1.5 | A business requires auditable approval and reproducible plans. Which design property matters more than tool branding? | Versioned intent, reviewed plans, controlled deployment and independent evidence. |
| A024 | 1.6 | What advantage does requests.Session provide over independent calls? | Connection pooling and persistent cookies/headers, useful for multi-step authentication; it does not refresh tokens automatically. |
| A025 | 1.6 | A next-page URL points to a different host. What should the client do? | Reject or explicitly validate against an authorized origin before sending credentials, preventing token leakage. |
| A026 | 1.6 | HTTP 429 includes Retry-After. How should the client respond? | Respect the delay within bounded retries and an overall deadline; avoid immediate retry storms. |
| A027 | 1.6 | Catalyst Center token exchange succeeds but inventory returns 403. Why? | Authentication succeeded but authorization for the resource may be absent; check roles/scopes rather than endlessly refreshing. |
| A028 | 1.6 | Why avoid automatically retrying every POST after a timeout? | The server may have applied the request before the response was lost. Reconcile state or use documented idempotency support. |
| A029 | 1.6 | What distinguishes ACI class queries from managed-object queries? | Class queries retrieve instances of a class; MO queries address an object by distinguished name, optionally including related data. |
| A030 | 1.6 | Why reject HTML when expecting a controller JSON inventory response? | A login page or proxy error may return HTTP 200; validate content and schema before treating it as successful discovery. |

Review target: 27/30 is a study benchmark only, not a predicted exam score. For every missed question, reproduce the relevant lab and write a counterexample. References: official AUTOCOR v2 blueprint; RFC 8040; Ansible network resource module documentation; Terraform state and dependency lock documentation.
