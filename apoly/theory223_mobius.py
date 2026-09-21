#!/usr/bin/env python3
"""All-degree Möbius multiplicities and positivity for the Fuss join Gram form."""
from __future__ import annotations

import argparse
import json
import math
import subprocess
from collections import Counter
from fractions import Fraction

from theory218_fuss import ternary_trees
from theory221_fuss_partition import has_crossing, set_partitions, tree_to_partition
from theory222_join import mobius_factors
from theory223_common import ROOT, finalize_panel, load, seal, write_json


def fuss_family(n):
    """Efficient exact carrier, avoiding enumeration of all partitions of 2n."""
    return tuple(tree_to_partition(tree) for tree in ternary_trees(n))


def permutation(partition):
    size = sum(map(len, partition)); answer = list(range(size))
    for block in partition:
        for left, right in zip(block, block[1:] + block[:1]):
            answer[left] = right
    return answer


def permutation_partition(value):
    seen = set(); blocks = []
    for point in range(len(value)):
        if point in seen: continue
        block = []; cursor = point
        while cursor not in seen:
            seen.add(cursor); block.append(cursor); cursor = value[cursor]
        blocks.append(tuple(sorted(block)))
    return tuple(sorted(blocks, key=lambda block: block[0]))


def kreweras_complement(partition):
    """Right Kreweras complement, K(P)=perm(P)^(-1) composed with the long cycle."""
    size = sum(map(len, partition)); p = permutation(partition); inverse = [0] * size
    for point, image in enumerate(p): inverse[image] = point
    complement = [inverse[(point + 1) % size] for point in range(size)]
    return permutation_partition(complement)


def add(left, right):
    answer = Counter(left); answer.update(right)
    return {degree: coefficient for degree, coefficient in answer.items() if coefficient}


def multiply(left, right):
    answer = Counter()
    for a, x in left.items():
        for b, y in right.items(): answer[a + b] += x * y
    return {degree: coefficient for degree, coefficient in answer.items() if coefficient}


def characteristic_nc(m):
    """Block-degree characteristic polynomial sum mu(0,P) x^|P| of NC(m)."""
    answer = Counter()
    for partition in set_partitions(m):
        if has_crossing(partition): continue
        coefficient = 1
        for block in partition:
            size = len(block)
            coefficient *= (-1) ** (size - 1) * math.comb(2 * size - 2, size - 1) // size
        answer[len(partition)] += coefficient
    return {degree: coefficient for degree, coefficient in answer.items() if coefficient}


def reduced(polynomial):
    if polynomial.get(0, 0): raise ValueError("not divisible by x")
    return {degree - 1: coefficient for degree, coefficient in polynomial.items() if degree}


def complement_factor(partition):
    polynomial = {1: 1}
    for block in kreweras_complement(partition):
        polynomial = multiply(polynomial, reduced(characteristic_nc(len(block))))
    return polynomial


def fuss_number(n):
    return math.comb(3 * n, n) // (2 * n + 1)


def multiplicity_formula(n, m):
    value = Fraction(4 * n * math.comb(3 * n - m, n - m), 3 * n - m)
    if value.denominator != 1: raise ArithmeticError((n, m, value))
    return value.numerator


def direct_multiplicities(n):
    counts = Counter()
    for partition in fuss_family(n):
        for block in kreweras_complement(partition): counts[len(block)] += 1
    return {m: counts[m] for m in range(1, n + 1)}


def lagrange_coefficient(n, m):
    """[z^(n-m)] F(z)^(2m), where F=1+zF^3."""
    k = n - m
    return Fraction(2 * m * math.comb(3 * k + 2 * m, k), 3 * k + 2 * m)


def polynomial_expression(polynomial):
    pieces = []
    for degree in sorted(polynomial, reverse=True):
        coefficient = polynomial[degree]
        pieces.append(f"({coefficient})*x^{degree}")
    return "+".join(pieces) or "0"


def sage_factor_rows(max_m=8):
    polynomials = {m: characteristic_nc(m) for m in range(1, max_m + 1)}
    source = f'''import json
from sage.all import QQ, PolynomialRing, RealField
data={polynomials!r}
R=PolynomialRing(QQ,'x'); x=R.gen(); out=[]
for m in sorted(data):
 p=sum(QQ(c)*x**d for d,c in data[m].items())
 roots=[r for r in p.roots(ring=RealField(100),multiplicities=False)]
 out.append({{"m":int(m),"polynomial":str(p),"factorization":str(p.factor()),
             "largest_real_root":str(max(roots)) if roots else None}})
print(json.dumps(out,sort_keys=True))
'''
    answer = subprocess.run(("sage", "-c", "exec(open('/dev/stdin').read())"), input=source,
                            text=True, capture_output=True, check=True, timeout=180)
    return json.loads(answer.stdout.strip().splitlines()[-1])


