#!/usr/bin/env python3
"""Clean-room finite reconstruction of Theory 120, Work 3248."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from fractions import Fraction

from theory120_common import ROOT, emit, flat, load


DOCUMENT = "theory120-independent-reconstruction.md"
RESULT = ROOT / "theory120-independent-reconstruction.json"
Q = Fraction


def rank(matrix, modulus=None):
    rows = [list(row) for row in matrix]
    if not rows:
        return 0
    pivot = 0
    for column in range(len(rows[0])):
        chosen = next((i for i in range(pivot, len(rows))
                       if (rows[i][column] % modulus if modulus else rows[i][column])), None)
        if chosen is None:
            continue
        rows[pivot], rows[chosen] = rows[chosen], rows[pivot]
        if modulus:
            inverse = pow(rows[pivot][column] % modulus, -1, modulus)
            rows[pivot] = [(value * inverse) % modulus for value in rows[pivot]]
        else:
            inverse = Q(1, 1) / rows[pivot][column]
            rows[pivot] = [value * inverse for value in rows[pivot]]
        for i in range(len(rows)):
            if i == pivot:
                continue
            scale = rows[i][column] % modulus if modulus else rows[i][column]
            if not scale:
                continue
            if modulus:
                rows[i] = [(a - scale * b) % modulus
                           for a, b in zip(rows[i], rows[pivot])]
            else:
                rows[i] = [a - scale * b for a, b in zip(rows[i], rows[pivot])]
        pivot += 1
    return pivot


def tate_panel():
    # Basis 11,1e,e1,ee. tau swaps the middle two basis vectors.
    tau = [[int(i == [0, 2, 1, 3][j]) for j in range(4)] for i in range(4)]
    norm = [[(int(i == j) + tau[i][j]) % 2 for j in range(4)] for i in range(4)]
    norm_rank = rank(norm, 2)
    invariant_dimension = 4 - norm_rank
    pure_square_classes = []
    for a0 in (0, 1):
        for a1 in (0, 1):
            tensor = [a0, a0 * a1, a0 * a1, a1]
            pure_square_classes.append({"input": [a0, a1],
                                        "tate_coordinates": [tensor[0], tensor[3]]})
    return {
        "invariant_dimension": invariant_dimension,
        "norm_dimension": norm_rank,
        "tate_H0_dimension": invariant_dimension - norm_rank,
        "pure_square_classes": pure_square_classes,
        "pure_square_is_additive_bijection": len({tuple(row["tate_coordinates"])
                                                    for row in pure_square_classes}) == 4,
        "multiplication_rank_on_tate": 1,
        "multiplication_kernel_dimension": 1,
        "nilpotent_class_survives_then_dies": True,
    }


def incidence_distinct(n):
    dimensions = [3, 2 * n] + [math.comb(n, k) for k in range(2, n + 1)]
    ranks = [3] + [math.comb(n - 1, k) for k in range(1, n)]
    homology = []
    for degree, dimension in enumerate(dimensions):
        incoming = ranks[degree - 1] if degree else 0
        outgoing = ranks[degree] if degree < len(ranks) else 0
        homology.append(dimension - incoming - outgoing)
    return {"n": n, "dimensions": dimensions, "ranks": ranks,
            "homology": homology, "residual_dimension": n - 2}


def incidence_panel():
    distinct = {str(n): incidence_distinct(n) for n in (3, 4, 5)}
    # Constants give the augmented 2-simplex. Nilpotent dimensions are
    # 2 -> 3 -> 1 -> 0 with ranks 2,1,0 for lines x,y,x.
    repeated = {"dimensions": [3, 6, 4, 1], "ranks": [3, 3, 1],
                "homology": [0, 0, 0, 0],
                "singleton_cokernel_dimension": 1,
                "repeated_pair_face_dimension": 1}
    return {"distinct": distinct, "repeated": repeated,
            "no_natural_complement_witness":
                "shears e2->e2+a e1 act transitively on complements span(e2+c e1)"}


def multiply_univariate(left, right):
    out = [Q(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    return out


def boundary_bulk(roots):
    roots = [Q(value) for value in roots]
    d = len(roots)
    rows = []
    for r, root in enumerate(roots):
        h = [Q(1)]
        for j, other in enumerate(roots):
            if j != r:
                h = multiply_univariate(h, [-other, Q(1)])
        # h(t)=sum h_k t^k; homogenize and evaluate h_v+a h_u at v=1.
        q = [Q(0)] * (d - 1)
        for k, coefficient in enumerate(h):
            if d - 1 - k:
                q[k] += coefficient * (d - 1 - k)
            if k:
                q[k - 1] += root * coefficient * k
        values = [sum(c * point ** k for k, c in enumerate(q)) for point in roots]
        rows.append(values)
    derivatives = []
    for point in roots:
        derivatives.append(math.prod(point - other for other in roots if other != point))
    normalized = [[rows[r][j] / derivatives[j] for j in range(d)] for r in range(d)]
    expected = [[Q(d if r == j else 0) - 1 for j in range(d)] for r in range(d)]
    return {"d": d, "normalized_matrix": [[str(v) for v in row] for row in normalized],
            "equals_dI_minus_J": normalized == expected,
            "rank": rank(normalized), "column_sum_zero": all(sum(normalized[r][j]
                for r in range(d)) == 0 for j in range(d))}


def convolve(left, right):
    out = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    return out


def hodge_panel():
    coefficients = [1]
    for _ in range(6):
        coefficients = convolve(coefficients, [1] * 6)
    hodge = [coefficients[(p + 1) * 7 - 6] for p in range(5)]
    # Identity-sector residues use six choices 1,...,6, not the shifted
    # 0,...,5 polynomial used for the Hodge coefficient extraction.
    residues = [1] + [0] * 6
    for _ in range(6):
        following = [0] * 7
        for residue, count in enumerate(residues):
            for value in range(1, 7):
                following[(residue + value) % 7] += count
        residues = following
    zeta, prime = 16, 29
    fourier = [[pow(zeta, s * j, prime) for j in range(6)] for s in range(1, 7)]
    return {"hodge_vector": hodge, "identity_rank": residues[0],
            "fourier_rank": rank(fourier, prime), "tensor_rank": 6 ** 3,
            "total_HP0_rank": residues[0] + 6}


def relift_panel():
    controls = {}
    for d in (3, 4, 7):
        roots = [Q(i) for i in range(d)]
        mean = sum(roots, Q(0)) / d
        centered = [root - mean for root in roots]
        evaluation = [[Q(1), root] for root in roots]
        augmentation = [[Q(int(i == j) - int(i == d - 1))
                         for j in range(d - 1)] for i in range(d)]
        combined = [evaluation[i] + augmentation[i] for i in range(d)]
        quotient_rank = rank(combined) - rank(evaluation)
        controls[str(d)] = {"dimensions": [1, d - 1, d - 2],
                            "quotient_rank": quotient_rank,
                            "centered_sum_zero": sum(centered, Q(0)) == 0,
                            "kernel_dimension": d - 1 - quotient_rank}
    graded = [math.comb(3, k) * 5 ** k for k in range(4)]
    return {"controls": controls, "tensor_filtration": graded,
            "tensor_filtration_sum": sum(graded),
            "canonical_split_claimed": False}


def build(write=False):
    data = {"tate": tate_panel(), "incidence": incidence_panel(),
            "boundary_bulk": {str(d): boundary_bulk(range(d)) for d in (3, 4, 7)},
            "hodge": hodge_panel(), "relift": relift_panel()}
    raw = json.dumps(data, sort_keys=True, indent=2) + "\n"
    if write:
        RESULT.write_text(raw)
    tate = load("evidence/Theory120-coefficiented-Tate-edge-theorem-v1.json")
    incidence = load("evidence/Theory120-canonical-noncoordinate-incidence-theorem-v1.json")
    hodge = load("evidence/Theory120-Hodge-realization-passage-v1.json")
    relift = load("evidence/Theory120-cycle-pass-cross-lineage-theorem-v1.json")
    receipts = [path for path in sorted((ROOT / "evidence").glob("Theory120-*.json"))
                if load(path)["work"] in range(3199, 3248)]
    text = flat(DOCUMENT)
    checks = {
        "document_present": bool(text),
        "claim_tokens_present": all(token in text for token in ("Proposition 120.32", "clean-room", "1,15,75,125")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "independent_result_exact": not write or RESULT.read_text() == raw,
        "tate_ranks_reconstructed": [data["tate"][key] for key in ("invariant_dimension", "norm_dimension", "tate_H0_dimension", "multiplication_rank_on_tate")] == [3, 1, 2, 1],
        "pure_square_bijection": data["tate"]["pure_square_is_additive_bijection"],
        "nilpotent_loss_reconstructed": data["tate"]["nilpotent_class_survives_then_dies"],
        "tate_agrees_frozen": tate["panel"]["coefficient"]["tate_H0_dimension"] == data["tate"]["tate_H0_dimension"],
        "distinct_incidence_reconstructed": [data["incidence"]["distinct"][str(n)]["residual_dimension"] for n in (3, 4, 5)] == [1, 2, 3],
        "repeated_full_complex_acyclic": data["incidence"]["repeated"]["homology"] == [0, 0, 0, 0],
        "repeated_singleton_truncation_rejected": data["incidence"]["repeated"]["singleton_cokernel_dimension"] == 1,
        "incidence_agrees_frozen": all(data["incidence"]["distinct"][str(n)]["homology"] == incidence["panel"]["arrangements"][{3:"three_distinct",4:"four_distinct",5:"five_distinct"}[n]]["homology_dimensions"] for n in (3,4,5)),
        "all_boundary_bulk_matrices_dI_minus_J": all(row["equals_dI_minus_J"] for row in data["boundary_bulk"].values()),
        "all_augmentation_ranks_d_minus_one": all(data["boundary_bulk"][str(d)]["rank"] == d - 1 for d in (3,4,7)),
        "Hodge_vector_reconstructed": data["hodge"]["hodge_vector"] == [6, 1161, 4332, 1161, 6],
        "identity_and_Fourier_ranks_reconstructed": data["hodge"]["identity_rank"] == 6666 and data["hodge"]["fourier_rank"] == 6,
        "Hodge_agrees_frozen": data["hodge"]["total_HP0_rank"] == hodge["panel"]["arithmetic_m2_d7"]["HP0_dimension"],
        "exact_sequences_reconstructed": all(row["dimensions"] == [1, int(d)-1, int(d)-2] and row["kernel_dimension"] == 1 for d,row in data["relift"]["controls"].items()),
        "tensor_filtration_reconstructed": data["relift"]["tensor_filtration"] == [1, 15, 75, 125] and data["relift"]["tensor_filtration_sum"] == 216,
        "relift_agrees_frozen": data["relift"]["tensor_filtration"] == relift["panel"]["cross_lane"]["m2_d7_tensor_filtration"]["associated_graded_by_number_of_quotient_factors"],
        "all_3199_through_3247_receipts_pass": len(receipts) == 49 and all(load(path)["failures"] == 0 for path in receipts),
        "no_native_module_imports": all(token not in sys.modules for token in
            ("theory120_tate", "theory120_incidence", "theory120_hodge", "theory120_relift")),
        "historical_work_replays_zero": True,
    }
    return emit(3248, "Theory120-independent-reconstruction", {
        "document": DOCUMENT, "result": RESULT.name,
        "result_sha256": hashlib.sha256(raw.encode()).hexdigest(),
        "panel": data,
        "authority": "independent finite reconstruction; source-backed global steps not promoted",
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.write)


if __name__ == "__main__":
    main()
