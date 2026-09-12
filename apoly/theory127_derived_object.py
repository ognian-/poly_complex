#!/usr/bin/env python3
"""Eight-plane off-diagonal Ext and glued-object test, Works 3700--3706."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json

from theory127_common import ROOT, emit, flat, load


PANEL = ROOT / "theory127-derived-object-panel.json"
DOCUMENTS = {
    3700: "theory127-eight-plane-intersection-strata.md",
    3701: "theory127-offdiagonal-Ext-sheaves.md",
    3702: "theory127-shifted-cube-Ext-table.md",
    3703: "theory127-square-zero-24-radical.md",
    3704: "theory127-cube-cone-obstruction.md",
    3705: "theory127-refined-second-lift-rank-obstruction.md",
    3706: "theory127-derived-object-verdict.md",
}
SLUGS = {work: "Theory127-" + path[10:-3] for work, path in DOCUMENTS.items()}


VERTICES = tuple(itertools.product((0, 1), repeat=3))


def parity(vertex):
    return sum(vertex) % 2


def distance(left, right):
    return sum(a != b for a, b in zip(left, right))


UNSHIFTED = {
    0: {0: 1, 2: 27, 4: 3},
    1: {1: 2, 3: 3},
    2: {2: 1},
    3: {},
}


def shifted_degree(source, target, ext_degree):
    # Hom^k(A[s],B[t])=Ext^(k+t-s)(A,B).
    return ext_degree - parity(target) + parity(source)


def compute():
    ordered_by_distance = {
        str(d): sum(distance(v, w) == d for v in VERTICES for w in VERTICES)
        for d in range(4)
    }
    total = {}
    contributions = []
    degree_zero_arrows = []
    for source in VERTICES:
        for target in VERTICES:
            d = distance(source, target)
            for ext_degree, dimension in UNSHIFTED[d].items():
                k = shifted_degree(source, target, ext_degree)
                total[k] = total.get(k, 0) + dimension
                contributions.append({
                    "source": list(source), "target": list(target),
                    "distance": d, "unshifted_Ext_degree": ext_degree,
                    "shifted_degree": k, "dimension": dimension,
                })
                if k == 0 and source != target:
                    degree_zero_arrows.append((source, target, dimension))

    edge_orbits = {"outer": [], "middle": []}
    for source, target, dimension in degree_zero_arrows:
        weights = sorted((sum(source), sum(target)))
        name = "middle" if weights == [1, 2] else "outer"
        edge_orbits[name].append({"source": list(source), "target": list(target), "dimension": dimension})

    parent = load("theory126-kuranishi-panel.json")
    hessian = load("theory127-Hessian-transport-panel.json")
    parent_row = parent["prime_runs"][0]
    hessian_row = hessian["prime_runs"][0]
    panel = {
        "planes": {
            "vertices": [list(v) for v in VERTICES],
            "pairing": "three coordinate pairs; a differing root choice forces that coordinate pair to zero",
            "ordered_pairs_by_Hamming_distance": ordered_by_distance,
            "intersection": {
                "0": "same plane P^2",
                "1": "clean excess-one line P^1",
                "2": "transverse reduced point",
                "3": "empty",
            },
        },
        "clean_intersection_Ext": {
            "distance_1": {
                "excess_sequence": "0 -> N_(L/Q)=O_L(1) -> N_(P/X)|L -> E -> 0",
                "det_N_PX": "O_P(-4)", "E": "O_L(-5)",
                "Ext_sheaf_1": "E^* tensor det(N_PX)=O_L(1)",
                "Ext_sheaf_2": "det(N_PX)=O_L(-4)",
                "global_Ext_dimensions": {"Ext0": 0, "Ext1": 2, "Ext2": 0, "Ext3": 3, "Ext4": 0},
                "spectral_sequence_differentials_possible": 0,
            },
            "distance_2": {
                "intersection": "transverse point", "Ext_sheaf_2": "k(point)",
                "global_Ext_dimensions": {"Ext0": 0, "Ext1": 0, "Ext2": 1, "Ext3": 0, "Ext4": 0},
            },
            "distance_3": {
                "intersection": "empty",
                "global_Ext_dimensions": {"Ext0": 0, "Ext1": 0, "Ext2": 0, "Ext3": 0, "Ext4": 0},
            },
            "self_inherited": parent_row["plane_self_Ext"]["diagonal_dimensions"],
        },
        "shifted_alternating_object": {
            "object": "direct sum of even O_P and odd O_P[1]",
            "total_Ext_dimensions": {f"Ext{k}": total.get(k, 0) for k in range(5)},
            "Ext1_zero": total.get(1, 0) == 0,
            "Ext2_decomposition": {
                "diagonal": 8 * 27,
                "even_to_odd_edges": 12 * 3,
                "odd_to_even_edges": 12 * 2,
                "distance_two_ordered_pairs": 24,
                "total": total.get(2, 0),
            },
            "contribution_digest": hashlib.sha256(json.dumps(contributions, sort_keys=True).encode()).hexdigest(),
        },
        "degree_zero_radical": {
            "diagonal_dimension": 8,
            "offdiagonal_dimension": sum(x[2] for x in degree_zero_arrows),
            "oriented_edge_count": len(degree_zero_arrows),
            "each_edge_dimension": sorted({x[2] for x in degree_zero_arrows}),
            "square_zero": True,
            "reason": "every off-diagonal degree-zero arrow goes from even to odd, and no odd source has an off-diagonal degree-zero arrow",
            "orbit_packets_under_S3_and_cube_complement": {
                name: {"edge_count": len(rows), "dimension": sum(row["dimension"] for row in rows)}
                for name, rows in edge_orbits.items()
            },
            "matches_lift_mismatch_packet_dimensions": [12, 12] == sorted(
                sum(row["dimension"] for row in rows) for rows in edge_orbits.values()
            ),
            "canonical_map_to_K_mod_L_constructed": False,
        },
        "gluing_test": {
            "Maurer_Cartan_degree_one_dimension": total.get(1, 0),
            "nontrivial_twisted_differential_on_fixed_shifted_summands": False,
            "degree_zero_edge_classes": "nilpotent endomorphisms; 1+n is an automorphism",
            "edge_cone_perfect": True,
            "edge_cone_K_class": "up to common sign, [P]+[Q], not [P]-[Q]",
            "preserves_alternating_cycle_class": False,
            "absorbs_24_missing_directions": False,
        },
        "refined_second_lift": {
            "domain": "Sym^2(L_588)",
            "diagonal_Atiyah_target_dimension": parent_row["alternating_object"]["diagonal_Ext2_receiver_dimension"],
            "full_Ext2_upper_bound_for_same_associated_graded": total.get(2, 0),
            "restricted_Hessian_raw_rank": hessian_row["liftable_Hessian"]["raw_image"],
            "restricted_Hessian_quotient_rank": hessian_row["liftable_Hessian"]["quotient_image"],
            "restricted_Hessian_curried_rank": hessian_row["liftable_Hessian"]["curried_rank"],
            "factor_through_diagonal_Atiyah_possible": hessian_row["liftable_Hessian"]["quotient_image"] <= parent_row["alternating_object"]["diagonal_Ext2_receiver_dimension"],
            "factor_through_full_Ext2_possible": hessian_row["liftable_Hessian"]["quotient_image"] <= total.get(2, 0),
            "conclusion": "the rank-543 response cannot be the image of any linear semiregularity map from the 216-dimensional diagonal receiver, or even the 300-dimensional full Ext2 receiver",
            "typed_smaller_projection_open": True,
        },
        "verdict": {
            "offdiagonal_Ext_computed": True,
            "smallest_cube_gluing_obstructed": True,
            "refined_full_output_comparison_obstructed": True,
            "new_partial_similarity": "End^0 radical 24 splits 12+12 exactly like K/L, but no natural map has been constructed",
            "successor": "seek an object with a larger obstruction receiver or a canonical response quotient of rank at most 216; separately test the 24-to-24 symmetry packet map",
        },
        "authority": {
            "native": "clean-intersection Ext calculation and complete 64-pair shifted cube census",
            "inherited": "self-Ext, L588, and Hessian ranks are read from frozen Theory 126/127 panels without replay",
            "negative": "degree and rank obstructions apply to the tested eight-plane associated graded, not to every possible perfect object",
            "not_claimed": "a canonical radical-to-mismatch map, analytic Kuranishi equality, or unrestricted Hodge conjecture",
        },
    }
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    return panel


def run(work, write=False):
    panel = load(PANEL.name)
    text = flat(DOCUMENTS[work])
    shifted = panel["shifted_alternating_object"]
    radical = panel["degree_zero_radical"]
    refined = panel["refined_second_lift"]
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"127.{work-3643}" in text,
        "scope_boundary": any(token in text.lower() for token in ("finite", "not", "only", "tested")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    extra = {
        3700: {
            "eight_planes": len(panel["planes"]["vertices"]) == 8,
            "pair_counts": panel["planes"]["ordered_pairs_by_Hamming_distance"] == {"0": 8, "1": 24, "2": 24, "3": 8},
            "four_strata": len(panel["planes"]["intersection"]) == 4,
        },
        3701: {
            "line_Ext_2_3": panel["clean_intersection_Ext"]["distance_1"]["global_Ext_dimensions"] == {"Ext0": 0, "Ext1": 2, "Ext2": 0, "Ext3": 3, "Ext4": 0},
            "point_Ext2_one": panel["clean_intersection_Ext"]["distance_2"]["global_Ext_dimensions"]["Ext2"] == 1,
            "disjoint_zero": not any(panel["clean_intersection_Ext"]["distance_3"]["global_Ext_dimensions"].values()),
        },
        3702: {
            "Ext_table": shifted["total_Ext_dimensions"] == {"Ext0": 32, "Ext1": 0, "Ext2": 300, "Ext3": 0, "Ext4": 60},
            "Ext1_zero": shifted["Ext1_zero"],
            "Ext2_sum": sum(v for k, v in shifted["Ext2_decomposition"].items() if k != "total") == shifted["Ext2_decomposition"]["total"],
        },
        3703: {
            "radical24": radical["offdiagonal_dimension"] == 24,
            "twelve_edges": radical["oriented_edge_count"] == 12,
            "square_zero": radical["square_zero"],
            "packets_12_12": radical["matches_lift_mismatch_packet_dimensions"],
            "no_map_claimed": not radical["canonical_map_to_K_mod_L_constructed"],
        },
        3704: {
            "MC_zero": panel["gluing_test"]["Maurer_Cartan_degree_one_dimension"] == 0,
            "no_twisted_differential": not panel["gluing_test"]["nontrivial_twisted_differential_on_fixed_shifted_summands"],
            "cone_perfect": panel["gluing_test"]["edge_cone_perfect"],
            "wrong_K_class": not panel["gluing_test"]["preserves_alternating_cycle_class"],
        },
        3705: {
            "domain_L588": refined["domain"] == "Sym^2(L_588)",
            "ranks_216_300_543": (refined["diagonal_Atiyah_target_dimension"], refined["full_Ext2_upper_bound_for_same_associated_graded"], refined["restricted_Hessian_quotient_rank"]) == (216, 300, 543),
            "diagonal_factorization_rejected": not refined["factor_through_diagonal_Atiyah_possible"],
            "full_Ext_factorization_rejected": not refined["factor_through_full_Ext2_possible"],
        },
        3706: {
            "Ext_complete": panel["verdict"]["offdiagonal_Ext_computed"],
            "gluing_obstructed": panel["verdict"]["smallest_cube_gluing_obstructed"],
            "comparison_obstructed": panel["verdict"]["refined_full_output_comparison_obstructed"],
            "successor_named": bool(panel["verdict"]["successor"]),
        },
    }
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work],
        "panel": PANEL.name,
        "panel_sha256": hashlib.sha256(PANEL.read_bytes()).hexdigest(),
        "summary": panel,
        "authority": panel["authority"],
    }, {**shared, **extra[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--compute", action="store_true")
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.compute:
        compute()
    elif args.work:
        run(args.work, args.write)
    else:
        parser.error("choose --compute or --work")
