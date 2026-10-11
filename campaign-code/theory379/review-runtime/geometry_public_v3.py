"""Typed public outputs around the two sealed geometry review entry points."""
import argparse
import hashlib
import json
from pathlib import Path
import runpy
import sys

CAMPAIGN = Path(__file__).resolve().parents[1]
DEPENDENCIES = {
    "gluing": ("review-geometry/nodal_gluing_checker_v2.py", "1831d0c8223d80caba223a884344babc69c87b5bce2edad42699c9c960b6fca7", "NodalGluingResult-v1"),
    "moment": ("review-geometry/toric_moment_checker_v2.py", "043f8b40481bdb2c9a096266b2aeff33268a3c85935ebaa85d28d6548b1441a8", "ToricMomentResult-v1"),
}


def solve(kind, data):
    name, digest, schema = DEPENDENCIES[kind]
    path = CAMPAIGN / name
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError("sealed geometry review dependency changed")
    result = runpy.run_path(str(path))["solve"](data)
    return dict(result, schema=schema)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kind", choices=sorted(DEPENDENCIES), required=True)
    parser.add_argument("--input", required=True)
    args = parser.parse_args()
    try:
        with open(args.input, "rb") as handle:
            raw = handle.read(1000001)
        if len(raw) > 1000000:
            raise ValueError("input byte budget")
        result = solve(args.kind, json.loads(raw))
    except (ValueError, TypeError, KeyError, IndexError, ZeroDivisionError) as error:
        result = dict(status="guard-rejected", reason=str(error), automatic_promotions=0)
    print(json.dumps(result, sort_keys=True))
    return 0 if result["status"] == "checked" else 2


if __name__ == "__main__":
    sys.exit(main())
