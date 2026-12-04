# Operations Practice Bank A

Original short-answer scenarios, not actual Cisco exam items. One point per correct explanation; review missed objectives.

| ID | Objective | Question | Explained answer |
|---|---|---|---|
| A181 | 3.1 | A 64-bit octet counter rises by 125 million in 10 seconds. Rate? | 100 Mb/s: delta times eight divided by elapsed seconds. |
| A182 | 3.1 | A counter drops after reboot. Calculate negative throughput? | No; detect discontinuity and establish a new baseline. |
| A183 | 3.1 | When prefer on-change over sample subscriptions? | For supported state transitions where periodic repetition is wasteful; counters generally need sampling. |
| A184 | 3.1 | What does gNMI Capabilities establish? | Supported models, encodings and protocol version; not support for every individual path. |
| A185 | 3.1 | What does sync_response signify in a gNMI subscription? | Initial synchronization completed; it does not mean all values are permanently current. |
| A186 | 3.1 | Collector receives updates out of order. How compute rates? | Use source timestamps per series, reject stale samples and handle resets. |
| A187 | 3.1 | Why avoid interface descriptions as metric labels? | Mutable or unbounded labels increase cardinality and fragment time series. |
| A188 | 3.1 | An interface stops emitting metrics. Is utilization zero? | No; distinguish missing or stale data from measured zero. |
| A189 | 3.1 | What is the difference between dial-in and dial-out telemetry? | Collector initiates dial-in; device initiates dial-out, subject to platform support. |
| A190 | 3.1 | A collector cannot process incoming updates fast enough. What measure? | Queue depth, dropped updates and ingestion lag; bound buffers and tune subscriptions. |
| A191 | 3.2 | Syslog severity 3 versus 6: which is more urgent? | 3 is error; 6 is informational. Lower numerical severity is more urgent. |
| A192 | 3.2 | What does facility local7 identify? | A locally defined message category, not severity. |
| A193 | 3.2 | Why prefer structured JSON application logs? | Stable fields permit reliable filtering, correlation and machine parsing. |
| A194 | 3.2 | A webhook is delivered twice. How prevent duplicate incident creation? | Deduplicate using a stable event ID with durable storage and atomic processing. |
| A195 | 3.2 | Why acknowledge a webhook only after durable acceptance? | Early acknowledgement can lose events if the receiver crashes before persisting them. |
| A196 | 3.2 | What risk does UDP syslog introduce? | Loss, reordering and lack of delivery acknowledgement; select reliable transport when required. |
| A197 | 3.2 | Two systems disagree on event ordering by minutes. First check? | Clock synchronization, timezone and source versus ingestion timestamps. |
| A198 | 3.2 | What should a deployment correlation ID connect? | Pipeline run, target, change artifact, API calls and verification events. |
| A199 | 3.2 | A traceback contains an Authorization header. What change? | Redact sensitive headers before logging and rotate any exposed credential. |
| A200 | 3.2 | Why verify a webhook signature over raw request bytes? | Re-serialization can change bytes and invalidate the signature; use the documented signing scheme. |
| A201 | 3.3 | CRC errors rise while CPU is normal. Which evidence next? | Physical interface counters, optics and peer-side link evidence; CPU alone cannot explain CRC errors. |
| A202 | 3.3 | Output drops increase during bursts but average utilization is low. Hypothesis? | Microbursts or queue contention; inspect queue counters and finer-grained telemetry. |
| A203 | 3.3 | BGP session is established but prefixes vanish. What inspect? | Address-family activation, received and advertised routes, policy and next-hop resolution. |
| A204 | 3.3 | Ping succeeds but HTTPS fails. What isolate? | TCP port reachability, TLS negotiation and application response separately. |
| A205 | 3.3 | An incident begins after a deployment. Does timing prove causation? | No; compare affected scope, changed state, baseline and alternative causes. |
| A206 | 3.3 | One collector reports every device down simultaneously. What check first? | Shared collector, network path and authentication dependencies before declaring fleet outage. |
| A207 | 3.3 | A device responds to SSH but automation times out parsing output. What inspect? | Prompt handling, command duration, pagination and parser compatibility. |
| A208 | 3.3 | A link flaps every minute. What evidence preserve? | Timestamped transitions, peer logs, physical counters and configuration history. |
| A209 | 3.3 | An ACL change blocks management only from the runner. How narrow cause? | Compare source address, VRF, route and ACL hit counters with an unaffected approved path. |
| A210 | 3.3 | Why record uncertainty in an automated incident diagnosis? | Evidence may be incomplete; separate observations from hypotheses and identify discriminating tests. |
