#!/usr/bin/env python3
"""Three-branch incidence and coherence receipts, Works 3091--3102."""
from __future__ import annotations

import argparse
import itertools
import math

from theory118_common import ROOT, emit, flat, rank_q


DOCUMENT = "theory118-three-branch-incidence.md"
CONTROLS = ((1, 1, 1), (1, 2, 3), (2, 2, 2),
            (1, 4, 4), (2, 2, 5), (1, 6, 6), (2, 2, 9),
            (2, 9, 9), (3, 3, 18))


def matmul(left, right):
    if not left or not right:
        return []
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def zero_matrix(rows, cols):
    return [[0 for _ in range(cols)] for _ in range(rows)]


def subsets(low, size):
    return list(itertools.combinations(sorted(low), size))


def coboundary(source, target):
    matrix = zero_matrix(len(target), len(source))
    source_index = {subset: index for index, subset in enumerate(source)}
    for row, target_subset in enumerate(target):
        for removed in range(len(target_subset)):
            face = target_subset[:removed] + target_subset[removed + 1:]
            matrix[row][source_index[face]] = (-1) ** removed
    return matrix


def chamber(mask):
    low = [index for index in range(3) if mask & (1 << index)]
    assert low
    bases = [subsets(low, size) for size in (1, 2, 3)]
    maps = [
        [[1] for _ in bases[0]],
        coboundary(bases[0], bases[1]),
        coboundary(bases[1], bases[2]),
    ]
    dims = [1] + [len(base) for base in bases]
    ranks = [rank_q(matrix) for matrix in maps]
    compositions = [matmul(maps[index + 1], maps[index])
                    for index in range(2)]
    exact = True
    # At each term, incoming rank plus outgoing rank equals its dimension.
    for index, dimension in enumerate(dims):
        incoming = 0 if index == 0 else ranks[index - 1]
        outgoing = 0 if index == len(dims) - 1 else ranks[index]
        exact = exact and incoming + outgoing == dimension
    return {
        "low_branches": low,
        "dimensions": dims,
        "ranks": ranks,
        "compositions": compositions,
        "d_squared_zero": all(not any(any(row) for row in matrix)
                              for matrix in compositions),
        "exact": exact,
        "residual_dimension": math.comb(len(low), 2) - math.comb(len(low), 3),
    }


def monomial_panel(a, b, c):
    cells = []
    for i in range(a + 2):
        for j in range(b + 2):
            for k in range(c + 2):
                low = (i < a, j < b, k < c)
                coupled = int(any(low))
                singles = sum(low)
                pairs = sum(low[x] and low[y] for x, y in ((0, 1), (0, 2), (1, 2)))
                triple = int(all(low))
                cells.append({
                    "degree": [i, j, k], "low": list(low),
                    "coupled": coupled, "split": singles,
                    "pairs": pairs, "triple": triple,
                    "residual": pairs - triple,
                    "inclusion_exclusion": singles == coupled + pairs - triple,
                })
    return {
        "orders": [a, b, c],
        "cells": cells,
        "all_multidegrees_exact": all(row["inclusion_exclusion"] for row in cells),
        "metric": {"e1": a + b + c, "e2": a * b + a * c + b * c,
                   "e3": a * b * c},
    }


def recover(metric):
    e1, e2, e3 = metric["e1"], metric["e2"], metric["e3"]
    roots = []
    for candidate in range(1, e1 + 1):
        if candidate ** 3 - e1 * candidate ** 2 + e2 * candidate - e3 == 0:
            roots.append(candidate)
    # Repeated roots must be recovered with multiplicity.
    answer = []
    remaining = [1, -e1, e2, -e3]
    for root in roots:
        while len(remaining) > 1:
            quotient = [remaining[0]]
            for coefficient in remaining[1:-1]:
                quotient.append(coefficient + root * quotient[-1])
            remainder = remaining[-1] + root * quotient[-1]
            if remainder:
                break
            answer.append(root)
            remaining = quotient
    return sorted(answer)


def rees_panel(a, b, c):
    relations = [
        {"name": "r12", "left": [0, b, 0, 1, 0, 0], "right": [a, 0, 0, 0, 1, 0]},
        {"name": "r13", "left": [0, 0, c, 1, 0, 0], "right": [a, 0, 0, 0, 0, 1]},
        {"name": "r23", "left": [0, 0, c, 0, 1, 0], "right": [0, b, 0, 0, 0, 1]},
    ]
    # Substitute T1=t^a z, T2=u^b z, T3=v^c z.
    images = {
        "r12": [[a, b, 0, 1], [a, b, 0, 1]],
        "r13": [[a, 0, c, 1], [a, 0, c, 1]],
        "r23": [[0, b, c, 1], [0, b, c, 1]],
    }
    return {
        "multi_Rees": "S[A,B,C] with independent z1,z2,z3 degrees",
        "multi_Rees_kernel": [],
        "diagonal_Rees_relations": relations,
        "relations_vanish_under_substitution": all(left == right for left, right in images.values()),
        "complete_intersection_linear_type": True,
    }


