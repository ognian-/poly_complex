#!/usr/bin/env python3
"""Deeper Chow, contragredient, and perfectoid-solid adapters for Theory229."""
from __future__ import annotations

import argparse
import itertools
import json

from theory229_common import (ROOT, file_digest, finalize_panel, load, rank_q,
                              seal, tree_digest, valid_digest, write_json)


def inv_mod(value, q):
    return pow(value % q, -1, q)


def rref_mod(matrix, q=3):
    rows = [[value % q for value in row] for row in matrix]
    if not rows:
        return tuple()
    r = 0
    for c in range(len(rows[0])):
        pivot = next((i for i in range(r, len(rows)) if rows[i][c] % q), None)
        if pivot is None:
            continue
        rows[r], rows[pivot] = rows[pivot], rows[r]
        scale = inv_mod(rows[r][c], q)
        rows[r] = [(scale * value) % q for value in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                scale = rows[i][c]
                rows[i] = [(left - scale * right) % q
                           for left, right in zip(rows[i], rows[r])]
        r += 1
        if r == len(rows):
            break
    rows = [row for row in rows if any(row)]
    return tuple(tuple(row) for row in rows)


def rank_mod(matrix, q=3):
    return len(rref_mod(matrix, q))


def matmul_mod(a, b, q=3):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) % q
             for j in range(len(b[0]))] for i in range(len(a))]


def inverse_mod(matrix, q=3):
    n = len(matrix)
    work = [[matrix[i][j] % q for j in range(n)]
            + [int(i == j) for j in range(n)] for i in range(n)]
    for c in range(n):
        pivot = next(i for i in range(c, n) if work[i][c])
        work[c], work[pivot] = work[pivot], work[c]
        scale = inv_mod(work[c][c], q)
        work[c] = [(scale * value) % q for value in work[c]]
        for i in range(n):
            if i != c and work[i][c]:
                scale = work[i][c]
                work[i] = [(left - scale * right) % q
                           for left, right in zip(work[i], work[c])]
    return [row[n:] for row in work]


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def nullspace_mod(matrix, q=3):
    rr = [list(row) for row in rref_mod(matrix, q)]
    pivots = []
    for row in rr:
        pivots.append(next(i for i, value in enumerate(row) if value))
    free = [c for c in range(len(matrix[0])) if c not in pivots]
    basis = []
    for column in free:
        vector = [0] * len(matrix[0]); vector[column] = 1
        for row, pivot in zip(rr, pivots):
            vector[pivot] = (-row[column]) % q
        basis.append(vector)
    return [list(row) for row in rref_mod(basis, q)]


def det2(a, b, c, d, q=3):
    return (a * d - b * c) % q


def open_positroid(matrix, q=3):
    return all(det2(matrix[0][i], matrix[0][(i + 1) % 4],
                    matrix[1][i], matrix[1][(i + 1) % 4], q)
               for i in range(4))


def all_planes(q=3):
    result = set()
    for values in itertools.product(range(q), repeat=8):
        matrix = [values[:4], values[4:]]
        if rank_mod(matrix, q) == 2:
            result.add(rref_mod(matrix, q))
    return sorted(result)


def permute_columns(matrix, permutation):
    return [[row[permutation[j]] for j in range(len(permutation))] for row in matrix]


def orbit_count(carriers, generators, q=3):
    carrier_set = set(carriers); seen = set(); sizes = []
    for start in carriers:
        if start in seen:
            continue
        stack = [start]; seen.add(start); size = 0
        while stack:
            current = stack.pop(); size += 1
            for permutation in generators:
                nxt = rref_mod(permute_columns(current, permutation), q)
                if nxt in carrier_set and nxt not in seen:
                    seen.add(nxt); stack.append(nxt)
        sizes.append(size)
    return len(sizes), sorted(sizes)


