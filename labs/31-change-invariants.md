# Lab 31: Change validation with structured pre/post snapshots

Objective 3.4 (pyATS change validation), supporting 3.3. Status: authored. This exercise uses normalized synthetic snapshots, not actual Genie parser output.

## Theory
A diff detects changes; an invariant decides whether those changes are acceptable. An intended interface description change should not hide a lost OSPF neighbor. Compare stable identifiers rather than timestamps or list ordering. Fail closed when evidence is absent.

## Prerequisites and guided task
Python 3.9+, repository root, no credentials. Save the following as `/tmp/autocor31.py`:

```python
import unittest

def validate(pre, post):
    errors = []
    for name in ("neighbors", "interfaces"):
        if not isinstance(pre.get(name), dict) or not isinstance(post.get(name), dict):
            errors.append(f"missing or invalid {name}")
    if errors:
        return errors
    for key, state in sorted(pre["neighbors"].items()):
        if state == "FULL" and post["neighbors"].get(key) != "FULL":
            errors.append(f"lost neighbor {key}")
    for key, state in sorted(pre["interfaces"].items()):
        if state == "up" and post["interfaces"].get(key) != "up":
            errors.append(f"lost interface {key}")
    return errors

BASE = {"neighbors": {"R2": "FULL"}, "interfaces": {"Gi1": "up"}}

class Tests(unittest.TestCase):
    def test_unchanged(self):
        self.assertEqual(validate(BASE, BASE), [])
    def test_intended_change(self):
        self.assertEqual(validate(BASE, dict(BASE, description="new")), [])
    def test_neighbor(self):
        self.assertEqual(validate(BASE, dict(BASE, neighbors={"R2": "INIT"})),
                         ["lost neighbor R2"])
    def test_missing_interface(self):
        self.assertEqual(validate(BASE, dict(BASE, interfaces={})),
                         ["lost interface Gi1"])
    def test_missing_evidence(self):
        self.assertEqual(validate(BASE, {}), ["missing or invalid neighbors",
                                              "missing or invalid interfaces"])

if __name__ == "__main__":
    unittest.main()
```

Run `python3 /tmp/autocor31.py -v`. Illustrative expected result: five tests, OK. No captured execution output is supplied.

## Live extension: pyATS CLI
Use an isolated IOS XE testbed with verified SSH keys and credentials supplied securely. Consult https://developer.cisco.com/docs/pyats/ and installed CLI help.

```bash
pyats validate testbed pyats/testbed.yml
pyats learn ospf --testbed-file pyats/testbed.yml --output pre
pyats parse "show ip interface brief" --testbed-file pyats/testbed.yml --devices R1
# Make an approved description-only change on a disposable interface.
pyats learn ospf --testbed-file pyats/testbed.yml --output post
pyats diff pre post
```

Capture interface output before and after the change. Inspect actual learned schema and normalize neighbor identifiers (include VRF, process and interface when needed) and adjacency states into the fixture contract. Do not assume the synthetic keys are native Genie keys. The adapter is a future live integration task.

## Break/fix
Change the post neighbor to INIT; observe the failing invariant. Restore FULL. Delete the entire interfaces key; missing evidence must fail rather than pass. In a disposable topology, reproduce an adjacency loss by changing the peer area, then restore it and collect new evidence.

## Independent challenge and worked solution
Require a newly commissioned neighbor R3 to be FULL even if absent from baseline. After validating evidence, append `"required neighbor R3 missing"` when `post["neighbors"].get("R3") != "FULL"`. Add tests for absent, INIT and FULL. This differs from preserving existing adjacency: new intent needs an explicit desired-state assertion.

## Acceptance and cleanup
Five supplied tests pass; challenge tests pass; explain why a diff alone is insufficient. Live acceptance additionally requires captured pre/post snapshots, correct normalization and demonstrated failure on adjacency loss. Restore original interface description and area, verify FULL and remove temporary files (`rm /tmp/autocor31.py`). Keep only sanitized evidence.
