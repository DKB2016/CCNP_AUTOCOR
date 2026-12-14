# Network Automation Practice Bank B

Original study exercises, not actual Cisco exam items. Answer before revealing the explanation. Objectives follow the official v2 blueprint.

## Ansible execution and precedence (A031–A035)

Assume ansible-core 2.19, ordinary role variables and the linear strategy unless explicitly changed. Select one answer per item.

### A031 (1.1)
A role defines vlan_name: USERS in defaults/main.yml. Inventory group_vars defines vlan_name: STAFF. The operator runs ansible-playbook site.yml -e vlan_name=VOICE. What value is used?
A. USERS
B. STAFF
C. VOICE
D. The play fails because three definitions exist.

### A032 (1.1)
A play targets ten switches with serial: 2 and strategy: linear. A configuration task is followed by a verification task. What is the normal execution order when all tasks succeed?
A. Configure and verify the first two switches before starting the next batch.
B. Configure all ten before verifying any.
C. Run both tasks concurrently on each switch.
D. Execute only on the first two switches.

### A033 (1.1)
A task returns changed=true and notifies a handler. A later task fails on the same host before handlers run. With default force_handlers behavior, what happens?
A. The handler executes immediately on notification.
B. The handler executes twice.
C. Ansible automatically rolls back the changed task.
D. The notified handler normally does not run on the failed host.

### A034 (1.1)
A role contains the following task:
```yaml
- ansible.builtin.include_tasks: configure.yml
  when: enable_change | bool
```
enable_change is false at the inclusion point. What happens?
A. The included tasks execute but cannot report changes.
B. The dynamic include is skipped and its tasks are not executed.
C. The file is statically imported and every task runs.
D. The play fails because include_tasks cannot accept when.

### A035 (1.1)
An engineer runs a read-only diagnostic command using a module that does not support check mode. The playbook uses --check, but the diagnostic must execute. Which task keyword explicitly requests normal execution?
A. check_mode: false
B. changed_when: false
C. ignore_errors: true
D. diff: true

## Explained key: A031–A035

- **A031 C.** A is the role fallback; B overrides role defaults but loses to extra vars; C is the extra-var value; D is false because precedence resolves the definitions.
- **A032 A.** A describes serial batching; B ignores the batch boundary; C contradicts linear task sequencing; D confuses batch size with host selection.
- **A033 D.** A confuses notification with execution; B invents duplicate execution; C assumes nonexistent automatic rollback; D describes default failure behavior. force_handlers can alter this, subject to reachability.
- **A034 B.** A invents check-mode semantics; B correctly describes a conditional dynamic include; C confuses include with import; D is false because conditional includes are supported.
- **A035 A.** A overrides check mode for the task; B changes reporting only; C changes failure handling; D requests diff output. Use this override only after verifying the diagnostic is genuinely read-only.

References: https://docs.ansible.com/ansible/core/2.19/reference_appendices/general_precedence.html ; https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_strategies.html ; https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_error_handling.html ; https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_conditionals.html ; https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_checkmode.html

Status: authored; independent review and execution pending.

## Legacy items A036–A060



| ID | Objective | Question | Explained answer |
|---|---|---|---|
| A036 | 1.2 | A VLAN exists before Terraform adoption. What must happen before managing it? | Import using the provider's documented ID and reconcile configuration with state before applying. |
| A037 | 1.2 | Why protect a saved Terraform plan? | It may contain sensitive values and encodes a specific proposed change; restrict access and apply only the reviewed plan. |
| A038 | 1.2 | Retired — use [Z118](network-automation-z.md#z118). | [Explained key](network-automation-z-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/network-automation-b.md) |
| A039 | 1.2 | What does for_each keyed by device ID improve over positional count? | Stable resource addresses when inventory ordering changes, reducing unintended replacement. |
| A040 | 1.2 | Retired — use [Z119](network-automation-z.md#z119). | [Explained key](network-automation-z-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/network-automation-b.md) |
| A041 | 1.3 | A RESTCONF list key contains a slash. How should it appear in a URI? | Percent-encode the key value according to RFC 8040 rather than treating the slash as a path separator. |
| A042 | 1.3 | Which media type identifies JSON YANG data? | application/yang-data+json; ordinary JSON syntax alone does not establish YANG conformance. |
| A043 | 1.3 | Why inspect the YANG config property before writing an interface counter? | Operational config-false data is not writable configuration. |
| A044 | 1.3 | A conditional PATCH receives 412. What next? | Retrieve current state and validator, reconcile intent, and reapprove if needed; do not blindly overwrite. |
| A045 | 1.3 | What is the risk of PUT on a parent container? | Replacement semantics can remove omitted children; scope the target carefully. |
| A046 | 1.4 | Why use ipaddress.ip_interface rather than splitting on slash? | It validates address and prefix and retains both host address and network semantics. |
| A047 | 1.4 | A threaded inventory collector raises one exception. How should results represent it? | Record the failed device separately and mark discovery incomplete; do not infer absence from failure. |
| A048 | 1.4 | Why separate transport from intent calculation? | Pure intent functions can be tested without devices, and transport failures can be isolated. |
| A049 | 1.4 | Retired — use [Z120](network-automation-z.md#z120). | [Explained key](network-automation-z-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/network-automation-b.md) |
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