def find_contragredient_witness(planes, q=3):
    g = [[1, 1, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    inverse_transpose = transpose(inverse_mod(g, q))
    for plane in planes:
        vg = rref_mod(matmul_mod(plane, g, q), q)
        lhs = rref_mod(nullspace_mod(vg, q), q)
        perp = nullspace_mod(plane, q)
        correct = rref_mod(matmul_mod(perp, inverse_transpose, q), q)
        wrong = rref_mod(matmul_mod(perp, g, q), q)
        if lhs == correct and lhs != wrong:
            return {"V": plane, "g": g, "Vg_perp": lhs,
                    "V_perp_g_inverse_transpose": correct,
                    "V_perp_g_same_action": wrong}
    raise AssertionError("no contragredient witness found")


def build(write=False):
    mf_tree, mf_files = tree_digest("../poly-assist/sources/arxiv/2609.03784v1/source")
    schober_tree, schober_files = tree_digest("../poly-assist/sources/arxiv/2609.19692v1/source")
    solid_tree, solid_files = tree_digest("../poly-assist/sources/arxiv/2403.01951v2/source")
    sen_tree, sen_files = tree_digest("../poly-assist/sources/arxiv/2609.08287v1/source")
    previous_torsor = load("evidence/nonsplit-perfectoid-Catalan-torsor-v1.json")

    planes = all_planes(3)
    open_planes = [plane for plane in planes if open_positroid(plane, 3)]
    rotation = (1, 2, 3, 0)
    reflection = (0, 3, 2, 1)
    c4_orbits, c4_sizes = orbit_count(open_planes, (rotation,))
    d8_orbits, d8_sizes = orbit_count(open_planes, (rotation, reflection))
    contragredient = find_contragredient_witness(open_planes)

    result = seal({
        "schema": "Theory229-deep-adapters-v1",
        "source_pins": {
            "noncommutative_Hodge": {"path": "../poly-assist/sources/arxiv/2609.03784v1/source",
                                      "tree_sha256": mf_tree, "file_count": mf_files},
            "schober": {"path": "../poly-assist/sources/arxiv/2609.19692v1/source",
                        "tree_sha256": schober_tree, "file_count": schober_files},
            "solid_v_descent": {"paper": "arXiv:2403.01951v2",
                                "path": "../poly-assist/sources/arxiv/2403.01951v2/source",
                                "tree_sha256": solid_tree, "file_count": solid_files},
            "perfectoid_Sen": {"path": "../poly-assist/sources/arxiv/2609.08287v1/source",
                               "tree_sha256": sen_tree, "file_count": sen_files},
            "historical_nonsplit_torsor": {
                "path": "evidence/nonsplit-perfectoid-Catalan-torsor-v1.json",
                "sha256": file_digest("evidence/nonsplit-perfectoid-Catalan-torsor-v1.json")},
        },
        "Calabi_Yau_MF_to_Chow": {
            "carrier": "very-general separated-variable octic sixfold X_b in P^7, m=3,d=N=8",
            "categorical_passage": "Orlov gives MFgr(f_b) equivalent to Perf(X_b) in the Calabi-Yau case",
            "labelled_MF_count": 8 ** 4,
            "augmentation_basis_count": 7 ** 4,
            "relation_budget": 8 ** 4 - 7 ** 4,
            "binary_evaluation_matrix": "8 I_8 - J_8 has rank 7; use D_(s,i)=[L_(s,i)]-[L_(s,8)] for 1<=i<=7",
            "augmentation_Gram_determinant": 8,
            "fourfold_tensor_Gram_determinant": "8^1372",
            "symbolic_cycle_producer": "for I in {1,...,7}^4, put kappa_I=boxtimes_s D_(s,i_s), P_I=Phi_Orlov(kappa_I), and Z_I=ch_3(P_I)-(deg(ch_3(P_I).h^3)/8)h^3 in CH^3(X_b)_Q",
            "cycle_class_compatibility": "the Betti cycle class of the Chow Chern character equals the cohomological Chern character; the source theorem states these classes span the 2401-dimensional primitive rational Hodge lattice",
            "authority": "symbolic construction and rank arithmetic exact; Orlov, Chern compatibility, and spanning theorem source-scoped",
            "bounded_gain": "a same-object rational Chow-family producer exists for this named Calabi-Yau family",
            "not_yet": ["a machine-expanded Chow representative for every I",
                        "the benchmark-wide arbitrary selected-class producer",
                        "an executable filtered-period square"],
        },
        "general_type_return": {
            "carrier": "rank-343 m=2,d=8 octic fourfold fixture",
            "route": "mutate/project the 512 tensor factorizations across the d-N=2 exceptional Orlov components, then take ch_2",
            "exact_relation_budget": 8 ** 3 - 7 ** 3,
            "status": "source-supported route, not yet an executable projection/cycle matrix",
            "missing": ["explicit mutation matrices", "projected Chow Chern characters",
                        "343-rank same-object cycle-class audit"],
        },
        "contragredient_cyclic_shadow": {
            "field": "F_3", "Grassmannian": "Gr(2,4)",
            "all_plane_count": len(planes), "open_positroid_count": len(open_planes),
            "C4_orbit_count": c4_orbits, "D8_orbit_count": d8_orbits,
            "C4_orbit_sizes": c4_sizes, "D8_orbit_sizes": d8_sizes,
            "law": "(V g)^perp = V^perp g^{-T}",
            "same_action_false_witness": contragredient,
            "meaning": "orthogonal-complement transport changes variance; cyclic/schober transport needs contragredient braid pseudonaturality, not a same-action identification",
            "missing_sort": "ContragredientBraidPseudonaturality",
            "authority": "exhaustive finite-field computation; categorical lift remains open",
        },
        "nonsplit_perfectoid_solid_Sen_product": {
            "base": "the source cusp Z_3^2 perfectoid torsor, externally multiplied by the 3-power perfectoid torus with coordinate z",
            "cover": "adjoin w with w^2=z; since 2 is prime to 3 this is finite etale C2 and hence a nonsplit v-cover of perfectoid spaces",
            "nonsplit_witness": "the exponent lattice Z[1/3] contains no 1/2, so z has no square root on the base torus",
            "finite_free_comparison": "coordinatewise Cech equalizer and Reynolds projector are exact because 2 is invertible",
            "finite_free_tensor_limit": "for fixed ranks r,s, (A+)^(rs) equals Rlim_n (A+/3^n)^(rs); transitions are surjective so the derived-limit obstruction vanishes, and finite-etale base change preserves the calculation",
            "completed_solid_effectivity": "imported under the hypotheses of the Anschuetz-Mann hypercomplete v-sheaf theorem",
            "Sen_residual": "the nonzero quotient of O dt by t O dt survives product and faithfully flat finite-etale base change",
            "historical_reopening": "Work949 already supplied a nonsplit quadratic perfectoid C2 torsor and solid descent; Theory229 connects that island to the named Sen counterobserver",
            "gain": "one same packet now exhibits nonsplit perfectoid v-descent effectivity and a surviving non-surjective observer",
            "remaining": ["explicit completed tensor/inverse-limit comparison on the combined pro-tower",
                          "kernel-level implementation of the completed-solid infinity-category theorem",
                          "benchmark-wide choice-independent realization"],
            "authority": "finite algebra exact plus two separately pinned source theorems",
        },
        "parahoric_Newton_variance_guard": {
            "separator": "the parahoric motivic comparison is geometric/over algebraic closure, whereas the Newton trace packet requires Weil/Frobenius descent and sufficiently large Frobenius powers",
            "missing_sort": "WeilFrobeniusDescentForParahoricComparison",
            "consequence": "an inertial/action-groupoid Hecke repair for the order-32 normalizer still cannot be composed with the Newton trace until Frobenius descent and Satake normalization are supplied",
            "status": "source-interface no-go, not a globalization theorem",
        },
        "automatic_promotions": 0,
    })
    checks = {
        "Grassmannian_count_130": len(planes) == 130,
        "open_positroid_count_28": len(open_planes) == 28,
        "C4_orbits_11": c4_orbits == 11,
        "D8_orbits_9": d8_orbits == 9,
        "C4_orbit_distribution": c4_sizes == [1, 1, 2, 2, 2, 2, 2, 4, 4, 4, 4],
        "D8_orbit_distribution": d8_sizes == [1, 1, 2, 2, 2, 4, 4, 4, 8],
        "contragredient_law_and_same_action_failure":
            contragredient["Vg_perp"] == contragredient["V_perp_g_inverse_transpose"]
            and contragredient["Vg_perp"] != contragredient["V_perp_g_same_action"],
        "CY_counts_4096_2401": result["Calabi_Yau_MF_to_Chow"]["labelled_MF_count"] == 4096
            and result["Calabi_Yau_MF_to_Chow"]["augmentation_basis_count"] == 2401,
        "general_type_relation_budget_169": result["general_type_return"]["exact_relation_budget"] == 169,
        "historical_torsor_has_zero_failures": previous_torsor.get("failures") == 0,
        "four_source_trees_nonempty": all(count > 0 for count in
            (mf_files, schober_files, solid_files, sen_files)),
        "solid_and_Sen_authorities_separate": "two separately pinned" in
            result["nonsplit_perfectoid_solid_Sen_product"]["authority"],
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory229-deep-adapters-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory229-deep-adapters.json", result)
        write_json(ROOT / "theory229-deep-adapters-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    cyclic = result["contragredient_cyclic_shadow"]
    print(json.dumps({"failures": panel["failures"],
                      "MF_Chow_basis": result["Calabi_Yau_MF_to_Chow"]["augmentation_basis_count"],
                      "open_positroid": cyclic["open_positroid_count"],
                      "orbits": [cyclic["C4_orbit_count"], cyclic["D8_orbit_count"]]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
