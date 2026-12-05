# Capstone 4: Multi-controller inventory assurance

Objectives 1.4, 1.5, 1.6, 2.6, 3.3, 3.6. Allow 90 minutes. Prerequisites: Python 3.9+, familiarity with JSON, pagination and inventory identity. No credentials or network access required.

## Theory and design
Controller inventory is observed state, not intent. Normalize at the adapter boundary, retain source identity, and never infer absence from an incomplete collection. Use a custom Python application for heterogeneous API normalization, Ansible for configuration convergence, and Terraform for supported declarative resources. The following fixture envelope is deliberately synthetic, not a Cisco API response schema. A live adapter must map the documented response for its installed release.

## Guided implementation
Create a disposable directory with `mktemp -d`, enter it, and save the following as inventory.py. All identifiers are synthetic. The program is read-only and uses no external packages.

```python
import json
import unittest

def collect(pages, limit=10):
    seen, assets = set(), {}
    cursor = "start"
    for _ in range(limit):
        if cursor in seen or cursor not in pages:
            raise ValueError("incomplete pagination")
        seen.add(cursor)
        page = pages[cursor]
        if page["status"] != 200:
            raise ValueError("collection failed")
        for row in page["items"]:
            key = row["serial"]
            if not isinstance(key, str) or not key.strip():
                raise ValueError("invalid identity")
            if key in assets and assets[key] != row["site"]:
                raise ValueError("conflicting identity")
            assets[key] = row["site"]
        cursor = page["next"]
        if cursor is None:
            return assets
    raise ValueError("page budget exceeded")

def reconcile(intent, sources):
    observed = {}
    for source, pages in sources.items():
        for serial, site in collect(pages).items():
            observed.setdefault(serial, {})[source] = site
    return {
        "missing": sorted(set(intent) - set(observed)),
        "unexpected": sorted(set(observed) - set(intent)),
        "drift": sorted(k for k in intent.keys() & observed.keys()
                        if any(s != intent[k] for s in observed[k].values()))
    }

def page(items, next_cursor=None, status=200):
    return {"status": status, "items": items, "next": next_cursor}

def row(serial, site):
    return {"serial": serial, "site": site}

INTENT = {"A": "east", "B": "west", "C": "east"}
SOURCES = {
    "controller-a": {"start": page([row("A", "east")], "p2"),
                     "p2": page([row("B", "east")])},
    "controller-b": {"start": page([row("A", "east"), row("D", "west")])}
}

class Tests(unittest.TestCase):
    def test_report(self):
        self.assertEqual(reconcile(INTENT, SOURCES),
                         {"missing": ["C"], "unexpected": ["D"], "drift": ["B"]})
    def test_cycle(self):
        with self.assertRaises(ValueError):
            collect({"start": page([], "start")})
    def test_failed_page(self):
        with self.assertRaises(ValueError):
            collect({"start": page([], "p2"), "p2": page([], status=429)})
    def test_conflict(self):
        with self.assertRaises(ValueError):
            collect({"start": page([row("A", "east"), row("A", "west")])})
    def test_budget(self):
        with self.assertRaises(ValueError):
            collect(SOURCES["controller-a"], limit=1)
    def test_duplicate(self):
        self.assertEqual(collect({"start": page([row("A", "east")] * 2)}),
                         {"A": "east"})

if __name__ == "__main__":
    print(json.dumps(reconcile(INTENT, SOURCES), sort_keys=True))
```

Run `python3 inventory.py` and `python3 -m unittest -v inventory`.

Expected output (illustrative, not captured): {"drift": ["B"], "missing": ["C"], "unexpected": ["D"]}; six passing tests. Verify that A is not double-counted and B is not silently overwritten. A missing page must abort the entire report.

## Break/fix
Change p2 to a nonexistent cursor, then run the program: expect ValueError rather than a false missing-asset report. Restore it. Change B's site to west: drift should become empty. Restore it and rerun tests.

## Independent challenge
Distinguish cross-controller disagreement from ordinary intent drift. Add a conflict field and a test where controller-b reports A in west. Do not overwrite controller-a evidence.

### Worked solution
In reconcile's returned dictionary add:
```python
"conflict": sorted(k for k, sites in observed.items()
                   if len(set(sites.values())) > 1),
```
Update the baseline expected dictionary with an empty conflict list. Add a test using a new sources dictionary with controller-b's start page replaced by page([row("A", "west")]); assert conflict equals ["A"]. The existing drift field should also contain A and B. Rerun all tests.

## Live extension (deferred)
Use read-only documented APIs: Catalyst Center GET /dna/intent/api/v1/network-device and Meraki GET /api/v1/organizations/{organizationId}/devices. Consult installed-version API documentation for auth, pagination and field mapping; do not treat fixture cursors as real API parameters. Use trusted TLS, scoped credentials from environment, bounded retries, and reject incomplete results. Map serial and site using explicit source-specific rules; compare with independently exported inventory. Do not perform writes. References: https://developer.cisco.com/docs/dna-center/ and https://developer.cisco.com/meraki/api-v1/.

## Cleanup and scoring
Delete only the disposable directory you created. No controller state changed. Score 25 identity/provenance, 25 complete pagination and fail-closed behavior, 20 deterministic report, 20 challenge/tests, 10 security and cleanup. Target 80/100 with mandatory failure on incomplete collection. Execution evidence pending; no live validation claimed.
