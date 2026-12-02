# Lab 40: Authenticated webhook ingestion
Objectives 3.2, 3.3, 3.6. Status: authored.
## Theory
Webhooks push events rather than polling. Authenticate the exact raw bytes before parsing; JSON reserialization changes signatures. TLS protects transport; HMAC authenticates a shared-secret sender. A timestamp bounds replay age, but duplicate delivery within that window still requires an event-ID ledger. This is a synthetic protocol, not a claim about any Cisco controller's signature format.
## Prerequisites
Python 3.9+, disposable directory, no network or credentials. The fixture key is deliberately public and must never be used in production.
## Guided exercise
Save as webhook.py:
```python
import hashlib
import hmac
import json
import unittest

def sign(key, timestamp, body):
    return hmac.new(key, str(timestamp).encode() + b"." + body,
                    hashlib.sha256).hexdigest()

def ingest(key, timestamp, body, signature, now, seen):
    if type(timestamp) is not int or abs(now - timestamp) > 300:
        raise ValueError("timestamp")
    if len(body) > 4096:
        raise ValueError("size")
    if not isinstance(signature, str) or not signature.isascii():
        raise ValueError("signature")
    if not hmac.compare_digest(sign(key, timestamp, body), signature):
        raise ValueError("signature")
    event = json.loads(body)
    if not isinstance(event, dict):
        raise ValueError("schema")
    ident = event.get("id")
    if not isinstance(ident, str) or not 1 <= len(ident) <= 64:
        raise ValueError("id")
    if event.get("status") not in ("success", "failure"):
        raise ValueError("status")
    if ident in seen:
        return "duplicate"
    seen.add(ident)
    return "accepted"

class Tests(unittest.TestCase):
    def setUp(self):
        self.key = b"synthetic-fixture-only"
        self.body = b'{"id":"run-1","status":"success"}'
        self.seen = set()

    def send(self, body=None, timestamp=1000, signature=None):
        body = self.body if body is None else body
        signature = sign(self.key, timestamp, body) if signature is None else signature
        return ingest(self.key, timestamp, body, signature, 1000, self.seen)

    def test_valid(self):
        self.assertEqual(self.send(), "accepted")

    def test_duplicate(self):
        self.send()
        self.assertEqual(self.send(), "duplicate")

    def test_tamper(self):
        with self.assertRaisesRegex(ValueError, "signature"):
            self.send(self.body + b" ", signature=sign(self.key, 1000, self.body))

    def test_stale(self):
        with self.assertRaisesRegex(ValueError, "timestamp"):
            self.send(timestamp=699)

    def test_schema(self):
        with self.assertRaisesRegex(ValueError, "status"):
            self.send(b'{"id":"run-1","status":"unknown"}')
        self.assertFalse(self.seen)

    def test_size(self):
        with self.assertRaisesRegex(ValueError, "size"):
            self.send(b"x" * 4097)

if __name__ == "__main__":
    unittest.main()
```
Run `python3 webhook.py -v`. Expected (illustrative): six tests pass. Captured execution: pending.
## Verification and break/fix
Change the age limit to 600: stale test must fail. Restore. Remove duplicate detection: duplicate test must fail. Restore. Remove signature comparison: tamper test must fail. Restore and rerun. Explain why a valid signature does not establish that a reported deployment actually succeeded; correlate the event with independent postchecks.
## Independent challenge
Reject future timestamps more than 30 seconds ahead while retaining a 300-second past window. Add a boundary test for 1030 and 1031.
## Worked solution
Replace the timestamp condition with `type(timestamp) is not int or timestamp < now - 300 or timestamp > now + 30`. In a fresh test call `self.send(timestamp=1030)` and assert accepted; then assert ValueError for 1031. The existing stale test still passes.
## Production extension
Use the actual controller's documented authentication scheme, verified HTTPS, request size limits before buffering, scoped sender identity, persistent transactional deduplication with retention, and a queue for downstream processing. The in-memory set is not concurrency-safe or durable; never expose this fixture as a public receiver. Log event ID and outcome only, not raw payload or secrets. Validate against a disposable authorized sender and capture sanitized delivery, duplicate and rejection evidence.
## Cleanup
Delete the disposable webhook.py and __pycache__ if created; no device state changes. Record Python version, test output and break/fix results separately.
## References
https://docs.python.org/3/library/hmac.html
https://docs.python.org/3/library/unittest.html
