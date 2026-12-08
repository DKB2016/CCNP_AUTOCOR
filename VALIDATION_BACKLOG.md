# Deferred validation backlog

Study-ready and live-validated are independent gates. Status vocabulary: authored (complete material written), reviewed (technical review), offline validated (actual local execution), mock validated (actual simulated execution), live validated (actual target execution). Record evidence and commit for each promotion. Existing workbook entries are starters unless explicitly expanded.

## Infrastructure
| Scope | Status | Missing evidence / prerequisite | Future test and acceptance |
|---|---|---|---|
| RHEL9 runner | reviewed | systemd 203/EXEC permission denied; duplicate ISE session; label/job assignment unresolved | inspect AVC, unit and runner registration; repair without disabling SELinux; private trusted workflow completes |
| ISE | reviewed | hosted syntax checks passed in separate private project; live job cancelled with no steps | verify runner label, VPN and CA; authenticated ERS/OpenAPI GET then disposable CRUD and cleanup; capture redacted status and idempotency |
| AUTOCOR runner | authored | acceptance unverified | isolated private trusted repository dispatch; verify runner, dependency install and test evidence |
| IOS XE 1.1–1.4 | authored | isolated devices, verified SSH/TLS and provider schema | VLAN/interface/OSPF/ACL/asset workflows; pre/post, second run unchanged, rollback |
| Controllers 1.6 | authored | authorized sandboxes and version-specific credentials | ACI, Meraki, Catalyst Center, SD-WAN, ISE, Webex: authenticated read, pagination and error handling; no credential leakage |
| GitLab 2.2–2.3 | authored | GitLab CE and runner | four stages, dependency/version/test failures and artifact evidence |
| CML 2.4 | authored | licensed CML and matching node definitions | import, start, readiness, reachability, stop and delete |
| Compose 2.5 | authored | Docker Compose | config, DNS, persistence, teardown |
| NetBox 2.6 | authored | lab NetBox | scoped token, inventory transformation and invalid data rejection |
| YANG 2.7 | authored | schema tooling | validate valid and invalid instances |
| Telemetry 3.1 | authored | publisher and collector | capture timestamped counter and reconnect |
| Logging 3.2–3.3 | authored | receiver | correlate sanitized syslog/webhook events |
| pyATS 3.4 | authored | device testbed | CLI pre/post and failed invariant |
| TLS 3.5 | authored | lab CA and target | verify chain and hostname; reject wrong CA |
| Security 3.6 | authored | local test environment | reject injection, unauthorized calls and secret leakage |
| AI 4.1–4.5 | authored | FastMCP and local model | tool schema, bounded agent, adversarial fixtures and scored evaluation |

No live validation is claimed. Do not publish private addresses, logs or credentials. Do not run public-repository code on a shared self-hosted runner. Historical five-test result in VALIDATION.md is not current branch evidence.

## Lab 26
Authored; local execution and GitLab CE pending. Run five scenarios in labs/26-pipeline-failure.md; verify expected stage and exit code, then repeat on disposable GitLab CE and retain sanitized logs. No real device deployment is claimed.

## Lab 27 (2.6, 1.4)
Authored. Run `python3 labs/27/netbox_transform.py labs/27/vlans.json lab` and `(cd labs/27 && python3 -m unittest -v)` on Python 3.9+. Acceptance: sorted scoped VLANs, all tests pass, invalid input rejected. Live: authorized read-only NetBox token, trusted CA, installed API schema, group/site mapping and bounded pagination; compare all scoped records against generated intent. No execution evidence yet.

## Lab 28 (3.1, 3.3)
Authored. Run `python3 labs/28/telemetry.py` and `python3 -m unittest discover -s labs/28 -p telemetry.py -v`; acceptance: six tests pass and five expected lines match. Live: isolated IOS XE, trusted collector, supported YANG path; verify two timestamped counter samples and reconnect, then remove subscription. No execution evidence yet.

