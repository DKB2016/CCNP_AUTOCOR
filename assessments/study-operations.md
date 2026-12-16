# Operations — self-contained study bank

60 original practice items for AUTOCOR v2 domain 3. Answer each question before opening its explanation. IDs, exhibits, answers, rationale and official references are preserved from the existing professional banks. Exhibits are illustrative; this consolidation is not independent technical acceptance.

## Z035

Refer to the exhibit. A collector uses OpenConfig gNMI 0.10.0. It opens a `STREAM` subscription with `updates_only` omitted and a `SAMPLE` interval of 10 seconds. The illustrative protobuf text below shows two distinct SubscribeResponse messages for one fixed interface.

```text
# SubscribeResponse 1
update {
  timestamp: 1760000000000000000
  update {
    path {
      elem { name: "interfaces" }
      elem {
        name: "interface"
        key { key: "name" value: "Ethernet1" }
      }
      elem { name: "state" }
      elem { name: "counters" }
      elem { name: "out-octets" }
    }
    val { uint_val: 4000000 }
  }
}

# SubscribeResponse 2
sync_response: true
```

Which behavior should the collector implement when it receives the marker? (Choose one.)

A. Compute a zero rate, using the marker as a second sample with the same value.
B. Mark initial synchronization complete, keep the stream open, and wait for a second timestamped counter update to compute the rate.
C. Mark the subscriber permanently current and stop checking the age of its latest sample.
D. Close the RPC and create a new subscription for every subsequent sample.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 3.1

