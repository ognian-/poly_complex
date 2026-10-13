"""Bounded input adapter for the frozen original-law tail calculator.

This changes input validation only. It neither samples nor promotes a result.
"""
import argparse
import importlib.util
import json
from pathlib import Path
import re

SCHEMA = "Theory401OriginalThorinTailRequest-v1"
MAX_BYTES = 2048


def pairs(items):
    out = {}
    for key, value in items:
        if key in out:
            raise ValueError("Duplicate JSON key")
        out[key] = value
    return out


def reject(reason):
    return {"schema": "Theory401OriginalThorinTailResponse-v1",
            "status": "guard-rejected", "reason": reason,
            "automatic_promotions": 0, "native_ports": 0}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    args = parser.parse_args()
    try:
        with open(args.input, "rb") as stream:
            raw = stream.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            raise ValueError("Request exceeds 2048 bytes")
        req = json.loads(raw, object_pairs_hook=pairs,
                         parse_constant=lambda _: (_ for _ in ()).throw(ValueError("Nonfinite JSON")))
        if type(req) is not dict or set(req) != {"schema", "terms", "threshold", "laplace_cap"}:
            raise ValueError("Exact schema, terms, threshold and laplace_cap fields required")
        if req["schema"] != SCHEMA:
            raise ValueError("Unknown request schema")
        if type(req["terms"]) is not int or not 1 <= req["terms"] <= 4096:
            raise ValueError("Terms must be an integer in 1..4096")
        for key in ("threshold", "laplace_cap"):
            value = req[key]
            if type(value) is not str or len(value) > 100 or re.fullmatch(r"-?[0-9]+(?:/[0-9]+)?", value) is None:
                raise ValueError("Bounded literal integer or rational string required")
            if "/" in value and int(value.split("/")[1]) == 0:
                raise ValueError("Zero denominator")
        source = Path(__file__).resolve().parents[1] / "analytic/perpetuity_v1.py"
        spec = importlib.util.spec_from_file_location("theory401_perpetuity", source)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        result = module.check({key: req[key] for key in ("terms", "threshold", "laplace_cap")})
        result.update(schema="Theory401OriginalThorinTailResponse-v1", status="checked",
                      authority="Certified finite truncation error bounds for the written original-law perpetuity; no sampler or native construction.")
    except (ValueError, TypeError, KeyError, UnicodeError, ArithmeticError) as exc:
        result = reject(str(exc))
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
