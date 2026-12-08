# Exam-style Network Automation A (refactor A001–A020)

Original questions mapped to the existing recall bank. Suggested time: 24 minutes. Choose one unless specified. Synthetic scenarios; not actual Cisco exam items.

### R001 (A001; 1.1)
A switch has VLAN 47 named OLD and VLAN 48 named VOICE. A task uses ios_vlans with config [{vlan_id: 47, name: USERS}] and state: merged. What should result?

A. 47 renamed; 48 retained

B. 47 renamed; 48 removed

C. 47 unchanged; 48 retained

D. Both removed

### R002 (A002; 1.1)
A CI runner has no route to the lab switch. It must generate IOS CLI from structured VLAN intent without applying it. Which resource state fits?

A. gathered

B. parsed

C. rendered

D. replaced

### R003 (A003; 1.1)
A shared switch has VLANs 10,20,30. An inventory file specifies only VLAN 10. Which state risks removing unspecified VLANs?

A. merged

B. overridden

C. rendered

D. gathered

### R004 (A004; 1.1)
First playbook run reports changed=1, failed=0. Which two observations demonstrate convergence and intended state? (Choose two.)

A. Second identical run reports changed=0

B. First run took less than 10 seconds

C. Independent read confirms desired address

D. SSH connection closed cleanly

### R005 (A005; 1.1)
An archived running configuration is supplied to an Ansible resource module. Which state returns structured data without connecting?

A. gathered

B. merged

C. parsed

D. rendered

### R006 (A006; 1.2)
Terraform state contains an address module.edge.example_interface.loopback and remote ID 42. What is the primary purpose of this association?

A. Store only provider credentials

B. Bind managed configuration address to remote object

C. Reserve an IP in DNS

D. Prevent all CLI changes

### R007 (A007; 1.2)
A plan shows -/+ for an interface carrying management traffic. What is the best next action?

A. Apply immediately

B. Delete the state

C. Run fmt

D. Review replacement behavior and dependency impact

### R008 (A008; 1.2)
An existing VLAN must be adopted by Terraform without creating a duplicate. Which two steps are needed? (Choose two.)

A. Write matching resource configuration

B. Import existing object into its resource address

C. Delete VLAN first

D. Disable refresh permanently

### R009 (A009; 1.2)
Two pipelines target the same Terraform state concurrently. Which control directly protects state writes?

A. Provider version pin alone

B. Separate local copies of state

C. Backend-supported state locking

D. Ansible serial setting

### R010 (A010; 1.2)
A colleague commits .terraform.lock.hcl. What does it improve?

A. Locks every remote device firmware

B. Records provider selections and checksums

C. Prevents out-of-band configuration

D. Stores all resource IDs

### R011 (A011; 1.3)
A RESTCONF client must retrieve a configured interface without modifying it. Which method?

A. PATCH

B. POST

C. PUT

D. GET

### R012 (A012; 1.3)
A client requests YANG-modeled JSON from RESTCONF. Which Accept value is defined for this representation?

A. application/yang-data+json

B. text/plain

C. application/yang

D. application/xml

### R013 (A013; 1.3)
A RESTCONF interface list has key name=Gi0/1. Which list-instance suffix correctly encodes the key?

A. interface/Gi0/1

B. interface=Gi0/1

C. interface=Gi0%2F1

D. interface?name=Gi0/1

### R014 (A014; 1.3)
A parent container has DNS and NTP configuration. Only DNS needs changing. Which approach best avoids replacing unrelated siblings?

A. DELETE parent then POST

B. Narrow PATCH containing DNS intent

C. PUT parent with DNS only

D. POST identical parent repeatedly

### R015 (A015; 1.3)
A supported conditional PATCH uses If-Match: old-tag and receives HTTP 412. What next?

A. Remove If-Match and retry

B. Retry forever

C. Treat as success

D. Read current representation and reconcile before a new approved write

### R016 (A016; 1.4)
Discovery code catches Exception and returns []. Reconciliation then deletes every absent inventory entry. What is the best correction?

