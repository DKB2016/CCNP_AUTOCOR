# Lab 36 — RESTCONF conditional updates and lost-update prevention

Objectives 1.3, 1.6, 3.6. Allow 45 minutes. Prerequisites: Python 3.9+, Bash, understanding of HTTP and YANG lists. No credentials or device required for the guided exercise.

## Theory
RESTCONF (RFC 8040 sections 3.4 and 4) exposes YANG data resources. GET retrieves state; PATCH changes selected fields; PUT replaces a resource. A strong ETag can serve as a version validator: If-Match makes a mutation conditional on the version read. A stale validator yields HTTP 412, not permission to overwrite a concurrent change. Support and granularity must be checked on the target. A weak ETag cannot satisfy strong If-Match comparison. Do not confuse 409 resource conflicts with 412 failed preconditions.

## Guided exercise
In a disposable directory save the following as conditional.py. This is an in-memory simulation of an interface resource, not a RESTCONF server or a claim about IOS XE implementation behavior.

```python
import unittest

class Resource:
    def __init__(self):
        self.description = "baseline"
        self.version = 1

    def get(self):
        return self.description, f'"{self.version}"'

    def patch(self, description, match):
        if match != self.get()[1]:
            return 412
        if not isinstance(description, str) or len(description) > 80 or not description.isprintable():
            return 400
        self.description = description
        self.version += 1
        return 204

def change(resource, desired, before_write=lambda: None):
    old, tag = resource.get()
    if old == desired:
        return "unchanged"
    before_write()
    status = resource.patch(desired, tag)
    if status == 412:
        return "conflict: review current state"
    if status != 204:
        raise ValueError(f"HTTP {status}")
    if resource.get()[0] != desired:
        raise RuntimeError("postcheck failed")
    return "changed"

class Tests(unittest.TestCase):
    def test_success(self):
        r = Resource()
        self.assertEqual(change(r, "managed"), "changed")
        self.assertEqual(r.get(), ("managed", '"2"'))

    def test_idempotent(self):
        r = Resource()
        self.assertEqual(change(r, "baseline"), "unchanged")
        self.assertEqual(r.version, 1)

    def test_race(self):
        r = Resource()
        def other_writer():
            self.assertEqual(r.patch("operator", r.get()[1]), 204)
        self.assertEqual(change(r, "managed", other_writer),
                         "conflict: review current state")
        self.assertEqual(r.get()[0], "operator")

    def test_weak(self):
        r = Resource()
        self.assertEqual(r.patch("managed", 'W/"1"'), 412)

    def test_invalid(self):
        r = Resource()
        with self.assertRaises(ValueError):
            change(r, "bad\nvalue")
        self.assertEqual(r.version, 1)

if __name__ == "__main__":
    unittest.main()
```

Run `python3 conditional.py -v`. Illustrative expected output: five tests, OK. No captured execution yet. Verify that the competing writer's description survives and the unchanged case does not increment the version.

## Break/fix
1. Remove the match comparison in patch; test_race and test_weak must fail. Restore it.
2. Remove the early unchanged return; test_idempotent must fail. Restore it.
3. Remove input validation; test_invalid must fail. Restore it.

## Independent challenge
Add a postcheck failure test without modifying change. Simulate a second writer immediately after the successful mutation.

### Worked solution
Subclass Resource and override patch: call super().patch(description, match), then if status is 204 set self.description to "external" and increment self.version. Return the original status. Assert that change raises RuntimeError and that the external value remains. Do not automatically roll back over the other writer.

## Optional live extension (not validated)
Read RFC 8040 https://www.rfc-editor.org/rfc/rfc8040 and the advertised ietf-interfaces model. Use a disposable interface, verified TLS CA, authorized account, and console access. Replace DEVICE_HOST and IFKEY with the lab hostname and percent-encoded interface key. Use an interactive curl password prompt; do not save credentials. First GET and save baseline description and response headers in a private temporary directory.

```bash
url="https://${DEVICE_HOST}/restconf/data/ietf-interfaces:interfaces/interface=${IFKEY}"
curl --cacert "$LAB_CA" -u "$DEVICE_USER" -H 'Accept: application/yang-data+json' -D headers.txt "$url" -o baseline.json
```

Inspect the response for a strong ETag; if absent or weak, stop this conditional-update exercise. Set TAG to the exact quoted strong validator. Confirm the interface resource supports plain PATCH with the advertised model. Use only the disposable interface.

```bash
curl --cacert "$LAB_CA" -u "$DEVICE_USER" -X PATCH -H "If-Match: $TAG" -H 'Content-Type: application/yang-data+json' --data '{"ietf-interfaces:interface":[{"name":"REPLACE_WITH_RAW_INTERFACE_NAME","description":"autocor-lab"}]}' -w '\n%{http_code}\n' "$url"
```

Replace the raw name inside JSON before running. GET again, verify description, and repeat with the stale tag only if the first mutation changed the validator. Expected: 412 and no change. If unsupported, record the actual response and stop; never remove the precondition just to make a write succeed. Restore only the original description using a fresh validator after confirming no other changes; if originally absent, use a conditional DELETE of the description leaf only if supported and its own validator is available. Otherwise use the isolated snapshot with operator approval. Remove private temporary files. No live results claimed.

## Cleanup and evidence
Delete the disposable directory after recording Python version, test output, negative test failures and restored pass. For live evidence retain sanitized status codes, validator behavior and verified baseline restoration; never publish credentials or actual infrastructure identifiers.
