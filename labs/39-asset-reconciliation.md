# Lab 39: Asset inventory reconciliation
Objectives 1.4, 2.6, 3.3. Status: authored; execution pending.

## Theory
Intent is the authorized inventory; observation is a point-in-time discovery result. A missing device is not proof that it should be deleted: discovery may have failed. Reconcile identity before attributes. This read-only exercise uses names as unique identifiers within one synthetic site; production systems should use stable IDs and scope, and track discovery completeness. IP addresses are attributes, not identity.

## Prerequisites
Python 3.9+, repository checkout, no credentials or network access. All addresses are documentation examples.

## Guided steps
From repository root run:
```bash
python3 labs/39/reconcile.py -v
cd labs/39
python3 - <<'PY'
from reconcile import reconcile
intent = [{"name":"R1","management_ip":"192.0.2.1"},
          {"name":"R2","management_ip":"192.0.2.2"}]
observed = [{"name":"R1","management_ip":"192.0.2.9"},
            {"name":"R3","management_ip":"192.0.2.3"}]
print(reconcile(intent, observed))
PY
```
Expected (illustrative, not captured): six tests OK; dictionary with missing R2, unexpected R3, drift R1. No writes occur.

## Verification
Inspect reconcile.py: duplicate identities abort, invalid IPv4 addresses abort, output ordering is deterministic. Repeat with reversed input order; output must match. A successful run with empty observations is not proof of complete discovery. In a production pipeline require a separate completeness signal before treating findings as authoritative.

## Break/fix
1. Duplicate R1 in observed: expect ValueError; remove duplicate only after resolving source identity.
2. Change intended IP to 999.0.0.1: expect ValueError; restore valid address.
3. Remove R1 from observed: expect missing R1, not a deletion command. Restore fixture and rerun.

## Independent challenge
Add a wrapper that rejects incomplete discovery before reconciliation. Demonstrate that a partial response cannot produce a trusted inventory report.

## Worked solution
```python
from reconcile import reconcile
def checked_reconcile(intent, observed, complete):
    if complete is not True:
        raise ValueError("incomplete discovery")
    return reconcile(intent, observed)

try:
    checked_reconcile([], [], False)
except ValueError:
    print("blocked incomplete discovery")
else:
    raise AssertionError("unsafe acceptance")
assert checked_reconcile([], [], True) == {
    "missing": [], "unexpected": [], "drift": []}
```
Expected illustrative output: blocked incomplete discovery.

## Live extension
Use an authorized read-only NetBox inventory and IOS XE discovery via verified SSH or HTTPS. Normalize stable device identifiers, management IPv4 and site into the fixture schema; reject ambiguous identities and incomplete pagination. Compare results against independently inspected inventory. Do not automatically mutate either system. Consult installed NetBox API schema and target IOS XE model before implementing adapters; this lab does not supply live adapters.

## Cleanup
Remove only temporary fixtures you created; no device state was modified. Record interpreter version, commit, actual test output and challenge result separately from illustrative output.