A. Propagate discovery failure and block reconciliation

B. Return None and treat it as empty

C. Retry deletes

D. Catch BaseException instead

### R017 (A017; 1.4)
Which Python expression correctly checks whether 192.0.2.10 is within 192.0.2.0/24, using ipaddress imports?

A. '192.0.2.10'.startswith('192.0.2.0')

B. ip_address('192.0.2.10') in ip_network('192.0.2.0/24')

C. ip_address('192.0.2.10') == ip_network('192.0.2.0/24')

D. '192.0.2.10' in '192.0.2.0/24'

### R018 (A018; 1.4)
An ordered ACL denies 192.0.2.0/24 at sequence 10 and permits 192.0.2.10/32 at sequence 20. What happens to matching traffic from .10?

A. Permit by longest prefix

B. Permit because last rule wins

C. Deny by first match

D. Both rules execute

### R019 (A019; 1.4)
Inventory uses Gi0/1 while device output uses GigabitEthernet0/1. Which comparison strategy avoids false drift?

A. Compare only final character

B. Ignore all interfaces

C. Compare raw strings

D. Platform-aware canonicalization before comparison

### R020 (A020; 1.4)
A script deploys OSPF changes and receives successful CLI responses. Which acceptance evidence is strongest?

A. Expected adjacencies and routes independently verified

B. No Python syntax errors

C. SSH session established

D. Configuration file exists

## Explained answer key

- R001: **A**. Merged changes specified intent; B implies override, C ignores the rename, D is deletion.
- R002: **C**. Rendered converts intent to CLI offline; gathered reads a device, parsed consumes CLI, replaced changes resources.
- R003: **B**. Overridden manages the entire resource set; merged preserves unspecified resources, rendered and gathered are nonmutating.
- R004: **AC**. A tests repeat convergence; C checks actual state. B and D establish neither.
- R005: **C**. Parsed consumes CLI text; gathered connects, merged applies intent, rendered converts in the opposite direction.
- R006: **B**. State tracks identity and attributes; A is not its purpose, C is unrelated, D is not enforced by state.
- R007: **D**. Replacement can interrupt access; A bypasses review, B loses tracking, C only formats.
- R008: **AB**. Configuration plus import establish desired and tracked state; C disrupts service, D hides drift.
- R009: **C**. Locking coordinates state operations; A controls versions, B creates divergent state, D is unrelated.
- R010: **B**. The dependency lock tracks provider versions and hashes; A and C are outside its scope, D belongs to state.
- R011: **D**. GET reads; PATCH modifies, POST can create or invoke operations, PUT replaces or creates a target.
- R012: **A**. A is the RESTCONF JSON media type; B is text, C is YANG schema media type, D is generic XML.
- R013: **C**. Equals identifies list keys and slash must be encoded; A and D use different addressing, B splits the path.
- R014: **B**. PATCH merges targeted data; A deletes, C replaces target, D is not a safe update strategy.
- R015: **D**. 412 indicates failed precondition; A bypasses protection, B repeats stale condition, C falsely reports success.
- R016: **A**. Failed discovery must differ from valid empty data; B retains ambiguity, C worsens impact, D broadens suppression.
- R017: **B**. Membership uses network semantics; A and D are string tests, C compares unlike objects.
- R018: **C**. ACL evaluation is first match; A confuses routing, B reverses ordering, D ignores termination.
- R019: **D**. Canonical names preserve identity; A can collide, B discards evidence, C yields false differences.
- R020: **A**. Operational checks verify intent; B, C and D are prerequisites or artifacts, not forwarding evidence.

References: [Ansible resource modules](https://docs.ansible.com/ansible/latest/network/user_guide/network_resource_modules.html), [Terraform state](https://developer.hashicorp.com/terraform/language/state), [RFC 8040](https://www.rfc-editor.org/rfc/rfc8040), [Python ipaddress](https://docs.python.org/3/library/ipaddress.html). Independent review pending.
