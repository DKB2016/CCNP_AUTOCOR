# Practice bank A: Network automation (30 original short-answer questions)
Closed-book first, then explain your reasoning aloud. One point per correct answer; no partial credit unless stated. These are original study questions, not actual Cisco exam items.

| ID | Objective | Question | Answer and explanation |
|---|---|---|---|
| A001 | 1.1 | An ios_vlans task uses merged with VLAN 47. VLAN 48 already exists. What happens to 48? | It is preserved; merged adds or updates specified resources rather than replacing the entire resource set. |
| A002 | 1.1 | Which resource state produces CLI without connecting? | rendered; it transforms structured intent into platform commands. |
| A003 | 1.1 | Why is overridden dangerous on a shared switch? | Unspecified resources can be removed; incomplete intent becomes destructive. |
| A004 | 1.1 | How do you demonstrate idempotency after adding an interface address? | Run the same play again and require no change, then independently read the address. A successful first run alone proves neither. |
| A005 | 1.1 | Which state converts supplied running configuration text into structured data? | parsed; gathered instead retrieves resource state from a device. |
| A006 | 1.2 | What does Terraform state associate with a resource address? | A managed remote object and tracked attributes; it is not merely a copy of HCL. |
| A007 | 1.2 | A plan reports delete then create for an interface. What should the reviewer investigate? | Replacement and resulting disruption, including dependencies and provider schema; do not assume an in-place update. |
| A008 | 1.2 | Why import an existing VLAN before managing it? | To associate the existing object with the Terraform resource address and avoid unintended duplicate creation; matching configuration is still needed. |
| A009 | 1.2 | Two engineers apply against the same state concurrently. What protects state consistency? | A backend supporting state locking, plus serialized approved changes. Locking does not prevent unrelated out-of-band device edits. |
| A010 | 1.2 | Why commit the provider dependency lock file? | It records selected provider versions and checksums, improving repeatability; it does not lock every external system version. |
| A011 | 1.3 | Which HTTP method retrieves a RESTCONF resource without modifying it? | GET; use the advertised model path and appropriate Accept header. |
| A012 | 1.3 | Which media type represents YANG-modeled JSON data? | application/yang-data+json, as defined for RESTCONF. |
| A013 | 1.3 | A list key contains a slash. How should it appear in a RESTCONF resource identifier? | Percent-encode the slash within the key value; do not treat it as a path separator. |
| A014 | 1.3 | Why prefer a narrowly scoped PATCH over replacing a parent container with PUT? | PATCH can modify selected data while preserving unrelated siblings; PUT replaces the target resource representation. |
| A015 | 1.3 | A conditional write with a stale ETag returns 412. What next? | Re-read, reconcile and seek approval for a new plan. Blind retry defeats concurrency protection. |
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