Source: [A185](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** The marker carries no counter value or source timestamp. A rate needs two timestamped counter samples.
- **B. Correct.** The marker indicates the initial data set has been sent. This is a streaming subscription, so subsequent counter notifications supply the second sample and then refresh the series.
- **C. Incorrect.** Initial synchronization says nothing about later freshness or gaps. The receiver still needs ordinary freshness handling.
- **D. Incorrect.** That would replace the live streaming session. A stream continues carrying updates after initial synchronization.

Official references

- [OpenConfig gNMI specification §3.5.1.5.2, STREAM subscriptions](https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md#35152-stream-subscriptions)

</details>

---

## Z036

Refer to the exhibit. An inventory worker connects to a controller with Python 3.12 and OpenSSL 3.0. The private CA is trusted, the certificate is time-valid and otherwise valid for TLS server use, and DNS resolves the requested hostname. The exhibit combines the worker's connection code and a certificate inspection excerpt.

```python
# inventory_transport.py
import socket
import ssl

host = "inventory.example.net"
context = ssl.create_default_context(cafile="/etc/pki/company-ca.pem")
with socket.create_connection((host, 443), timeout=5) as tcp:
    with context.wrap_socket(tcp, server_hostname=host):
        print("TLS established")
```

```text
X509v3 Subject Alternative Name:
    DNS:provisioning.example.net
```

Which result should the worker expect? (Choose one.)

A. The connection succeeds because the CA chain alone authenticates the requested hostname.
B. The connection succeeds if the two DNS names resolve to the same IP address.
C. The connection succeeds if the certificate common name is `inventory.example.net`, even with the displayed DNS SAN.
D. The handshake raises `ssl.SSLCertVerificationError` because the leaf does not identify `inventory.example.net`.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 3.5

Source: [A222](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** Chain validation establishes trust in the certificate. The default client context separately checks the requested hostname.
- **B. Incorrect.** Sharing an address does not make two DNS names interchangeable in certificate identity checks.
- **C. Incorrect.** With a presented DNS SAN, a common name cannot override the mismatching DNS identity in the SAN.
- **D. Correct.** The default client context uses certificate and hostname verification. OpenSSL checks `server_hostname` against the leaf's DNS identity and the example fails that check.

Official references

- [Python 3.12 ssl, TLS client context and hostname checking](https://docs.python.org/3.12/library/ssl.html#ssl.SSLContext.check_hostname)
- [RFC 9525 §6.3, DNS identity matching](https://www.rfc-editor.org/rfc/rfc9525.html#section-6.3)

</details>

---

## Z037

Refer to the exhibit. A Python 3.12 postcheck consumes normalized Genie snapshots containing only the IPv4 prefixes of one routing table. The change request allows withdrawal of the listed test prefix and allows new routes. Every other pre-change prefix must remain.

```python
before = {"10.10.0.0/24", "10.20.0.0/24", "10.99.0.0/24"}
after = {"10.10.0.0/24", "10.30.0.0/24"}
approved_withdrawals = {"10.99.0.0/24"}
```

Which gate enforces the policy and fails on the displayed post-state? (Choose one.)

A. `assert (before - approved_withdrawals) <= after`
B. `assert len(after) >= len(before - approved_withdrawals)`
C. `assert after <= (before - approved_withdrawals)`
D. `assert after ^ before == approved_withdrawals`

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 3.4

Source: [A220](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Correct.** The difference computes required pre-change prefixes and the subset test checks that each still exists. `10.20.0.0/24` is missing, so this fails. An added route does not affect the gate.
- **B. Incorrect.** Both sides contain two entries after the allowed withdrawal is accounted for. Equal cardinality masks the substitution of one route for another.
- **C. Incorrect.** The subset test is reversed. It disallows additions and can still pass when required routes are missing.
- **D. Incorrect.** The symmetric difference contains both additions and removals. Comparing it to the withdrawal list rejects permitted new prefixes and treats listed withdrawals as mandatory.

Official references

- [Python 3.12 set operations](https://docs.python.org/3.12/library/stdtypes.html#set-types-set-frozenset)

</details>

---

## Z038

Refer to the exhibit. A webhook adapter runs Python 3.12 and uses a durable incident queue. Its fictional sender treats HTTP 202 as final and retries on timeout or 503. The receiver's documented contract permits duplicate deliveries and requires that each verified event reach the worker after a process crash. The exhibit is an illustrative trace.

```text
14:03:07.011 verify_signature event=evt-480 result=ok
14:03:07.012 http_response event=evt-480 status=202
14:03:07.013 worker_buffer event=evt-480 store=memory
14:03:07.014 receiver process exited
14:03:14.000 receiver restarted durable_queue_depth=0
```

Which change closes the loss window and lets the sender stop retrying after durable acceptance? (Choose one.)

A. Return 202 as soon as the signature verifies and shorten the in-memory worker queue.
B. Wait for the background thread to read the event into memory, then return 202.
C. Commit the verified event to the durable queue before returning 202. Use the event ID to recognize already-committed deliveries and return a retryable failure when durable acceptance fails.
D. Return 503 after successful worker processing to make the sender store the event again.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 3.2

Source: [A195](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Signature verification establishes authenticity. A faster memory handoff still disappears in a process crash.
- **B. Incorrect.** Reading the message into another thread does not survive process termination. The success response would still precede a durable handoff.
- **C. Correct.** Committing first ensures a terminal success corresponds to durable acceptance. If the response is lost after commit, the event ID allows the retry to be acknowledged without enqueuing it twice.
- **D. Incorrect.** A retryable response after success creates avoidable retries and does not define how an event is preserved across a crash before processing.

Official references

- [RFC 9110 §15.3.3, 202 Accepted](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.3)
- [SQLite transactional durability and atomic commit (example durable implementation)](https://sqlite.org/atomiccommit.html)

</details>

---

## Z039

Refer to the exhibit. An isolated build runner uses Python 3.12 and pip 24.3 to install approved artifacts for an inventory tool. The requirements below are the complete set for this runner. Assume the first artifact matches its approved SHA-256, `certifi` is available for the selected version, and the illustrated digest is a stand-in for a real approved digest.

```text
# requirements.txt
idna==3.10 --hash=sha256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
certifi==2024.8.30

# runner command
python -m pip install --require-hashes -r requirements.txt
```

Which change meets the integrity requirement and lets the installation proceed? (Choose one.)

A. Drop `--require-hashes` while leaving the hash on `idna`.
B. Add a SHA-256 hash for the approved `certifi` distribution and keep both requirements pinned and hash-checked.
C. Replace the `certifi` requirement with `certifi>=2024.8.30` and put its version in a build log.
D. Use `--no-deps` while keeping the explicit unhashed `certifi` requirement.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 3.6

Source: [A238](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** A per-requirement hash activates hash-checking mode even without the flag. The missing hash remains a failure.
- **B. Correct.** Hash-checking mode requires pinned requirements and approved hashes for the artifacts to be installed. The `certifi` version pin supplies a version constraint but does not verify artifact bytes.
- **C. Incorrect.** An open-ended requirement and a logged version do not provide a pinned, verified distribution.
- **D. Incorrect.** The option skips dependency discovery. `certifi` is explicitly requested and still needs its own hash.

Official references

- [pip 24.3.1 secure installs, hash-checking mode](https://pip.pypa.io/en/24.3.1/topics/secure-installs/#hash-checking-mode)

</details>

---

## Z040

Refer to the exhibit. A Python 3.12 collector displays decimal megabits per second for an egress interface. The fixture contains two RFC 2863 `ifHCOutOctets` readings for one interface, with source timestamps in nanoseconds. Assume neither rollover nor discontinuity occurred and both readings are valid.

```python
first = {"ts_ns": 1760000000000000000, "ifHCOutOctets": 900000000}
second = {"ts_ns": 1760000010000000000, "ifHCOutOctets": 1025000000}
```

Which calculation and display value should the release check expect? (Choose one.)

A. Divide the octet delta by elapsed seconds and display `12.5 Mb/s`.
B. Convert the octet delta to bits but divide by the raw nanosecond delta, displaying `0.0000001 Mb/s`.
C. Use the second counter reading, convert to bits, divide by elapsed seconds and display `820 Mb/s`.
D. Convert the octet delta to bits, divide by elapsed seconds and by 1,000,000, and display `100 Mb/s`.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 3.1

Source: [A181](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** The result is 12.5 million octets per second. The display unit is megabits per second, which requires multiplying by eight.
- **B. Incorrect.** Dividing by the unconverted nanosecond delta yields bits per nanosecond. Scaling that as if it were bits per second gives the wrong rate by a factor of one billion.
- **C. Incorrect.** The reading is cumulative and includes traffic sent before the measurement window. The rate uses the counter difference.
- **D. Correct.** The change is 125,000,000 octets over ten seconds. Multiplying by eight and dividing by ten yields 100,000,000 bits per second, or 100 Mb/s.

Official references

- [RFC 2863, IF-MIB ifHCOutOctets object definition](https://www.rfc-editor.org/rfc/rfc2863.html#section-6)

</details>

---

## O001

Refer to the exhibit. An inventory collector must validate that a new IOS XE adapter can subscribe to a specific counter. Assume gNMI 0.10.0, the listed model is installed, and the collector can decode JSON_IETF. The two blocks are illustrative Protobuf text-format excerpts from the same target.

**Capabilities response**

```protobuf
supported_models {
  name: "openconfig-interfaces"
  organization: "OpenConfig working group"
}
supported_encodings: JSON_IETF
gNMI_version: "0.10.0"
```

**Proposed Subscribe request**

```protobuf
subscribe {
  subscription {
    path {
      elem { name: "interfaces" }
      elem { name: "interface" key { key: "name" value: "Ethernet1" } }
      elem { name: "state" }
      elem { name: "counters" }
      elem { name: "in-discards" }
    }
    mode: SAMPLE
    sample_interval: 10000000000
  }
  mode: STREAM
  encoding: JSON_IETF
}
```

Which evidence is sufficient to mark this target's counter subscription supported for the tested interface? (Choose one.)

A. The supported model and protocol version alone establish that all leaves in the model are accepted.
B. The list of encodings proves that the target supports the counter at the configured sample interval.
C. The test receives a decodable update for this exact path from a Subscribe RPC using the proposed encoding and interval.
D. A successful Get on the interface's `state/name` leaf establishes that the proposed Subscribe succeeds.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 3.1

Source: [A184](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Capabilities list models, encodings, and the service version. They do not establish implementation of every model path.
- **B. Incorrect.** The encoding establishes a representation the device supports. Sample-interval and path support are separate requirements.
- **C. Correct.** A real update identifies the tested interface and counter and shows the requested subscription was accepted. Separately measure timing if the application also has a delivery-cadence requirement.
- **D. Incorrect.** A read of `state/name` verifies a different path and operation. It does not exercise this subscription or sample interval.

Official references

- [OpenConfig gNMI, capability discovery](https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md#32-capability-discovery)
- [OpenConfig gNMI, SubscribeResponse behavior](https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md#3524-subscriberesponse-behavior-table)

</details>

---

## O002

Refer to the exhibit. A Python 3.12 exporter must report rate intervals for a single interface using IF-MIB as specified in RFC 2863. It records readings in poll order. The first two polls belong to one device lifetime. A separately verified reboot began a new device lifetime before poll 3.

**Counter fixture**

```python
# monotonic seconds at collector, device lifetime, ifHCInOctets
samples = [
    (100, "boot-a", 450_000_000),
    (110, "boot-a", 460_000_000),
    (120, "boot-b",   3_000_000),
    (130, "boot-b",  13_000_000),
]
```

Which two decisions give valid rate intervals across the restart? (Choose two.)

A. Suppress the rate for the interval ending at poll 3 and make poll 3 the baseline for the new lifetime.
B. Replace the negative delta with zero and report that poll 3 measured zero traffic.
C. Treat the counter decrease as unsigned 64-bit wrap and report the resulting positive rate for poll 3.
D. Report 8 Mb/s for the interval ending at poll 4 using the two readings from `boot-b`.
E. Keep poll 2 as the only baseline until the counter in `boot-b` exceeds the old counter value.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A, D** · Objectives 3.1

Source: [A182](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Correct.** The known restart makes the cross-lifetime difference invalid. Retaining poll 3 gives the new lifetime a valid first sample.
- **B. Incorrect.** Zero would be an invented measurement. The interval is unknown because it spans a discontinuity.
- **C. Incorrect.** Width describes the representation and possible wrap. The independently observed reboot identifies this decrease as a discontinuity.
- **D. Correct.** The increase after reboot is 10 million octets in 10 seconds, or 8 million bits per second.
- **E. Incorrect.** The readings in a single new lifetime may be differenced without waiting for the cumulative total to exceed the old value.

Official references

- [RFC 2863, IF-MIB counter discontinuity and `ifHCInOctets`](https://www.rfc-editor.org/rfc/rfc2863.html#section-6)

</details>

---

## O003

Refer to the exhibit. A receiver listens on TCP/50000 for a configured dial-out subscription. These are illustrative Linux 6.6 flow records. The stateful firewall defaults to denying new flows and automatically permits established return traffic. The telemetry decoder and certificates have already passed on an isolated segment.

**Receiver listener and firewall log**

```text
collector$ ss -ltn '( sport = :50000 )'
State   Recv-Q Send-Q Local Address:Port  Peer Address:Port
LISTEN  0      128    192.0.2.40:50000   0.0.0.0:*

fw DROP in=devices out=collectors src=198.51.100.12 dst=192.0.2.40
        proto=tcp sport=45368 dport=50000 flags=SYN ct_state=new
```

Which narrowly scoped firewall change allows the initial connection while keeping the configured dial-out behavior? (Choose one.)

A. Allow collector `192.0.2.40` to initiate TCP/50000 to device `198.51.100.12`.
B. Allow device `198.51.100.12` to initiate TCP to collector `192.0.2.40` on destination port 50000.
C. Allow only TCP with device source port 50000 to any collector destination port.
D. Permit UDP/50000 from the device to the collector and retain the default TCP rule.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 3.1

Source: [A189](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** The SYN in the exhibit originates on the device. Dial-in would require the opposite direction and a different subscription setup.
- **B. Correct.** A configured dial-out subscription opens the transport from the publisher to the receiver. The observed SYN and listening socket identify the addresses and destination port.
- **C. Incorrect.** The capture shows an ephemeral source port, 45368. The receiver listens on destination port 50000.
- **D. Incorrect.** The rejected segment is a TCP SYN. Opening UDP does not admit the new TCP flow.

Official references

- [RFC 8639 §2.5, configured subscriptions](https://www.rfc-editor.org/rfc/rfc8639.html#section-2.5)
- [RFC 9293 §3.5, establishing a TCP connection](https://www.rfc-editor.org/rfc/rfc9293.html#section-3.5)

</details>

---

## O004

Refer to the exhibit. A pipeline receives RFC 5424 messages. The incident rule must page for severity Error and more urgent from any facility. Assume the receiver exposes each message's valid leading PRI value as `priority`. These two example messages have different facilities.

**Syslog datagrams**

```text
<187>1 2026-12-11T09:14:00Z edge01 optics 277 LINK - Optical receiver failure
<30>1 2026-12-11T09:14:01Z edge01 inventory 341 DONE - Inventory poll completed
```

Which predicate selects the first message and excludes the second for the correct reason across all facilities? (Choose one.)

A. `priority <= 3`
B. `priority // 8 <= 3`
C. `priority % 8 >= 3`
D. `priority % 8 <= 3`

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 3.2

Source: [A191](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** PRI combines facility and severity. Comparing the complete value misclassifies errors from facilities with nonzero codes.
- **B. Incorrect.** Division by eight extracts the facility code. It does not determine urgency.
- **C. Incorrect.** This decodes the severity but selects values in the wrong direction. It includes Information at severity 6.
- **D. Correct.** Subtracting the facility multiple of eight leaves the severity. The remainders are 3 (Error) and 6 (Informational), and lower codes are more urgent.

Official references

- [RFC 5424 §6.2.1, PRI](https://www.rfc-editor.org/rfc/rfc5424.html#section-6.2.1)

</details>

---

## O005

Refer to the exhibit. Two approved changes overlap on the same router. Within each distributed trace, the rollout, controller client, and verification service emit JSON lines to a single collector. Assume W3C Trace Context Level 1 and OpenTelemetry's logs data model. These are illustrative records; `trace_id` is emitted as lowercase hex.

**Collected logs**

```jsonl
{"service":"rollout","target":"edge01","job":416,"artifact":"sha256:4d113c0fc13355d4087a9df998c3b15316d61dc7ac32a1d595a04b5656a3acdc","trace_id":"0af7651916cd43dd8448eb211c80319c","span_id":"00f067aa0ba902b7"}
{"service":"controller","target":"edge01","status":204,"trace_id":"b9c7c989f97918e1a016a73be275a000","span_id":"915dc0e500b73abc"}
{"service":"verify","target":"edge01","result":"failed","trace_id":"0af7651916cd43dd8448eb211c80319c","span_id":"48aa6e4901eb742d"}
```

Which rule joins the failed verification to the correct deployment record without attributing the displayed controller response to that deployment? (Choose one.)

A. Join by `target` and include every result on `edge01` during the rollout window.
B. Join on the propagated `trace_id` and keep the target, pipeline job, and artifact as attributes.
C. Require the same `span_id` on the rollout and verification records.
D. Join by the controller status alone because `204` identifies a successful change.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 3.2

Source: [A198](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** The overlap makes device identity insufficient to disambiguate the changes.
- **B. Correct.** The rollout and verifier have the same trace ID. The controller response shown belongs to another trace, even though the target matches.
- **C. Incorrect.** Each service operation can have its own span ID within the shared trace. Requiring equal span IDs misses cross-operation relationships.
- **D. Incorrect.** An HTTP status is the outcome of a request and is reusable across changes. It has no deployment identity.

Official references

- [W3C Trace Context, trace-id and parent-id](https://www.w3.org/TR/trace-context/#traceparent-header)
- [OpenTelemetry logs data model, trace context fields](https://opentelemetry.io/docs/specs/otel/logs/data-model/#trace-context-fields)

</details>

---

## O006

Refer to the exhibit. A Python 3.12 webhook consumer receives HTTPS webhooks from a service whose documented signature is `sha256=` followed by the HMAC-SHA256 hex digest of the original HTTP request body. The test records the bytes handed to the handler. `secret` is the configured shared key and `signature` is the sender-supplied header string.

**Handler excerpt**

```python
import hashlib
import hmac
import json

def check_delivery(raw_body, signature, secret):
    event = json.loads(raw_body)
    signed_bytes = json.dumps(event, sort_keys=True).encode("utf-8")
    digest = hmac.new(secret, signed_bytes, hashlib.sha256).hexdigest()
    return hmac.compare_digest("sha256=" + digest, signature)

raw_body = b'{"state":"up", "device":"edge01"}\n'
```

Which modification lets the handler verify the example without changing the signing protocol? (Choose one.)

A. Pass `raw_body` to HMAC and compare the result before parsing it for processing.
B. Use `json.dumps(event, separators=(',', ':'))` so the body is compact.
C. Use `json.dumps(event, sort_keys=False)` and retain the current verification sequence.
D. Remove the whitespace from both the received body and the signing input before validation.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 3.2

Source: [A200](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Correct.** HMAC must cover the original byte sequence. The raw buffer retains the original key order, spacing, and final newline.
- **B. Incorrect.** Compact JSON changes whitespace and removes the trailing newline. A matching JSON object can still have different bytes.
- **C. Incorrect.** Preserving insertion order does not preserve whitespace and the trailing newline from the HTTP request.
- **D. Incorrect.** The sender signs bytes before any such normalization. The receiver cannot normalize the input without departing from the contract.

Official references

- [GitHub's official webhook guide, validating the raw payload](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries)
- [Python 3.12 hmac, digest and timing-safe comparison](https://docs.python.org/3.12/library/hmac.html)

</details>

---

## O007

Refer to the exhibit. An automation run changed an inbound BGP policy. An approved IPv4 prefix disappeared from the local BGP table while the session stayed established. Assume FRRouting 10.2, inbound soft reconfiguration is enabled and retained the peer's latest advertisements, and the exhibit shows the only term in `PEER-IN`.

**Policy and diagnostic output**

```text
router bgp 64515
 address-family ipv4 unicast
  neighbor 192.0.2.2 soft-reconfiguration inbound
  neighbor 192.0.2.2 route-map PEER-IN in
 exit-address-family
!
ip prefix-list PEER-NETS seq 10 permit 203.0.113.0/24
route-map PEER-IN permit 10
 match ip address prefix-list PEER-NETS

edge01# show bgp ipv4 unicast neighbors 192.0.2.2 received-routes
     Network          Next Hop
 *>  203.0.113.0/25   192.0.2.2

edge01# show bgp ipv4 unicast 203.0.113.0/25
% Network not in table
```

Which first action follows from the collected evidence? (Choose one.)

A. Ask the neighbor to advertise the route because the local BGP table proves it was never received.
B. Approve an outbound prefix-list change and wait for the local table to repopulate.
C. Review the inbound prefix-list for the approved /25 and, after correcting it, re-evaluate inbound routes using the platform's soft refresh workflow.
D. Change the local routing distance because a BGP administrative distance mismatch suppresses the route from the received-routes list.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 3.3

Source: [A203](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** The retained pre-policy view already shows the /25. The distinction is between what the peer sent and what inbound policy accepted.
- **B. Incorrect.** Outbound policy controls advertisements from this router. The suspect decision is on the inbound route map.
- **C. Correct.** Without `ge` or `le`, the /24 prefix-list term requires an exact prefix length. The /25 misses the only permit term, so the inbound policy should be corrected for approved intent and reapplied.
- **D. Incorrect.** Administrative distance affects route selection and installation across protocols. The route is visible in received-routes, and the inbound policy provides a concrete rejection mechanism.

Official references

- [FRRouting 10.2 filtering, IP prefix list behavior](https://docs.frrouting.org/en/stable-10.2/filter.html#ip-prefix-list)
- [FRRouting 10.2 BGP, route policy and inspection](https://docs.frrouting.org/en/stable-10.2/bgp.html)

</details>

---

## O008

Refer to the exhibit. A 1 Gbit/s uplink intermittently drops bulk traffic. The Python 3.12 collector reports IF-MIB rate and discard deltas per RFC 2863. The egress ASIC queue sampler supplies the vendor counters shown. All readings use the same interface and five-minute interval and no counter reset occurred.

**Illustrative correlated measurement**

```text
ifName                                  Gi1/0/48
ifHighSpeed                              1000 Mb/s
ifHCOutOctets-derived mean                 92 Mb/s
ifOutDiscards delta                      3987 packets
ifOutErrors delta                           0 packets
egress queue 3 high-water mark             99 percent
egress queue 3 tail-drop delta           3987 packets
```

Which next diagnostic step best tests the working hypothesis before changing QoS? (Choose one.)

A. Exclude egress congestion because average egress rate is below line rate, then reduce the polling frequency.
B. Correlate shorter-interval queue occupancy and drop timestamps with per-class load to distinguish short queue saturation from sustained contention.
C. Replace the optic because increased `ifOutDiscards` establish physical transmission errors.
D. Raise the queue limit immediately because the evidence establishes a memory leak.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 3.3

Source: [A202](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** A five-minute mean hides bursts. Slower polling would further obscure their timing.
- **B. Correct.** The high-water mark and tail drops support egress queue pressure. Finer-grained per-class evidence tests burst timing and separates possible causes without changing policy.
- **C. Incorrect.** IF-MIB distinguishes discarded outbound packets from transmissions that fail with errors. The explicit queue tail drops are stronger evidence for queue pressure.
- **D. Incorrect.** The queue reached its limit within the window. That observation does not establish a memory leak or the effect of a larger buffer.

Official references

- [RFC 2863, definitions for `ifOutDiscards`, `ifOutErrors`, and high-capacity counters](https://www.rfc-editor.org/rfc/rfc2863.html#section-6)

</details>

---

## O009

Refer to the exhibit. A collector on Python 3.12 drives an IOS XE 17.12 SSH CLI through an interactive session. Its SSH reader waits for `edge01#` before handing the text to a parser. The account is authorized for the show command and to set the terminal length for its own session. The captured prefix is illustrative.

**SSH read trace**

```text
2026-12-11T09:05:01Z prompt=edge01# command="show interfaces"
2026-12-11T09:05:02Z data="GigabitEthernet1/0/1 is up, line protocol is up\r\n..."
2026-12-11T09:05:02Z data=" --More-- "
2026-12-11T09:05:32Z TimeoutError: expected terminal prompt "edge01#"
2026-12-11T09:05:32Z parse_started=false
```

Which change addresses the evidenced cause and makes the dataset safe to treat as complete? (Choose one.)

A. Lengthen the prompt wait and parse the initial buffered page when the deadline expires.
B. Mark the pager token as equivalent to the final device prompt and hand the first page to the parser.
C. Reinstall the parser schema because it timed out while transforming raw output.
D. Set `terminal length 0` for the collector's session, rerun the command, and require the final prompt before parsing.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 3.3

Source: [A207](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** The session is paused for input at the pager. Waiting longer does not collect the rest of the command output.
- **B. Incorrect.** The pager is a continuation prompt. Treating it as end-of-command silently makes the snapshot incomplete.
- **C. Incorrect.** The trace shows the parser never began. The failure is in CLI collection.
- **D. Correct.** The session-local terminal setting disables paginated pauses. Waiting for the final prompt after the command distinguishes completion from a read timeout.

Official references

- [Cisco IOS XE command reference, terminal length](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/fundamentals/command/Cisco_IOS_Configuration_Fundamentals_Command_Reference/T_through_Z.html)

</details>

---

## O010

Refer to the exhibit. A pyATS 25.11 AEtest suite acquires a session during `CommonSetup`, then verifies mandatory baseline evidence. A failed baseline must bypass all testcases and still run cleanup. Assume `before` is a valid Boolean supplied by the fixture and that cleanup can release a partially initialized session.

**aetest excerpt**

```python
from pyats import aetest

class CommonSetup(aetest.CommonSetup):
    @aetest.subsection
    def establish_baseline(self, before):
        if not before:
            # Outcome call goes here.
            pass

class ChangeTests(aetest.Testcase):
    @aetest.test
    def verify(self):
        assert self.parent.parameters["after_ok"]

class CommonCleanup(aetest.CommonCleanup):
    @aetest.subsection
    def close_session(self, release_session):
        release_session()
```

Which replacement for `pass` makes AEtest record the baseline failure and jump directly to resource cleanup? (Choose one.)

A. `self.failed('Baseline missing', goto=['common_cleanup'])`
B. `self.skipped('Baseline missing')`
C. `self.failed('Baseline missing', goto=['exit'])`
D. `self.passed('Baseline missing', goto=['common_cleanup'])`

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 3.4

Source: [A215](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Correct.** The result API marks the subsection failed and directs execution to CommonCleanup, bypassing the testcases.
- **B. Incorrect.** Skipped describes a subsection that did not run its check. It neither records the baseline failure nor requests a direct branch to CommonCleanup.
- **C. Incorrect.** `exit` terminates the run without executing the required CommonCleanup section.
- **D. Incorrect.** This jumps to cleanup but records success for a failed mandatory prerequisite.

Official references

- [Cisco pyATS documentation, AEtest flow control and goto targets](https://devnet-pubhub-site.s3.amazonaws.com/media/pyats/docs/aetest/control.html#goto)

</details>

---

## O011

Refer to the exhibit. A pyATS and Genie 25.11 precheck must verify the absence of OSPF neighbors before repurposing a spare link. Assume IOS XE 17.12 and that both commands shown use the same session and credentials. These are illustrative CLI and Python log excerpts.

**Precheck output**

```text
>>> device.parse("show ip ospf neighbor")
genie.metaparser.util.exceptions.SchemaEmptyParserError: Parser Output is empty

>>> device.execute("show ip ospf neighbor")
'% Authorization failed.\r\n'
```

How should the precheck report this outcome? (Choose one.)

A. Pass based on an empty Genie result and record zero neighbors.
B. Record a verified-empty state because the raw CLI result has no neighbor rows.
C. Report the check as inconclusive or failed, block deployment, and rerun with authorized access to the required evidence.
D. Change the parser's empty default to `{}` so normal precheck success applies.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 3.4

Source: [A213](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** The exception reports that parsing did not produce structured data. It does not certify zero neighbors.
- **B. Incorrect.** The raw CLI response denies access. It supplies no OSPF neighbor state.
- **C. Correct.** A blocked observation cannot satisfy the release condition. Authorized output and supported parsing are needed to distinguish no neighbors from no evidence.
- **D. Incorrect.** Converting the exception to an empty dictionary would erase the failure distinction before the release decision.

Official references

- [Cisco pyATS, parsing device output](https://developer.cisco.com/docs/pyats/parsing-device-output/)
- [Cisco Genie parser project](https://github.com/CiscoTestAutomation/genieparser)

</details>

---

## O012

Refer to the exhibit. A pyATS 25.11 postcheck runs on Python 3.12 after a routing change. The authorized convergence window is 25 seconds. The read function is bounded, returns one normalized state string for the required peer, and accepts a timeout. A pass must come from a fresh `Full` observation within that window.

**Postcheck excerpt**

```python
state = read_ospf_state(peer="192.0.2.7", timeout=2)
if state != "Full":
    self.failed(f"Unexpected OSPF state: {state}")
```

**Illustrative independent observation**

```text
   0 s   Init
  10 s   Exchange
  20 s   Full
```

Which implementation meets the check's acceptance criterion without failing this normal transition at time zero? (Choose one.)

A. Cache the first observation and recheck the cached value at two-second intervals until the deadline.
B. Treat `Init` and `Exchange` as successful terminal results within the convergence window.
C. Use an unbounded poll so even a late `Full` result passes.
D. Compute a monotonic deadline, re-read the peer within the remaining time, pass when a fresh in-window result is `Full`, and fail at the deadline otherwise.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 3.4

Source: [A217](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** Polling a fixed value cannot observe progression from Init to Full.
- **B. Incorrect.** Those states indicate progress. Neither fulfills the required protocol state.
- **C. Incorrect.** An unbounded poll violates the maintenance deadline and may hang the run.
- **D. Correct.** A monotonic clock measures elapsed time independently of wall-clock adjustments. Fresh bounded observations permit legitimate convergence and fail consistently if it never happens in time.

Official references

- [Python 3.12, monotonic clocks](https://docs.python.org/3.12/library/time.html#time.monotonic)
- [RFC 2328 §10.1, OSPF neighbor states](https://www.rfc-editor.org/rfc/rfc2328.html#section-10.1)

</details>

---

## O013

Refer to the exhibit. An inventory client uses OpenSSL 3.0 and trusts `root.pem`. The leaf is valid for `inventory.example.net` and its issuer is `Fabric SubCA`. The root directly signed that intermediate. Fresh clients cannot fetch or cache intermediates. These are illustrative excerpts from the same endpoint.

**TLS inspection**

```console
$ openssl s_client -connect inventory.example.net:443 \
    -servername inventory.example.net -CAfile root.pem \
    -verify_hostname inventory.example.net -verify_return_error -showcerts
...
Certificate chain
 0 s:CN=inventory.example.net
   i:CN=Fabric SubCA
...
verify error:num=20:unable to get local issuer certificate
```

**Local verification with the supplied intermediate**

```console
$ openssl verify -CAfile root.pem -untrusted fabric-subca.pem \
    -verify_hostname inventory.example.net inventory-leaf.pem
inventory-leaf.pem: OK
```

Which server-side change makes verification work for these clients with the original trust configuration? (Choose one.)

A. Replace the server leaf with `root.pem`.
B. Serve the leaf followed by `fabric-subca.pem` as the server chain.
C. Serve the leaf followed directly by `root.pem`.
D. Set a new server hostname and keep sending the same leaf only.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 3.5

Source: [A225](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** The root is a trust anchor, not the endpoint identity certificate. The server must present the matching leaf and prove possession of its key.
- **B. Correct.** The chain builder can link the server leaf to the intermediate sent by the server, and then to the local trust anchor. The second command demonstrates that path.
- **C. Incorrect.** Sending the root cannot fill the missing intermediate. The leaf's issuer is the intermediate.
- **D. Incorrect.** The missing issuer remains. Changing the hostname may add a separate identity mismatch.

Official references

- [OpenSSL 3.0 verify, trusted and untrusted certificate inputs](https://docs.openssl.org/3.0/man1/openssl-verify/)
- [RFC 8446 §4.4.2, TLS certificate chain order](https://www.rfc-editor.org/rfc/rfc8446.html#section-4.4.2)

</details>

---

## O014

Refer to the exhibit. An NGINX 1.26 TLS 1.3 listener fronts an automation API. A test client trusts the API server CA and verifies the endpoint identity. The automation client certificates are issued by the separate CA in `clients-ca.pem`. The requirement is to admit only clients that prove possession of a private key for an accepted client certificate through TLS client authentication.

**Listener configuration excerpt**

```nginx
server {
    listen 443 ssl;
    server_name inventory.example.net;
    ssl_protocols TLSv1.3;
    ssl_certificate /etc/nginx/tls/server-chain.pem;
    ssl_certificate_key /etc/nginx/tls/server.key;
    ssl_client_certificate /etc/nginx/tls/clients-ca.pem;
    ssl_verify_client optional;
}
```

Which change makes certificate authentication mandatory for incoming clients? (Choose one.)

A. Set `ssl_verify_client on;` and keep the configured client CA.
B. Keep `ssl_verify_client optional;` and shorten the TLS session timeout.
C. Replace `ssl_certificate` with the client CA certificate.
D. Set `ssl_verify_client optional_no_ca;`.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 3.5

Source: [A224](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Correct.** This requests and verifies a client certificate. NGINX rejects API requests when the required certificate is missing or unacceptable. The client's server verification remains separate.
- **B. Incorrect.** Optional client authentication allows sessions without a client certificate. Session lifetime does not impose client authentication.
- **C. Incorrect.** `ssl_certificate` supplies the server's own identity chain. The client trust store is configured separately.
- **D. Incorrect.** That setting asks for a certificate without requiring a certificate signed by a trusted CA. It is unsuitable for this mandatory verification contract.

Official references

- [NGINX SSL module, ssl_verify_client](https://nginx.org/en/docs/http/ngx_http_ssl_module.html#ssl_verify_client)
- [RFC 8446 §4.3.2, CertificateRequest](https://www.rfc-editor.org/rfc/rfc8446.html#section-4.3.2)

</details>

---

## O015

Refer to the exhibit. A team is rotating the server CA for an HTTPS controller. Linux automation runners use Python 3.12 with explicit OpenSSL CA bundles and strict hostname verification. Each root is independent and the new leaf is correctly issued under the new root for the same identity. The service has a single active server chain at any instant, and client updates are rolling.

**Illustrative trust inventory before the change**

```yaml
endpoint: inventory.example.net
active_chain: old-leaf-to-old-root
runners:
  - pool: east
    trusted_roots: [old-root]
  - pool: west
    trusted_roots: [old-root]
candidate_chain: new-leaf-to-new-root
```

Which sequence avoids expected verification failures during the rollout and ends with only the new root trusted? (Choose one.)

A. Switch the server chain, then replace each runner bundle with the new root as runners become available.
B. Replace the old root with the new root in every runner bundle first, then switch the chain.
C. Leave the old root in each bundle during the switch and change the service DNS name.
D. Install both roots in all runner bundles, confirm the transition trust, switch the served chain, verify all pools, then remove the old root.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 3.5

Source: [A228](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** Runners still on the old bundle cannot authenticate the new chain during the rolling transition.
- **B. Incorrect.** The first runner updated this way would stop trusting the still-active old chain.
- **C. Incorrect.** A DNS change cannot make the new certificate path terminate at the old trusted anchor and may break hostname verification too.
- **D. Correct.** Overlapping trust keeps both server chains verifiable during cutover. Verification at each pool confirms it can use the new chain before retiring the old trust anchor.

Official references

- [RFC 5280 §6.1.1, trust anchor inputs to certification path validation](https://www.rfc-editor.org/rfc/rfc5280.html#section-6.1.1)
- [Python 3.12 ssl, load_verify_locations](https://docs.python.org/3.12/library/ssl.html#ssl.SSLContext.load_verify_locations)

</details>

---

## O016

Refer to the exhibit. An inventory agent on Python 3.12 and Requests 2.32.5 accepts at most 1 MiB of decoded response body and must bound a stalled read. HTTPS verification is enabled and normal servers sometimes send gzip-compressed, chunked responses. The body must be complete and within budget before parsing or updating inventory.

**Client excerpt**

```python
import requests

def fetch_inventory(url):
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    return response.json()
```

**Illustrative response headers**

```http
HTTP/1.1 200 OK
Content-Type: application/json
Content-Encoding: gzip
Transfer-Encoding: chunked
```

Which two changes enforce the requirements? (Choose two.)

A. Set `stream=True` and count decoded bytes from `iter_content` before buffering each chunk, closing and rejecting the transfer if the limit would be exceeded.
B. Use `Content-Length` as the sole size gate before parsing.
C. Keep finite connect and read timeouts. Parse only after the bounded streaming loop completes successfully.
D. Allow `stream=True` but access `response.content` before checking its size.
E. Use `response.raw` to count the compressed wire bytes and treat a small wire size as a decoded size guarantee.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A, C** · Objectives 3.6

Source: [A233](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Correct.** `iter_content` decodes gzip for the caller. Counting those bytes before extending a buffer gates the payload size that would reach the parser.
- **B. Incorrect.** Chunked responses can omit Content-Length. Compressed length would also be the wrong quantity for the decoded limit.
- **C. Correct.** Requests distinguishes the connect timeout from the wait for response bytes. The bounded read loop must complete before parsing. A read timeout bounds inactivity rather than aggregate transfer duration.
- **D. Incorrect.** Fetching `content` loads the entire decoded payload. Checking afterward permits the memory use the gate is meant to prevent.
- **E. Incorrect.** Compression can change byte size substantially. A small wire payload can exceed the decoded budget.

Official references

- [Requests, raw and decoded response content](https://requests.readthedocs.io/en/latest/user/quickstart/#raw-response-content)
- [Requests, timeout behavior](https://requests.readthedocs.io/en/latest/user/advanced/#timeouts)

</details>

---

## O017

Refer to the exhibit. An inventory service account uses OAuth 2.0 client credentials and needs only `GET /devices`. Assume OpenAPI 3.1.0 and an authorization service that issues only requested approved scopes. The API enforces the displayed scope per operation. The current account can request both scopes.

**API authorization excerpt**

```yaml
paths:
  /devices:
    get:
      security:
        - inventoryOAuth: [inventory.read]
      responses:
        '200':
          description: Inventory returned
  /devices/{id}:
    parameters:
      - name: id
        in: path
        required: true
        schema:
          type: string
    patch:
      security:
        - inventoryOAuth: [inventory.write]
      responses:
        '204':
          description: Device updated
components:
  securitySchemes:
    inventoryOAuth:
      type: oauth2
      flows:
        clientCredentials:
          tokenUrl: https://auth.example.net/token
          scopes:
            inventory.read: Read inventory
            inventory.write: Modify inventory
```

Which authorization change prevents the collector identity itself from obtaining write-capable tokens and retains read access? (Choose one.)

A. Keep both scopes available to the service account and delete the collector's PATCH code.
B. Rename the `inventory.write` scope and give its renamed equivalent to the collector.
C. Restrict the authorization service's grant for the collector identity to `inventory.read` and request that scope when obtaining a token.
D. Use the same read/write grant and shorten the token's lifetime.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 3.6

Source: [A234](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** The authority granted to the credential would remain. Code paths do not constrain what the credential holder could request from the authorization server.
- **B. Incorrect.** Changing scope names does not remove write authority if the API still accepts the scope on PATCH.
- **C. Correct.** The account can receive the scope required for GET while writes remain outside its authorized scope. This constrains the credential rather than relying on callers to limit themselves.
- **D. Incorrect.** A shorter token lifetime limits the time available for use. It does not restrict the permitted operations while the token is valid.

Official references

- [RFC 6749 §§3.3 and 4.4, scope and client credentials](https://www.rfc-editor.org/rfc/rfc6749.html#section-3.3)
- [OpenAPI 3.1.0, Security Requirement Object](https://spec.openapis.org/oas/v3.1.0#security-requirement-object)

</details>

---

## O018

Refer to the exhibit. Assume Prometheus 3.x. A collector exposes one sample per interface per scrape. Interface IDs are stable; descriptions may be edited frequently and can contain arbitrary text.

```text
# at 10:00
if_in_octets{device="r1",if_id="17",description="WAN-A"} 1000
# at 10:01
if_in_octets{device="r1",if_id="17",description="WAN-primary"} 1600
```

Which design keeps a stable counter series when the description changes? (Choose one.)

A. Keep descriptions as labels and reset the counter on each edit.
B. Use stable device and interface IDs as labels; keep mutable descriptions in separate inventory metadata.
C. Replace the device ID with the description.
D. Add the scrape timestamp as a label.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 3.1

Source: [A187](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** A changed label set creates a different time series regardless of a counter reset.
- **B. Correct.** Stable labels preserve series identity; separate metadata can change independently.
- **C. Incorrect.** Descriptions are mutable and may not uniquely identify devices.
- **D. Incorrect.** A new timestamp label creates a distinct series at every scrape.

Official reference: https://prometheus.io/docs/practices/naming/#labels

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O019

Refer to the exhibit. Assume Prometheus 3.x. An interface exports a counter every 15 seconds. The monitoring system declares samples older than 45 seconds stale; there is no secondary measurement.

```text
Current time: 12:01:30 UTC
Interface  Last sample time  in_octets
Gi1        12:01:15          140000
Gi2        12:00:15          88000
Gi3        12:01:15          51000
```

Which status should the dashboard assign to Gi2's current utilization? (Choose one.)

A. Zero, because no fresh traffic was recorded.
B. Equal to the last known utilization indefinitely.
C. Unknown/stale, because current utilization cannot be inferred from an expired measurement.
D. 100%, because telemetry stopped.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 3.1

Source: [A188](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Missing evidence is not an observed zero rate.
- **B. Incorrect.** An older measurement cannot establish current behavior.
- **C. Correct.** The sample is 75 seconds old, outside the stated freshness limit.
- **D. Incorrect.** Missing samples do not establish saturation.

Official reference: https://prometheus.io/docs/prometheus/latest/querying/basics/#staleness

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O020

Refer to the exhibit. Assume RFC 5424 timestamps; the collector records ingestion time separately. Both events claim UTC. Delivery delays are known to be below two seconds and no replay occurred.

```text
source  event          source timestamp       ingestion timestamp
r1      LINK_DOWN      12:04:00Z              12:00:01Z
r2      BGP_DOWN       12:00:02Z              12:00:03Z
```

Which diagnostic should precede a causal conclusion based on source timestamps? (Choose one.)

A. Sort messages by severity.
B. Assume BGP went down first because its timestamp is earlier.
C. Discard the ingestion timestamps.
D. Verify r1 clock synchronization and timestamp generation, then reconstruct the sequence with uncertainty.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 3.2

Source: [A197](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Severity does not establish event ordering.
- **B. Incorrect.** r1's source clock appears ahead of the collector; its reported time is not reliable yet.
- **C. Incorrect.** Ingestion time is useful independent evidence under the stated delay bound.
- **D. Correct.** The timestamps conflict with the delivery assumption, so clock or timestamp validation is necessary.

Official reference: https://www.rfc-editor.org/rfc/rfc5424.html#section-6.2.3

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O021

Refer to the exhibit. Assume OpenSSL 3.x. An internal CA signs CSRs for automation clients. A client already has a protected local private key; the CA accepts PKCS#10 PEM requests.

```bash
openssl req -new -key client.key \
  -subj '/CN=automation-client' \
  -out client.csr
```

Which artifact should the engineer submit to the CA under the described enrollment process? (Choose one.)

A. client.csr only; retain client.key locally.
B. client.key only; the CA derives the requested identity from it.
C. Both client.key and client.csr; signing requires the client's private key.
D. Neither; a self-signed root certificate is automatically created by this command.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 3.5

Source: [A226](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Correct.** The CSR carries the public key, requested subject and proof-of-possession signature; the private key stays local.
- **B. Incorrect.** The CA needs the request and must not be given the client private key.
- **C. Incorrect.** The CA signs using its own signing key, not the requester's private key.
- **D. Incorrect.** The command creates a certificate request, not a root certificate.

Official reference: https://docs.openssl.org/3.0/man1/openssl-req/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O022

Refer to the exhibit. Assume Python 3.12 on Linux. A trusted local read-only diagnostic executable accepts exactly one approved device identifier after --device. The application must not interpret user input as shell syntax.

```python
import subprocess

def collect(device):
    return subprocess.run(
        f"/opt/tools/diag --device {device}",
        shell=True, check=True
    )
```

Which replacement is appropriate when approved_ids is a server-controlled allowlist? (Choose one.)

A. Keep shell=True and surround the entire command string with single quotes.
B. Reject device values outside approved_ids; call subprocess.run(['/opt/tools/diag', '--device', device], check=True).
C. Remove check=True but leave string interpolation unchanged.
D. Accept every device value and replace spaces with underscores before calling the shell.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 3.6

Source: [A231](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** Quoting a complete interpolated command is not a reliable argument-validation strategy.
- **B. Correct.** The allowlist validates scope and the argument array with default shell=False avoids shell interpretation.
- **C. Incorrect.** check controls exception behavior, not command parsing.
- **D. Incorrect.** Space replacement does not prevent shell metacharacters or establish authorization.

Official reference: https://docs.python.org/3.12/library/subprocess.html#security-considerations

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O023

Refer to the exhibit. Assume gNMI 0.10. The target advertises support for ON_CHANGE on interface oper-status and SAMPLE on in-octets. The client must observe transitions promptly and compute counter rates every ten seconds.

```text
Path                                      Supported stream modes
/interfaces/interface/state/oper-status   ON_CHANGE, SAMPLE
/interfaces/interface/state/counters/in-octets SAMPLE
Desired: immediate transitions; 10 s utilization samples
```

Which subscription configuration fits both requirements? (Choose one.)

A. SAMPLE every ten seconds for both paths.
B. ON_CHANGE for oper-status and SAMPLE with 10-second interval for in-octets.
C. ON_CHANGE for both paths.
D. ONCE for both paths.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 3.1

Source: [A183](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Polling status may delay a transition for up to an interval.
- **B. Correct.** It uses the supported event mode for state and periodic counter observations.
- **C. Incorrect.** The target does not support that counter mode in this scenario.
- **D. Incorrect.** ONCE does not provide ongoing updates.

Official reference: https://www.openconfig.net/docs/gnmi/gnmi-specification/#subscriptions

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O024

Refer to the exhibit. Assume A gNMI collector uses source timestamps per series. Counter resets are absent in this fixture. It has already emitted the rate for source time 20 s and must not revise emitted intervals.

```text
Arrival order    Source time (s)   Octets
1                10                1000
2                20                2000
3                15                1500
4                30                3500
```

Which rate should it emit at source time 30 s? (Choose one.)

A. 133.3 octets/s, using the delayed sample.
B. 100 octets/s, reusing the previous interval.
C. 150 octets/s, discarding the stale sample and using 20 to 30 s.
D. 0 octets/s, treating reordering as a reset.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 3.1

Source: [A186](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Using arrival 3 as the baseline would revisit a finalized interval and actually yield about 133.3 octets/s.
- **B. Incorrect.** The previous interval does not establish the new rate.
- **C. Correct.** (3500-2000)/10 = 150; source time 15 is stale under the stated policy.
- **D. Incorrect.** Reordering does not prove a reset.

Official reference: https://www.openconfig.net/docs/gnmi/gnmi-specification/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O025

Refer to the exhibit. Assume A Python 3.12 telemetry receiver has a fixed queue limit of 10000. The target emits 4000 updates/s and sustained processing capacity is 2500/s. The application must bound memory and report data loss.

```text
Time      Queue depth   Dropped total   Ingestion lag
00:00     1000          0               0.4 s
00:04     7000          0               2.8 s
00:08     10000         3000            4.0 s
```

Which action directly addresses the sustained overload? (Choose one.)

A. Remove the queue limit and continue indefinitely.
B. Reset the dropped counter each second to show recovery.
C. Increase sampling frequency.
D. Keep the bounded queue, alert on drops/lag, and reduce subscription load or increase processing capacity.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 3.1

Source: [A190](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Unbounded growth risks exhausting memory.
- **B. Incorrect.** Resetting evidence hides loss rather than reducing it.
- **C. Incorrect.** More updates increase offered load.
- **D. Correct.** The action exposes incomplete data while correcting the capacity mismatch.

Official reference: https://docs.python.org/3.12/library/queue.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O026

Refer to the exhibit. Assume A webhook receiver uses PostgreSQL 16. The sender retries the same event ID on timeout. Incident creation and the deduplication record must commit together; two workers may process the event concurrently.

```sql
CREATE TABLE incidents (
    event_id text PRIMARY KEY,
    summary text NOT NULL
);
-- Worker A and worker B both receive event E42.
```

Which statement enforces a single incident row for E42 without a check-then-insert race? (Choose one.)

A. INSERT INTO incidents VALUES ('E42', 'link down') ON CONFLICT (event_id) DO NOTHING;
B. SELECT event_id FROM incidents WHERE event_id = 'E42'; then insert if absent, outside a transaction.
C. INSERT a new random event_id for each delivery.
D. Remove the primary key and deduplicate in each worker's local memory.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 3.2

Source: [A194](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Correct.** The unique constraint arbitrates concurrent inserts; a duplicate cannot add another row.
- **B. Incorrect.** Both workers can observe absence before either inserts.
- **C. Incorrect.** Changing the identifier destroys deduplication.
- **D. Incorrect.** Worker-local memory cannot coordinate concurrent workers or survive restarts.

Official reference: https://www.postgresql.org/docs/16/sql-insert.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O027

Refer to the exhibit. Assume RFC 5426 UDP syslog. A maintenance receiver records the following sequence IDs generated by the device, but the sender received no application acknowledgements. The site requires transport-level reliable ordered delivery for future events.

```text
Device emitted: 100, 101, 102, 103
UDP receiver:   100, 103, 101
Receiver restart: none
```

Which change addresses the transport deficiency without claiming exactly-once processing? (Choose one.)

A. Increase UDP destination port number.
B. Use syslog over a reliable TCP/TLS transport and keep sequence-gap monitoring.
C. Treat the highest received ID as proof of all previous deliveries.
D. Enable DNS caching on the receiver.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 3.2

Source: [A196](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Port number does not change UDP reliability.
- **B. Correct.** TCP provides ordered reliable byte delivery while a connection is healthy; application loss/replay monitoring is still needed.
- **C. Incorrect.** The missing 102 contradicts the inference.
- **D. Incorrect.** Name resolution is unrelated to delivery guarantees.

Official reference: https://www.rfc-editor.org/rfc/rfc5425.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O028

Refer to the exhibit. Assume IOS XE 17.15, illustrative counter snapshots taken 60 seconds apart. The port is up and no maintenance is scheduled. The goal is to narrow a physical receive-error incident before changing configuration.

```text
Gi1/0/24       t0      t1
CRC            12      912
Output drops   0       0
CPU (5 sec)    8%      9%
Speed          1G      1G
```

Which investigation is best supported by the evidence? (Choose one.)

A. Increase the routing process CPU priority.
B. Change the egress queue limit.
C. Inspect link media, local and peer interface error counters, and transceiver or cabling condition.
D. Clear the counters and declare resolution.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 3.3

Source: [A201](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Low CPU and rising CRC do not point to CPU scheduling.
- **B. Incorrect.** The egress drop counter is unchanged.
- **C. Correct.** CRC errors indicate corrupted received frames; physical and peer evidence can isolate the link fault.
- **D. Incorrect.** Clearing counters discards evidence without fixing the cause.

Official reference: https://www.cisco.com/c/en/us/support/docs/switches/catalyst-6500-series-switches/12027-53.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O029

Refer to the exhibit. Assume Linux runner, curl 8.x, controller endpoint uses HTTPS. The certificate is issued by a private CA. Assume DNS is correct and the TCP connection is established as shown.

```console
$ ping -c 1 controller.example.net
1 packets transmitted, 1 received
$ curl -v https://controller.example.net/api/status
* Connected to controller.example.net port 443
* SSL certificate problem: unable to get local issuer certificate
```

Which conclusion is supported? (Choose one.)

A. The controller TCP port is blocked.
B. The API credentials were rejected with HTTP 401.
C. The controller is unreachable at the IP layer.
D. IP and TCP connectivity succeeded; investigate the TLS trust chain before diagnosing HTTP authentication.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 3.3

Source: [A204](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** The connection was established.
- **B. Incorrect.** The failure occurred before an HTTP response.
- **C. Incorrect.** The ping succeeded.
- **D. Correct.** The trace isolates the observed failure to certificate verification; application status is still unknown.

Official reference: https://curl.se/docs/sslcerts.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O030

Refer to the exhibit. Assume A fleet collector uses one service account for 80 devices through a controller. An independent authorized probe uses a separate credential. The data below is illustrative.

```text
10:02 collector: 80/80 devices UNKNOWN; HTTP 401
10:02 independent probe: 3 sampled devices reachable
10:01 collector token expiry: 10:01 UTC
```

What is the best first diagnostic? (Choose one.)

A. Verify collector authentication and token refresh; avoid declaring a fleet outage from the failed observation.
B. Reload the 80 devices.
C. Open 80 hardware replacement tickets.
D. Treat UNKNOWN as operationally down and trigger rollback.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 3.3

Source: [A206](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Correct.** The common expired credential explains the observed authorization failure; independent samples also contradict a universal outage claim.
- **B. Incorrect.** Reloads are unsupported and disruptive.
- **C. Incorrect.** There is no hardware failure evidence.
- **D. Incorrect.** Unknown is a measurement failure, not a verified device state.

Official reference: https://www.rfc-editor.org/rfc/rfc6750.html#section-3.1

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O031

Refer to the exhibit. Assume pyATS 24.x. A team must describe one IOS XE router for an authorized SSH connection. Authentication is injected by an approved runtime mechanism; no password is stored in the exhibit.

```yaml
devices:
  r1:
    os: iosxe
    type: router
    connections:
      cli:
        protocol: ssh
        ip: 192.0.2.11
```

Which role does the shown YAML serve? (Choose one.)

A. It is a Genie parsed operational snapshot.
B. It describes the device and connection metadata used by the testbed loader; testcases and credentials are separate.
C. It automatically asserts all routing neighbors are up.
D. It is a RESTCONF YANG model.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 3.4

Source: [A211](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** It defines a device rather than command results.
- **B. Correct.** The testbed supplies platform and connectivity metadata; tests still must be written and run.
- **C. Incorrect.** A connection definition contains no neighbor assertion.
- **D. Incorrect.** This is pyATS testbed configuration, not a YANG schema.

Official reference: https://devnet-pubhub-site.s3.amazonaws.com/media/pyats/docs/topology/schema.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O032

Refer to the exhibit. Assume pyATS/Genie 24.x. The connected device supports a Genie parser for show interfaces. The application requires structured interface data, not manual parsing of terminal text.

```python
from genie.testbed import load

tb = load("testbed.yaml")
dev = tb.devices["r1"]
dev.connect()
raw = dev.execute("show interfaces")
```

Which expression obtains the structured result from the supported parser? (Choose one.)

A. dev.connect('show interfaces')
B. str(raw)
C. dev.parse('show interfaces')
D. tb.devices.keys()

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 3.4

Source: [A212](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** connect establishes the device session.
- **B. Incorrect.** Converting CLI text to a string does not parse it.
- **C. Correct.** The Genie parse method invokes a supported parser and returns structured data.
- **D. Incorrect.** The device names are inventory, not operational interface data.

Official reference: https://developer.cisco.com/docs/pyats/parsing-device-output/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O033

Refer to the exhibit. Assume pyATS AEtest 24.x. A release gate requires each listed check to have passed; skipped checks do not satisfy policy. The runner produces the following summarized section results.

```text
InterfaceState    PASSED
BGPNeighbors      SKIPPED
RouteRetention    PASSED
Cleanup           PASSED
```

Which decision is correct? (Choose one.)

A. Promote because there are no FAILED results.
B. Count cleanup as a substitute for the skipped BGP check.
C. Assign BGP a pass because the other checks passed.
D. Block promotion until BGPNeighbors is evaluated and passes.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 3.4

Source: [A218](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** The policy demands positive evidence, not just absence of failure.
- **B. Incorrect.** Cleanup does not test BGP.
- **C. Incorrect.** Other invariants do not imply this one.
- **D. Correct.** Skipped means the required check was not evaluated.

Official reference: https://devnet-pubhub-site.s3.amazonaws.com/media/pyats/docs/aetest/results.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O034

Refer to the exhibit. Assume PyYAML 6.0.2 and Python 3.12. The application receives YAML inventory from a less-trusted source. Only plain data types are permitted; the application also has a separate inventory schema.

```python
import yaml

def read_inventory(payload):
    return yaml.load(payload, Loader=yaml.UnsafeLoader)
```

Which change satisfies the data-loading requirement? (Choose one.)

A. Use yaml.safe_load(payload), then validate the resulting data against the inventory schema.
B. Use yaml.UnsafeLoader and reject files over 1 KB only.
C. Use yaml.dump on the untrusted text before unsafe loading.
D. Catch exceptions after unsafe loading and continue.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 3.6

Source: [A232](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Correct.** SafeLoader restricts construction to supported safe tags; schema validation separately checks application semantics.
- **B. Incorrect.** Size limits do not prevent unsafe object construction.
- **C. Incorrect.** Serialization is not a reliable substitute for using a safe loader.
- **D. Incorrect.** Side effects may already have occurred before an exception.

Official reference: https://pyyaml.org/wiki/PyYAMLDocumentation

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O035

Refer to the exhibit. Assume Python 3.12 logging. A request fails and the exception handler logs the following structured record. Policy prohibits retaining bearer credentials in logs.

```json
{"status":502,"request_id":"r42","headers":{"Authorization":"Bearer EXAMPLE","Accept":"application/json"}}
```

Which two actions address both future logging and the existing exposure? (Choose two.)

A. Filter sensitive header values before records reach handlers.
B. Change the handler level to ERROR only.
C. Revoke and replace the exposed token.
D. Hash the request ID instead.
E. Encrypt future log files without changing their contents.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A, C** · Objectives 3.2

Source: [A199](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Correct.** Filtering at emission prevents the credential entering downstream logs.
- **B. Incorrect.** The failure itself is logged at ERROR.
- **C. Correct.** Revocation limits reuse of the already exposed token.
- **D. Incorrect.** The request ID is not the exposed credential.
- **E. Incorrect.** Encryption does not remove credentials from authorized log readers.

Official reference: https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O036

Refer to the exhibit. Assume IOS XE 17.15. An inbound management ACL is applied to the routed ingress interface. Both probes target TCP 22; counters are isolated to these probes.

```text
Source           Result    ACL counter delta
192.0.2.10       timeout   deny +1
192.0.2.20       success   permit +1
Both: same VRF, destination and route
```

Which next action best isolates the policy defect? (Choose one.)

A. Change the SSH server port.
B. Compare the runner source against the matched deny ACE and approved source policy.
C. Replace the default route in the management VRF.
D. Increase the SSH authentication timeout.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 3.3

Source: [A209](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Both probes use the same destination port successfully from one source.
- **B. Correct.** The isolated counter delta identifies the relevant policy decision.
- **C. Incorrect.** The stated route is common to both probes.
- **D. Incorrect.** The denied packet has not reached SSH authentication.

Official reference: https://www.cisco.com/c/en/us/support/docs/security/ios-firewall/23602-confaccesslists.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O037

Refer to the exhibit. Assume Python 3.12 and pyATS/Genie 24.x. The gate requires unchanged neighbor identity and state, but uptime is not an invariant.

```json
{"before":{"peer":"192.0.2.1","state":"Established","uptime":100},"after":{"peer":"192.0.2.1","state":"Idle","uptime":0}}
```

Which comparison implements the gate? (Choose one.)

A. Compare only peer and state; fail this change.
B. Compare only peer; pass this change.
C. Compare all fields; fail even if only uptime changes.
D. Compare uptime alone; pass when uptime decreases.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 3.4

Source: [A214](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Correct.** The required fields are preserved and state differs.
- **B. Incorrect.** Identity alone misses the state regression.
- **C. Incorrect.** This would reject permitted uptime changes.
- **D. Incorrect.** Uptime is explicitly not an invariant.

Official reference: https://developer.cisco.com/docs/pyats/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O038

Refer to the exhibit. Assume OpenSSL 3.0. Both runners receive the same certificate and chain; verification succeeds on runner B. The times below are UTC.

```text
Certificate notBefore: Dec 14 10:00:00 2026 GMT
Certificate notAfter:  Dec 14 10:00:00 2027 GMT
Runner A clock:        Dec 14 09:42:00 2026 GMT
Runner B clock:        Dec 14 10:42:00 2026 GMT
A: certificate is not yet valid
```

Which first corrective investigation is supported? (Choose one.)

A. Install a different root CA on A.
B. Disable certificate validity checks on A.
C. Verify A's time against an approved time source and restore synchronization if incorrect.
D. Renew the certificate with a later notBefore.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 3.5

Source: [A227](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** A trust anchor does not change the validity interval.
- **B. Incorrect.** Disabling checks bypasses the protection.
- **C. Correct.** A's reported time precedes the validity interval; verify its clock first.
- **D. Incorrect.** A later start would worsen the observed mismatch.

Official reference: https://www.rfc-editor.org/rfc/rfc5280.html#section-4.1.2.5

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O039

Refer to the exhibit. Assume Requests 2.32.3. The client is authorized to send a bearer token only to api.example.net. A redirect is returned from that origin.

```http
HTTP/1.1 307 Temporary Redirect
Location: https://files.example.org/import
Content-Length: 0
```

Which policy meets the credential boundary? (Choose one.)

A. Forward the token because 307 preserves the method.
B. Forward the token because both URLs use HTTPS.
C. Allow any redirect with a valid certificate.
D. Reject the cross-origin redirect unless separately approved; never forward this token to the new origin.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 3.6

Source: [A235](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** Method preservation does not extend credential authorization.
- **B. Incorrect.** TLS does not establish that a destination is authorized for this token.
- **C. Incorrect.** Certificate validity is not an authorization policy.
- **D. Correct.** Explicit origin policy preserves the credential boundary.

Official reference: https://requests.readthedocs.io/en/v2.32.3/user/quickstart/#custom-headers

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O040

Refer to the exhibit. Assume Python 3.12 on Linux. The artifact directory is trusted and cannot be modified concurrently. Device identifiers must be alphanumeric with hyphens only.

```python
from pathlib import Path
root = Path("/srv/reports").resolve()
name = "../outside"
target = (root / (name + ".json")).resolve()
```

Which two checks should be required before writing? (Choose two.)

A. Require name to match the entire approved identifier pattern.
B. Require target.is_relative_to(root).
C. Require the filename to end in .json only.
D. Check that str(target) starts with str(root) only.
E. Check that root.exists() only.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A, B** · Objectives 3.6

Source: [A237](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Correct.** A full match rejects separators and traversal tokens.
- **B. Correct.** Resolved path containment verifies the destination boundary.
- **C. Incorrect.** A suffix does not constrain parent directories.
- **D. Incorrect.** String prefixes can match sibling directories.
- **E. Incorrect.** Directory existence does not constrain the target.

Official reference: https://docs.python.org/3.12/library/pathlib.html#pathlib.PurePath.is_relative_to

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O041

Refer to the exhibit. Assume Git 2.43. A real API token was committed and pushed; the next commit removes it. A colleague fetched both commits.

```console
$ git log --oneline -2
b200abc Remove token from config
a100abc Add controller config
```

Which two actions address the exposure? (Choose two.)

A. Revoke and replace the token.
B. Delete only the working-tree config file.
C. Follow approved history cleanup and coordinate with holders of existing clones.
D. Run git gc locally and assume remote copies are gone.
E. Add the filename to .gitignore and keep the token active.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A, C** · Objectives 3.6

Source: [A240](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Correct.** Revocation invalidates the exposed credential.
- **B. Incorrect.** Earlier commits remain accessible.
- **C. Correct.** History cleanup and clone coordination reduce retained copies but do not replace revocation.
- **D. Incorrect.** Local garbage collection cannot remove remote or colleague copies.
- **E. Incorrect.** Ignore rules do not remove historical tracked content.

Official reference: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O042

Refer to the exhibit. Assume RFC 5424. The collector decodes PRI into facility and severity. Routing policy sends every local7 message, regardless of severity, to the network audit index. It sends severity 3 or more urgent messages from any facility to the alert index.

```text
Event  PRI  Facility  Severity
e1     187  local7    3
e2     190  local7    6
e3     179  local6    3
e4     182  local6    6
```

Which two events go to the network audit index? (Choose two.)

A. e1
B. e3
C. e2
D. e4

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A, C** · Objectives 3.2

Source: [A192](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Correct.** local7 matches the audit rule.
- **B. Incorrect.** This event meets the alert rule but not the local7 audit rule.
- **C. Correct.** local7 matches independently of severity.
- **D. Incorrect.** Neither condition for the audit index is met.

Official references: https://www.rfc-editor.org/rfc/rfc5424.html#section-6.2.1

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O043

Refer to the exhibit. Assume Python 3.12. The input is a sequence of JSON-decoded log records conforming to the displayed schema. The report must select only failed deployment events for device 17, not failed discovery events or successful deployments.

```json
[{"device_id":17,"phase":"deploy","outcome":"failed","message":"timeout"},{"device_id":17,"phase":"discover","outcome":"failed","message":"timeout"},{"device_id":18,"phase":"deploy","outcome":"failed","message":"timeout"},{"device_id":17,"phase":"deploy","outcome":"ok","message":"retry completed"}]
```

Which filter over records satisfies the report contract? (Choose one.)

A. [r for r in records if r['device_id'] == 17 and r['outcome'] == 'failed']
B. [r for r in records if r['phase'] == 'deploy' and 'timeout' in r['message']]
C. [r for r in records if r['device_id'] == 17 and r['phase'] == 'deploy']
D. [r for r in records if (r['device_id'], r['phase'], r['outcome']) == (17, 'deploy', 'failed')]

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 3.2

Source: [A193](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Includes the failed discovery.
- **B. Incorrect.** Includes device 18 and relies on message wording.
- **C. Incorrect.** Includes the successful deployment.
- **D. Correct.** Matches all three required structured fields.

Official references: https://docs.python.org/3.12/tutorial/datastructures.html#list-comprehensions

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O044

Refer to the exhibit. Assume IOS XE 17.15. Two sites use separate access switches but share an upstream WAN router. A VLAN description-only change was deployed to site A. Observations are time-synchronized; all snapshots are complete.

```text
12:00 site A description change: applied
12:01 WAN router: BGP peer down
12:01 site A: remote prefixes lost
12:01 site B: same remote prefixes lost
12:02 local VLAN forwarding at site A: normal
```

Which conclusion best reflects the available evidence? (Choose one.)

A. Rollback at site A is sufficient proof of causation.
B. The shared WAN failure is a stronger initial hypothesis; inspect upstream session and routing evidence before attributing the incident to the local change.
C. Site B must have received an undocumented VLAN change.
D. The description change is proven unrelated because descriptions can never affect any automation system.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 3.3

Source: [A205](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Temporal adjacency and rollback alone do not establish causation.
- **B. Correct.** Both sites lost the same remote prefixes and share the failed upstream dependency.
- **C. Incorrect.** No evidence shows a deployment at site B.
- **D. Incorrect.** The evidence supports an alternative hypothesis, not a universal guarantee of irrelevance.

Official references: https://developer.cisco.com/docs/pyats/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O045

Refer to the exhibit. Assume IOS XE 17.15. A link repeatedly drops and recovers every minute. The authorized collector may read both endpoints, but cannot make changes. The incident team must preserve evidence before a maintenance window.

```text
r1 Gi0/1: UP at 10:00:00
r1 Gi0/1: DOWN at 10:00:59
r1 Gi0/1: UP at 10:01:01
r2 peer: logs not yet retrieved
Counters: cumulative since boot
```

Which two evidence collection actions best support correlation of the repeated transitions? (Choose two.)

A. Clear both interfaces' counters before every poll.
B. Capture timestamped counter deltas and link transitions on both ends.
C. Increase the carrier-delay timer before collecting evidence.
D. Collect peer logs and timestamped configuration/change history covering the flap intervals.
E. Use a single five-minute average as the complete incident record.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B, D** · Objectives 3.3

Source: [A208](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Clearing counters is a write and can erase useful history.
- **B. Correct.** Correlated deltas and transitions help identify the direction and timing of the fault.
- **C. Incorrect.** Changing the timer can mask symptoms and violates read-only scope.
- **D. Correct.** Peer logs and change history distinguish shared link events from local or periodic configuration effects.
- **E. Incorrect.** A coarse average can hide short recurrent drops.

Official references: https://www.rfc-editor.org/rfc/rfc2863.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O046

Refer to the exhibit. Assume pyATS AEtest 24.x and Python 3.12. CommonSetup connects to two devices and records only successfully opened connections. An ordinary testcase failure does not interrupt the process. The team must attempt to close every owned connection even when one disconnect raises an exception.

```python
from pyats import aetest

class CommonCleanup(aetest.CommonCleanup):
    @aetest.subsection
    def close(self, opened):
        for dev in opened:
            dev.disconnect()
```

Which revision best meets the cleanup requirement? (Choose one.)

A. Wrap each disconnect in its own try/except, collect failures, continue through opened, then mark the subsection failed if errors were recorded.
B. Wrap the entire loop in a single try/except and return on the first error.
C. Move the loop into the successful final testcase.
D. Call self.passed() before the loop.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 3.4

Source: [A216](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Correct.** Each owned session gets an attempt, and failures remain visible.
- **B. Incorrect.** An exception exits the loop and skips later devices.
- **C. Incorrect.** A failed testcase can bypass the successful final path.
- **D. Incorrect.** A result call terminates the current section; it does not guarantee cleanup.

Official references: https://devnet-pubhub-site.s3.amazonaws.com/media/pyats/docs/aetest/objects.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O047

Refer to the exhibit. Assume Python 3.12 and two pinned Genie parser releases. The following are captured, simplified fixtures from the supported platform. The invariant is that peer 192.0.2.1 is established. Unknown schemas must fail the gate.

```json
{"v1":{"neighbors":{"192.0.2.1":{"state":"Established"}}},"v2":{"peers":{"192.0.2.1":{"session_state":"Established"}}}}
```

Which approach preserves the invariant across the planned upgrade? (Choose one.)

A. Use a recursive search for the string Established anywhere in each result.
B. Catch KeyError and substitute Established.
C. Normalize each explicitly supported schema to peer/state, run positive and negative fixtures for both versions, and reject unknown shapes.
D. Remove the state field from the gate.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 3.4

Source: [A219](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** A different peer could contain the desired string.
- **B. Incorrect.** The default manufactures successful evidence when data is missing.
- **C. Correct.** Versioned normalization preserves peer attribution and required state while detecting unsupported schema changes.
- **D. Incorrect.** Identity alone cannot establish operational readiness.

Official references: https://developer.cisco.com/docs/pyats/parsing-device-output/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O048

Refer to the exhibit. Assume Requests 2.32.3. An internal API uses a private enterprise CA. The certificate SAN matches the URL hostname, and the runner has an approved CA bundle. No client certificate is required.

```python
import requests

r = requests.get(
    'https://controller.example.net/api/status',
    verify=False,
    timeout=(3, 10),
)
```

Which change restores server authentication while keeping the intended private PKI trust? (Choose one.)

A. Set cert='/etc/pki/enterprise-ca.pem' and keep verify=False.
B. Set verify='/etc/pki/enterprise-ca.pem' and retain the URL hostname.
C. Suppress InsecureRequestWarning and leave verify=False.
D. Set verify=True and change the URL to an IP address absent from the SAN.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 3.5

Source: [A223](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** cert configures client authentication, not server trust; verification remains disabled.
- **B. Correct.** A CA bundle enables chain validation, while the matching hostname supports identity validation.
- **C. Incorrect.** Warning suppression does not restore verification.
- **D. Incorrect.** The new URL identity would not match the stated certificate.

Official references: https://requests.readthedocs.io/en/stable/user/advanced/#ssl-cert-verification

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O049

Refer to the exhibit. Assume OpenSSL 3.x and a Requests 2.32.3 client. All certificates use acceptable algorithms. The trusted CA is installed. The test harness uses the same requested hostname for four independent TLS endpoints and requires rejection of invalid server identity or validity.

```text
Endpoint  Chain anchor   SAN matches hostname  Valid at test time
A         trusted        yes                   yes
B         trusted        no                    yes
C         untrusted      yes                   yes
D         trusted        yes                   no
```

Which three endpoints must the verifying client reject? (Choose three.)

A. Endpoint A
B. Endpoint B
C. Endpoint C
D. Endpoint D

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B, C, D** · Objectives 3.5

Source: [A230](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** The stated chain, name and time checks all succeed.
- **B. Correct.** The identity mismatch fails verification.
- **C. Correct.** An untrusted anchor fails chain validation.
- **D. Correct.** An expired or not-yet-valid certificate fails time validation.

Official references: https://requests.readthedocs.io/en/stable/user/advanced/#ssl-cert-verification ; https://www.rfc-editor.org/rfc/rfc5280.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O050

Refer to the exhibit. Assume Python 3.12 and JSON Schema 2020-12. The gate may accept only the boolean true as device readiness. The API unexpectedly returns a string. There is no permitted coercion.

```json
{"schema":{"type":"object","properties":{"ready":{"type":"boolean"}},"required":["ready"]},"response":{"ready":"false"}}
```

Which implementation prevents a false positive? (Choose one.)

A. Use if response['ready'] because nonempty values are valid.
B. Use bool(response['ready']) before validating.
C. Convert every value using str(value).lower() and test for nonempty text.
D. Validate the original response against the schema and fail on the type mismatch before evaluating readiness.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 3.6

Source: [A239](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** The nonempty string 'false' is truthy in Python.
- **B. Incorrect.** Converting before validation hides the contract violation and yields True.
- **C. Incorrect.** Both 'true' and 'false' are nonempty strings.
- **D. Correct.** A JSON string does not satisfy type boolean; the invalid observation must not pass.

Official references: https://json-schema.org/understanding-json-schema/reference/boolean

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O051

Refer to the exhibit. Assume gNMI 0.10. An ON_CHANGE subscription for interface status is supported, with suppress_redundant and heartbeat_interval behavior as specified by the target. The collector must distinguish an unchanged state from a broken stream. It receives initial UP at t=0, and the link remains UP.

```text
Subscription A: ON_CHANGE, heartbeat_interval=0
Subscription B: ON_CHANGE, heartbeat_interval=30 s
Collector freshness threshold: 45 s
No transport failure; state never changes
```

Which subscription allows periodic state confirmation without switching to fixed-rate SAMPLE mode? (Choose one.)

A. B, because the heartbeat requests periodic updates even without a value change.
B. A, because the initial update proves permanent freshness.
C. A, because heartbeat intervals apply only to transport reconnects.
D. Neither; ON_CHANGE cannot support heartbeat updates.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 3.1

Source: Original scenario; not a legacy conversion.

- **A. Correct.** The heartbeat interval requests refreshed values even when unchanged.
- **B. Incorrect.** An initial update becomes stale under the stated policy.
- **C. Incorrect.** A heartbeat is not merely reconnect behavior.
- **D. Incorrect.** The gNMI subscription supports heartbeat intervals for ON_CHANGE.

Official references: https://www.openconfig.net/docs/gnmi/gnmi-specification/#subscriptions

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O052

Refer to the exhibit. Assume RFC 5425 syslog over TLS with octet-counted framing. The ASCII bytes below represent two complete syslog messages carried in one TLS connection. The application reads chunks that do not align with message boundaries.

```text
read 1: "31 <165>1 - r1 app -"
read 2: " - - link down29 <16"
read 3: "5>1 - r2 app - - - link up"
No newline characters are transmitted.
```

Which receiver design extracts the messages correctly? (Choose one.)

A. Treat each read as one complete syslog message.
B. Buffer bytes, parse each decimal length prefix and following space, consume exactly that many message octets, and retain partial or excess bytes for the next frame.
C. Split the stream at each occurrence of the text <165>.
D. Wait for a newline after each message.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 3.2

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** TLS reads may split or coalesce application frames.
- **B. Correct.** The octet-counted format establishes boundaries independently of transport reads.
- **C. Incorrect.** PRI-like strings can occur inside message content; this is not a framing rule.
- **D. Incorrect.** Octet-counted framing does not require newline terminators.

Official reference: https://www.rfc-editor.org/rfc/rfc5425.html#section-4.3.1

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O053

Refer to the exhibit. Assume pyATS AEtest 24.x. A test section must collect both interface and BGP evidence even when the first assertion fails, while retaining a failed section result if either required check fails. Both observations are already available. The following method belongs to an AEtest testcase.

```python
@aetest.test
def verify(self, steps):
    with steps.start('interface'):
        assert False
    with steps.start('bgp'):
        assert True
```

Which change allows the second step to run and preserves the failed result? (Choose one.)

A. Wrap both assertions in one try/except AssertionError and suppress it.
B. Mark the first step passed before its assertion.
C. Add continue_=True to steps.start('interface').
D. Add continue_=True only to steps.start('bgp').

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 3.4

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Suppressing the assertion can hide failure evidence and does not guarantee resumption inside the try block.
- **B. Incorrect.** Reporting a pass before executing the check is not a valid assertion.
- **C. Correct.** AEtest allows later steps to run after a failed step when continue_ is enabled; the failure still contributes to the section result.
- **D. Incorrect.** The first failed step stops the section before the BGP step is reached by default.

Official reference: https://devnet-pubhub-site.s3.amazonaws.com/media/pyats/docs/aetest/steps.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## O054

Refer to the exhibit. Assume gNMI 0.10. The collector maintains a current-state cache from an initialized STREAM subscription. The simplified decoded notification uses absolute paths and contains an explicit delete. No other observation exists for Ethernet2.

```json
{
  "cache_before": {
    "/interfaces/interface[name=Ethernet1]/state/oper-status": "UP",
    "/interfaces/interface[name=Ethernet2]/state/oper-status": "UP"
  },
  "notification": {
    "delete": [
      "/interfaces/interface[name=Ethernet2]"
    ],
    "update": []
  }
}
```

Which two actions reflect the notification without inventing a state measurement? (Choose two.)

A. Set Ethernet2 oper-status to DOWN.
B. Keep Ethernet2's old UP value indefinitely.
C. Remove cached Ethernet2 descendants covered by the deleted path.
D. Report Ethernet2 as removed from current observed data, not as a measured DOWN state.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C, D** · Objectives 3.1

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** A delete is not an update carrying the DOWN value.
- **B. Incorrect.** Retaining the subtree misrepresents the current observed data.
- **C. Correct.** The delete applies to the specified path and its descendants.
- **D. Correct.** Absence of the data and an explicit operational DOWN value are different observations.

Official reference: https://www.openconfig.net/docs/gnmi/gnmi-specification/#subscriptions

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---