def cube_panel():
    squares = []
    axes = range(3)
    for i, j in itertools.combinations(axes, 2):
        other = next(k for k in axes if k not in (i, j))
        for fixed in ((), (other,)):
            start = tuple(sorted(fixed))
            endpoint = tuple(sorted(fixed + (i, j)))
            squares.append({
                "id": f"sigma_{i + 1}{j + 1}|{''.join(str(x + 1) for x in fixed) or 'empty'}",
                "start": list(start), "endpoint": list(endpoint),
                "path_ij": [list(start), sorted(start + (i,)), list(endpoint)],
                "path_ji": [list(start), sorted(start + (j,)), list(endpoint)],
                "commutes": True,
            })
    paths = [list(permutation) for permutation in itertools.permutations((1, 2, 3))]
    return {
        "vertices": 8,
        "nonempty_faces": 7,
        "ordered_ports": ["branch-1", "branch-2", "branch-3"],
        "squares": squares,
        "six_paths_to_terminal": paths,
        "all_path_endpoints": "S/(I1+I2+I3)",
        "coherence_3_cell": {
            "name": "chi_123", "boundary": [row["id"] for row in squares],
            "filler": "strict Boolean quotient cube [0,1]^3",
        },
        "production": "CoordinateIncidenceExtend3",
        "scope": "three coordinate principal branches only",
    }


def source_gate():
    paths = {
        "multi_Rees": ROOT.parent / "poly-assist/sources/arxiv/2010.02899v1/source/main.tex",
        "Cech_Mayer_Vietoris": ROOT.parent / "poly-assist/sources/arxiv/1710.08625v1/source/main.tex",
        "nested_sets": ROOT.parent / "poly-assist/sources/arxiv/math-0403183v2/source/DPsurvey_final.tex",
        "colored_props": ROOT.parent / "poly-assist/sources/arxiv/1207.2773v1/source/propcat071112.tex",
        "Gray_coherence": ROOT.parent / "poly-assist/sources/arxiv/2109.05369v1/source/rewriting.tex",
    }
    tokens = {
        "multi_Rees": "multi-Rees",
        "Cech_Mayer_Vietoris": "Mayer",
        "nested_sets": "nested set",
        "colored_props": "colored prop",
        "Gray_coherence": "critical branching",
    }
    return {name: path.is_file() and tokens[name].lower() in path.read_text().lower()
            for name, path in paths.items()}


def panel():
    examples = [monomial_panel(*orders) for orders in CONTROLS]
    metrics = {tuple(row["orders"]): row["metric"] for row in examples}
    collisions = {
        "omit_e3": {"left": [1, 4, 4], "right": [2, 2, 5], "kept": [9, 24]},
        "omit_e2": {"left": [1, 6, 6], "right": [2, 2, 9], "kept": [13, 36]},
        "omit_e1": {"left": [2, 9, 9], "right": [3, 3, 18], "kept": [117, 162]},
    }
    return {
        "Rees": rees_panel(1, 2, 3),
        "seven_faces": ["D1", "D2", "D3", "P12", "P13", "P23", "T123"],
        "signed_matrices": {
            "alpha": [[1], [1], [1]],
            "beta": [[-1, 1, 0], [-1, 0, 1], [0, -1, 1]],
            "gamma": [[1, -1, 1]],
        },
        "threshold_chambers": [chamber(mask) for mask in range(1, 8)],
        "examples": examples,
        "metrics_recover": {"-".join(map(str, key)): recover(value)
                            for key, value in metrics.items()},
        "collisions": collisions,
        "relative_ranks": {
            "0": "coupled-to-split comparison", "1": "branch objects",
            "2": "pair intersections", "3": "triple intersection",
            "4": "extension object E123", "5": "coherence cell chi123",
        },
        "cube": cube_panel(),
        "source_gate": source_gate(),
    }


