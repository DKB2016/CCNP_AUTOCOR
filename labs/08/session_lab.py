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