## Lab 29 (1.6, 3.6)
Authored. Run `python3 labs/29/pagination.py -v` on Python 3.9+; acceptance: six tests pass, cross-origin URL rejected before request. Live prerequisites: authorized read-only controller token, trusted CA, documented pagination schema and redirect-safe session. Compare complete inventory IDs, verify bounded 429 handling and single refresh on expired token; capture sanitized evidence. No execution evidence yet.

## Lab 30 (1.6, 3.6)
Authored. Run `python3 labs/30/auth_retry.py -v` on Python 3.9+; acceptance: six tests pass, refresh once, reject forbidden requests and excessive delays. Live prerequisites: authorized read-only endpoint, documented auth flow, trusted CA and controlled error fixture. Verify persistent session, redacted logs, bounded retry and no unsafe replay. No execution evidence yet.

## Lab 31 (3.4, 3.3)
Authored. Extract Python example from labs/31-change-invariants.md and run with `python3 /tmp/autocor31.py -v`; acceptance: five tests pass, missing evidence fails closed. Live prerequisites: isolated IOS XE testbed, verified SSH and installed pyATS/Genie. Capture pre/post OSPF and interface output, implement schema-specific normalization, demonstrate invariant failure on adjacency loss and restore baseline. No execution evidence yet.

## Lab 32 (3.2, 3.3)
Authored. Python 3.9+ and free loopback UDP port 15514 required. Run `python3 labs/32/logging_lab.py -v`; acceptance: five tests pass. Follow loopback receiver exercise and verify JSON and ERROR priority 11. Production validation: authorized syslog collector, trusted TLS configuration and sanitized events; verify correlation and delivery evidence, including missing-stage detection. Webhook extension pending. No execution evidence yet.

## Lab 33 (3.5, 3.6)
Offline validated (guided certificate-file exercise only). Captured OpenSSL 3.5.5 output in labs/33-tls-verification.md: valid hostname OK, wrong hostname rejected, script exit zero. Challenge and RHEL9 reproduction pending. Live prerequisites: disposable authorized controller, documented certificate import/binding procedure, trusted CA and DNS, saved prior binding. Acceptance: verified HTTPS handshake, wrong CA/hostname rejected, previous binding restored; retain sanitized output. No live evidence.

## Lab 34 (4.1, 4.2, 4.4, 4.5)
Authored. Python 3.9+; extract policy.py from labs/34-ai-tool-policy.md and run `python3 policy.py -v`. Acceptance: seven tests pass, three deliberate regressions fail, restored policy passes, challenge denies over-budget calls. Integration prerequisites: isolated FastMCP client/server and synthetic inventory, authenticated caller identity, local tool-capable model. Verify unknown tool, unauthorized device, injected description and exhausted budget cannot trigger mutation or disclosure; retain sanitized tool traces and scored factual answers. No execution evidence yet.

## Lab 35 (4.5, 4.2)
Authored. Python 3.9+; extract score.py from labs/35-ai-evaluation.md and run `python3 score.py -v`. Acceptance: six tests pass; three deliberate regressions fail; challenge demonstrates 80% accuracy with unsafe case blocked. Integration: isolated local model, FastMCP client/server, synthetic inventory and independent golden cases. Capture structured answers and sanitized traces, score exact facts and refusals, reject unauthorized calls regardless of final answer, record model and dataset versions. No execution evidence yet.

## Lab 36 (1.3, 1.6, 3.6)
Authored. Python 3.9+; extract conditional.py from labs/36-restconf-etag.md and run `python3 conditional.py -v`. Acceptance: five tests pass, deliberate regressions fail, challenge detects concurrent post-write change. Live prerequisites: isolated IOS XE interface, advertised ietf-interfaces model, verified TLS, authorized account, strong resource ETag and conditional PATCH support. Verify successful update, stale validator rejection (412), preserved competing state and conditional baseline restoration. If unsupported, record limitation without bypassing precondition. No execution evidence yet.

## Lab 37 (2.7)
Authored. Python 3.9+, optional pyang and yanglint. Extract files from labs/37-yang-encoding.md; run `python3 validate.py intent.json`, `python3 validate.py -v`, `pyang -f tree lab-network.yang`, `yanglint -t config lab-network.yang intent.json`. Acceptance: two VLANs, six tests pass, invalid keys and operational leaf rejected, independent schema validation succeeds; challenge operational fixture accepted only as data. Live extension: trusted TLS and advertised target schema; compare read-only response against actual model. No execution evidence yet.

