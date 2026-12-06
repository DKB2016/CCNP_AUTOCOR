"""Synthetic ISE ERS pagination exercise; no network access."""
import unittest
from contracts import records

def inventory(fetch, page_size=2, max_pages=100):
    """fetch(page, size) returns a decoded ERS SearchResult envelope."""
    if type(page_size) is not int or not 1 <= page_size <= 100:
        raise ValueError("invalid page size")
    if type(max_pages) is not int or max_pages < 1:
        raise ValueError("invalid page budget")
    result = {}
    expected = None
    for page in range(1, max_pages + 1):
        payload = fetch(page, page_size)
        rows = records("ise", payload)
        total = payload["SearchResult"].get("total")
        if type(total) is not int or total < 0:
            raise ValueError("invalid total")
        if expected is None:
            expected = total
        if total != expected or len(rows) > page_size:
            raise ValueError("inconsistent pagination")
        for row in rows:
            key = row.get("id")
            if not isinstance(key, str) or not key.strip() or key in result:
                raise ValueError("invalid or duplicate ID")
            result[key] = row
        if len(result) > expected:
            raise ValueError("total exceeded")
        if len(result) == expected:
            return list(result.values())
        if len(rows) != page_size:
            raise ValueError("premature short page")
    raise RuntimeError("page budget exhausted")

def fixture(total, *ids):
    return {"SearchResult": {"total": total,
            "resources": [{"id": key} for key in ids]}}

class PaginationTests(unittest.TestCase):
    def test_complete(self):
        pages = [fixture(3, "a", "b"), fixture(3, "c")]
        calls = []
        def fetch(page, size):
            calls.append((page, size))
            return pages[page - 1]
        self.assertEqual([r["id"] for r in inventory(fetch)], ["a", "b", "c"])
        self.assertEqual(calls, [(1, 2), (2, 2)])

    def test_empty(self):
        self.assertEqual(inventory(lambda p, s: fixture(0)), [])

    def test_duplicate(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            inventory(lambda p, s: fixture(4, "a", "b"))

    def test_drift(self):
        with self.assertRaisesRegex(ValueError, "inconsistent"):
            inventory(lambda p, s: fixture(4, "a", "b") if p == 1 else fixture(3, "c"))

    def test_short(self):
        with self.assertRaisesRegex(ValueError, "short"):
            inventory(lambda p, s: fixture(3, "a"))

    def test_budget(self):
        with self.assertRaisesRegex(RuntimeError, "budget"):
            inventory(lambda p, s: fixture(3, "a", "b"), max_pages=1)

    def test_invalid_total(self):
        with self.assertRaisesRegex(ValueError, "total"):
            inventory(lambda p, s: fixture(True))

    def test_excess(self):
        with self.assertRaisesRegex(ValueError, "exceeded"):
            inventory(lambda p, s: fixture(1, "a", "b"))

if __name__ == "__main__":
    unittest.main()
