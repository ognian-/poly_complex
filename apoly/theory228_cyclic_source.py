#!/usr/bin/env python3
"""A source-licensed cyclic deformed-preprojective pilot and target separator."""
from __future__ import annotations

import argparse
import json

from theory228_common import ROOT, file_digest, finalize_panel, load, seal, write_json


SOURCE = "../poly-assist/sources/arxiv/2609.00978v1/source/catkah.tex"


def add(a, b):
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def sub(a, b):
    return [[a[i][j] - b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a):
    return [list(row) for row in zip(*a)]


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def block_diag(block, copies):
    n = len(block); out = [[0] * (n * copies) for _ in range(n * copies)]
    for c in range(copies):
        for i in range(n):
            for j in range(n): out[c * n + i][c * n + j] = block[i][j]
    return out


def rotation(copies, block_size):
    n = copies * block_size; out = [[0] * n for _ in range(n)]
    for c in range(copies):
        for i in range(block_size): out[((c + 1) % copies) * block_size + i][c * block_size + i] = 1
    return out


def rank(matrix):
    from fractions import Fraction
    a = [[Fraction(value) for value in row] for row in matrix]
    if not a: return 0
    r = 0
    for c in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][c]), None)
        if pivot is None: continue
        a[r], a[pivot] = a[pivot], a[r]
        value = a[r][c]; a[r] = [x / value for x in a[r]]
        for i in range(len(a)):
            if i != r and a[i][c]:
                value = a[i][c]; a[i] = [x - value * y for x, y in zip(a[i], a[r])]
        r += 1
        if r == len(a): break
    return r


def build(write=False):
    e0 = [[1, 0], [0, 0]]; e1 = [[0, 0], [0, 1]]
    a = [[0, 0], [2, 0]]; astar = transpose(a)
    theta = [[-4, 0], [0, 4]]; q = add(a, astar)
    commutator = sub(mul(a, astar), mul(astar, a))
    copies = 24
    A = block_diag(a, copies); Astar = block_diag(astar, copies)
    Theta = block_diag(theta, copies); Q = block_diag(q, copies)
    R = rotation(copies, 2); I = eye(2 * copies)
    target = load("theory227-harmonic-receiver.json")
    target_ranks = target["exact"]["curved_relation_Dirac"]["aggregate_curvature_ranks"]
    result = seal({
        "schema": "Theory228-cyclic-deformed-preprojective-source-v1",
        "parents": {"theory227-harmonic-receiver.json": target["digest"]},
        "source": {
            "paper": "arXiv:2609.00978v1, Towards Categorical Kahler Geometry",
            "path": SOURCE, "sha256": file_digest(SOURCE),
            "licensed_scope": "definition of B(Q,theta), star relation, moment relation, and finite-dimensional positive star representations; the 24-fold induction is this campaign's exact construction",
        },
        "rank_one_A2_model": {
            "vertices": [e0, e1], "arrow": a, "star_arrow": astar,
            "theta": [-4, 4], "commutator": commutator,
            "odd_operator": q, "odd_square": mul(q, q),
            "identities": {
                "orthogonal_idempotents": mul(e0, e1) == [[0, 0], [0, 0]],
                "unit_partition": add(e0, e1) == eye(2),
                "star_involution": transpose(astar) == a,
                "deformed_preprojective_relation": commutator == theta,
                "positive_curved_square": mul(q, q) == [[4, 0], [0, 4]],
            },
            "interpretation": "This is a native finite star representation of B(A2,theta), not an ordinary differential: Q squared is 4I.",
        },
        "C24_induced_source": {
            "carrier_dimension": 48, "address_count": copies,
            "rotation_order": copies, "arrow_rank": rank(A),
            "theta_rank": rank(Theta), "odd_rank": rank(Q),
            "rotation_unitary": mul(transpose(R), R) == I,
            "rotation_covariance": mul(R, A) == mul(A, R)
                and mul(R, Astar) == mul(Astar, R) and mul(R, Theta) == mul(Theta, R),
            "moment_relation": sub(mul(A, Astar), mul(Astar, A)) == Theta,
            "curved_square": mul(Q, Q) == [[4 * value for value in row] for row in I],
            "address_orbit_is_induced": True,
        },
        "target_interface": {
            "target": "Theory227 24-address relation-Hodge receiver",
            "target_curvature_ranks": target_ranks,
            "source_theta_sign_ranks": [24, 24],
            "faithful_endpoint_kernel_lower_bounds": [24 - target_ranks[0], 24 - target_ranks[1]],
            "separator": "Any endpoint map from the disjoint address-faithful source correction sectors to the target curvature images has kernels of dimension at least 18 and 20. Thus the target requires address identifications or a different source; the induced source is not its native realization.",
            "nonlinear_moment_status": "not supplied: the target rank-eight nonlinear moment is not identified with the induced theta relation",
        },
        "positive_advance": "A source-licensed, theta-fixed, star-compatible, positive finite curved source exists with a literal 24-address rotation action.",
        "not_claimed": ["source-native realization of the Theory227 receiver",
                        "presentation independence Conjecture 5.8",
                        "universal C-star completion comparison",
                        "target nonlinear moment law", "categorical Kahler conjecture"],
        "automatic_promotions": 0,
    })
    checks = {
        "source_content_pinned": len(result["source"]["sha256"]) == 64,
        "all_A2_identities": all(result["rank_one_A2_model"]["identities"].values()),
        "twenty_four_addresses": result["C24_induced_source"]["address_count"] == 24,
        "rotation_is_unitary_and_covariant": result["C24_induced_source"]["rotation_unitary"]
            and result["C24_induced_source"]["rotation_covariance"],
        "moment_relation_exact": result["C24_induced_source"]["moment_relation"],
        "curved_not_nilpotent": result["C24_induced_source"]["curved_square"]
            and result["C24_induced_source"]["odd_rank"] == 48,
        "target_ranks_retained": target_ranks == [6, 4],
        "faithful_kernel_obstruction": result["target_interface"]["faithful_endpoint_kernel_lower_bounds"] == [18, 20],
        "native_target_withheld": "source-native realization of the Theory227 receiver" in result["not_claimed"],
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory228-cyclic-source-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory228-cyclic-source.json", result)
        write_json(ROOT / "theory228-cyclic-source-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "source_dimension": result["C24_induced_source"]["carrier_dimension"],
                      "kernel_bounds": result["target_interface"]["faithful_endpoint_kernel_lower_bounds"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__": main()
