import unittest
from ipaddress import IPv4Address

def reconcile(intent, observed):
    desired = {}
    for row in intent:
        name = row["name"]
        if name in desired or not name.isascii() or not name.isalnum():
            raise ValueError("invalid or duplicate name")
        desired[name] = str(IPv4Address(row["management_ip"]))
    actual = {}
    for row in observed:
        name = row["name"]
        if name in actual:
            raise ValueError("duplicate observation")
        actual[name] = str(IPv4Address(row["management_ip"]))
    return {
        "missing": sorted(desired.keys() - actual.keys()),
        "unexpected": sorted(actual.keys() - desired.keys()),
        "drift": sorted(n for n in desired.keys() & actual.keys()
                        if desired[n] != actual[n]),
    }

class Tests(unittest.TestCase):
    def setUp(self):
        self.intent = [{"name": "R1", "management_ip": "192.0.2.1"}]

    def test_match(self):
        self.assertEqual(reconcile(self.intent, self.intent),
                         {"missing": [], "unexpected": [], "drift": []})

    def test_missing(self):
        self.assertEqual(reconcile(self.intent, [])["missing"], ["R1"])

    def test_drift(self):
        self.assertEqual(reconcile(self.intent, [{"name": "R1",
                         "management_ip": "192.0.2.2"}])["drift"], ["R1"])

    def test_unexpected(self):
        self.assertEqual(reconcile([], self.intent)["unexpected"], ["R1"])

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            reconcile(self.intent, self.intent * 2)

    def test_invalid_ip(self):
        with self.assertRaises(ValueError):
            reconcile([{"name": "R1", "management_ip": "bad"}], [])

if __name__ == "__main__":
    unittest.main()