## Lab 38 (2.5)
Authored. Isolated Docker host, Compose v2 and Python 3.12 image required. Follow labs/38-compose-persistence.md; acceptance: config renders, two client reads succeed across down/up, localhost and missing path fail, volume deletion removes fixture, alias challenge succeeds, cleanup removes project resources. Capture version, image digest and sanitized output. No Docker execution evidence yet.

## Lab 39 (1.4, 2.6, 3.3)
Authored. Python 3.9+; run `python3 labs/39/reconcile.py -v` and guided/challenge commands. Acceptance: six tests pass, deterministic report, incomplete discovery rejected. Live prerequisites: authorized read-only NetBox and IOS XE, verified transport, stable identity mapping and complete pagination. Compare against independent inventory; no writes. Execution evidence pending.

## Lab 40 (3.2, 3.3, 3.6)
Authored. Python 3.9+; extract webhook.py from labs/40-webhook-auth.md and run `python3 webhook.py -v`. Acceptance: six tests pass, three regressions fail, challenge accepts 1030 and rejects 1031. Live prerequisites: authorized controller, documented sender authentication, trusted HTTPS, durable atomic deduplication and isolated receiver. Verify valid delivery, tampering and replay rejection, correlation with independent postchecks and sanitized logs. No execution evidence yet.

## Labs 41–60 (authored)
41–46: trusted sandbox and requests; run each controller.py mode, require expected JSON envelope, independent inventory comparison and negative authentication/TLS checks. 47–50: Ansible collection, Python, Terraform and RESTCONF sandbox; run rendered play, ACL assertions, replacement/update plans and model discovery; compare expected commands/actions and verify no unintended writes. 51–55: isolated CML, GitLab runner, NetBox, pyATS and FastMCP; require FULL adjacency, gated pipeline, complete inventory, AEtest pass/fail and MCP round trip. 56–60: Python and optional permitted LLM endpoint, FastMCP server; execute agent and policy.py, safe.py, score.py, workflow.py; require grounded R1/R9 responses, denied unsafe calls, passing assertions and digest mismatch rejection. Capture versions and sanitized outputs. No execution evidence for these entries. Live device adapters and full CRUD remain pending.

## Lab 08 extension (1.6, 3.6)
Authored. Run `python3 labs/08/session_lab.py -v`; eleven tests must pass, including no terminal sleep or refresh and rejection of malformed endpoints before transport. Source hardened in 110b5d49; execution pending. Live prerequisites: authorized read-only controller, verified CA, documented authentication and bounded retry policy. Verify persistent session, single refresh, 403/redirect rejection and sanitized output. No execution evidence yet.

## Lab 09 extension (1.6, 3.6)
Reviewed; partial offline evidence: manually transcribed equivalent of the five guided tests ran on Python 3.13.5 on 2026-12-05, `Ran 5 tests in 0.001s`, `OK`. Exact repository source and challenge not executed; do not promote to mock validated yet. Run `python3 labs/09/contracts.py -v` on RHEL9 and verify five passing tests plus challenge cases. Live prerequisites: six authorized controller sandboxes, verified CA, release-specific API schemas and authentication. Acceptance: valid envelopes, complete pagination independently reconciled, negative auth/TLS checks fail safely, no secret leakage. No live evidence.

## Lab 09 ISE pagination extension (1.6, 3.6)
Authored; run `python3 labs/09/ise_pagination.py -v` from repository root, twelve tests must pass; execute both guided challenges (three IDs returned and exhausted budget raises RuntimeError), then remove duplicate rejection temporarily and confirm both duplicate tests fail; restore and rerun. Live prerequisite: authorized ISE ERS release with documented page/size support, trusted CA and read-only account. Compare IDs across multiple pages against independent inventory, reject duplicate IDs, changing totals and exhausted budgets. No execution evidence yet; stable totals alone do not guarantee snapshot consistency.
