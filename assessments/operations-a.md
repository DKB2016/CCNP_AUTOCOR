# Operations Practice Bank A

Original short-answer scenarios, not actual Cisco exam items. One point per correct explanation; review missed objectives.

| ID | Objective | Question | Explained answer |
|---|---|---|---|
| A181 | 3.1 | A 64-bit octet counter rises by 125 million in 10 seconds. Rate? | 100 Mb/s: delta times eight divided by elapsed seconds. |
| A182 | 3.1 | A counter drops after reboot. Calculate negative throughput? | No; detect discontinuity and establish a new baseline. |
| A183 | 3.1 | Retired — use [O023](operations-z.md#o023). | [Explained key](operations-z-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/operations-a.md) |
| A184 | 3.1 | What does gNMI Capabilities establish? | Supported models, encodings and protocol version; not support for every individual path. |
| A185 | 3.1 | What does sync_response signify in a gNMI subscription? | Initial synchronization completed; it does not mean all values are permanently current. |
| A186 | 3.1 | Retired — use [O024](operations-z.md#o024). | [Explained key](operations-z-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/operations-a.md) |
| A187 | 3.1 | Retired — use [O018](operations-z.md#o018). | [Explained key](operations-z-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/operations-a.md) |
| A188 | 3.1 | Retired — use [O019](operations-z.md#o019). | [Explained key](operations-z-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/operations-a.md) |
| A189 | 3.1 | What is the difference between dial-in and dial-out telemetry? | Collector initiates dial-in; device initiates dial-out, subject to platform support. |
| A190 | 3.1 | Retired — use [O025](operations-z.md#o025). | [Explained key](operations-z-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/operations-a.md) |
| A191 | 3.2 | Syslog severity 3 versus 6: which is more urgent? | 3 is error; 6 is informational. Lower numerical severity is more urgent. |
| A192 | 3.2 | What does facility local7 identify? | A locally defined message category, not severity. |
| A193 | 3.2 | Why prefer structured JSON application logs? | Stable fields permit reliable filtering, correlation and machine parsing. |
| A194 | 3.2 | Retired — use [O026](operations-z.md#o026). | [Explained key](operations-z-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/operations-a.md) |
| A195 | 3.2 | Why acknowledge a webhook only after durable acceptance? | Early acknowledgement can lose events if the receiver crashes before persisting them. |
| A196 | 3.2 | Retired — use [O027](operations-z.md#o027). | [Explained key](operations-z-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/operations-a.md) |
| A197 | 3.2 | Retired — use [O020](operations-z.md#o020). | [Explained key](operations-z-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/operations-a.md) |
| A198 | 3.2 | What should a deployment correlation ID connect? | Pipeline run, target, change artifact, API calls and verification events. |
| A199 | 3.2 | A traceback contains an Authorization header. What change? | Redact sensitive headers before logging and rotate any exposed credential. |
| A200 | 3.2 | Why verify a webhook signature over raw request bytes? | Re-serialization can change bytes and invalidate the signature; use the documented signing scheme. |
| A201 | 3.3 | Retired — use [O028](operations-z.md#o028). | [Explained key](operations-z-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/operations-a.md) |
| A202 | 3.3 | Output drops increase during bursts but average utilization is low. Hypothesis? | Microbursts or queue contention; inspect queue counters and finer-grained telemetry. |
| A203 | 3.3 | BGP session is established but prefixes vanish. What inspect? | Address-family activation, received and advertised routes, policy and next-hop resolution. |
| A204 | 3.3 | Retired — use [O029](operations-z.md#o029). | [Explained key](operations-z-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/operations-a.md) |
| A205 | 3.3 | An incident begins after a deployment. Does timing prove causation? | No; compare affected scope, changed state, baseline and alternative causes. |
| A206 | 3.3 | Retired — use [O030](operations-z.md#o030). | [Explained key](operations-z-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/operations-a.md) |
| A207 | 3.3 | A device responds to SSH but automation times out parsing output. What inspect? | Prompt handling, command duration, pagination and parser compatibility. |
| A208 | 3.3 | A link flaps every minute. What evidence preserve? | Timestamped transitions, peer logs, physical counters and configuration history. |
| A209 | 3.3 | An ACL change blocks management only from the runner. How narrow cause? | Compare source address, VRF, route and ACL hit counters with an unaffected approved path. |
| A210 | 3.3 | Why record uncertainty in an automated incident diagnosis? | Evidence may be incomplete; separate observations from hypotheses and identify discriminating tests. |
