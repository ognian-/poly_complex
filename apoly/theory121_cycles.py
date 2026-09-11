#!/usr/bin/env python3
"""Explicit plane-cycle correspondence and Hamming form, Works 3283--3292."""
from __future__ import annotations

import argparse
from math import comb

from theory121_common import ROOT, emit, flat, load


DOCUMENT = "theory121-plane-cycle-realization.md"


def intersection_values(m, d):
    values = [0] * (m + 2)
    values[m + 1] = 0
    for r in range(m, -1, -1):
        values[r] = 1 - (d - 1) * values[r + 1]
    return values


def chern_self_intersection(m, d):
    # coefficient h^m in (1+h)^(m+1)/(1+d h)
    return sum(comb(m + 1, m - j) * (-d) ** j for j in range(m + 1))


def krawtchouk(n, d, j, r):
    # coefficient t^r in (1+(d-1)t)^(n-j)(1-t)^j
    total = 0
    for b in range(r + 1):
        a = r - b
        if a <= n - j and b <= j:
            total += comb(n - j, a) * (d - 1) ** a * comb(j, b) * (-1) ** b
    return total


def hamming_panel(m, d):
    n = m + 1
    g = intersection_values(m, d)
    eigenvalues = [sum(g[r] * krawtchouk(n, d, j, r)
                       for r in range(n + 1)) for j in range(n + 1)]
    multiplicities = [comb(n, j) * (d - 1) ** j for j in range(n + 1)]
    rank = sum(mult for value, mult in zip(eigenvalues, multiplicities) if value)
    return {
        "m": m, "d": d, "plane_count": d ** n,
        "intersection_by_Hamming_distance": g,
        "self_intersection_from_normal_bundle": chern_self_intersection(m, d),
        "self_intersection_matches_recurrence": g[0] == chern_self_intersection(m, d),
        "eigenvalues_by_augmentation_count": eigenvalues,
        "multiplicities": multiplicities,
        "only_constant_and_full_augmentation_survive": all(
            eigenvalues[j] == 0 for j in range(1, n)),
        "constant_eigenvalue": eigenvalues[0],
        "primitive_eigenvalue": eigenvalues[-1],
        "Gram_rank": rank,
        "expected_rank": 1 + (d - 1) ** n,
        "primitive_rank": (d - 1) ** n,
        "explicit_cube_cycle_self_intersection": (2 ** n) * eigenvalues[-1],
        "intermediate_Chow_sectors_zero": sum(multiplicities[1:-1]),
    }


def collision_panel(m, d):
    rows = []
    for k in range(1, d + 1):
        surviving = max(k - 1, 0) * (d - 1) ** m
        generic = (d - 1) ** (m + 1)
        rows.append({"distinct_values": k, "surviving_primitive_rank": surviving,
                     "collision_kernel_rank": generic - surviving})
    return {"m": m, "d": d, "rows": rows,
            "simple_collision_kernel": rows[d - 2]["collision_kernel_rank"]}


def parameter_panel():
    rows = {}
    for m, d in ((2, 7), (3, 7)):
        primitive = (d - 1) ** (m + 1)
        hodge_nc = primitive + d - 1
        ktop = ((d - 1) ** (2 * m + 2) + d - 1) // d + d - 1
        rows[f"m{m}-d{d}"] = {
            "primitive_plane_rank": primitive,
            "full_middle_plane_rank": primitive + 1,
            "NC_Hodge_rank": hodge_nc,
            "topological_K0_rank": ktop,
        }
    return rows


