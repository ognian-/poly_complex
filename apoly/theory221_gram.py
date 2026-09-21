#!/usr/bin/env python3
"""Exact join-Gram factorization, positivity controls, and determinant-class guard."""
from __future__ import annotations

import argparse
import json
import subprocess
from fractions import Fraction

from theory221_common import ROOT, finalize_panel, load, seal, write_json
from theory221_fuss_partition import canonical, even_noncrossing_partitions
from theory221_planar import cap, cup, rotate


def nc_join(left, right):
    """Join in the ambient noncrossing-partition lattice."""
    size = sum(map(len, left))
    parent = list(range(size))

    def find(point):
        while parent[point] != point:
            parent[point] = parent[parent[point]]; point = parent[point]
        return point

    def unite(a, b):
        a, b = find(a), find(b)
        if a != b:
            parent[b] = a

    for partition in (left, right):
        for block in partition:
            for point in block[1:]:
                unite(block[0], point)
    while True:
        blocks = {}
        for point in range(size):
            blocks.setdefault(find(point), set()).add(point)
        values = list(blocks.values()); collision = None
        for index, first in enumerate(values):
            for second in values[index + 1:]:
                if any(a < b < c < d or b < a < d < c
                       for a in first for c in first if a < c
                       for b in second for d in second if b < d):
                    collision = (next(iter(first)), next(iter(second))); break
            if collision:
                break
        if not collision:
            return canonical(values)
        unite(*collision)


def gram_exponents(n):
    family = even_noncrossing_partitions(n)
    return [[len(nc_join(left, right)) for right in family] for left in family]


def bareiss(matrix):
    """Fraction-free determinant over integers."""
    a = [list(map(int, row)) for row in matrix]
    size = len(a)
    if not size:
        return 1
    previous = 1; sign = 1
    for pivot in range(size - 1):
        if a[pivot][pivot] == 0:
            swap = next((row for row in range(pivot + 1, size) if a[row][pivot]), None)
            if swap is None:
                return 0
            a[pivot], a[swap] = a[swap], a[pivot]; sign *= -1
        value = a[pivot][pivot]
        for row in range(pivot + 1, size):
            for column in range(pivot + 1, size):
                numerator = a[row][column] * value - a[row][pivot] * a[pivot][column]
                if numerator % previous:
                    raise ArithmeticError("Bareiss division failed")
                a[row][column] = numerator // previous
        previous = value
        for row in range(pivot + 1, size):
            a[row][pivot] = 0
    return sign * a[-1][-1]


def ldlt_inertia(matrix):
    size = len(matrix)
    lower = [[Fraction(0) for _ in range(size)] for _ in range(size)]
    diagonal = []
    for row in range(size):
        for column in range(row):
            lower[row][column] = (matrix[row][column] -
                sum(lower[row][k] * lower[column][k] * diagonal[k]
                    for k in range(column))) / diagonal[column]
        value = matrix[row][row] - sum(lower[row][k] ** 2 * diagonal[k]
                                       for k in range(row))
        if value == 0:
            return None
        diagonal.append(value); lower[row][row] = 1
    return {"positive": sum(value > 0 for value in diagonal),
            "negative": sum(value < 0 for value in diagonal),
            "zero": 0,
            "minimum_pivot": str(min(diagonal)), "maximum_pivot": str(max(diagonal))}


def sage_factors(exponent_matrices):
    source = f'''import json\nmatrices={json.dumps(exponent_matrices)}\nR=PolynomialRing(QQ,"x");x=R.gen()\nout=[]\nfor key in sorted(matrices,key=int):\n M=matrix(R,[[x**e for e in row] for row in matrices[key]])\n out.append([int(key),len(M.rows()),str(factor(M.det()))])\nprint(json.dumps(out))\n'''
    answer = subprocess.run(("sage", "-c", "exec(open('/dev/stdin').read())"),
                            input=source, text=True, capture_output=True, check=True, timeout=300)
    return json.loads(answer.stdout.strip().splitlines()[-1])


def factor_value(n, x):
    if n == 1:
        return x
    if n == 2:
        return x ** 3 * (x - 1) ** 2
    if n == 3:
        return x ** 12 * (x - 1) ** 14 * (x - 2) ** 2
    if n == 4:
        return x ** 55 * (x - 1) ** 90 * (x - 2) ** 16 * (x * x - 5 * x + 5) ** 2
    raise ValueError(n)


def signed_cap_matrix(n, loop_parameter=4):
    source = even_noncrossing_partitions(n)
    target = even_noncrossing_partitions(n - 1)
    index = {partition: row for row, partition in enumerate(target)}
    matrix = [[0 for _ in source] for _ in target]
    for column, partition in enumerate(source):
        for slot in range(2 * n - 1):
            lowered, loops = cap(partition, slot)
            matrix[index[lowered]][column] += (-1) ** slot * loop_parameter ** loops
    return matrix


def multiply(left, right):
    return [[sum(left[row][k] * right[k][column] for k in range(len(right)))
             for column in range(len(right[0]))] for row in range(len(left))]


