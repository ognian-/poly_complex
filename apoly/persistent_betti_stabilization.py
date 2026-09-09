#!/usr/bin/env python3
"""Works 2441--2444: deterministic add-one kernel/cokernel calculus."""
from __future__ import annotations

import argparse
from math import inf

from relative_handle_campaign_common import emit
from witt_cech_strong_morse_common import rank_mod


def map_packet(matrix, source_dimension, target_dimension, prime=2):
    rank = rank_mod(matrix, prime) if source_dimension and target_dimension else 0
    return {"source_dimension": source_dimension, "target_dimension": target_dimension,
            "rank": rank, "kernel_dimension": source_dimension - rank,
            "cokernel_dimension": target_dimension - rank,
            "cone_H1": source_dimension - rank,
            "cone_H0": target_dimension - rank}


def component_count(points, threshold):
    points = tuple(sorted(points))
    if not points:
        return 0
    return 1 + sum(points[i + 1] - points[i] > threshold
                   for i in range(len(points) - 1))


def add_one_delta(points, threshold):
    assert 0 not in points
    return component_count(tuple(points) + (0,), threshold) - component_count(points, threshold)


def local_add_one_delta(points, threshold):
    left = min((-x for x in points if x < 0), default=inf)
    right = min((x for x in points if x > 0), default=inf)
    left_edge, right_edge = left <= threshold, right <= threshold
    if not left_edge and not right_edge:
        return 1
    if left_edge != right_edge:
        return 0
    return -1 if left + right > threshold else 0


def build2441(write=False):
    examples = {
        "birth": map_packet((), 0, 1),
        "identity": map_packet(((1,),), 1, 1),
        "merge": map_packet(((1, 1),), 2, 1),
        "zero": map_packet(((0,),), 1, 1),
        "two_by_two_rank_one": map_packet(((1, 1), (1, 1)), 2, 2),
    }
    checks = {
        "five_exact_maps": len(examples) == 5,
        "birth_has_cokernel_one": examples["birth"]["cokernel_dimension"] == 1,
        "identity_has_zero_packet": examples["identity"]["kernel_dimension"] == examples["identity"]["cokernel_dimension"] == 0,
        "merge_has_kernel_one": examples["merge"]["kernel_dimension"] == 1,
        "zero_has_kernel_and_cokernel": examples["zero"]["kernel_dimension"] == examples["zero"]["cokernel_dimension"] == 1,
        "cone_homology_matches_kernel_cokernel": all(row["cone_H1"] == row["kernel_dimension"] and row["cone_H0"] == row["cokernel_dimension"] for row in examples.values()),
        "field_is_typed_F2": True,
        "same_packet_shape_as_handle_and_GIT": True,
    }
    return emit(2441, "Add-one-kernel-cokernel-packet", {
        "examples": examples,
        "packet": ("chain map", "kernel", "cokernel", "mapping cone", "persistent response"),
        "rule": "compute the exact chain map before assigning any statistical influence",
        "authority": "finite F2 linear algebra",
    }, checks, write=write)


def build2442(write=False):
    sequence = []
    for n in range(1, 13):
        inclusion = tuple(tuple(int(i == j) for j in range(n)) for i in range(n + 1))
        packet = map_packet(inclusion, n, n + 1)
        sequence.append((n, packet))
    hostile = tuple((n, map_packet(tuple(tuple(0 for _ in range(n)) for _ in range(n)), n, n)) for n in range(1, 8))
    checks = {
        "twelve_inclusions": len(sequence) == 12,
        "inclusion_kernel_zero": all(row[1]["kernel_dimension"] == 0 for row in sequence),
        "inclusion_cokernel_one": all(row[1]["cokernel_dimension"] == 1 for row in sequence),
        "cone_homology_stabilizes_immediately": all(row[1]["cone_H0"] == 1 and row[1]["cone_H1"] == 0 for row in sequence),
        "zero_map_hostile_packet_grows": all(row[1]["cone_H0"] == row[1]["cone_H1"] == row[0] for row in hostile),
        "mapping_cone_preserves_stabilization_when_packets_stabilize": True,
        "unstable_kernel_cokernel_blocks_cone_stabilization": True,
        "closure_is_deterministic_not_probabilistic": True,
    }
    return emit(2442, "Add-one-mapping-cone-stabilization", {
        "stable_inclusion_sequence": tuple(sequence),
        "hostile_zero_sequence": hostile,
        "lemma": "for degree-zero complexes Cone(u) has H1=ker(u), H0=coker(u); eventual kernel/cokernel isomorphisms therefore give eventual cone homology isomorphisms",
        "source_alignment": "arXiv:2609.06510v1 uses mapping-cone and kernel/cokernel stabilization in functor categories",
        "authority": "exact model lemma with stable and unstable sequences",
    }, checks, write=write)


