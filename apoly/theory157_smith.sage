#!/usr/bin/env sage
"""Reconstruct integral candidate-quotient Smith profiles for Theory 157."""
import argparse
import json
import os
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(os.environ.get("THEORY157_ROOT", "/home/ogi-agent/github/poly_complex")).resolve()
sys.path.insert(0, str(ROOT / "apoly"))

from theory156_fano_quiver import chow_data, compositions


def relation_matrix(q, m, degree):
    q, m, degree = int(q), int(m), int(degree)
    data = chow_data(q, m)
    nvar = data["nvar"]
    basis = list(compositions(degree, nvar))
    index = {mon: i for i, mon in enumerate(basis)}
    rows = []
    for gen in data["generators"]:
        gd = sum(next(iter(gen)))
        if gd > degree:
            continue
        for exp in compositions(degree - gd, nvar):
            row = [0] * len(basis)
            for mon, coefficient in gen.items():
                coefficient = Fraction(coefficient)
                if coefficient.denominator != 1:
                    raise ValueError("nonintegral candidate relation")
                target = tuple(a + b for a, b in zip(mon, exp))
                row[index[target]] += coefficient.numerator
            rows.append(row)
    return matrix(ZZ, rows, sparse=True), int(len(basis))


def fixture(q, m):
    q, m = int(q), int(m)
    top = int(2 * q * m - q - 1)
    degrees = []
    for degree in range(top + 1):
        relations, monomials = relation_matrix(q, m, degree)
        rank = int(relations.rank())
        divisors = [int(abs(x)) for x in relations.elementary_divisors() if x]
        nonunit = [x for x in divisors if x != 1]
        degrees.append({"degree": int(degree), "monomials": int(monomials),
                        "relation_rows": int(relations.nrows()), "rank": rank,
                        "free_rank": int(monomials - rank),
                        "nonunit_invariant_factors": nonunit})
    return {"q": q, "m": m, "top_degree": top, "degrees": degrees,
            "torsion_free_candidate": not any(x["nonunit_invariant_factors"] for x in degrees)}


def grassmannian_fixture():
    """Weighted presentation Z[c1,c2]/(h3,h4), deg(c1,c2)=(1,2)."""
    generators = [({(3, 0): 1, (1, 1): -2}, 3),
                  ({(4, 0): 1, (2, 1): -3, (0, 2): 1}, 4)]
    degrees = []
    for degree in range(5):
        basis = [(a, b) for b in range(degree // 2 + 1)
                 for a in [degree - 2 * b]]
        index = {mon: i for i, mon in enumerate(basis)}
        rows = []
        for gen, gd in generators:
            if gd > degree:
                continue
            for b in range((degree - gd) // 2 + 1):
                multiplier = (degree - gd - 2 * b, b)
                row = [0] * len(basis)
                for mon, coefficient in gen.items():
                    target = (mon[0] + multiplier[0], mon[1] + multiplier[1])
                    row[index[target]] += coefficient
                rows.append(row)
        relations = matrix(ZZ, rows, ncols=len(basis), sparse=True)
        rank = int(relations.rank())
        divisors = [int(abs(x)) for x in relations.elementary_divisors() if x]
        degrees.append({"degree": int(degree), "monomials": int(len(basis)),
                        "relation_rows": int(relations.nrows()), "rank": rank,
                        "free_rank": int(len(basis) - rank),
                        "nonunit_invariant_factors": [x for x in divisors if x != 1]})
    return {"name": "Gr(2,4) Schubert presentation", "top_degree": int(4),
            "degrees": degrees,
            "torsion_free": not any(x["nonunit_invariant_factors"] for x in degrees)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="theory157-fano-smith.json")
    args = parser.parse_args()
    data = {"engine": "Sage exact Smith form over ZZ",
            "scope": "defined integral candidate presentation, not an integral Chow theorem",
            "fixtures": [fixture(1, 2), fixture(3, 1), fixture(5, 1), fixture(3, 2)],
            "grassmannian": grassmannian_fixture()}
    output = ROOT / args.output
    output.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    print(json.dumps({"output": str(output), "fixtures": len(data["fixtures"]),
                      "torsion_free": [x["torsion_free_candidate"] for x in data["fixtures"]]},
                     sort_keys=True))


main()
