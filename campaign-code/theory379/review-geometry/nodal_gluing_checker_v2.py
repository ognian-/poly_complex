#!/usr/bin/env python3
"""Strict typed entry point for the sealed exact nodal quotient implementation."""
import argparse
import hashlib
import json
import pathlib
import runpy
import sys

DEPENDENCY = pathlib.Path(__file__).resolve().parents[1] / "geometry/nodal_gluing_checker_v1.py"
DEPENDENCY_SHA256 = "6d6fdf319baefb22c644eb933cc5856f75aaf58b434238013a4d6173840200d3"
if hashlib.sha256(DEPENDENCY.read_bytes()).hexdigest() != DEPENDENCY_SHA256:
    raise RuntimeError("sealed nodal implementation dependency changed")
_solve = runpy.run_path(str(DEPENDENCY))["solve"]

def solve(d):
    if type(d) is not dict:
        raise ValueError("input must be a JSON object")
    for field in ("vertex_genera", "edges", "gluing", "spanning_tree"):
        if field not in d or type(d[field]) is not list:
            raise ValueError(field + " must be a JSON array")
    return _solve(d)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    args = parser.parse_args()
    try:
        with open(args.input, "rb") as handle:
            raw = handle.read(1000001)
        if len(raw) > 1000000:
            raise ValueError("input budget")
        result = solve(json.loads(raw))
    except (ValueError, TypeError, KeyError, IndexError, ZeroDivisionError) as error:
        result = dict(status="guard-rejected", reason=str(error), automatic_promotions=0)
    print(json.dumps(result, sort_keys=True))
    return 0 if result["status"] == "checked" else 2

if __name__ == "__main__":
    sys.exit(main())
