#!/usr/bin/env python3
"""Schema-bearing service front end; v1 remains frozen evidence."""
import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from polarization_service_v1 import check as check_v1, strict_pairs

REQUEST_SCHEMA = "Theory441PolarizationRequest-v1"


def check(request):
    fields = {"schema", "a", "cyclic_order", "kernel_second", "mode"}
    if type(request) is not dict or set(request) != fields:
        raise ValueError("Exactly schema, a, cyclic_order, kernel_second, mode are required.")
    if type(request["schema"]) is not str or request["schema"] != REQUEST_SCHEMA:
        raise ValueError("Wrong polarization request schema.")
    out = check_v1({k: request[k] for k in fields if k != "schema"})
    out["request"] = request
    out["service_revision"] = 2
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    args = parser.parse_args()
    try:
        if args.input == "-":
            raw = sys.stdin.buffer.read(16385)
        else:
            p = Path(args.input)
            if p.stat().st_size > 16384:
                raise ValueError("Request exceeds 16KiB.")
            raw = p.read_bytes()
        if len(raw) > 16384:
            raise ValueError("Request exceeds 16KiB.")
        request = json.loads(raw, object_pairs_hook=strict_pairs,
                             parse_constant=lambda x: (_ for _ in ()).throw(ValueError("Nonfinite JSON value.")))
        print(json.dumps(check(request), indent=2, sort_keys=True))
        return 0
    except (ValueError, TypeError, OSError, ZeroDivisionError) as exc:
        print(json.dumps({"schema": "Theory441PolarizationServiceResult-v1",
                          "service_revision": 2, "status": "rejected",
                          "reason": str(exc), "automatic_promotions": 0}, sort_keys=True))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
