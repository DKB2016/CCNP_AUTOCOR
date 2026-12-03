# Network Automation Practice Bank B

Original short-answer exercises, not actual Cisco exam items. Answer before revealing the explanation. Objectives follow the official v2 blueprint.

| ID | Objective | Question | Explained answer |
|---|---|---|---|
| A031 | 1.1 | A gathered VLAN has a name different from intent. Which state reads without changing it? | gathered; it retrieves structured resource configuration, unlike merged which can modify it. |
| A032 | 1.1 | A role must remove one ACL entry but preserve other entries. Why avoid overridden? | Its scope may include other resources; use a narrowly scoped deletion supported by the module and review rendered commands. |
| A033 | 1.1 | Why is a second changed=false result insufficient to prove correctness? | An incorrect desired state can converge too; compare independent operational and configuration invariants. |
| A034 | 1.1 | An OSPF resource module is absent for the target release. What is a safe fallback? | Use reviewed platform-specific configuration with explicit pre/post checks and document the loss of structured resource semantics. |
| A035 | 1.1 | What does parsed state consume? | Previously captured native configuration text; it converts it into structured data without connecting to a device. |
| A036 | 1.2 | A VLAN exists before Terraform adoption. What must happen before managing it? | Import using the provider's documented ID and reconcile configuration with state before applying. |
| A037 | 1.2 | Why protect a saved Terraform plan? | It may contain sensitive values and encodes a specific proposed change; restrict access and apply only the reviewed plan. |
| A038 | 1.2 | A provider upgrade changes a resource schema. What should be reviewed? | Lockfile diff, migration notes, refreshed state and plan actions; version changes can alter behavior. |
| A039 | 1.2 | What does for_each keyed by device ID improve over positional count? | Stable resource addresses when inventory ordering changes, reducing unintended replacement. |
| A040 | 1.2 | Why does sensitive=true not encrypt state? | It suppresses certain displays, not stored values; secure the backend separately. |
| A041 | 1.3 | A RESTCONF list key contains a slash. How should it appear in a URI? | Percent-encode the key value according to RFC 8040 rather than treating the slash as a path separator. |
| A042 | 1.3 | Which media type identifies JSON YANG data? | application/yang-data+json; ordinary JSON syntax alone does not establish YANG conformance. |
| A043 | 1.3 | Why inspect the YANG config property before writing an interface counter? | Operational config-false data is not writable configuration. |
| A044 | 1.3 | A conditional PATCH receives 412. What next? | Retrieve current state and validator, reconcile intent, and reapprove if needed; do not blindly overwrite. |
| A045 | 1.3 | What is the risk of PUT on a parent container? | Replacement semantics can remove omitted children; scope the target carefully. |
| A046 | 1.4 | Why use ipaddress.ip_interface rather than splitting on slash? | It validates address and prefix and retains both host address and network semantics. |
| A047 | 1.4 | A threaded inventory collector raises one exception. How should results represent it? | Record the failed device separately and mark discovery incomplete; do not infer absence from failure. |
| A048 | 1.4 | Why separate transport from intent calculation? | Pure intent functions can be tested without devices, and transport failures can be isolated. |
| A049 | 1.4 | An ACL generator sorts sequence numbers as strings. What fails? | Lexical ordering places 100 before 20; parse integer sequence values before sorting. |
| A050 | 1.4 | What is a safe default when an asset lacks a stable ID? | Reject or quarantine the record rather than guessing identity and risking a wrong-device change. |
| A051 | 1.5 | A simple daily report uses one supported connector and no complex state. Which approach is worth evaluating first? | Low-code workflow, if authentication, audit, error handling and portability meet requirements. |
| A052 | 1.5 | A multivendor team wants a single abstraction but features differ. What design is appropriate? | Common intent schema with explicit platform adapters and capability validation; avoid pretending every feature is universal. |
| A053 | 1.5 | Why include operational ownership in automation selection? | Maintenance, skills, support and incident response costs can outweigh initial implementation speed. |
| A054 | 1.6 | A paginated API repeats the same next link. What should happen? | Detect the cycle and fail with incomplete-discovery status; bound page count as a second safeguard. |
| A055 | 1.6 | What distinguishes a connect timeout from a read timeout? | Connection establishment versus waiting for response data; neither proves a write was not applied. |
| A056 | 1.6 | A server returns 204 after DELETE. Should the client call json()? | No; successful no-content responses have no JSON body. Verify absence separately. |
| A057 | 1.6 | Why validate token audience and expiry when using JWTs? | A valid signature alone does not establish that the token is intended for this service or still valid. |
| A058 | 1.6 | A Meraki response supplies a Link header. Why not infer page numbers? | Follow the documented next relation and validate its origin; cursor-based pagination need not be numeric. |
| A059 | 1.6 | Why distinguish 401 from 403 in retry logic? | 401 may justify a documented authentication refresh; 403 usually requires permission correction, not repeated refresh. |
| A060 | 1.6 | An ISE ERS inventory response contains summaries only. How retrieve full details? | Follow documented per-resource retrieval using IDs and validated origin, with bounded concurrency and error reporting. |

Score one point per correct explanation. Review missed objectives using the lab guide. Target 27/30 for practice, not a pass prediction.
