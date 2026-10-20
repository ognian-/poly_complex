#!/usr/bin/env python3
"""Strict JSON front end for the bounded polarization/theta adapter."""
import argparse
import json
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from polarization_theta_adapter_v1 import polarization, theta_representation


def strict_pairs(pairs):
    d = {}
    for k, v in pairs:
        if k in d:
            raise ValueError("Duplicate JSON key: " + k)
        d[k] = v
    return d


def check(request):
    if type(request) is not dict:
        raise ValueError("Request must be a JSON object.")
    fields = {"a", "cyclic_order", "kernel_second", "mode"}
    if set(request) != fields:
        raise ValueError("Exactly a, cyclic_order, kernel_second, mode are required.")
    a, n, k, mode = (request[x] for x in ("a", "cyclic_order", "kernel_second", "mode"))
    if type(a) is not str or len(a) > 64 or not re.fullmatch(r"[+-]?[0-9]+(?:/[1-9][0-9]*)?", a):
        raise ValueError("a must be a bounded exact rational string.")
    if type(n) is not int or n != 3:
        raise ValueError("cyclic_order must be the integer 3.")
    if type(k) is not int or k not in (1, 2):
        raise ValueError("kernel_second must be the integer 1 or 2.")
    if type(mode) is not str or mode not in ("polarization", "theta"):
        raise ValueError("mode must be polarization or theta.")
    result = {"polarization": polarization(a, n=n, kernel_second=k)}
    if mode == "theta":
        result["theta_representation"] = theta_representation()
    return {"schema": "Theory441PolarizationServiceResult-v1",
            "status": "finite-check-passed", "request": request, "result": result,
            "authority": "exact finite rational arithmetic and representation identities",
            "automatic_promotions": 0, "native_composition": False,
            "certifies_isogeny_or_Hom_guard": False,
            "certifies_analytic_quartic_or_algebraic_coordinate_map": False,
            "source_scope": ["alg-geom/9712025v2 Theorem1.2 and §3",
                             "alg-geom/9712026v2 §1"]}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    args = parser.parse_args()
    try:
        raw = sys.stdin.buffer.read(16385) if args.input == "-" else Path(args.input).read_bytes()
        if len(raw) > 16384:
            raise ValueError("Request exceeds 16KiB.")
        request = json.loads(raw, object_pairs_hook=strict_pairs,
                             parse_constant=lambda x: (_ for _ in ()).throw(ValueError("Nonfinite JSON value.")))
        out = check(request)
        print(json.dumps(out, indent=2, sort_keys=True))
        return 0
    except (ValueError, TypeError, OSError, ZeroDivisionError) as exc:
        print(json.dumps({"schema": "Theory441PolarizationServiceResult-v1",
                          "status": "rejected", "reason": str(exc),
                          "automatic_promotions": 0}, sort_keys=True))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
