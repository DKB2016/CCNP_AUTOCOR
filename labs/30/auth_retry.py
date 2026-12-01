"""Synthetic REST authentication and rate-limit exercise; no network."""
from dataclasses import dataclass
import unittest

@dataclass
class Response:
    status: int
    retry_after: str = ""

def read_inventory(send, refresh, sleep, token, max_attempts=5):
    """send is a trusted adapter for a fixed HTTPS GET endpoint."""
    refreshed = False
    for attempt in range(max_attempts):
        response = send(token)
        if response.status == 200:
            return response
        if response.status == 401 and not refreshed and attempt + 1 < max_attempts:
            token = refresh()
            refreshed = True
        elif response.status == 429 and attempt + 1 < max_attempts:
            raw = response.retry_after
            if not raw.isascii() or not raw.isdecimal() or len(raw) > 3:
                raise RuntimeError("unsupported Retry-After")
            delay = int(raw)
            if delay > 30:
                raise RuntimeError("retry delay exceeds budget")
            sleep(delay)
        else:
            raise RuntimeError(f"request failed: HTTP {response.status}")
    raise RuntimeError("attempt budget exhausted")

class Tests(unittest.TestCase):
    def scenario(self, responses):
        queue = iter(responses)
        tokens, delays, refreshes = [], [], []
        def send(token):
            tokens.append(token)
            return next(queue)
        def refresh():
            refreshes.append(True)
            return "synthetic-new"
        return send, refresh, delays.append, tokens, delays, refreshes

    def test_refresh_then_throttle(self):
        s, r, w, tokens, delays, refreshes = self.scenario(
            [Response(401), Response(429, "2"), Response(200)])
        self.assertEqual(read_inventory(s, r, w, "synthetic-old").status, 200)
        self.assertEqual(tokens, ["synthetic-old", "synthetic-new", "synthetic-new"])
        self.assertEqual(delays, [2])
        self.assertEqual(len(refreshes), 1)

    def test_second_401(self):
        s, r, w, _, _, refreshes = self.scenario([Response(401), Response(401)])
        with self.assertRaisesRegex(RuntimeError, "401"):
            read_inventory(s, r, w, "old")
        self.assertEqual(len(refreshes), 1)

    def test_forbidden(self):
        s, r, w, _, _, refreshes = self.scenario([Response(403)])
        with self.assertRaisesRegex(RuntimeError, "403"):
            read_inventory(s, r, w, "old")
        self.assertEqual(refreshes, [])

    def test_excessive_delay(self):
        s, r, w, _, delays, _ = self.scenario([Response(429, "31")])
        with self.assertRaisesRegex(RuntimeError, "budget"):
            read_inventory(s, r, w, "old")
        self.assertEqual(delays, [])

    def test_attempt_budget(self):
        s, r, w, tokens, delays, _ = self.scenario([Response(429, "1")] * 3)
        with self.assertRaisesRegex(RuntimeError, "429"):
            read_inventory(s, r, w, "old", 3)
        self.assertEqual(len(tokens), 3)
        self.assertEqual(delays, [1, 1])

    def test_invalid_delay(self):
        s, r, w, _, delays, _ = self.scenario([Response(429, "-1")])
        with self.assertRaisesRegex(RuntimeError, "unsupported"):
            read_inventory(s, r, w, "old")
        self.assertEqual(delays, [])

if __name__ == "__main__":
    unittest.main()
