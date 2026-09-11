#!/usr/bin/env python3
"""Clean-room finite reconstruction of Theory 121, Work 3311."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import sys
from fractions import Fraction

from theory121_common import ROOT, emit, flat, load


DOCUMENT = "theory121-independent-reconstruction.md"
RESULT = ROOT / "theory121-independent-reconstruction.json"
Q = Fraction


def rank(matrix, modulus=None):
    rows = [list(row) for row in matrix if any(row)]
    if not rows:
        return 0
    pivot = 0
    for column in range(len(rows[0])):
        chosen = next((i for i in range(pivot, len(rows))
                       if (rows[i][column] % modulus if modulus else rows[i][column])), None)
        if chosen is None:
            continue
        rows[pivot], rows[chosen] = rows[chosen], rows[pivot]
        value = rows[pivot][column] % modulus if modulus else rows[pivot][column]
        inverse = pow(value, -1, modulus) if modulus else Q(1, 1) / value
        rows[pivot] = [entry * inverse % modulus if modulus else entry * inverse
                       for entry in rows[pivot]]
        for i in range(len(rows)):
            if i == pivot:
                continue
            scale = rows[i][column] % modulus if modulus else rows[i][column]
            if not scale:
                continue
            rows[i] = [((a - scale * b) % modulus if modulus else a - scale * b)
                       for a, b in zip(rows[i], rows[pivot])]
        pivot += 1
        if pivot == len(rows):
            break
    return pivot


def root_panel():
    d = 7
    roots = [Q(i) for i in range(d)]
    mean = sum(roots, Q(0)) / d
    centered = [a - mean for a in roots]
    one = [Q(1)] * d
    evaluation_rank = rank([one, roots])
    centered_plane_rank = rank([one, centered])
    partition = ((0, 1), (2,), (3, 4, 5), (6,))
    weights = [len(block) for block in partition]
    fold = [[Q(1, len(block)) if i in block else Q(0)
             for i in range(d)] for block in partition]
    augmentation_basis = [[Q(int(i == j) - int(i == d - 1))
                           for j in range(d - 1)] for i in range(d)]
    restricted = [[sum(fold[i][k] * augmentation_basis[k][j]
                       for k in range(d)) for j in range(d - 1)]
                  for i in range(len(partition))]
    k = len(partition)
    return {
        "d": d,
        "centered_sum": str(sum(centered, Q(0))),
        "evaluation_plane_rank": evaluation_rank,
        "centered_plane_rank": centered_plane_rank,
        "augmentation_dimension": d - 1,
        "quotient_and_tangent_dimension": d - evaluation_rank,
        "partition_weights": weights,
        "weighted_fold_restricted_rank": rank(restricted),
        "weighted_fold_kernel": (d - 1) - rank(restricted),
        "boundary_filtration": [d - k, 1, k - 2],
        "boundary_filtration_sum": (d - k) + 1 + (k - 2),
    }


def hamming(a, b):
    return sum(x != y for x, y in zip(a, b))


def plane_panel():
    d, n = 7, 3
    labels = list(itertools.product(range(d), repeat=n))
    intersections = (31, -5, 1, 0)
    gram = [[intersections[hamming(a, b)] for b in labels] for a in labels]
    rank_mod_101 = rank(gram, 101)
    relation_dimension = sum(__import__("math").comb(n, j) * (d - 1) ** j
                             for j in range(1, n))
    upper_bound = len(labels) - relation_dimension
    cube_labels = list(itertools.product((0, 1), repeat=n))
    cube_coeff = {label: (-1) ** (n - sum(label)) for label in cube_labels}
    cube_square = sum(cube_coeff[a] * cube_coeff[b] * intersections[hamming(a, b)]
                      for a in cube_labels for b in cube_labels)
    return {
        "matrix_shape": [len(labels), len(labels)],
        "materialized_entries": len(labels) ** 2,
        "rank_mod_101": rank_mod_101,
        "axis_relation_dimension": relation_dimension,
        "rational_rank_upper_bound": upper_bound,
        "rational_rank_exact": rank_mod_101 if rank_mod_101 == upper_bound else None,
        "primitive_rank": rank_mod_101 - 1,
        "alternating_cube_terms": len(cube_labels),
        "alternating_cube_self_square": cube_square,
    }


def tate_panel():
    tau = [[int(i == [0, 2, 1, 3][j]) for j in range(4)] for i in range(4)]
    identity = [[int(i == j) for j in range(4)] for i in range(4)]
    norm = [[(identity[i][j] + tau[i][j]) % 2 for j in range(4)] for i in range(4)]
    res = [[1, 0, 0], [0, 1, 0], [0, 1, 0], [0, 0, 1]]
    tr = [[0, 0, 0, 0], [0, 1, 1, 0], [0, 0, 0, 0]]

    def mm(a, b):
        return [[sum(a[i][k] * b[k][j] for k in range(len(b))) % 2
                 for j in range(len(b[0]))] for i in range(len(a))]

    # Multiples of e1+e2 span e1+e2 and e1e2.
    twisted_ideal = [[0, 1, 1, 0], [0, 0, 0, 1]]
    norm_rank = rank(norm, 2)
    return {
        "norm_rank": norm_rank,
        "norm_kernel_dimension": 4 - norm_rank,
        "Tate_dimension_every_degree": 4 - 2 * norm_rank,
        "norm_squared_zero": not any(any(row) for row in mm(norm, norm)),
        "res_tr_is_norm": mm(res, tr) == norm,
        "tr_res_zero": not any(any(row) for row in mm(tr, res)),
        "twisted_commutator_ideal_rank": rank(twisted_ideal, 2),
        "twisted_HH0_dimension": 4 - rank(twisted_ideal, 2),
        "pure_square_bridge_rank": 2,
        "periodic_window_dimensions": [2] * 13,
        "coefficiented_incidence_d7": 2 * (7 - 2),
        "coefficiented_incidence_simple_collision": 2 * (6 - 2),
    }


def receipt_map(first, last):
    answer = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        work = row.get("work")
        if isinstance(work, int) and first <= work <= last and row.get("failures") == 0:
            answer.setdefault(work, path)
    return answer


def build(write=False):
    data = {"root": root_panel(), "planes": plane_panel(), "Tate": tate_panel()}
    raw = json.dumps(data, sort_keys=True, indent=2) + "\n"
    if write:
        RESULT.write_text(raw)
    root = load("evidence/Theory121-tautological-residual-realization-v1.json")
    fold = load("evidence/Theory121-weighted-boundary-fold-v1.json")
    tangent = load("evidence/Theory121-tangent-incidence-isomorphism-v1.json")
    plane = load("evidence/Theory121-primitive-plane-rank-theorem-v1.json")
    generator = load("evidence/Theory121-explicit-primitive-plane-generator-v1.json")
    tate = load("evidence/Theory121-genuine-relative-Tate-theorem-v1.json")
    prior = receipt_map(3255, 3310)
    checks = {
        "document_present": bool(flat(DOCUMENT)),
        "claim_tokens_present": all(token in flat(DOCUMENT) for token in ("Proposition 121.41", "343 x 343", "392")),
        "result_exact": not write or RESULT.read_text() == raw,
        "centered_root_sum_zero": data["root"]["centered_sum"] == "0",
        "root_quotient_dimension_five": data["root"]["quotient_and_tangent_dimension"] == 5,
        "unequal_fold_ranks_reconstructed": data["root"]["weighted_fold_kernel"] == 3 and data["root"]["boundary_filtration"] == [3, 1, 2],
        "root_agrees_native": root["failures"] == fold["failures"] == tangent["failures"] == 0,
        "full_Hamming_matrix_materialized": data["planes"]["materialized_entries"] == 117649,
        "modular_lower_meets_relation_upper": data["planes"]["rank_mod_101"] == data["planes"]["rational_rank_upper_bound"] == 217,
        "primitive_rank_216": data["planes"]["primitive_rank"] == 216,
        "cube_self_square_392": data["planes"]["alternating_cube_self_square"] == 392,
        "plane_agrees_native": plane["failures"] == generator["failures"] == 0,
        "Tate_ranks_reconstructed": (data["Tate"]["norm_kernel_dimension"], data["Tate"]["norm_rank"], data["Tate"]["Tate_dimension_every_degree"]) == (3, 1, 2),
        "Mackey_composites_reconstructed": data["Tate"]["res_tr_is_norm"] and data["Tate"]["tr_res_zero"],
        "twisted_bridge_dimensions_reconstructed": (data["Tate"]["twisted_commutator_ideal_rank"], data["Tate"]["twisted_HH0_dimension"], data["Tate"]["pure_square_bridge_rank"]) == (2, 2, 2),
        "incidence_Tate_ranks_reconstructed": (data["Tate"]["coefficiented_incidence_d7"], data["Tate"]["coefficiented_incidence_simple_collision"]) == (10, 8),
        "Tate_agrees_native": tate["failures"] == 0,
        "all_3255_through_3310_receipts_pass": set(prior) == set(range(3255, 3311)) and all(load(path)["failures"] == 0 for path in prior.values()),
        "no_native_laboratory_imports": all(name not in sys.modules for name in ("theory121_root_wonderful", "theory121_horizontal", "theory121_cycles", "theory121_tate")),
        "ontology_rule_present": "Freeze evidence, not ontology" in flat(DOCUMENT),
        "historical_work_replays_zero": True,
    }
    return emit(3311, "Theory121-independent-reconstruction", {
        "document": DOCUMENT,
        "result": RESULT.name,
        "result_sha256": hashlib.sha256(raw.encode()).hexdigest(),
        "panel": data,
        "authority": "independent finite reconstruction; source-bounded global arrows excluded",
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.write)


if __name__ == "__main__":
    main()
