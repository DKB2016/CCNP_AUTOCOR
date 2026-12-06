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