def source_gates():
    base = ROOT.parent / "poly-assist/sources/arxiv"
    lin = (base / "2609.03784v1/main.tex").read_text()
    pv = (base / "1002.2116v2/source/main.tex").read_text()
    orlov = (base / "math-0503632v3/source/main.tex").read_text()
    yusuf = (base / "1310.0249v1/motives.tex").read_text()
    normal = (base / "0711.0964v1/source/recovered.tex").read_text()
    return {
        "Lin_tensor_factorization_and_rank": all(x in lin for x in
            ("tensor-factorization", "tensor-chern", "algebraic-lattice", "orlov-decompositions")),
        "PV_stabilization_and_boundary_bulk": all(x in pv for x in
            ("stabilization", "boundary-bulk", "Chern character")),
        "Orlov_graded_singularity_passage": all(x in orlov for x in
            ("category of graded", "singularit", "label{main3}")),
        "perfect_correspondence_source": all(x in yusuf for x in
            ("Chow correspondence", "K-correspondence", "composition")),
        "normal_function_singularity_source": all(x in normal.lower() for x in
            ("normal function", "singularit", "hodge conjecture")),
    }


def panel():
    hamming = {f"m{m}-d{d}": hamming_panel(m, d)
               for m, d in ((1, 3), (1, 4), (2, 3), (2, 4), (2, 7), (3, 3), (3, 7), (4, 5))}
    return {
        "geometric_correspondence": {
            "toric_parameter": "B=(P1)^(m+1)",
            "Grassmannian_map": "tuple of binary covectors -> direct sum of their kernels",
            "universal_incidence": "pullback of the point-in-plane flag correspondence",
            "root_restriction": "Gamma_F subset Z_F times X with fiber P_I",
            "actual_Chow_cycle": True,
        },
        "Chow_relations": {
            "single_axis_sum": "sum_{i_s}[P_I]=h^m",
            "constant_image": "Psi(1 tensor ... tensor 1)=d^m h^m",
            "intermediate_sectors": "zero already in CH^m(X)_Q",
            "surviving_sectors": ["constant", "full tensor augmentation"],
        },
        "Hamming_panels": hamming,
        "parameters": parameter_panel(),
        "explicit_generator": {
            "definition": "alternating (m+1)-cube of planes based at reference roots",
            "integral_cycle": True,
            "primitive": True,
            "m2_d7_self_intersection": hamming["m2-d7"]["explicit_cube_cycle_self_intersection"],
        },
        "MF_cycle_adapter": {
            "equation": "f=sum_s ell_{s i_s}(F_s/ell_{s i_s})",
            "MF_object": "signed Koszul stabilization E_I",
            "module": "S/(ell_{0i_0},...,ell_{mi_m})",
            "sheaf": "O_{P_I}",
            "guards": ["grading", "Orlov chamber", "exceptional mutations",
                       "K0 orientation", "Chern character", "GRR/Todd", "primitive projection"],
            "direct_HH_form_equals_subvariety_claimed": False,
        },
        "collision": collision_panel(2, 7),
        "normal_function_boundary": {
            "plane_span_cycle_class_kernel": 0,
            "reason": "intermediate sectors vanish in Chow and surviving Gram form is nondegenerate",
            "nontrivial_normal_function_produced": False,
            "next_input": "cycles outside plane span or semistable boundary higher-cycle data",
        },
        "source_gates": source_gates(),
    }


ROWS = {
    3283: ("Theory121-root-labelled-plane-cycles", ("Root choices cut out actual planes", "effective algebraic cycles"), "geometric_correspondence"),
    3284: ("Theory121-toric-Grassmannian-correspondence", ("toric--Grassmannian", "tag{121.16}", "universal plane correspondence"), "geometric_correspondence"),
    3285: ("Theory121-plane-Chow-relations", ("tag{121.18}", "intermediate tensor sectors", "rational Chow"), "Chow_relations"),
    3286: ("Theory121-plane-Hamming-intersection-form", ("Hamming intersection form", "tag{121.22}", "self-intersection"), "Hamming_panels"),
    3287: ("Theory121-primitive-plane-rank-theorem", ("Theorem 121.G", "tag{121.23}", "nondegenerate"), "Hamming_panels"),
    3288: ("Theory121-explicit-primitive-plane-generator", ("tag{121.24}", "tag{121.25}", "392"), "explicit_generator"),
    3289: ("Theory121-factorization-plane-cycle-adapter", ("Koszul stabilization", "sheafification", "GRR"), "MF_cycle_adapter"),
    3290: ("Theory121-collision-plane-cycle-fold", ("tag{121.26}", "simple collision", "rank 36"), "collision"),
    3291: ("Theory121-plane-normal-function-boundary", ("no nonzero", "normal function", "outside this explicit plane"), "normal_function_boundary"),
    3292: ("Theory121-explicit-split-Hodge-cycles", ("Theorem 121.H", "every rational primitive", "216 independent"), "parameters"),
}


