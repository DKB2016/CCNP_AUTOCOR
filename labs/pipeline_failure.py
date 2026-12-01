"""Offline pipeline simulator; no network or third-party dependencies."""
import argparse
import json
import os
from pathlib import Path
import tempfile

STAGES = ("build", "prevalidation", "deploy", "post-validation")
SCENARIOS = ("good", "missing", "incompatible", "assertion", "drift")

def stage(name, scenario):
    intent = Path("intent.json")
    observed = Path("observed.json")
    if name == "build":
        if scenario == "missing":
            raise RuntimeError("simulated missing dependency")
        if scenario == "incompatible":
            raise RuntimeError("simulated incompatible dependency API")
        intent.write_text(json.dumps({"vlans": [0 if scenario == "assertion" else 10]}))
    elif name == "prevalidation":
        data = json.loads(intent.read_text())
        if not all(1 <= v <= 4094 for v in data["vlans"]):
            raise ValueError("VLAN outside valid range")
    elif name == "deploy":
        data = json.loads(intent.read_text())
        if scenario == "drift":
            data["vlans"] = [20]
        observed.write_text(json.dumps(data))
    elif name == "post-validation":
        if json.loads(intent.read_text()) != json.loads(observed.read_text()):
            raise ValueError("observed state differs from intent")
    print(f"{name}: PASS")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("scenario", choices=SCENARIOS)
    parser.add_argument("--stage", choices=STAGES)
    args = parser.parse_args()
    current = args.stage or "build"
    try:
        if args.stage:
            stage(current, args.scenario)
        else:
            original = os.getcwd()
            with tempfile.TemporaryDirectory() as directory:
                try:
                    os.chdir(directory)
                    for current in STAGES:
                        stage(current, args.scenario)
                finally:
                    os.chdir(original)
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"{current}: FAIL: {exc}")
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
