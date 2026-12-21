# Review batch 12 — Operations

Closed-book practice. Illustrative exhibits; choose the stated number of answers.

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

---

## O024

Refer to the exhibit. Assume a gNMI collector uses source timestamps per series. Counter resets are absent in this fixture. It has already emitted the rate for source time 20 s and must not revise emitted intervals.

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

---

## O025

Refer to the exhibit. Assume a Python 3.12 telemetry receiver has a fixed queue limit of 10000. The target emits 4000 updates/s and sustained processing capacity is 2500/s. The application must bound memory and report data loss.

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

---

## O030

Refer to the exhibit. Assume a fleet collector uses one service account for 80 devices through a controller. An independent authorized probe uses a separate credential. The data below is illustrative.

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

---

