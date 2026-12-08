# Lab 09 extension: controller response contracts (1.6, 3.6)

## Theory and prerequisites
Python 3.9+, no network or packages required for the guided exercise. Controller APIs differ in authentication, envelope and pagination; a successful HTTP status does not prove inventory completeness. Normalize only documented response fields and reject malformed data. This exercise uses synthetic fixtures, not captured controller responses.

| Controller | Documented read example | Authentication | Envelope |
|---|---|---|---|
| Catalyst Center | GET /dna/intent/api/v1/network-device | X-Auth-Token from POST /dna/system/api/v1/auth/token | response |
| ISE ERS | GET /ers/config/networkdevice | Basic over verified TLS | SearchResult.resources |
| Meraki | GET /api/v1/organizations | Bearer API key | array |
| ACI | GET /api/node/class/fabricNode.json | APIC-cookie from aaaLogin | imdata |
| SD-WAN | GET /dataservice/device | session cookie; token where required | data |
| Webex | GET /v1/rooms | Bearer access token | items |

References: https://developer.cisco.com/docs/dna-center/ ; https://developer.cisco.com/docs/identity-services-engine/ ; https://developer.cisco.com/meraki/api-v1/ ; https://developer.cisco.com/docs/aci/ ; https://developer.cisco.com/docs/sdwan/ ; https://developer.webex.com/docs/api/v1/rooms/list-rooms . Verify installed release before live requests. These are first-page contracts, not complete pagination implementations.

## Guided exercise
Create a temporary directory, save the following as contracts.py, and run python3 contracts.py -v. No credentials are needed.

```python
import unittest

PATHS = {
    "catalyst": ("response",),
    "ise": ("SearchResult", "resources"),
    "meraki": (),
    "aci": ("imdata",),
    "sdwan": ("data",),
    "webex": ("items",),
}

def records(controller, payload):
    if controller not in PATHS:
        raise ValueError("unknown controller")
    for key in PATHS[controller]:
        if not isinstance(payload, dict) or key not in payload:
            raise ValueError("missing envelope")
        payload = payload[key]
    if not isinstance(payload, list) or any(
        not isinstance(row, dict) for row in payload
    ):
        raise ValueError("invalid records")
    return payload

class Contracts(unittest.TestCase):
    def test_all_envelopes(self):
        row = {"synthetic": True}
        for name, path in PATHS.items():
            payload = [row]
            for key in reversed(path):
                payload = {key: payload}
            with self.subTest(name=name):
                self.assertEqual(records(name, payload), [row])

    def test_empty(self):
        self.assertEqual(records("webex", {"items": []}), [])

    def test_missing(self):
        with self.assertRaises(ValueError):
            records("ise", {"SearchResult": {}})

    def test_bad_type(self):
        with self.assertRaises(ValueError):
            records("meraki", ["not an object"])

    def test_unknown(self):
        with self.assertRaises(ValueError):
            records("other", [])

if __name__ == "__main__":
    unittest.main()
```

Expected (illustrative, not captured): Ran 5 tests; OK. An empty array is a valid page, not necessarily proof that the complete inventory is empty.

## Independent challenge and worked solution
Add an ISE completeness check for a single page. If SearchResult.total is larger than the returned record count, return False rather than treating absent devices as deleted.

```python
def ise_single_page_complete(payload):
    rows = records("ise", payload)
    total = payload["SearchResult"].get("total")
    return type(total) is int and total >= 0 and total == len(rows)
```

Verify with total=2 and one resource (False), total=1 and one resource (True), and missing total (False). A complete multi-page implementation must additionally deduplicate stable IDs and validate pagination metadata.

## Break/fix
Change the ISE envelope path to ("resources",); the all-envelopes test must fail. Restore it. Change the Meraki fixture to an object; expect ValueError, not silent empty inventory. Explain why retrying a 403 is not an authentication refresh strategy.

## Live extension and acceptance
Use an authorized read-only sandbox per controller, verified CA and explicit timeout. Obtain credentials through the documented flow; never print tokens or cookies. Capture only status, envelope keys and record count. Compare against an independent inventory and implement API-specific pagination (including Link headers where applicable), bounded throttling and same-origin checks before declaring completeness. Use the Lab 08 session extension and Lab 29 pagination exercise. Reject unexpected redirects and invalid TLS. No writes are required. Live acceptance: all six documented reads return valid envelopes, negative auth/TLS tests fail safely, complete inventory reconciles independently. Record release and sanitized evidence separately.

## Cleanup
Delete temporary fixtures and scripts, close sessions and revoke temporary credentials where supported. No device state is changed. Status: authored; execution evidence tracked separately.

## Guided extension: bounded ISE pagination
From the repository root run `python3 labs/09/ise_pagination.py -v`. The twelve synthetic tests exercise page/size requests, total consistency, stable IDs, empty inventory, short pages and bounded execution. Expected (illustrative): twelve tests pass. Boundary tests reject oversized pages, malformed IDs and invalid limits before transport; duplicate IDs are tested both within and across pages. A stable count is not a snapshot guarantee: concurrent replacement can preserve the total. Reconcile against an independent inventory before acting on absence.

Challenge: use page size 1 and three records; the worked solution is `inventory(lambda p,s: fixture(3, str(p)), page_size=1, max_pages=3)`, returning IDs 1, 2, 3. Break/fix: remove duplicate-ID rejection and run `python3 labs/09/ise_pagination.py PaginationTests.test_duplicate_within_page PaginationTests.test_duplicate_across_pages -v`; restore the guard. No device writes or temporary files are required.

Live extension: consult the installed ISE ERS API documentation for networkdevice page and size parameters, use a verified TLS session with read-only credentials and explicit timeout, and inject a fetch function that requests only the fixed authorized endpoint with numeric page/size parameters. Do not follow arbitrary next-page URLs. Verify independently that all IDs match and reject drift; this simulator is not a live adapter or snapshot protocol.

## Additional independent exercise: incomplete inventory
Use `inventory(lambda p,s: fixture(5, str(p)), page_size=1, max_pages=3)`. Predict the outcome before running. Worked solution: three pages are collected but the function raises RuntimeError because the declared total is five. Never catch this error and return partial inventory as authoritative. For an empty inventory, `inventory(lambda p,s: fixture(0))` returns an empty list. Explain why the two outcomes must remain distinct.
