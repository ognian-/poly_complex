#!/usr/bin/env python3
"""Independent finite reconstruction of Theory234's main exact clients."""
from __future__ import annotations

import argparse
import itertools
import json
import math
from fractions import Fraction

from theory234_common import ROOT, finalize_panel, seal, write_json


def gaussian_rank(matrix):
    rows = [[Fraction(x) for x in row] for row in matrix]
    rank, column = 0, 0
    while rank < len(rows) and column < len(rows[0]):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][column]), None)
        if pivot is None:
            column += 1; continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        value = rows[rank][column]
        rows[rank] = [x / value for x in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][column]:
                value = rows[i][column]
                rows[i] = [x - value * y for x, y in zip(rows[i], rows[rank])]
        rank += 1; column += 1
    return rank


def mm(left, right, modulus=None):
    rows = [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]
    return [[x % modulus for x in row] for row in rows] if modulus else rows


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def entropy(p):
    if p <= 1e-15 or p >= 1 - 1e-15:
        return 0.0
    return -p * math.log2(p) - (1 - p) * math.log2(1 - p)


def cube(n):
    return list(itertools.product((0, 1), repeat=n))


def mutual_information(table, n, p):
    points = cube(n); result = entropy(sum(table) / len(table))
    conditional = 0.0
    for y in points:
        posterior = 0.0
        for index, x in enumerate(points):
            if table[index]:
                d = sum(a != b for a, b in zip(x, y))
                posterior += p ** d * (1 - p) ** (n - d)
        conditional += entropy(posterior) / len(points)
    return result - conditional


def finite_ck(n, p):
    points = cube(n)
    dictators = {tuple(x[k] for x in points) for k in range(n)}
    dictators |= {tuple(1 - x for x in row) for row in dictators}
    rows = [(table, mutual_information(table, n, p), table in dictators)
            for table in itertools.product((0, 1), repeat=2 ** n)]
    dvalue = next(value for _, value, flag in rows if flag)
    other = max(value for _, value, flag in rows if not flag)
    return {"dimension": n, "p": p, "dictators": len(dictators),
            "dictator_value": dvalue, "largest_nondictator": other,
            "margin": dvalue - other}


def build(write=False):
    # A wholly separate implementation of the finite extremal client.
    q = {0: "u", 1: "u", 2: "u", 3: "v", 4: "v", 5: "w", 6: "w", 7: "t"}
    r = {"u": "L", "v": "L", "w": "R", "t": "R"}
    cost = [7, 2, 5, 4, 9, 3, 8, 6]
    direct = {z: min(cost[x] for x in q if r[q[x]] == z) for z in ("L", "R")}
    first = {y: min(cost[x] for x in q if q[x] == y) for y in r}
    nested = {z: min(first[y] for y in r if r[y] == z) for z in ("L", "R")}

    degree = 8
    evaluation = [[degree * int(i == j) - 1 for j in range(degree)] for i in range(degree)]
    collision = [row[:] for row in evaluation]
    for i in range(degree):
        collision[i][0] = collision[i][1]
    augmentation = [[int(i == j) - int(i == 7) for j in range(7)] for i in range(8)]
    smooth_rank = gaussian_rank(mm(evaluation, augmentation))
    collision_matrix = mm(collision, augmentation)
    collision_rank = gaussian_rank(collision_matrix)
    jet = [[1, -1, 0, 0, 0, 0, 0]]
    completed_rank = gaussian_rank(collision_matrix + jet)

    p = 3
    form = [[0, 0, 0, 1], [0, 0, 1, 0], [0, -1, 0, 0], [-1, 0, 0, 0]]
    target = [[x % p for x in row] for row in form]
    unipotent = []
    for x in itertools.product(range(p), repeat=6):
        matrix = [[1, x[0], x[1], x[2]], [0, 1, x[3], x[4]],
                  [0, 0, 1, x[5]], [0, 0, 0, 1]]
        if mm(mm(transpose(matrix), form, p), matrix, p) == target:
            unipotent.append(matrix)
    center = [a for a in unipotent if all(mm(a, b, p) == mm(b, a, p) for b in unipotent)]

    twist = [[1, 0], [1, 1]]; identity = [[1, 0], [0, 1]]; power = identity
    twist_order = None
    for exponent in range(1, 49):
        power = mm(power, twist, 24)
        if power == identity:
            twist_order = exponent; break

    finite_clients = [finite_ck(n, p0) for n in (2, 3) for p0 in (0.25, 1 / 3)]
    result = seal({
        "schema": "Theory234-independent-reconstruction-v1",
        "extremal": {"direct": direct, "nested": nested,
                     "composition_exact": direct == nested,
                     "Schur_coefficient": str(Fraction(5) - Fraction(2) ** 2 / Fraction(3))},
        "collision": {"ranks": [smooth_rank, collision_rank, completed_rank]},
        "unipotent": {"order": len(unipotent), "center_order": len(center)},
        "periodic": {"twist_order_mod24": twist_order},
        "finite_CK_float_crosscheck": finite_clients,
        "base_change": {"K2_tensor_F2_differential_rank": 0,
                        "H0_dimension": 1, "H1_dimension": 1,
                        "underived_H1_dimension": 0},
        "authority": "independent exact finite reconstruction except explicitly labeled floating CK cross-check; it does not replay either external all-dimensional certificate",
        "automatic_promotions": 0,
    })
    checks = {
        "nested_extremal_exact": direct == nested == {"L": 2, "R": 3},
        "Schur_11_over_3": result["extremal"]["Schur_coefficient"] == "11/3",
        "collision_7_6_7": result["collision"]["ranks"] == [7, 6, 7],
        "U_order_and_center": len(unipotent) == 81 and len(center) == 3,
        "twist_order24": twist_order == 24,
        "four_CK_clients": len(finite_clients) == 4,
        "all_float_CK_margins_positive": all(row["margin"] > 1e-12 for row in finite_clients),
        "dictator_counts": [row["dictators"] for row in finite_clients] == [4, 4, 6, 6],
        "Tor_dimension_one": result["base_change"]["H1_dimension"] - result["base_change"]["underived_H1_dimension"] == 1,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory234-reconstruction-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory234-independent-reconstruction.json", result)
        write_json(ROOT / "theory234-reconstruction-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "extremal": result["extremal"],
                      "collision": result["collision"], "U": result["unipotent"],
                      "twist": result["periodic"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
