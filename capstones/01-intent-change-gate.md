# Capstone 1: Intent-to-change gate (offline)
Objectives 1.1, 1.4, 2.3, 2.6, 3.3, 3.6. Allow 90 minutes. Python 3.9+; no packages, devices, or credentials required.

## Assignment
A source of truth supplies desired VLAN names. A complete observed snapshot supplies current names. Produce a deterministic change plan, preserve unmanaged VLANs, reject malformed input before any change, simulate deployment, and independently verify the result. A successful transport response is not evidence of convergence. This is a synthetic state exercise, not an Ansible or device execution.

## Setup
Save the following as gate.py in a disposable directory. Run python3 gate.py -v.

```python
import re
import unittest

def validate(rows):
    result = {}
    for vid, name in rows:
        if type(vid) is not int or not 1 <= vid <= 4094:
            raise ValueError("invalid VLAN")
        if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z0-9_-]{1,32}", name):
            raise ValueError("invalid name")
        if vid in result:
            raise ValueError("duplicate VLAN")
        result[vid] = name
    return result

def plan(desired, observed, complete):
    if complete is not True:
        raise ValueError("incomplete observation")
    want, have = validate(desired), validate(observed)
    return [(v, want[v]) for v in sorted(want) if have.get(v) != want[v]]

def deploy(observed, changes):
    state = validate(observed)
    state.update(validate(changes))
    return sorted(state.items())

def verify(desired, before, after):
    want, old, new = map(validate, (desired, before, after))
    expected = dict(old)
    expected.update(want)
    return expected == new

class Tests(unittest.TestCase):
    def setUp(self):
        self.want = [(20, "SERVERS"), (10, "USERS")]
        self.have = [(10, "OLD"), (99, "UNMANAGED")]
    def test_plan(self):
        self.assertEqual(plan(self.want, self.have, True),
                         [(10, "USERS"), (20, "SERVERS")])
    def test_convergence(self):
        after = deploy(self.have, plan(self.want, self.have, True))
        self.assertTrue(verify(self.want, self.have, after))
        self.assertEqual(plan(self.want, after, True), [])
    def test_unmanaged_loss(self):
        self.assertFalse(verify(self.want, self.have, self.want))
    def test_incomplete(self):
        with self.assertRaises(ValueError):
            plan(self.want, self.have, False)
    def test_injection(self):
        with self.assertRaises(ValueError):
            plan([(10, "BAD\nshutdown")], self.have, True)
    def test_duplicate(self):
        with self.assertRaises(ValueError):
            plan([(10, "A"), (10, "B")], self.have, True)

if __name__ == "__main__":
    unittest.main()
```

## Guided solution and verification
Build = validate input; prevalidation = compute plan from complete observation; deploy = apply only planned changes to a copy; post-validation = compare entire expected state against independently observed state. Expected illustrative output: six tests, OK. No captured execution yet. The second plan must be empty; VLAN 99 must remain. In production the deploy adapter would use a resource module with explicit merged state, and post-validation must collect fresh device evidence rather than reuse the simulated return.

## Independent challenge
Add VLAN 30 VOICE and simulate a deployment that reports success but omits VLAN 30. Write a test that fails verification. Worked solution: append (30, "VOICE") to desired, compute the plan, filter out entries whose first element is 30 before deploy, and assertFalse(verify(desired, before, after)). Restore full plan and assertTrue.

## Break/fix
Replace expected == new with all(new.get(v) == n for v,n in want.items()). The unmanaged-loss test should fail. Restore equality. Explain why checking only desired objects misses collateral damage.

## Rollback and evidence
No external state is modified. Delete the disposable directory after retaining sanitized test output and Python version. For a future live extension, use isolated switch, verified SSH, saved baseline, fresh gathered state, approved changes, and remove only newly created lab VLANs after dependency checks. Restore renamed VLANs to baseline. Never apply this simulator to production.

## Rubric (100)
Input validation 20; deterministic minimal plan 20; preservation 20; independent verification 20; challenge and regression evidence 20. Safety failure blocks acceptance regardless of score. Suggested mastery threshold 90, not a Cisco passing score.
