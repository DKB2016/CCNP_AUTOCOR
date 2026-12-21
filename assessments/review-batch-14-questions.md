# Closed-book review batch 14 — Operations

Illustrative exhibits; choose the specified number of answers.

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

The team mistakenly treats successful testbed loading as proof that routing is healthy. Which interpretation correctly identifies the missing validation? (Choose one.)

A. It is a Genie parsed operational snapshot.
B. It describes the device and connection metadata used by the testbed loader; testcases and credentials are separate.
C. It automatically asserts all routing neighbors are up.
D. It is a RESTCONF YANG model.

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

The next stage indexes interface names and operational states, but raw is terminal text. Which replacement expression supplies the structured result required by that stage? (Choose one.)

A. dev.connect('show interfaces')
B. str(raw)
C. dev.parse('show interfaces')
D. tb.devices.keys()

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
