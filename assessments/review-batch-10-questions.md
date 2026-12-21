# Review batch 10 — Operations

Illustrative exhibits; use stated versions. Answer before opening the separate key.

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
