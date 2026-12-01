"""Offline NetBox inventory transformation; no network or credentials."""
import json
import sys
from pathlib import Path

def transform(rows, site):
    result = {}
    for row in rows:
        if row["site"]["slug"] != site:
            continue
        vid, name = row["vid"], row["name"]
        if type(vid) is not int or not 1 <= vid <= 4094:
            raise ValueError("invalid VLAN ID")
        if not isinstance(name, str) or not name or not all(c.isascii() and (c.isalnum() or c in "_-") for c in name):
            raise ValueError("invalid VLAN name")
        if vid in result:
            raise ValueError("duplicate VLAN ID in selected site")
        result[vid] = name
    if not result:
        raise ValueError("empty site selection")
    return {"vlans": [{"id": v, "name": result[v]} for v in sorted(result)]}

if __name__ == "__main__":
    try:
        print(json.dumps(transform(json.loads(Path(sys.argv[1]).read_text()), sys.argv[2]), indent=2))
    except (ValueError, KeyError, TypeError, IndexError, OSError) as exc:
        sys.exit("invalid inventory: " + type(exc).__name__)
