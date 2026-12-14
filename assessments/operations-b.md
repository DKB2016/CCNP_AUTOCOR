# Operations Practice Bank B

Original short-answer scenarios, not actual Cisco exam items. One point per correct explanation; review missed objectives.

| ID | Objective | Question | Explained answer |
|---|---|---|---|
| A211 | 3.4 | Retired — use [O031](operations-z.md#o031). | [Explained key](operations-z-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/operations-b.md) |
| A212 | 3.4 | Retired — use [O032](operations-z.md#o032). | [Explained key](operations-z-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/operations-b.md) |
| A213 | 3.4 | A parser raises SchemaEmptyParserError. Does that prove zero neighbors? | No; inspect raw output and command context before interpreting absence. |
| A214 | 3.4 | Why normalize pre/post snapshots before comparing? | Remove irrelevant volatile fields while preserving operational invariants. |
| A215 | 3.4 | What belongs in AEtest CommonSetup? | Shared prerequisites such as connecting devices and capturing baseline; failures should gate dependent tests. |
| A216 | 3.4 | Why use CommonCleanup even after a failed test? | Release connections and restore owned temporary resources; report cleanup failures. |
| A217 | 3.4 | A neighbor takes 20 seconds to converge. How test reliably? | Poll the invariant with a bounded deadline rather than one immediate assertion. |
| A218 | 3.4 | Retired — use [O033](operations-z.md#o033). | [Explained key](operations-z-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/operations-b.md) |
| A219 | 3.4 | A parser changes dictionary keys after upgrade. How protect tests? | Pin compatible versions, test captured fixtures and adapt normalization explicitly. |
| A220 | 3.4 | How detect unexpected route loss while allowing new routes? | Assert required baseline prefix set is a subset of post-state, with approved exceptions. |
| A221 | 3.5 | What does a TLS certificate chain establish? | A path from leaf through intermediates to a trusted anchor, subject to validation. |
| A222 | 3.5 | A trusted certificate has the wrong SAN. Should connection succeed? | No; endpoint identity verification must also pass. |
| A223 | 3.5 | Why is verify=False unsafe even on an internal network? | It disables server certificate verification and permits impersonation. |
| A224 | 3.5 | What is mutual TLS? | Both endpoints authenticate using certificates, with appropriate trust and identity checks. |
| A225 | 3.5 | A server omits its intermediate certificate. What fix? | Configure the server to present the required chain; do not disable validation. |
| A226 | 3.5 | Retired — use [O021](operations-z.md#o021). | [Explained key](operations-z-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/operations-b.md) |
| A227 | 3.5 | A certificate is not yet valid on one runner only. What check? | Runner clock and time synchronization before changing trust configuration. |
| A228 | 3.5 | Why stage certificate rotation with overlapping trust? | Avoid outages while clients and servers transition between valid credentials. |
| A229 | 3.5 | Does encryption alone prove the peer is the intended controller? | No; verify trust chain and endpoint identity. |
| A230 | 3.5 | How test TLS negative cases? | Use controlled wrong-hostname, untrusted and expired certificates and assert rejection. |
| A231 | 3.6 | Retired — use [O022](operations-z.md#o022). | [Explained key](operations-z-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/operations-b.md) |
| A232 | 3.6 | Retired — use [O034](operations-z.md#o034). | [Explained key](operations-z-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/operations-b.md) |
| A233 | 3.6 | Why bound HTTP response sizes and timeouts? | Prevent resource exhaustion and indefinite hangs. |
| A234 | 3.6 | An API token grants global admin for read-only inventory. What improve? | Issue a scoped read-only identity with limited lifetime and auditability. |
| A235 | 3.6 | A redirect points to another host. Should a client forward bearer credentials? | No by default; enforce trusted origin and explicit redirect policy. |
| A236 | 3.6 | Why avoid retrying every POST automatically? | Non-idempotent operations can duplicate changes; use supported idempotency or reconcile state. |
| A237 | 3.6 | How prevent path traversal in generated artifact filenames? | Use validated identifiers and verify resolved paths remain inside the intended directory. |
| A238 | 3.6 | What does dependency hash verification add to version pinning? | Integrity checking of selected distributions; it does not guarantee absence of vulnerabilities. |
| A239 | 3.6 | Why validate API response schemas before acting? | Unexpected types or missing fields can trigger incorrect changes or unsafe defaults. |
| A240 | 3.6 | A secret was committed then deleted in a later commit. Is it safe? | No; rotate it and follow approved history-remediation procedures; prior copies may persist. |
