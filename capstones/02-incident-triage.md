# Capstone 2: telemetry-driven incident triage

Objectives: 3.1–3.4, 3.6, 2.3. Time budget: 90 minutes. Python 3.9+, no external packages. Work in a new disposable directory. All events are synthetic, not captured device output.

## Theory
A model-driven telemetry publisher streams subscribed YANG paths to a collector, which decodes and stores timestamped measurements. A counter is cumulative; derive a rate from two samples, not from the absolute value. Counter resets and out-of-order events must not be interpreted as traffic. Correlate change logs with pre/post operational invariants; temporal correlation alone does not establish causation.

## Build
Save as triage.py:
```python
import json
import math
import sys
import unittest

def rate(before, after):
    t0, c0 = before
    t1, c1 = after
    if any(type(x) not in (int, float) or not math.isfinite(x)
           for x in (t0, t1, c0, c1)):
        raise ValueError("invalid sample")
    if min(c0, c1) < 0 or t1 <= t0 or c1 < c0:
        raise ValueError("reset or invalid interval")
    return 8 * (c1 - c0) / (t1 - t0)

def triage(event):
    if not isinstance(event["run"], str) or not event["run"].isalnum():
        raise ValueError("invalid correlation ID")
    pre, post = event["pre"], event["post"]
    if not isinstance(pre, list) or not isinstance(post, list):
        raise ValueError("missing adjacency evidence")
    if not pre or any(not isinstance(x, str) or not x for x in pre + post):
        raise ValueError("invalid adjacency evidence")
    lost = sorted(set(pre) - set(post))
    try:
        bps = rate(*event["samples"])
    except ValueError:
        bps = None
    decision = "HOLD" if lost or bps is None else "REVIEW"
    return {"run": event["run"], "lost": lost, "bps": bps,
            "decision": decision}

class Tests(unittest.TestCase):
    def event(self):
        return {"run": "change42", "pre": ["R2"], "post": ["R2"],
                "samples": [[10, 100], [20, 1100]]}
    def test_rate(self):
        self.assertEqual(triage(self.event())["bps"], 800)
    def test_loss(self):
        e = self.event()
        e["post"] = []
        self.assertEqual(triage(e)["decision"], "HOLD")
    def test_reset(self):
        e = self.event()
        e["samples"][1][1] = 1
        self.assertIsNone(triage(e)["bps"])
        self.assertEqual(triage(e)["decision"], "HOLD")
    def test_stale(self):
        with self.assertRaises(ValueError):
            rate([10, 1], [10, 2])
    def test_missing(self):
        e = self.event()
        del e["post"]
        with self.assertRaises(KeyError):
            triage(e)
    def test_injection(self):
        e = self.event()
        e["run"] = "bad\nlog"
        with self.assertRaises(ValueError):
            triage(e)

if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "--test":
        unittest.main(argv=[sys.argv[0]])
    else:
        try:
            with open(sys.argv[1], encoding="utf-8") as f:
                result = triage(json.load(f))
            print(json.dumps(result, sort_keys=True))
            sys.exit(2 if result["decision"] == "HOLD" else 0)
        except (ValueError, KeyError, TypeError, IndexError, OSError):
            print("invalid evidence; HOLD", file=sys.stderr)
            sys.exit(2)
```

Save incident.json:
```json
{"run":"change42","pre":["R2","R3"],"post":["R2"],"samples":[[10,100],[20,1100]]}
```

Run python3 triage.py --test, then python3 triage.py incident.json; echo $?. Illustrative expected output: six tests pass; JSON contains bps 800.0, lost ["R3"], decision HOLD; exit 2. No captured execution evidence yet.

## Break/fix
Restore R3 in post; expect REVIEW and exit 0. Change second counter to 1; expect null bps and HOLD. Delete post; expect sanitized error and exit 2. Restore fixture after each experiment. REVIEW is not automatic deployment approval.

## Independent challenge and solution
Add a 1000 bps threshold; HOLD on a strictly greater rate. Replace decision expression with:
```python
    decision = "HOLD" if lost or bps is None or bps > 1000 else "REVIEW"
```
With both neighbors present, second counter 1350 yields exactly 1000 bps and REVIEW; 1351 yields 1000.8 and HOLD. Add tests for both boundaries.

## Integration and verification
On an isolated authorized testbed, use pyATS CLI commands `pyats learn ospf --testbed-file testbed.yaml --output pre` and repeat with output post after an approved change. Inspect installed CLI help and Genie schema; normalize full neighbor identities (VRF, process, interface, router ID), not just router names. Feed normalized evidence to this program. Obtain two decoded octet samples from the same interface and subscription; use source timestamps in seconds. Correlate a sanitized change ID in syslog or webhook records. A missing collector or parser failure must block promotion. Do not intentionally disrupt production adjacency. GitLab post-validation should treat exit 2 as failed and retain sanitized artifacts; do not publish credentials or raw device logs.

## Cleanup and rubric
Remove only the disposable directory. For live extension remove temporary subscriptions and restore approved baseline, then capture fresh pre/post evidence. Score 20 each: rate math, reset/stale handling, adjacency invariant, failure exit, threshold tests. Require all safety tests to pass. Authored only; future acceptance: six baseline tests plus two challenge tests pass, fixture exit codes match, live extension captures real telemetry and pyATS evidence separately.
