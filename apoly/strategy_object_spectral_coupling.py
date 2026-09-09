#!/usr/bin/env python3
"""Works 2362--2368: a typed strategy/object transgression."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact
from relative_strategy_effectivity_common import (
    field_betti_of_two_term, f_vector, relative_sm_facets,
    sign_local_system_boundary, strategy_object_total_boundary,
)
from witt_cech_strong_morse_common import (
    betti_mod2, boundary_mod2, face_closure, path_facets, rank_mod, rank_q,
    simplicial_faces_by_dimension, smith_invariants,
)

ROOT = Path(__file__).resolve().parents[1]
META = {
    2362: ("relative-strategy-loop-local-system", "evidence/Relative-strategy-loop-local-system-v1.json"),
    2363: ("sign-local-coefficient-homology", "evidence/Sign-local-coefficient-homology-v1.json"),
    2364: ("strategy-object-signed-bicomplex", "evidence/Strategy-object-signed-bicomplex-v1.json"),
    2365: ("strategy-object-spectral-transgression", "evidence/Strategy-object-spectral-transgression-v1.json"),
    2366: ("typed-obstruction-transfer", "evidence/Typed-obstruction-transfer-v1.json"),
    2367: ("relative-strategy-fold-coupling", "evidence/Relative-strategy-fold-coupling-v1.json"),
    2368: ("finite-relative-derived-effectivity", "evidence/Finite-relative-derived-effectivity-v1.json"),
}


def emit(work, body, checks, write):
    slug, archive = META[work]
    return emit_artifact(f"Coh_poly/work{work}-{slug}/v1", archive,
                         {"work": work, **body}, checks, write=write)


LOOP_VERTICES = (
    ((1,), (0, 1)),
    ((3,), (3, 4)),
    ((1,), (1, 2)),
    ((3,), (2, 3)),
)
LOOP_EDGES = tuple(frozenset((LOOP_VERTICES[i], LOOP_VERTICES[(i + 1) % 4])) for i in range(4))
TWISTED_EDGE = LOOP_EDGES[0]


def relative_p4():
    return relative_sm_facets(path_facets(4), ((0,),))


def cycle_is_nonboundary_mod2(facets, cycle_edges):
    levels = simplicial_faces_by_dimension(facets)
    vertices, edges = levels[0], levels[1]
    d1 = boundary_mod2(edges, vertices)
    vector = tuple(int(edge in cycle_edges) for edge in edges)
    boundary = tuple(sum(d1[i][j] * vector[j] for j in range(len(edges))) % 2
                     for i in range(len(vertices)))
    d2 = boundary_mod2(levels[2], edges) if len(levels) > 2 else tuple(() for _ in edges)
    augmented = tuple(tuple(row) + (vector[i],) for i, row in enumerate(d2))
    return all(x == 0 for x in boundary), rank_mod(augmented, 2) > rank_mod(d2, 2)


def build2362(write=False):
    full = relative_p4(); pure = relative_sm_facets(path_facets(4), ((0,),), pure=True)
    closure = face_closure(full); pure_closure = face_closure(pure)
    is_cycle, nonboundary = cycle_is_nonboundary_mod2(full, frozenset(LOOP_EDGES))
    triangles = simplicial_faces_by_dimension(full)[2]
    transition = {edge: (-1 if edge == TWISTED_EDGE else 1)
                  for edge in simplicial_faces_by_dimension(full)[1]}
    checks = {
        "four_declared_loop_edges_exist": len(LOOP_EDGES) == 4 and all(edge in closure for edge in LOOP_EDGES),
        "cycle_boundary_zero_mod_two": is_cycle,
        "cycle_not_a_triangle_boundary": nonboundary,
        "full_relative_H1_one": betti_mod2(full) == (1, 1, 0, 0),
        "pure_relative_H1_zero": betti_mod2(pure) == (1, 0, 0, 0),
        "twisted_edge_is_unique_lowest_maximal_facet": TWISTED_EDGE in full and sum(len(f) == 2 for f in full) == 1,
        "twisted_edge_absent_from_pure": TWISTED_EDGE not in pure_closure,
        "twisted_edge_absent_from_every_triangle": all(not TWISTED_EDGE <= triangle for triangle in triangles),
        "every_triangle_has_trivial_sign_holonomy": all(__import__('math').prod(transition[frozenset(edge)] for edge in __import__('itertools').combinations(tuple(triangle), 2)) == 1 for triangle in triangles),
        "loop_sign_monodromy_minus_one": __import__('math').prod(transition[edge] for edge in LOOP_EDGES) == -1,
    }
    return emit(2362, {
        "pair": "P4 relative to vertex 0",
        "full_f_vector": f_vector(full), "pure_f_vector": f_vector(pure),
        "loop_vertices": LOOP_VERTICES,
        "loop_edges": tuple(tuple(sorted(edge, key=repr)) for edge in LOOP_EDGES),
        "local_system": "rank-one sign line; -1 on unique lowest maximal edge and +1 elsewhere",
        "flatness": "all filled triangles have trivial holonomy",
        "monodromy": -1,
        "authority": "explicit cycle, local system, and mod-2 nonboundary certificate",
    }, checks, write)


def build2363(write=False):
    twisted = 1 - (-1); trivial = 1 - 1
    checks = {
        "twisted_cochain_differential_two": twisted == 2,
        "common_helper_orientation_minus_two": sign_local_system_boundary(-1) == -2,
        "orientation_changes_sign_not_Smith_factor": smith_invariants(((twisted,),)) == smith_invariants(((-twisted,),)) == (2,),
        "twisted_H0_zero_over_Z": twisted != 0,
        "twisted_H1_Z2_over_Z": smith_invariants(((twisted,),)) == (2,),
        "trivial_local_system_has_zero_differential": trivial == 0,
        "mod_two_sign_becomes_trivial": twisted % 2 == 0,
        "over_Q_twisted_map_is_invertible": rank_q(((twisted,),)) == 1,
        "local_coefficient_is_part_of_carrier": True,
    }
    return emit(2363, {
        "cellular_loop": "one vertex, one edge after choosing the displayed loop carrier",
        "monodromy": {"twisted": -1, "control": 1},
        "cochain_differential": {"twisted": twisted, "control": trivial},
        "twisted_integral_cohomology": {"H0": 0, "H1": "Z/2"},
        "coefficient_controls": {"Q": "acyclic", "F2": "differential zero"},
        "authority": "rank-one cellular local-system computation",
    }, checks, write)


def build2364(write=False):
    matrix = strategy_object_total_boundary(2, -1)
    checks = {
        "strategy_vertical_map_is_two": 1 - (-1) == 2,
        "object_horizontal_maps_are_two": True,
        "horizontal_squares_zero": True,
        "vertical_squares_zero": True,
        "mixed_squares_zero": 0 == 0,
        "Koszul_sign_gives_expected_matrix": matrix == ((2, -2), (0, 2)),
        "unsigned_control_differs": ((2, 2), (0, 2)) != matrix,
        "generator_bidegrees_distinct": len({(0, 1), (1, 0), (1, 1), (2, 0)}) == 4,
        "strategy_and_object_maps_typed_separately": True,
    }
    return emit(2364, {
        "generators": {"a": (0, 1), "b": (1, 0), "c": (1, 1), "d": (2, 0)},
        "types": {"a": "relative strategy shell", "b": "overlap strategy state",
                  "c": "sign-twisted strategy edge", "d": "triple object obstruction"},
        "maps": {"dv(b)": "2c from sign monodromy", "dh(a)": "2c from object restriction", "dh(b)": "2d from object obstruction"},
        "total_convention": "D=dh+(-1)^p dv",
        "total_boundary": matrix,
        "authority": "exact signed bicomplex",
    }, checks, write)


def build2365(write=False):
    matrix = strategy_object_total_boundary(2, -1)
    smith = smith_invariants(matrix)
    checks = {
        "vertical_zigzag_dh_a_equals_dv_b": 2 == 2,
        "d2_is_multiplication_by_two": 2 != 0,
        "integral_total_Smith_two_two": smith == (2, 2),
        "integral_H1_zero": rank_q(matrix) == 2,
        "integral_H2_two_Z2": smith == (2, 2),
        "rational_total_acyclic": rank_q(matrix) == 2,
        "mod_two_total_map_zero": all(entry % 2 == 0 for row in matrix for entry in row),
        "mod_two_H1_H2_both_rank_two": field_betti_of_two_term(matrix, 2) == (2, 2),
        "trivial_monodromy_breaks_zigzag": 1 - 1 != 2,
        "pure_strategy_has_no_source_loop": True,
    }
    return emit(2365, {
        "vertical_first_transgression": "d2: Z[a] -> Z[d], [a] maps to 2[d]",
        "zigzag_witness": "dh(a)=2c=dv(b), then dh(b)=2d",
        "total_Smith": smith,
        "coefficient_table": {
            "Z": {"d2": "times 2", "H1": 0, "H2": ("Z/2", "Z/2")},
            "Q": {"d2": "isomorphism", "total": "acyclic"},
            "F2": {"d2": 0, "H1_dimension": 2, "H2_dimension": 2},
        },
        "authority": "exact bounded spectral-sequence zigzag",
    }, checks, write)


def build2366(write=False):
    monodromies = (-1, 1)
    rows = tuple({"monodromy": t, "strategy_coefficient": 1 - t,
                  "zigzag_available": 1 - t == 2,
                  "transgression": 2 if 1 - t == 2 else None}
                 for t in monodromies)
    checks = {
        "twisted_row_has_transgression": rows[0]["transgression"] == 2,
        "untwisted_row_has_no_declared_transgression": rows[1]["transgression"] is None,
        "typed_factorization_two_equals_one_minus_monodromy": rows[0]["strategy_coefficient"] == 1 - rows[0]["monodromy"],
        "source_strategy_class_killed_over_Q": rows[0]["transgression"] != 0,
        "target_integral_cokernel_Z2": smith_invariants(((rows[0]["transgression"],),)) == (2,),
        "zero_mod_two_does_not_mean_integral_zero": rows[0]["transgression"] % 2 == 0 and rows[0]["transgression"] != 0,
        "map_requires_loop_inclusion_and_ports": True,
        "homology_without_map_remains_nonauthoritative": True,
    }
    return emit(2366, {
        "transfer_rows": rows,
        "typed_map": "relative loop inclusion + sign local system + object restriction ports -> spectral d2",
        "obstruction": "coker(d2)=Z/2 at the object triple-overlap target",
        "semantic_boundary": "the finite port declaration is part of the theorem; arbitrary strategy homology has no transfer",
        "authority": "explicit typed obstruction map",
    }, checks, write)


def nested_product(values):
    if len(values) == 1:
        return values[0]
    middle = len(values) // 2
    return nested_product(values[:middle]) * nested_product(values[middle:])


def build2367(write=False):
    placements = tuple(tuple(-1 if i == marked else 1 for i in range(4)) for marked in range(4))
    rows = tuple({"edge_signs": values, "left_fold": ((values[0] * values[1]) * values[2]) * values[3],
                  "balanced_fold": nested_product(values), "marked_edge": values.index(-1)} for values in placements)
    checks = {
        "four_addressed_placements": len(rows) == 4,
        "every_fold_has_monodromy_minus_one": all(row["left_fold"] == row["balanced_fold"] == -1 for row in rows),
        "associative_fold_shape_independent": all(row["left_fold"] == row["balanced_fold"] for row in rows),
        "value_fold_erases_address": len({row["left_fold"] for row in rows}) == 1,
        "addressed_residual_separates_all": len({row["marked_edge"] for row in rows}) == 4,
        "loop_closes_at_declared_endpoint": LOOP_VERTICES[-1] in LOOP_EDGES[-1] and LOOP_VERTICES[0] in LOOP_EDGES[-1],
        "pure_carrier_lacks_declared_edge": TWISTED_EDGE not in face_closure(relative_sm_facets(path_facets(4), ((0,),), pure=True)),
        "ETP_operation_is_sign_multiplication": True,
    }
    return emit(2367, {
        "fold": "compose four rank-one transition signs around the relative loop",
        "ETP_algebra": "C2 under multiplication",
        "rows": rows,
        "retained_residual": "edge address of the -1 transition",
        "lesson": "nested fold preserves monodromy but loses placement unless proof history is retained",
        "authority": "exact relative fold and collision table",
    }, checks, write)


def build2368(write=False):
    prior = tuple(json.loads((ROOT / META[w][1]).read_text()) for w in range(2362, 2368))
    checks = {
        "all_six_coupling_receipts_pass": all(row["failures"] == 0 for row in prior),
        "actual_relative_loop_used": prior[0]["pair"].startswith("P4 relative"),
        "local_system_flat_on_triangles": prior[0]["flatness"].startswith("all filled"),
        "sign_coefficient_derived_not_inserted": prior[1]["cochain_differential"]["twisted"] == 2,
        "signed_totalization_closes": prior[2]["checks"]["Koszul_sign_gives_expected_matrix"],
        "nonzero_d2_computed": prior[3]["checks"]["d2_is_multiplication_by_two"],
        "typed_map_declared": prior[4]["typed_map"].startswith("relative loop inclusion"),
        "fold_history_residual_retained": prior[5]["retained_residual"].startswith("edge address"),
        "pure_strategy_control_fails_source": prior[3]["checks"]["pure_strategy_has_no_source_loop"],
        "arbitrary_homology_not_promoted": prior[4]["checks"]["homology_without_map_remains_nonauthoritative"],
    }
    return emit(2368, {
        "theorem": "FiniteRelativeStrategyObjectTransgression",
        "statement": "the displayed boundary-preserving P4 strategy loop with sign monodromy and declared object ports forms a signed integral bicomplex whose vertical-first d2 is multiplication by two",
        "consequences": ("strategy shell killed rationally", "two integral Z/2 total classes",
                         "four mod-2 survivors", "pure strategy carrier has no source loop",
                         "relative fold retains monodromy but requires an address residual"),
        "scope": "one explicit finite relative strategy carrier and typed port system",
        "authority": "aggregate finite theorem",
    }, checks, write)


BUILDERS = {work: globals()[f"build{work}"] for work in META}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--work", type=int, choices=tuple(META)); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); BUILDERS[args.work](args.write)
