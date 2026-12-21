# Review batch 09 — Operations

Illustrative exhibits; choose one per item. Open the separate key after answering.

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
