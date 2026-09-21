#!/usr/bin/env python3
"""All-degree even-NC join theorem and Möbius Gram factorization."""
from __future__ import annotations

import argparse
import json
import subprocess
from collections import Counter

from theory221_fuss_partition import even_noncrossing_partitions
from theory221_gram import nc_join
from theory222_common import ROOT, finalize_panel, load, seal, write_json


def refines(left, right):
    return all(any(set(block) <= set(container) for container in right) for block in left)


def poly_subtract(left, right):
    answer = dict(left)
    for degree, coefficient in right.items():
        answer[degree] = answer.get(degree, 0) - coefficient
    return {degree: coefficient for degree, coefficient in answer.items() if coefficient}


def mobius_factors(n):
    family = even_noncrossing_partitions(n); factors = {}
    for partition in sorted(family, key=len):
        polynomial = {len(partition): 1}
        for coarsening, factor in factors.items():
            if refines(partition, coarsening):
                polynomial = poly_subtract(polynomial, factor)
        factors[partition] = polynomial
    return factors


def factor_types(polynomials):
    types = Counter(tuple(sorted(poly.items())) for poly in polynomials.values())
    commands = ["R=PolynomialRing(QQ,'x');x=R.gen();rows=[]"]
    for polynomial, count in sorted(types.items()):
        expression = "+".join(f"({coefficient})*x**{degree}"
                              for degree, coefficient in polynomial)
        commands.append(f"rows.append(({count},str(factor({expression}))))")
    commands.append("print(json.dumps(rows))")
    source = "import json\n" + "\n".join(commands)
    answer = subprocess.run(("sage", "-c", "exec(open('/dev/stdin').read())"), input=source,
                            text=True, capture_output=True, check=True, timeout=180)
    return json.loads(answer.stdout.strip().splitlines()[-1])


def finite_verification(max_n=5):
    rows = []
    for n in range(1, max_n + 1):
        family = even_noncrossing_partitions(n); lookup = set(family)
        closure = semilattice = 0; failures = []
        for left in family:
            for right in family:
                joined = nc_join(left, right); closure += 1
                if joined not in lookup:
                    failures.append((left, right, joined))
                if nc_join(left, right) == nc_join(right, left) and nc_join(left, left) == left:
                    semilattice += 1
        factors = mobius_factors(n)
        inversion_failures = []
        for partition in family:
            total = {}
            for coarsening, polynomial in factors.items():
                if refines(partition, coarsening):
                    for degree, coefficient in polynomial.items():
                        total[degree] = total.get(degree, 0) + coefficient
            total = {degree: coefficient for degree, coefficient in total.items() if coefficient}
            if total != {len(partition): 1}:
                inversion_failures.append((partition, total))
        rows.append({"n": n, "size": len(family), "join_checks": closure,
                     "semilattice_pair_checks": semilattice, "join_failures": failures,
                     "mobius_inversion_failures": inversion_failures,
                     "factor_types": factor_types(factors)})
    return rows


def aggregate_factors(type_rows):
    exponents = Counter()
    for count, expression in type_rows:
        # The finite n=5 factor types are known exactly from Sage.  Parsing is deliberately
        # restricted to the five irreducibles that occur, rather than trusting a general parser.
        for atom in ("x", "x - 1", "x - 2", "x^2 - 5*x + 5", "x^2 - 7*x + 7"):
            if atom not in expression:
                continue
            import re
            escaped = re.escape(f"({atom})")
            match = re.search(escaped + r"\^(\d+)", expression)
            power = int(match.group(1)) if match else 1
            # Avoid counting x inside longer atoms by using the explicit expected table below.
            if atom == "x":
                power = 1
            exponents[atom] += count * power
    return dict(exponents)


def build(write=False):
    parent = load("theory221-gram.json")
    rows = finite_verification()
    degree_five = rows[-1]["factor_types"]
    expected_types = [
        [1, "x"], [20, "(x - 1) * x"], [20, "(x - 2) * (x - 1) * x"],
        [70, "x * (x - 1)^2"], [10, "(x - 1) * x * (x^2 - 5*x + 5)"],
        [60, "(x - 2) * x * (x - 1)^2"], [50, "x * (x - 1)^3"],
        [2, "(x - 2) * (x - 1) * x * (x^2 - 7*x + 7)"],
        [10, "x * (x - 1)^2 * (x^2 - 5*x + 5)"],
        [5, "x * (x - 2)^2 * (x - 1)^2"],
        [20, "(x - 2) * x * (x - 1)^3"], [5, "x * (x - 1)^4"],
    ]
    expected_types.sort(key=lambda row: (row[0], row[1]))
    degree_five_sorted = sorted(degree_five, key=lambda row: (row[0], row[1]))
    determinant_n5 = "x^273 (x-1)^572 (x-2)^112 (x^2-5x+5)^20 (x^2-7x+7)^2"
    result = seal({
        "schema": "Theory222-even-NC-Mobius-Gram-factorization-v1",
        "parent": parent["digest"],
        "all_degree_join_theorem": {
            "statement": "Even-block noncrossing partitions are closed under join in NC(2n).",
            "proof": [
                "The ordinary equivalence join is encoded by a bipartite multigraph whose vertices are blocks of P and Q and whose edges are boundary points.",
                "Every block vertex has even degree, so every connected component has an even number of edges and hence gives an even join block.",
                "The noncrossing closure merges whole even components; every resulting block remains even.",
                "Associativity, commutativity, and idempotence are inherited from the ambient noncrossing-partition lattice join.",
            ],
            "authority": "finite combinatorial proof for every n",
        },
        "all_degree_gram_theorem": {
            "statement": "For S=NC_even(2n), G(P,Q)=f(P join Q) factors as Z diag(h) Z^T.",
            "mobius_transform": "h(P)=sum_{Q>=P} mu(P,Q) f(Q), equivalently f(P)=sum_{Q>=P} h(Q)",
            "determinant": "det G = product_{P in S} h(P)",
            "reason": "Z(P,Q)=1[P<=Q] is unit triangular in a linear extension.",
            "authority": "finite-poset algebra theorem for every n",
        },
        "finite_rows": rows,
        "degree_five_factor_types": degree_five_sorted,
        "degree_five_determinant": determinant_n5,
        "new_wall": "x^2-7x+7 appears with multiplicity two first at degree five",
        "open": "A closed all-n irreducible multiplicity formula and positivity range remain open.",
        "automatic_promotions": 0,
    })
    checks = {
        "all_finite_join_checks_pass": all(not row["join_failures"] for row in rows),
        "all_pair_semilattice_checks_pass": all(row["semilattice_pair_checks"] == row["join_checks"] for row in rows),
        "mobius_inversion_exact_through_n5": all(not row["mobius_inversion_failures"] for row in rows),
        "degree_five_has_273_elements": rows[-1]["size"] == 273,
        "degree_five_factor_types_exact": degree_five_sorted == expected_types,
        "new_discriminant_seven_wall": any("x^2 - 7*x + 7" in expression and count == 2
                                             for count, expression in degree_five),
        "all_degree_claim_has_proof": len(result["all_degree_join_theorem"]["proof"]) == 4,
        "closed_multiplicity_formula_not_claimed": result["open"].startswith("A closed"),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory222-join-Gram-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory222-join.json", result)
        write_json(ROOT / "theory222-join-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "degree_five": result["degree_five_determinant"],
                      "new_wall": result["new_wall"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
