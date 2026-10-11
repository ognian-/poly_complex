"""Strict array boundary around the sealed fixed-partition Gamma calculation."""
import argparse
import hashlib
import json
from pathlib import Path
import runpy
import sys

DEPENDENCY = Path(__file__).resolve().parents[1] / "analytic/gamma_simplex_v1.py"
DEPENDENCY_SHA256 = "373d49a2774df9a1c33115986b2e1f720fc2ca8bc827568d2d3606e3e453140e"


def run(data):
    if hashlib.sha256(DEPENDENCY.read_bytes()).hexdigest() != DEPENDENCY_SHA256:
        raise ValueError("sealed Gamma simplex dependency changed")
    if type(data) is not dict:
        raise ValueError("input must be a JSON object")
    for field in ("masses", "shapes", "labels"):
        if type(data.get(field)) is not list:
            raise ValueError(field + " must be a JSON array")
    return runpy.run_path(str(DEPENDENCY))["run"](data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True)
    args = parser.parse_args()
    try:
        with open(args.input, "rb") as handle:
            raw = handle.read(1000001)
        if len(raw) > 1000000:
            raise ValueError("input byte budget")
        result = run(json.loads(raw))
    except (ValueError, TypeError, KeyError, ZeroDivisionError) as error:
        result = dict(status="guard-rejected", reason=str(error), automatic_promotions=0)
    print(json.dumps(result, default=str, sort_keys=True))
    return 0 if result["status"] == "checked" else 2


if __name__ == "__main__":
    sys.exit(main())
