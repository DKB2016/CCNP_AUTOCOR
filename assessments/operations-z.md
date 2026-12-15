# Operations exhibit bank

Original practice questions adapted from the legacy banks. Exhibits are illustrative. Use the stated platform and version assumptions. Choices are explained in the [separate key](operations-z-key.md).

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
