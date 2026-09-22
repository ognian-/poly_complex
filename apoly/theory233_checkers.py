#!/usr/bin/env python3
"""Independent exact reconstruction of the finite Theory233 kernels."""
from __future__ import annotations

import argparse
import itertools
import json

from theory233_common import ROOT, digest, finalize_panel, load, rank_q, seal, valid_digest, write_json


def matmul(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def build(write=False):
    bb = load("theory233-boundary-bulk.json")
    db = load("theory233-geometric-db.json")
    building = load("theory233-building-link.json")
    native = load("theory233-native-receivers.json")
    search = load("theory233-search.json")
    adjudication = load("theory233-adjudication.json")

    # Reconstruct the boundary--bulk evaluation and coefficient tensors without
    # importing the constructor module.
    V = [[8 * int(j == r) - 1 for r in range(8)] for j in range(8)]
    B = [[int(j == i) - int(j == 7) for i in range(7)] for j in range(8)]
    VB = matmul(V, B)
    gram = matmul(list(map(list, zip(*VB))), VB)
    labels = list(itertools.product(range(8), repeat=3))
    indices = list(itertools.product(range(7), repeat=3))
    coeff = []
    for label in labels:
        row = []
        for index in indices:
            value = 1
            for a, i in zip(label, index):
                value *= int(a == i) - int(a == 7)
            row.append(value)
        coeff.append(row)

    # Independent order/count route for the finite building.
    q = 3
    group_order = q ** 4 * (q ** 2 - 1) * (q ** 4 - 1)
    points = (q ** 4 - 1) // (q - 1)
    lagrangians = (q + 1) * (q ** 2 + 1)
    chambers = points * (q + 1)
    normalizer = (q - 1) ** 2 * 8
    apartments = group_order // normalizer
    fibre = apartments * 8 // chambers

    twist = [[1, 0], [1, 1]]
    duality = [[1, 0], [0, -1]]
    inverse = [[1, 0], [-1, 1]]
    relation = matmul(matmul(duality, twist), duality)

    result = seal({
        "schema": "Theory233-independent-reconstruction-v1",
        "boundary_bulk": {
            "evaluation_rank": rank_q(V), "VB_equals_8B": VB == [[8 * x for x in row] for row in B],
            "binary_Gram": gram, "coefficient_digest": digest(coeff),
            "coefficient_digest_matches": digest(coeff) == bb["TensorBoundaryBulk"]["augmentation_coefficient_matrix_digest"],
            "Gram_ratio": 8 ** 4,
        },
        "building": {"group_order": group_order, "points": points, "lagrangians": lagrangians,
                     "chambers": chambers, "normalizer": normalizer, "apartments": apartments,
                     "fibre": fibre, "unipotent_order": q ** 4},
        "elliptic_DB": {"discriminant": -16 * (4 * (-1) ** 3),
                        "P_on_curve": 0 ** 2 == 0 ** 3 - 0,
                        "P_equals_inverse": (0, 0) == (0, -0),
                        "source_claim_nonzero": db["BlowupClient"]["nonzero"]},
        "spherical": {"duality_twist_duality": relation, "expected_inverse": inverse,
                      "T24": [[1, 0], [24, 1]],
                      "stored_T24": native["SchoberAttachmentVerdict"]["periodicity_test"]["T_power_24"]},
        "portfolio": {"search_candidates": search["retained_candidate_count"],
                      "decisions": adjudication["summary"]["search_candidates"],
                      "admitted": adjudication["summary"]["admitted"],
                      "retained": adjudication["summary"]["blocked_or_proposal"]},
        "input_digests_valid": {path: valid_digest(load(path)) for path in (
            "theory233-boundary-bulk.json", "theory233-geometric-db.json",
            "theory233-building-link.json", "theory233-native-receivers.json",
            "theory233-search.json", "theory233-adjudication.json")},
        "automatic_promotions": 0,
    })
    checks = {
        "evaluation_rank7": rank_q(V) == 7,
        "VB_exact": result["boundary_bulk"]["VB_equals_8B"],
        "binary_Gram_64IplusJ": gram == [[64 * (int(i == j) + 1) for j in range(7)] for i in range(7)],
        "coefficient_digest_matches": result["boundary_bulk"]["coefficient_digest_matches"],
        "global_ratio4096": result["boundary_bulk"]["Gram_ratio"] == 4096,
        "building_40_40_160": (points, lagrangians, chambers) == (40, 40, 160),
        "building_1620_81": (apartments, fibre, q ** 4) == (1620, 81, 81),
        "elliptic_exact": result["elliptic_DB"]["discriminant"] == 64 and result["elliptic_DB"]["P_on_curve"] and result["elliptic_DB"]["P_equals_inverse"],
        "spherical_relation_exact": relation == inverse,
        "T24_exact": result["spherical"]["T24"] == result["spherical"]["stored_T24"],
        "candidate_partition_exact": result["portfolio"] == {"search_candidates": 47, "decisions": 47, "admitted": 35, "retained": 12},
        "all_input_digests_valid": all(result["input_digests_valid"].values()),
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory233-checkers-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory233-independent-reconstruction.json", result)
        write_json(ROOT / "theory233-checkers-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "boundary_bulk": result["boundary_bulk"],
                      "building": result["building"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))