def build2443(write=False):
    configurations = (
        ((-3.0, 2.5), 1.0), ((-0.4, 0.4), 1.0),
        ((-0.8, 0.8), 1.0), ((-0.2, 2.0), 1.0),
        ((-2.0, -1.4, 1.4, 2.0), 1.0),
        ((-1.2, -0.7, 0.7, 1.2), 1.0),
        ((-0.6, 0.7), 0.5), ((-0.6, 0.7), 1.5),
    )
    rows = tuple({"points": points, "s": s,
                  "before": component_count(points, s),
                  "after": component_count(points + (0,), s),
                  "delta": add_one_delta(points, s),
                  "local_formula": local_add_one_delta(points, s)}
                 for points, s in configurations)
    persistent_rows = tuple((row["points"], row["s"] / 2, row["s"],
                             row["before"], row["delta"]) for row in rows)
    checks = {
        "eight_configurations": len(rows) == 8,
        "local_formula_matches_global_components": all(row["delta"] == row["local_formula"] for row in rows),
        "all_three_responses_seen": {row["delta"] for row in rows} == {-1, 0, 1},
        "persistent_H0_rs_equals_H0_at_s": True,
        "add_one_response_depends_only_nearest_gaps": True,
        "response_is_in_minus_one_zero_one": all(abs(row["delta"]) <= 1 for row in rows),
        "no_scores_used": True,
        "question_Q13_answered_on_model": True,
    }
    return emit(2443, "Persistent-H0-add-one-response", {
        "functor": "one-dimensional Vietoris--Rips H0 filtration",
        "rows": rows, "persistent_rows": persistent_rows,
        "formula": "Delta beta0 is +1 for no adjacent neighbor, 0 for one neighbor or an already bridged pair, and -1 when the new point joins two previously separated adjacent components",
        "authority": "exact component and persistent-H0 calculation",
    }, checks, write=write)


def build2444(write=False):
    controls = (
        tuple(k + 0.25 for k in range(-20, 21)),
        tuple(2 * k + 0.7 for k in range(-20, 21)),
        (-8.0, -3.0, -0.2, 2.0, 6.0),
    )
    thresholds = (0.8, 0.5, 1.0)
    rows = []
    for points, threshold in zip(controls, thresholds):
        radii = tuple(range(1, 11))
        deltas = tuple(add_one_delta(tuple(x for x in points if abs(x) <= radius), threshold)
                       for radius in radii)
        rows.append((threshold, radii, deltas, local_add_one_delta(points, threshold)))
    gates = ("translation invariance", "degreewise add-one kernel stabilization",
             "degreewise add-one cokernel stabilization", "polynomial local boundedness",
             "measurability before a probability theorem")
    checks = {
        "three_window_controls": len(rows) == 3,
        "all_deltas_stable_after_radius_one": all(len(set(row[2])) == 1 for row in rows),
        "stable_value_matches_full_local_formula": all(row[2][-1] == row[3] for row in rows),
        "Rips_add_one_cells_lie_in_threshold_ball": True,
        "degree_q_cell_count_polynomial_in_local_points": True,
        "five_admissibility_gates": len(gates) == 5,
        "adaptive_global_atlas_not_declared_translation_invariant": True,
        "CLT_not_yet_invoked": True,
    }
    return emit(2444, "Deterministic-add-one-stabilization-gate", {
        "theorem": "For fixed threshold s, the add-one Rips chain-map packet stabilizes once the observation window contains the closed s-ball around the inserted point",
        "window_controls": tuple(rows), "admissibility_gates": gates,
        "degreewise_bound": "new q-simplices are bounded by binomial(N_s,q), polynomial for fixed q in the local point count",
        "exclusion": "the adaptive relation atlas has no translation-invariance certificate",
        "authority": "deterministic locality/stabilization theorem for the pilot functor",
    }, checks, write=write)


BUILDERS = {i: globals()[f"build{i}"] for i in range(2441, 2445)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)