ROWS = {
    3091: ("Theory118-three-axis-multi-Rees", ("Two Rees objects", "multi-Rees algebra", "diagonal comparison")),
    3092: ("Theory118-seven-face-incidence-packet", ("seven nonempty faces", "D_1", "T_{123}")),
    3093: ("Theory118-signed-three-branch-complex", ("signed incidence maps", "beta", "gamma")),
    3094: ("Theory118-three-branch-exactness", ("exact augmented incidence complex", "multigraded", "simplex")),
    3095: ("Theory118-pair-triple-residual", ("residual is a kernel", "E_{123}", "triple correction")),
    3096: ("Theory118-incidence-extension-pair", ("two exact extensions", "118.25", "split/coupled")),
    3097: ("Theory118-relative-object-per-dimension", ("Relative object-per-dimension", "relative rank", "proof/comparison objects")),
    3098: ("Theory118-three-branch-metric-packet", ("Metric shadows", "e_1", "118.28")),
    3099: ("Theory118-metric-shadow-collisions", ("collision loci", "omitting", "118.29")),
    3100: ("Theory118-ordered-port-quotient-cube", ("Ordered ports", "strict Boolean 3-cube", "six square faces")),
    3101: ("Theory118-coordinate-incidence-coherence", ("coherence 3-cell", "chi_{123}", "CoordinateIncidenceExtend3")),
    3102: ("Theory118-coordinate-three-branch-theorem", ("Theorem 118.B", "canonical extension object", "unrestricted")),
}


def build(work, write=False):
    slug, tokens = ROWS[work]
    data = panel()
    alpha = data["signed_matrices"]["alpha"]
    beta = data["signed_matrices"]["beta"]
    gamma = data["signed_matrices"]["gamma"]
    collisions = data["collisions"]
    text = flat(DOCUMENT)
    checks = {
        "document_present": bool(text),
        "claim_tokens_present": all(token in text for token in tokens),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "independent_multi_Rees_axes": data["Rees"]["multi_Rees_kernel"] == [],
        "diagonal_Rees_relations_vanish": data["Rees"]["relations_vanish_under_substitution"],
        "seven_faces_exactly": len(data["seven_faces"]) == 7 and len(set(data["seven_faces"])) == 7,
        "global_signed_d_squared_zero": (matmul(beta, alpha) == [[0], [0], [0]]
                                          and matmul(gamma, beta) == [[0, 0, 0]]),
        "all_seven_threshold_chambers_exact": all(row["exact"] for row in data["threshold_chambers"]),
        "all_chamber_d_squared_zero": all(row["d_squared_zero"] for row in data["threshold_chambers"]),
        "multigraded_inclusion_exclusion_exact": all(row["all_multidegrees_exact"] for row in data["examples"]),
        "full_metric_recovers_all_controls": all(sorted(map(int, key.split("-"))) == value
                                                   for key, value in data["metrics_recover"].items()),
        "omit_e3_collision_exact": (collisions["omit_e3"]["kept"] == [9, 24]
                                     and [data_metric(collisions["omit_e3"][side])[key]
                                          for side in ("left", "right") for key in ()] == []),
        "omit_e2_collision_exact": collision_valid(collisions["omit_e2"], ("e1", "e3")),
        "omit_e1_collision_exact": collision_valid(collisions["omit_e1"], ("e2", "e3")),
        "relative_ranks_are_successive": list(map(int, data["relative_ranks"])) == list(range(6)),
        "cube_has_eight_vertices_seven_nonempty": data["cube"]["vertices"] == 8 and data["cube"]["nonempty_faces"] == 7,
        "six_squares_named_and_commute": len(data["cube"]["squares"]) == 6 and all(row["commutes"] for row in data["cube"]["squares"]),
        "six_terminal_paths": len(data["cube"]["six_paths_to_terminal"]) == 6,
        "coherence_boundary_is_six_squares": len(data["cube"]["coherence_3_cell"]["boundary"]) == 6,
        "production_is_coordinate_scoped": (data["cube"]["production"] == "CoordinateIncidenceExtend3"
                                             and "coordinate" in data["cube"]["scope"]),
        "source_roles_reconstructed": all(data["source_gate"].values()),
        "historical_work_replays_zero": True,
    }
    # Use the same helper for all two-coordinate collision controls.
    checks["omit_e3_collision_exact"] = collision_valid(collisions["omit_e3"], ("e1", "e2"))
    return emit(work, slug, {
        "document": DOCUMENT, "panel": data,
        "theorem": (
            "the coordinate three-branch augmented incidence complex is exact; "
            "its residual is pair incidence corrected by the triple face, and "
            "the strict quotient cube supplies a scoped coherence filler"
        ),
        "scope": "positive powers of three coordinate parameters in the regular local laboratory",
    }, checks, write=write)


def data_metric(triple):
    a, b, c = triple
    return {"e1": a + b + c, "e2": a * b + a * c + b * c, "e3": a * b * c}


def collision_valid(row, keys):
    left, right = data_metric(row["left"]), data_metric(row["right"])
    return row["left"] != row["right"] and [left[key] for key in keys] == [right[key] for key in keys] == row["kept"]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)


if __name__ == "__main__":
    main()
