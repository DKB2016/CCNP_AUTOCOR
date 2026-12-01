import unittest
from urllib.parse import urlsplit, urljoin

def collect(get, start, limit=10):
    origin = urlsplit(start)
    if origin.scheme != "https" or not origin.hostname or origin.username or origin.password:
        raise ValueError("invalid origin")
    seen, records = set(), {}
    url = start
    for _ in range(limit):
        p = urlsplit(url)
        if (p.scheme, p.hostname, p.port) != (origin.scheme, origin.hostname, origin.port) or p.username or p.password or p.fragment:
            raise ValueError("unsafe next URL")
        if url in seen:
            raise ValueError("pagination loop")
        seen.add(url)
        status, body = get(url)
        if status != 200:
            raise RuntimeError(f"HTTP {status}")
        for row in body["results"]:
            key = row["id"]
            if key in records and records[key] != row:
                raise ValueError("conflicting record")
            records[key] = row
        if body["next"] is None:
            return list(records.values())
        url = urljoin(url, body["next"])
    raise ValueError("page budget exhausted")

START = "https://controller.example/api/devices"
def fixture(next_url=None):
    return {"results": [{"id": 1, "name": "R1"}], "next": next_url}

class Tests(unittest.TestCase):
    def test_two_pages(self):
        pages = iter([(200, fixture("?page=2")), (200, {"results":[{"id":2,"name":"R2"}], "next":None})])
        self.assertEqual([1,2], [r["id"] for r in collect(lambda _: next(pages), START)])
    def test_cross_origin(self):
        calls = []
        def get(url):
            calls.append(url)
            return 200, fixture("https://other.example/api")
        with self.assertRaisesRegex(ValueError, "unsafe"):
            collect(get, START)
        self.assertEqual([START], calls)
    def test_loop(self):
        with self.assertRaisesRegex(ValueError, "loop"):
            collect(lambda _: (200, fixture(START)), START)
    def test_auth(self):
        with self.assertRaisesRegex(RuntimeError, "401"):
            collect(lambda _: (401, {}), START)
    def test_budget(self):
        with self.assertRaisesRegex(ValueError, "budget"):
            collect(lambda _: (200, fixture("?page=2")), START, 1)
    def test_duplicate(self):
        pages = iter([(200, fixture("?page=2")), (200, fixture())])
        self.assertEqual(1, len(collect(lambda _: next(pages), START)))

if __name__ == "__main__":
    unittest.main()
