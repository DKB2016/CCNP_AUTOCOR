# Lab 08 extension: persistent HTTP session and bounded retry (1.6, 3.6)

## Theory and prerequisites
Python 3.9+, requests installed in the project virtual environment. A Session retains cookies and pools connections; a bearer token is not a cookie. A 401 may justify one reauthentication; a 403 is an authorization failure. Retry safe reads only, with a finite budget. This exercise uses an injected transport, not a real controller.

## Guided implementation
Run the checked-in `labs/08/session_lab.py` from the repository root, or save the following identical source in a temporary directory.

```python
import unittest
from collections import deque
from urllib.parse import urlsplit

def read_inventory(session, url, refresh, sleep):
    if not isinstance(url, str) or any(c.isspace() or ord(c) < 32 for c in url) or "\\" in url:
        raise ValueError("invalid HTTPS endpoint")
    origin = urlsplit(url)
    port = origin.port
    if origin.scheme != "https" or not origin.hostname or origin.username is not None or origin.password is not None or origin.fragment or port == 0:
        raise ValueError("invalid HTTPS endpoint")
    refreshed = False
    for attempt in range(4):
        response = session.get(url, timeout=(3, 10), allow_redirects=False)
        status = response.status_code
        if status == 200:
            data = response.json()
            if not isinstance(data, dict) or not isinstance(data.get("items"), list):
                raise ValueError("unexpected schema")
            return data["items"]
        if status == 401 and not refreshed:
            if attempt == 3:
                break
            refresh(session)
            refreshed = True
            continue
        if status in (429, 503):
            delay = response.headers.get("Retry-After", "1")
            if not delay.isascii() or not delay.isdecimal() or len(delay) > 2 or int(delay) > 10:
                raise ValueError("unsupported retry delay")
            if attempt == 3:
                break
            sleep(int(delay))
            continue
        raise RuntimeError(f"HTTP {status}")
    raise RuntimeError("retry budget exhausted")

class Response:
    def __init__(self, status, data=None, headers=None):
        self.status_code = status
        self.data = data
        self.headers = headers or {}
    def json(self):
        return self.data

class FakeSession:
    def __init__(self, *responses):
        self.responses = deque(responses)
        self.calls = []
        self.headers = {}
    def get(self, url, **kwargs):
        self.calls.append((url, kwargs, dict(self.headers)))
        return self.responses.popleft()

class Tests(unittest.TestCase):
    def run_case(self, *responses):
        session = FakeSession(*responses)
        waits = []
        def refresh(s):
            s.headers["Authorization"] = "Bearer synthetic"
        result = read_inventory(session, "https://controller.example/api/items", refresh, waits.append)
        return result, session, waits

    def test_success(self):
        result, session, waits = self.run_case(Response(200, {"items": ["R1"]}))
        self.assertEqual(result, ["R1"])
        self.assertEqual(waits, [])
        self.assertFalse(session.calls[0][1]["allow_redirects"])

    def test_refresh_and_throttle(self):
        result, session, waits = self.run_case(Response(401), Response(429, headers={"Retry-After": "2"}), Response(200, {"items": []}))
        self.assertEqual(result, [])
        self.assertEqual(waits, [2])
        self.assertEqual(session.calls[1][2]["Authorization"], "Bearer synthetic")

    def test_forbidden(self):
        with self.assertRaisesRegex(RuntimeError, "403"):
            self.run_case(Response(403))

    def test_second_401(self):
        with self.assertRaisesRegex(RuntimeError, "401"):
            self.run_case(Response(401), Response(401))

    def test_redirect(self):
        with self.assertRaisesRegex(RuntimeError, "302"):
            self.run_case(Response(302))

    def test_budget(self):
        with self.assertRaisesRegex(RuntimeError, "budget"):
            self.run_case(*[Response(503)] * 4)

    def test_no_wait_after_final_attempt(self):
        session = FakeSession(*[Response(503)] * 4)
        waits = []
        with self.assertRaisesRegex(RuntimeError, "budget"):
            read_inventory(session, "https://controller.example/api/items", self.fail, waits.append)
        self.assertEqual(waits, [1, 1, 1])
        self.assertEqual(len(session.calls), 4)

    def test_no_refresh_after_final_attempt(self):
        session = FakeSession(Response(503), Response(503), Response(503), Response(401))
        with self.assertRaisesRegex(RuntimeError, "budget"):
            read_inventory(session, "https://controller.example/api/items", self.fail, lambda _: None)

    def test_invalid_endpoints(self):
        for url in ("http://controller.example", "https://@controller.example",
                    "https://controller.example:bad", "https://controller.example:0",
                    "https://controller.example/#fragment", "https://controller.example/\n"):
            with self.subTest(url=url):
                session = FakeSession()
                with self.assertRaises(ValueError):
                    read_inventory(session, url, self.fail, self.fail)
                self.assertEqual(session.calls, [])

    def test_schema(self):
        with self.assertRaisesRegex(ValueError, "schema"):
            self.run_case(Response(200, {"items": "wrong"}))

    def test_delay(self):
        with self.assertRaisesRegex(ValueError, "delay"):
            self.run_case(Response(429, headers={"Retry-After": "60"}))

if __name__ == "__main__":
    unittest.main()
```

Run `python3 labs/08/session_lab.py -v` from the repository root. Expected (illustrative, not captured): eleven tests pass. The mock never opens a socket. Inspect the recorded calls to see that the same session receives the refreshed header.

## Independent challenge and worked solution
Add a test for a 503 followed by a successful read. Use `result, session, waits = self.run_case(Response(503), Response(200, {"items": ["R2"]}))`; assert result equals ["R2"], waits equals [1], and len(session.calls) equals 2.

## Break/fix
Change allow_redirects to True; test_success must fail. Restore False. Remove the refreshed guard; test_second_401 must fail (the fixture runs out of responses). Restore the guard. Change the loop budget to five; test_budget must fail. Restore four.

## Live extension (not validated)
Use requests.Session in a context manager, set session.verify to the trusted lab CA bundle, and supply a refresh callback matching the documented controller authentication flow. Replace the synthetic items envelope with the actual controller schema; do not assume all Cisco APIs use this shape. This exercise intentionally rejects HTTP-date Retry-After values rather than parsing them. See RFC 9110 and https://requests.readthedocs.io/en/latest/user/advanced/ . Use only an authorized read-only endpoint; do not print headers or tokens. Endpoint syntax validation is not an SSRF allowlist; use a trusted configured endpoint, not an arbitrary user-supplied URL. No sleep or refresh occurs after the final attempt. Pagination is covered separately in lab 29.

## Verification and cleanup
Capture Python version, test output, and challenge result. No captured execution is claimed here. Delete the temporary directory after retaining sanitized evidence. Live acceptance: authorized read succeeds with verified TLS, one documented refresh succeeds, forbidden and redirect responses stop, and no credentials appear in logs. No device configuration changes are required.