def build(write=False):
    parent = load("theory221-planar.json")
    exponent_matrices = {str(n): gram_exponents(n) for n in range(1, 5)}
    factors = sage_factors(exponent_matrices)
    expected_factors = [
        [1, 1, "x"],
        [2, 3, "(x - 1)^2 * x^3"],
        [3, 12, "(x - 2)^2 * x^12 * (x - 1)^14"],
        [4, 55, "(x - 2)^16 * x^55 * (x - 1)^90 * (x^2 - 5*x + 5)^2"],
    ]
    determinant_checks = []
    for n in range(1, 5):
        exponents = exponent_matrices[str(n)]
        for value in (3, 4, 5):
            determinant_checks.append({"n": n, "x": value,
                "bareiss": bareiss([[value ** exponent for exponent in row] for row in exponents]),
                "factor": factor_value(n, value)})
    inertia = {}
    for value in (3, 4, 5):
        exponents = exponent_matrices["4"]
        inertia[str(value)] = ldlt_inertia(
            [[Fraction(value ** exponent) for exponent in row] for row in exponents])

    join_closure_defects = []
    semilattice_failures = []
    for n in range(1, 6):
        family = even_noncrossing_partitions(n)
        for left in family:
            for right in family:
                joined = nc_join(left, right)
                if any(len(block) % 2 for block in joined):
                    join_closure_defects.append({"n": n, "left": left, "right": right,
                                                 "ambient_join": joined})
                if nc_join(left, right) != nc_join(right, left) or nc_join(left, left) != left:
                    semilattice_failures.append((n, left, right, "commutative-or-idempotent"))
    for n in range(1, 5):
        family = even_noncrossing_partitions(n)
        for first in family:
            for second in family:
                for third in family:
                    if nc_join(nc_join(first, second), third) != nc_join(first, nc_join(second, third)):
                        semilattice_failures.append((n, first, second, third, "associative"))
    trace_checks = 0; trace_failures = []
    for n in range(1, 5):
        family = even_noncrossing_partitions(n)
        for left in family:
            for right in family:
                blocks = len(nc_join(left, right))
                for shift in range(2 * n):
                    trace_checks += 1
                    if len(nc_join(rotate(left, shift), rotate(right, shift))) != blocks:
                        trace_failures.append((n, left, right, shift))
                for slot in range(2 * n + 1):
                    trace_checks += 1
                    if len(nc_join(cup(left, slot), cup(right, slot))) != blocks + 1:
                        trace_failures.append((n, left, right, slot, "cup"))

    chain_defects = []
    for n in range(2, 6):
        composite = multiply(signed_cap_matrix(n - 1), signed_cap_matrix(n))
        nonzero = [(row, column, value) for row, values in enumerate(composite)
                   for column, value in enumerate(values) if value]
        chain_defects.append({"n": n, "nonzero_entries": len(nonzero),
                              "first_witness": nonzero[0] if nonzero else None})
    result = seal({
        "schema": "Theory221-Fuss-partition-join-Gram-v1",
        "parent": parent["digest"],
        "Gram": "G_n(x)[P,Q]=x^(number of blocks of the ambient noncrossing join P vee Q)",
        "symbolic_determinants": factors,
        "expected_symbolic_determinants": expected_factors,
        "independent_integer_evaluations": determinant_checks,
        "degree_four_wall": {
            "new_factor": "x^2-5x+5",
            "roots": ["(5-sqrt(5))/2", "(5+sqrt(5))/2"],
            "multiplicity_in_determinant": 2,
            "x3_inertia": inertia["3"], "x4_inertia": inertia["4"],
            "statement": "the 55-dimensional form is indefinite at x=3 and positive definite at x=4",
        },
        "rotation_and_cup_Gram_law": {
            "checks": trace_checks, "failures": trace_failures,
            "law": "simultaneous rotation fixes G; simultaneous cup multiplies G by x",
        },
        "bounded_join_semilattice": {
            "closed_in_even_carrier_through_n5": not join_closure_defects,
            "pair_checks_through_n5": sum(len(even_noncrossing_partitions(n)) ** 2 for n in range(1, 6)),
            "associativity_bound": 4,
            "defect_count": len(join_closure_defects) + len(semilattice_failures),
            "first_defect": join_closure_defects[0] if join_closure_defects else None,
            "meaning": "the ambient NC join restricts to a finite exact join semilattice through n=5; an all-degree proof remains open",
        },
        "degreewise_L2_attempt": {
            "candidate": "alternating sum of all adjacent caps at loop parameter four",
            "composite_defects": chain_defects,
            "status": "rejected as a chain complex",
            "consequence": "positive degreewise Gram determinants do not yet define L2 torsion",
        },
        "Fuss_L2_adjacency": {
            "existing_atom": "1/sqrt(5) for the source-scoped Bisch-Jones (4,4) control",
            "new_arithmetic": "discriminant 5 in the exact degree-four Gram factor",
            "status": "arithmetic bridge candidate only",
            "missing": "native standard-invariant comparison map carrying trace and differential",
        },
        "authority": "Sage exact polynomial determinants plus independent Bareiss and rational LDL controls",
        "automatic_promotions": 0,
    })
    checks = {
        "four_symbolic_factors_exact": factors == expected_factors,
        "all_integer_determinants_reconstructed": all(row["bareiss"] == row["factor"]
                                                        for row in determinant_checks),
        "degree_four_x3_indefinite": inertia["3"]["negative"] == 2,
        "degree_four_x4_positive": inertia["4"] == {"positive": 55, "negative": 0,
            "zero": 0, "minimum_pivot": "4", "maximum_pivot": "108"},
        "Gram_naturality_exact": trace_checks > 10000 and not trace_failures,
        "bounded_join_semilattice_exact": not join_closure_defects and not semilattice_failures,
        "naive_L2_chain_rejected": all(row["nonzero_entries"] for row in chain_defects),
        "Fuss_atom_not_identified": result["Fuss_L2_adjacency"]["status"].endswith("only"),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory221-Fuss-Gram-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory221-gram.json", result)
        write_json(ROOT / "theory221-gram-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "determinants": result["symbolic_determinants"],
                      "wall": result["degree_four_wall"],
                      "join_defects": result["bounded_join_semilattice"]["defect_count"],
                      "chain_defects": result["degreewise_L2_attempt"]["composite_defects"]}, indent=2))
    if panel["failures"]:
        print({key: value for key, value in panel["checks"].items() if not value})
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
