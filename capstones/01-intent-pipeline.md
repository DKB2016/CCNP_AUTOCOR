# Capstone 1: intent-to-change pipeline (offline)

Objectives: 1.1–1.6, 2.2–2.3, 2.6, 3.3–3.4, 3.6. Allow 90 minutes. This capstone models a VLAN change, not a live IOS XE adapter. Python 3.9+; no external packages or credentials.

## Theory and task
A source of truth describes desired state; observed state is evidence, not intent. Build a deterministic plan, reject ambiguous input, apply only to a disposable state, then verify convergence. A successful API response alone is not proof of convergence. Never delete unmanaged VLANs. In production, a concurrent writer requires a version check or exclusive change window.

## Guided implementation
Create a temporary directory with `mktemp -d`, enter it, and save the following as change.py.

```python
import json
import sys
from pathlib import Path

def normalize(rows):
    result = {}
    for row in rows:
        vid, name = row["id"], row["name"]
        if type(vid) is not int or not 2 <= vid <= 1001:
            raise ValueError("invalid VLAN")
        if not isinstance(name, str) or not name.isascii() or not name.replace("_", "").isalnum():
            raise ValueError("invalid name")
        if vid in result:
            raise ValueError("duplicate VLAN")
        result[vid] = name
    return result

def plan(intent, observed):
    return {k: v for k, v in sorted(intent.items()) if observed.get(k) != v}

def run(intent, observed, fail=False):
    delta = plan(intent, observed)
    candidate = dict(observed)
    candidate.update(delta)
    if fail and delta:
        candidate.pop(next(iter(delta)))
    if plan(intent, candidate):
        raise RuntimeError("postcheck failed; discard candidate")
    return candidate, delta

def main():
    intent = normalize(json.loads(Path("intent.json").read_text()))
    observed = normalize(json.loads(Path("observed.json").read_text()))
    candidate, delta = run(intent, observed, "--fail" in sys.argv)
    print(json.dumps({"changes": delta, "second_plan": plan(intent, candidate)}, sort_keys=True))
    Path("candidate.json").write_text(json.dumps(
        [{"id": k, "name": v} for k, v in sorted(candidate.items())], indent=2))

if __name__ == "__main__":
    main()
```

Create intent.json:
```json
[{"id": 20, "name": "USERS"}, {"id": 30, "name": "VOICE"}]
```
Create observed.json:
```json
[{"id": 20, "name": "OLD"}, {"id": 99, "name": "UNMANAGED"}]
```

Run `python3 change.py`. Illustrative expected output:
```
{"changes": {"20": "USERS", "30": "VOICE"}, "second_plan": {}}
```
Inspect candidate.json: VLAN 99 must remain. Copy candidate.json to observed.json and rerun; both maps must be empty. Restore original observed.json before the next exercise.

## Verification and break/fix
Remove candidate.json, run `python3 change.py --fail`, and check nonzero exit and absence of candidate.json. The simulated postcheck failure prevents publication; the observed fixture remains unchanged. Add a duplicate ID to intent.json; expect ValueError before application. Restore intent. Add a name containing a newline; expect rejection.

## Independent challenge
Add a maximum-change budget of one VLAN, enforced before candidate construction. Prove that two changes are rejected, one succeeds, and zero is permitted. Explain why a budget is not authorization.

### Worked solution
Insert after delta assignment in run:
```python
    if len(delta) > 1:
        raise ValueError("change budget exceeded")
```
Use the original fixtures for rejection, remove VLAN 30 from intent for one change, then copy the successful candidate to observed for zero. Authorization separately decides which devices and VLANs the caller may change.

## Pipeline integration
Build: compile change.py with python3 -m py_compile. Prevalidation: parse both fixtures with normalize and inspect plan. Deploy: run change.py in the disposable directory. Postvalidation: compare candidate with intent, ensure VLAN 99 remains, and rerun against candidate. Archive sanitized plan and postcheck output only. In GitLab CE use four ordered stages and artifacts to pass candidate state; do not deploy to a real switch from this exercise. In a real Ansible implementation use cisco.ios.ios_vlans with state merged, gather before and after, and check the installed collection's schema. Terraform requires a real provider and state ownership; RESTCONF requires the advertised YANG model. Neither is simulated as a real integration here.

## Cleanup and rubric
Delete only the temporary directory created for this exercise. Original fixture is rollback baseline; live rollback would require fresh observation and conflict checks. Score 20 each for input rejection, deterministic plan, unmanaged preservation, postcheck failure handling, and independent budget tests. Require 100/100 for this safety-focused exercise.

Evidence status: authored; outputs illustrative, execution not captured. Live extension requires isolated IOS XE, trusted transport, scoped credentials and a reserved VLAN range. Acceptance: actual gathered state matches intent, unmanaged VLAN remains, second run unchanged, failed postcheck prevents promotion, baseline restored. No live runner required for offline exercise.
