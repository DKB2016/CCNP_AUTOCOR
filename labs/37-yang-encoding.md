# Lab 37 — YANG instance encoding and constraints

Objective 2.7. Allow 45 minutes. Prerequisites: Python 3.9+, Bash, disposable directory. Optional: pyang and yanglint installed from trusted packages. No network access or credentials needed.

## Theory
YANG defines a schema, not a wire format. RFC 7951 JSON uses module names for namespace qualification, arrays for lists, and JSON numbers for uint16. A keyed list requires unique keys. A config false leaf is operational data and cannot be submitted as configuration. YAML is useful for intent but is not the RESTCONF JSON media type. See RFC 7950 and RFC 7951.

## Guided exercise
Save as lab-network.yang:

```yang
module lab-network {
  yang-version 1.1;
  namespace "urn:example:lab-network";
  prefix ln;
  container network {
    list vlan {
      key "id";
      leaf id { type uint16 { range "1..4094"; } }
      leaf name { type string { length "1..32"; } mandatory true; }
      leaf active { config false; type boolean; }
    }
  }
}
```

Save as intent.json:

```json
{"lab-network:network":{"vlan":[{"id":10,"name":"USERS"},{"id":20,"name":"SERVERS"}]}}
```

Equivalent YAML (save as intent.yml for comparison, not as an HTTP payload):

```yaml
lab-network:network:
  vlan:
    - id: 10
      name: USERS
    - id: 20
      name: SERVERS
```

Save as validate.py. This deliberately implements only the subset of constraints in this exercise; it is not a general YANG validator.

```python
import json
import sys
import unittest

def validate(doc):
    if not isinstance(doc, dict) or set(doc) != {"lab-network:network"}:
        raise ValueError("namespace")
    net = doc["lab-network:network"]
    if not isinstance(net, dict) or set(net) - {"vlan"}:
        raise ValueError("container")
    rows = net.get("vlan", [])
    if not isinstance(rows, list):
        raise ValueError("list")
    seen = set()
    for row in rows:
        if not isinstance(row, dict) or set(row) != {"id", "name"}:
            raise ValueError("configuration fields")
        key, name = row["id"], row["name"]
        if type(key) is not int or not 1 <= key <= 4094 or key in seen:
            raise ValueError("key")
        if not isinstance(name, str) or not 1 <= len(name) <= 32:
            raise ValueError("name")
        seen.add(key)
    return len(rows)

def doc(*rows):
    return {"lab-network:network": {"vlan": list(rows)}}

class Tests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(validate(doc({"id":10,"name":"USERS"})), 1)
    def test_duplicate(self):
        row = {"id":10,"name":"USERS"}
        with self.assertRaises(ValueError):
            validate(doc(row,row))
    def test_range(self):
        for key in (0,4095,True,"10"):
            with self.subTest(key=key), self.assertRaises(ValueError):
                validate(doc({"id":key,"name":"USERS"}))
    def test_operational(self):
        with self.assertRaises(ValueError):
            validate(doc({"id":10,"name":"USERS","active":True}))
    def test_mandatory(self):
        with self.assertRaises(ValueError):
            validate(doc({"id":10}))
    def test_namespace(self):
        with self.assertRaises(ValueError):
            validate({"network":{"vlan":[]}})

if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1].endswith(".json"):
        with open(sys.argv[1], encoding="utf-8") as f:
            print("Valid VLANs:", validate(json.load(f)))
    else:
        unittest.main()
```

Run:
```bash
python3 validate.py intent.json
python3 validate.py -v
# Optional independent schema validation:
pyang -f tree lab-network.yang
yanglint -t config lab-network.yang intent.json
```

Illustrative expected output: Valid VLANs: 2; six tests OK; yanglint exits zero. No captured execution yet. Verify the tree identifies id as key and active as read-only.

## Break/fix
Change id to "10" (string), duplicate id 10, add active:true, or remove name. Save each invalid document separately; expect nonzero validator exit and, with yanglint, a schema rejection. Restore the original file after each case. Explain why valid JSON syntax alone is insufficient.

## Independent challenge
Add VLAN 4094 with name EDGE and encode an operational response where active is true. Explain why the operational response is not valid configuration.

## Worked solution
Append {"id":4094,"name":"EDGE"} to the vlan array. The configuration validator returns 3. For operational data, add "active":true to that row and validate with yanglint -t data lab-network.yang operational.json. The configuration validator must reject that same document. A device can expose operational state without accepting it as desired configuration.

## Cleanup and evidence
Retain sanitized schema, fixtures, Python version, test results and optional yanglint version/exit codes. Remove the disposable directory. No live device mutation is required. For live extension use advertised target schema rather than this invented module, verify TLS, and compare a read-only RESTCONF response against the actual schema.

References: https://www.rfc-editor.org/rfc/rfc7950 and https://www.rfc-editor.org/rfc/rfc7951.