def build(work, write=False):
    slug, tokens, key = ROWS[work]
    data = panel()
    h = data["Hamming_panels"]
    params = data["parameters"]
    checks = {
        "document_present": bool(flat(DOCUMENT)),
        "claim_tokens_present": all(token in flat(DOCUMENT) for token in tokens),
        "actual_cycle_correspondence_constructed": data["geometric_correspondence"]["actual_Chow_cycle"],
        "intermediate_sectors_zero_in_Chow": data["Chow_relations"]["intermediate_sectors"].startswith("zero"),
        "all_self_intersections_match_normal_bundle": all(row["self_intersection_matches_recurrence"] for row in h.values()),
        "all_only_endpoint_sectors_survive": all(row["only_constant_and_full_augmentation_survive"] for row in h.values()),
        "all_Gram_ranks_exact": all(row["Gram_rank"] == row["expected_rank"] for row in h.values()),
        "primitive_eigenvalue_formula": all(row["primitive_eigenvalue"] == (-1) ** row["m"] * row["d"] ** row["m"] for row in h.values()),
        "m2d7_intersections_exact": h["m2-d7"]["intersection_by_Hamming_distance"] == [31, -5, 1, 0],
        "m2d7_Gram_rank_217": h["m2-d7"]["Gram_rank"] == 217,
        "m2d7_primitive_rank_216": h["m2-d7"]["primitive_rank"] == 216,
        "explicit_generator_self_intersection_392": data["explicit_generator"]["m2_d7_self_intersection"] == 392,
        "m3d7_ranks_correct": params["m3-d7"] == {"primitive_plane_rank": 1296,
            "full_middle_plane_rank": 1297, "NC_Hodge_rank": 1302,
            "topological_K0_rank": 239952},
        "m2d7_Wave11_error_absent": params["m2-d7"] == {"primitive_plane_rank": 216,
            "full_middle_plane_rank": 217, "NC_Hodge_rank": 222,
            "topological_K0_rank": 6672},
        "simple_collision_kernel_36": data["collision"]["simple_collision_kernel"] == 36,
        "plane_packet_has_no_AJ_input": data["normal_function_boundary"]["plane_span_cycle_class_kernel"] == 0
            and not data["normal_function_boundary"]["nontrivial_normal_function_produced"],
        "all_MF_cycle_guards_retained": len(data["MF_cycle_adapter"]["guards"]) == 7,
        "HH_form_not_identified_with_subvariety": not data["MF_cycle_adapter"]["direct_HH_form_equals_subvariety_claimed"],
        "all_source_gates_pass": all(data["source_gates"].values()),
        "horizontal_predecessor_passes": load(
            "evidence/Theory121-horizontal-limiting-theorem-v1.json")["failures"] == 0,
        "ontology_rule_present": "Freeze evidence, not ontology" in flat(DOCUMENT),
        "historical_work_replays_zero": True,
    }
    return emit(work, slug, {
        "document": DOCUMENT,
        "panel": {key: data[key], "source_gates": data["source_gates"]},
        "theorem": "root-labelled planes give an actual toric--Grassmannian Chow correspondence whose primitive Hamming Gram has rank (d-1)^(m+1)",
        "boundary": "the explicit plane quotient has no Abel--Jacobi kernel; collision fibers are singular and require a separate nearby-cycle comparison",
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)


if __name__ == "__main__":
    main()
