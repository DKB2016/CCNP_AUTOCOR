# Closed-book review batch 13 — Operations

Existing canonical scenarios; illustrative exhibits. Choose the specified number of options. Answers are separate.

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

---

## O047

Refer to the exhibit. Assume Python 3.12 and two pinned Genie parser releases. The following are illustrative simplified fixtures representing two supported schemas. The invariant is that peer 192.0.2.1 is established. Unknown schemas must fail the gate.

```json
{"v1":{"neighbors":{"192.0.2.1":{"state":"Established"}}},"v2":{"peers":{"192.0.2.1":{"session_state":"Established"}}}}
```

Which approach preserves the invariant across the planned upgrade? (Choose one.)

A. Use a recursive search for the string Established anywhere in each result.
B. Catch KeyError and substitute Established.
C. Normalize each explicitly supported schema to peer/state, run positive and negative fixtures for both versions, and reject unknown shapes.
D. Remove the state field from the gate.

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

---