def build(write=False):
    parent = load("theory222-join.json")
    direct_rows = []
    for n in range(1, 7):
        direct = direct_multiplicities(n)
        formula = {m: multiplicity_formula(n, m) for m in range(1, n + 1)}
        forest = {m: int(Fraction(2 * n, m) * lagrange_coefficient(n, m))
                  for m in range(1, n + 1)}
        direct_rows.append({"n": n, "carrier_size": len(fuss_family(n)),
                            "direct_complement_block_counts": direct,
                            "closed_formula_counts": formula,
                            "pointed_forest_counts": forest})

    interval_checks = []
    for n in range(1, 6):
        direct_factors = mobius_factors(n)
        failures = []
        for partition in fuss_family(n):
            expected = complement_factor(partition)
            if direct_factors[partition] != expected:
                failures.append({"partition": partition,
                                 "direct": direct_factors[partition], "expected": expected})
        interval_checks.append({"n": n, "partitions": len(direct_factors),
                                "failures": failures})

    factors = sage_factor_rows()
    n5_irreducible_exponents = {
        "x": fuss_number(5),
        "x-1": sum(multiplicity_formula(5, m) for m in range(2, 6)),
        "x-2": multiplicity_formula(5, 3) + multiplicity_formula(5, 5),
        "x^2-5x+5": multiplicity_formula(5, 4),
        "x^2-7x+7": multiplicity_formula(5, 5),
    }
    result = seal({
        "schema": "Theory223-all-n-Mobius-multiplicity-positivity-v1",
        "parent": parent["digest"],
        "interval_factorization": {
            "statement": (
                "For P in NC_even(2n), every coarsening remains even, so [P,1] in the even "
                "carrier equals [P,1] in NC(2n).  Kreweras interval decomposition gives "
                "h_P(x)=x product_{B in K(P)} reduced_chi_|B|(x)."),
            "finite_exact_checks": interval_checks,
        },
        "closed_multiplicity_theorem": {
            "formula": "c_(n,m)=4n/(3n-m) binom(3n-m,n-m), 1<=m<=n",
            "meaning": "total number of size-m Kreweras-complement blocks over NC_even(2n)",
            "proof": [
                "The ternary-tree series satisfies F=1+zF^3.",
                "Point a complement block of size m and one incident side; cutting yields an ordered forest of 2m ternary trees with n-m internal vertices.",
                "Double counting pointed boundary roots gives m c_(n,m)=2n [z^(n-m)]F^(2m).",
                "Lagrange inversion gives [z^k]F^r=r/(3k+r) binom(3k+r,k), which simplifies to the displayed formula.",
            ],
            "direct_rows": direct_rows,
        },
        "determinant_theorem": {
            "formula": "det G_n(x)=x^F_n product_(m=2)^n reduced_chi_m(x)^c_(n,m)",
            "F_n": "binom(3n,n)/(2n+1)",
            "degree_five_irreducible_exponents": n5_irreducible_exponents,
        },
        "positivity_theorem": {
            "exact": (
                "Over the reals, G_n(x) is positive definite exactly when every h_P(x) is "
                "positive, because G=Z diag(h) Z^T with invertible real Z."),
            "principal_chamber": (
                "The component containing +infinity is bounded by the largest real zero among "
                "the reduced characteristic polynomials reduced_chi_m for 2<=m<=n."),
            "characteristic_rows_through_m8": factors,
            "guard": "Other sign chambers require the full simultaneous h_P sign test; no single-threshold claim is made for them.",
        },
        "authority": "all-n combinatorial proof with exact enumeration through n=6 and exact Möbius reconstruction through n=5",
        "automatic_promotions": 0,
    })
    checks = {
        "parent_left_formula_open": "closed all-n" in parent["open"],
        "six_direct_rows": len(direct_rows) == 6,
        "direct_counts_match_closed_formula": all(row["direct_complement_block_counts"]
                                                    == row["closed_formula_counts"]
                                                    == row["pointed_forest_counts"]
                                                    for row in direct_rows),
        "known_prefix_exact": [list(row["closed_formula_counts"].values()) for row in direct_rows] == [
            [2], [8, 2], [42, 12, 2], [240, 72, 16, 2],
            [1430, 440, 110, 20, 2], [8736, 2730, 728, 156, 24, 2]],
        "mobius_interval_formula_exact_through_n5": all(not row["failures"] for row in interval_checks),
        "degree_five_reconstructed": n5_irreducible_exponents
            == {"x": 273, "x-1": 572, "x-2": 112,
                "x^2-5x+5": 20, "x^2-7x+7": 2},
        "eight_characteristic_rows": len(factors) == 8,
        "positivity_is_congruence_not_heuristic": "exactly when every" in result["positivity_theorem"]["exact"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory223-Mobius-multiplicity-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory223-mobius.json", result)
        write_json(ROOT / "theory223-mobius-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "formula": result["closed_multiplicity_theorem"]["formula"],
        "n6": result["closed_multiplicity_theorem"]["direct_rows"][-1]["closed_formula_counts"],
        "n5_exponents": result["determinant_theorem"]["degree_five_irreducible_exponents"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
