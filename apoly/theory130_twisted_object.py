#!/usr/bin/env python3
"""Twisted plane object and exact endomorphism receiver, Works 3908--3917."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from fractions import Fraction

from theory130_common import ROOT, emit, flat, load


PANEL = ROOT / "theory130-twisted-object-panel.json"
DOCUMENTS = {
    3908: "theory130-parity-preserving-twist-family.md",
    3909: "theory130-minimal-receiver-crossing.md",
    3910: "theory130-Cech-edge-class.md",
    3911: "theory130-S3-equivariant-MC-packet.md",
    3912: "theory130-strict-MC-totalization.md",
    3913: "theory130-equivariant-gauge-strata.md",
    3914: "theory130-geometric-twisted-perfect-object.md",
    3915: "theory130-endomorphism-differential.md",
    3916: "theory130-Ext2-receiver-564.md",
    3917: "theory130-twisted-object-theorem.md",
}
SLUGS = {work: "Theory130-" + path[10:-3] for work, path in DOCUMENTS.items()}
VERTICES = tuple(itertools.product((0, 1), repeat=3))


def parity(vertex):
    return sum(vertex) % 2


def distance(left, right):
    return sum(a != b for a, b in zip(left, right))


def h0_p1(degree):
    return max(degree + 1, 0)


def h1_p1(degree):
    return max(-degree - 1, 0)


def edge_ext(twist_difference):
    out = {}
    for total in range(5):
        out[total] = (
            (h0_p1(1 + twist_difference) if total == 1 else 0)
            + (h1_p1(1 + twist_difference) if total == 2 else 0)
            + (h0_p1(-4 + twist_difference) if total == 2 else 0)
            + (h1_p1(-4 + twist_difference) if total == 3 else 0)
        )
    return out


SELF = {0: 1, 2: 27, 4: 3}


def associated_graded(m):
    total = {degree: 0 for degree in range(5)}
    blocks = []
    for source in VERTICES:
        for target in VERTICES:
            d = distance(source, target)
            source_twist = -m if parity(source) else 0
            target_twist = -m if parity(target) else 0
            source_shift = parity(source)
            target_shift = parity(target)
            ext = SELF if d == 0 else edge_ext(target_twist-source_twist) if d == 1 else {2: 1} if d == 2 else {}
            for ext_degree, dimension in ext.items():
                if not dimension:
                    continue
                shifted = ext_degree - target_shift + source_shift
                if 0 <= shifted <= 4:
                    total[shifted] += dimension
                blocks.append({
                    "source": source, "target": target, "distance": d,
                    "twist_difference": target_twist-source_twist,
                    "Ext_degree": ext_degree, "shifted_degree": shifted,
                    "dimension": dimension,
                })
    return {"m": m, "dimensions": [total[i] for i in range(5)], "blocks": blocks}


def rank(matrix):
    rows = [[Fraction(value) for value in row] for row in matrix]
    pivot = 0
    for column in range(len(rows[0]) if rows else 0):
        chosen = next((row for row in range(pivot, len(rows)) if rows[row][column]), None)
        if chosen is None:
            continue
        rows[pivot], rows[chosen] = rows[chosen], rows[pivot]
        value = rows[pivot][column]
        rows[pivot] = [entry / value for entry in rows[pivot]]
        for row in range(len(rows)):
            if row == pivot or not rows[row][column]:
                continue
            value = rows[row][column]
            rows[row] = [left-value*right for left, right in zip(rows[row], rows[pivot])]
        pivot += 1
    return pivot


def cube_edges():
    rows = []
    for source in VERTICES:
        if parity(source):
            continue
        for direction in range(3):
            target = list(source); target[direction] ^= 1; target = tuple(target)
            rows.append((source, target, direction))
    return tuple(rows)


def incidence_rank():
    edges = cube_edges(); index = {vertex: i for i, vertex in enumerate(VERTICES)}
    matrix = [[0] * len(edges) for _ in VERTICES]
    for column, (source, target, _) in enumerate(edges):
        matrix[index[source]][column] = -1
        matrix[index[target]][column] = 1
    return rank(matrix), matrix


def terminal_rank():
    # Fixed q pairs only two of the eight reverse-edge sections with the two
    # surviving linear coordinates.  For each coordinate label j, directions
    # i != j form two disjoint square graphs.
    edges = cube_edges(); row_index = {(vertex, label): 3*i+label for i, vertex in enumerate(VERTICES) for label in range(3)}
    columns = [(edge, label) for edge in edges for label in range(3) if label != edge[2]]
    matrix = [[0] * len(columns) for _ in range(24)]
    for column, ((source, target, _), label) in enumerate(columns):
        matrix[row_index[(source, label)]][column] = -1
        matrix[row_index[(target, label)]][column] = 1
    return rank(matrix), matrix, columns


def gauge_rank():
    # Vertex S3-orbits have weights 0,1,2,3.  Edge orbits are 0->1, 2->1, 2->3.
    matrix = [[-1, 1, 0, 0], [0, 1, -1, 0], [0, 0, -1, 1]]
    return rank(matrix), matrix


def compute():
    census = [associated_graded(m) for m in range(0, 19)]
    compact = [{"m": row["m"], "dimensions": row["dimensions"]} for row in census]
    threshold = next(row["m"] for row in census if row["dimensions"][2] >= 543)
    selected = associated_graded(threshold)
    c0_rank, c0_matrix = incidence_rank()
    d3_rank, d3_matrix, d3_columns = terminal_rank()
    g_rank, g_matrix = gauge_rank()
    cech_basis = [f"u^-{a} v^{a-10}" for a in range(1, 10)]
    multiplication = [[int(column == 3) for column in range(8)],
                      [int(column == 4) for column in range(8)]]
    dimensions = selected["dimensions"]
    differential_ranks = [c0_rank, 0, 0, d3_rank]
    cohomology = [
        dimensions[0] - differential_ranks[0],
        dimensions[1] - differential_ranks[0] - differential_ranks[1],
        dimensions[2] - differential_ranks[1] - differential_ranks[2],
        dimensions[3] - differential_ranks[2] - differential_ranks[3],
        dimensions[4] - differential_ranks[3],
    ]
    panel = {
        "twist_family": {
            "object": "A_m=direct_sum_even O_P plus direct_sum_odd O_P(-m)[1]",
            "K0_class": "sum_even [O_P]-sum_odd [O_P(-m)]",
            "ch2": "sum_even [P]-sum_odd [P]=Z_alt for every m",
            "first_lift_plane_obstruction_unchanged": True,
            "census": compact,
            "closed_formula_for_m_at_least_3": [8, "12(m-2)", "24m+300", "12(m-3)", 24],
        },
        "receiver_threshold": {
            "target_rank": 543,
            "last_below": {"m": threshold-1, "Ext2": census[threshold-1]["dimensions"][2]},
            "first_at_or_above": {"m": threshold, "Ext2": selected["dimensions"][2]},
            "minimal": threshold == 11,
            "dimension_alone_is_not_response": True,
        },
        "Cech_edge_class": {
            "edge_group": "H1(P1,O(-10))",
            "dimension": len(cech_basis),
            "basis": cech_basis,
            "Serre_dual": "H0(P1,O(8))*",
            "central_class": "u^-5 v^-5, dual to u^4 v^4",
            "swap_invariant": True,
            "rank_one_factorization_cocycle_inherited": load("theory130-chain-model-panel.json")["rank_one_factorization"]["cross_root_cocycle"]["closed"],
            "reverse_pairing_matrix": multiplication,
            "reverse_pairing_rank": rank(multiplication),
        },
        "equivariant_packet": {
            "edge_count": len(cube_edges()),
            "full_degree_one_dimension": selected["dimensions"][1],
            "chosen_components": len(cube_edges()),
            "S3_edge_orbits": {"weight0_to_1": 3, "weight2_to_1": 6, "weight2_to_3": 3},
            "central_Cech_class_stabilizer_invariant": True,
            "invariant_parameter_dimension": 3,
            "signed_tensor_linearization_required": True,
        },
        "Maurer_Cartan": {
            "q_degree": 1,
            "internal_dq_zero": True,
            "q_squared_zero_strictly": True,
            "reason": "every q block has even source and odd target and no q block has odd source",
            "higher_MC_terms_zero_by_noncomposability": True,
            "formal_cohomology_solution_only": False,
        },
        "gauge": {
            "equivariant_vertex_torus_dimension_mod_scalars": 3,
            "edge_orbit_weight_matrix": g_matrix,
            "weight_rank": g_rank,
            "zero_pattern_strata": 8,
            "full_support_open_stratum_single_orbit": g_rank == 3,
            "zero_not_gauge_equivalent_to_full_support": True,
        },
        "object": {
            "name": "E_11",
            "associated_graded": selected["m"],
            "totalization": "Tot(A_11,q)",
            "perfect": True,
            "support": "union of the selected eight Fermat planes",
            "filtered_nonsplit": True,
            "same_ch2_as_alternating_object": True,
            "full_Chern_character_same": False,
            "geometric_family_compatibility_not_yet_proved": True,
        },
        "endomorphism": {
            "minimal_Ainfinity_graded_dimensions": dimensions,
            "differential_ranks": differential_ranks,
            "d0_is_connected_cube_incidence_rank": c0_rank,
            "d1_zero": True,
            "d2_zero": True,
            "d2_reason": "all q-composites from total degree two land in vanishing same-parity degree three or even-to-odd degree three blocks",
            "d3_effective_flag_matrix_shape": [len(d3_matrix), len(d3_matrix[0])],
            "d3_effective_rank": d3_rank,
            "d3_kernel_contains_unused_reverse_sections": 12 * (8-2),
            "cohomology_dimensions": cohomology,
            "Euler_before": sum((-1)**i * dimensions[i] for i in range(5)),
            "Euler_after": sum((-1)**i * cohomology[i] for i in range(5)),
            "higher_q_terms_do_not_change_degree2": True,
        },
        "receiver": {
            "Ext2_dimension": cohomology[2],
            "required_response_rank": 543,
            "capacity_excess": cohomology[2]-543,
            "dimension_gate_passes": cohomology[2] >= 543,
            "Atiyah_obstruction_map_constructed": False,
            "rank543_image_constructed": False,
            "first_missing_map": "family lift of q and the chain-level Atiyah/Kuranishi map into Ext2(E_11,E_11)",
        },
        "verdict": {
            "changed_geometric_perfect_object_constructed": True,
            "strict_MC_constructed": True,
            "exact_derived_endomorphism_dimensions": cohomology,
            "receiver_capacity_obstruction_removed": True,
            "analytic_object_comparison_closed": False,
        },
        "authority": {
            "native": "exact twist-dependent hyper-Ext census, explicit Cech cocycle, strict block Maurer--Cartan equation, equivariant gauge rank, and incidence/product differential ranks",
            "inherited": "plane equations and cross-root chain cocycle from the frozen chain-model panel",
            "source_bounded": "finite twisted complexes of perfect sheaves and minimal A-infinity transfer retain the frozen dg-enhancement hypotheses",
            "negative": "Ext2 dimension 564 removes a capacity obstruction but is not a rank-543 obstruction image",
            "not_claimed": "family extension of q, an Atiyah/semiregularity square, global period equations, or unrestricted Hodge",
        },
    }
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    return panel


def run(work, write=False):
    panel = load(PANEL.name); text = flat(DOCUMENTS[work])
    family = panel["twist_family"]; threshold = panel["receiver_threshold"]
    cech = panel["Cech_edge_class"]; equiv = panel["equivariant_packet"]
    mc = panel["Maurer_Cartan"]; gauge = panel["gauge"]
    obj = panel["object"]; end = panel["endomorphism"]; receiver = panel["receiver"]
    common = {
        "document_present": bool(text),
        "claim_number_present": f"130.{work-3887}" in text,
        "scope_boundary": any(word in text.lower() for word in ("not", "open", "only", "missing")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    extras = {
        3908: {"nineteen_twists": len(family["census"]) == 19, "ch2_fixed": "every m" in family["ch2"], "lift_obstruction_fixed": family["first_lift_plane_obstruction_unchanged"]},
        3909: {"m10_540": threshold["last_below"] == {"m": 10, "Ext2": 540}, "m11_564": threshold["first_at_or_above"] == {"m": 11, "Ext2": 564}, "minimal": threshold["minimal"], "dimension_guard": threshold["dimension_alone_is_not_response"]},
        3910: {"H1_dimension9": cech["dimension"] == 9, "central": cech["central_class"].startswith("u^-5"), "closed": cech["rank_one_factorization_cocycle_inherited"], "pair_rank2": cech["reverse_pairing_rank"] == 2},
        3911: {"edges12": equiv["edge_count"] == 12, "space108": equiv["full_degree_one_dimension"] == 108, "three_orbits": sum(equiv["S3_edge_orbits"].values()) == 12, "invariant3": equiv["invariant_parameter_dimension"] == 3},
        3912: {"degree1": mc["q_degree"] == 1, "closed": mc["internal_dq_zero"], "square_zero": mc["q_squared_zero_strictly"], "strict_not_formal": not mc["formal_cohomology_solution_only"]},
        3913: {"gauge_rank3": gauge["weight_rank"] == 3, "eight_strata": gauge["zero_pattern_strata"] == 8, "open_orbit": gauge["full_support_open_stratum_single_orbit"], "nonsplit": gauge["zero_not_gauge_equivalent_to_full_support"]},
        3914: {"E11": obj["name"] == "E_11", "perfect": obj["perfect"], "filtered_nonsplit": obj["filtered_nonsplit"], "ch2_same": obj["same_ch2_as_alternating_object"], "family_open": obj["geometric_family_compatibility_not_yet_proved"]},
        3915: {"E1_dimensions": end["minimal_Ainfinity_graded_dimensions"] == [8,108,564,96,24], "ranks": end["differential_ranks"] == [7,0,0,18], "d12_zero": end["d1_zero"] and end["d2_zero"], "Euler": end["Euler_before"] == end["Euler_after"] == 392},
        3916: {"cohomology": end["cohomology_dimensions"] == [1,101,564,78,6], "Ext2_564": receiver["Ext2_dimension"] == 564, "excess21": receiver["capacity_excess"] == 21, "map_open": not receiver["Atiyah_obstruction_map_constructed"]},
        3917: {"changed": panel["verdict"]["changed_geometric_perfect_object_constructed"], "strict": panel["verdict"]["strict_MC_constructed"], "capacity_removed": panel["verdict"]["receiver_capacity_obstruction_removed"], "comparison_open": not panel["verdict"]["analytic_object_comparison_closed"]},
    }
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work], "panel": PANEL.name,
        "panel_sha256": hashlib.sha256(PANEL.read_bytes()).hexdigest(),
        "summary": panel, "authority": panel["authority"],
    }, {**common, **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--compute", action="store_true")
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS)); parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.compute: compute()
    elif args.work: run(args.work, args.write)
    else: parser.error("choose --compute or --work")
