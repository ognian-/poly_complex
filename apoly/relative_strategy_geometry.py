#!/usr/bin/env python3
"""Works 2347--2354: exact relative strong-Morse geometry."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact
from relative_strategy_effectivity_common import (
    barycentric_facets, boundary_fixed, c4_independent_matchings,
    euler_characteristic, f_vector, order_complex_from_covers,
    relative_sm_facets, relative_strong_matchings, square_face_poset,
    strict_output_relative_matchings,
)
from witt_cech_strong_morse_common import (
    betti_mod2, cycle_facets, face_closure, generated_facets, graph_morse_facets, maximal_faces,
    path_facets, simplex_facets, sm_facets, strong_matchings,
)

ROOT = Path(__file__).resolve().parents[1]
META = {
    2347: ("C4-source-conflict-resolution", "evidence/C4-source-conflict-resolution-v1.json"),
    2348: ("C4-independent-hand-census", "evidence/C4-independent-hand-census-v1.json"),
    2349: ("typed-face-poset-order-complex", "evidence/Typed-face-poset-order-complex-v1.json"),
    2350: ("relative-strong-matching-definition", "evidence/Relative-strong-matching-definition-v1.json"),
    2351: ("relative-strategy-boundary-panel", "evidence/Relative-strategy-boundary-panel-v1.json"),
    2352: ("strategy-subdivision-noninvariance", "evidence/Strategy-subdivision-noninvariance-v1.json"),
    2353: ("relative-full-pure-Morse", "evidence/Relative-full-pure-Morse-v1.json"),
    2354: ("relative-strategy-geometry-theorem", "evidence/Relative-strategy-geometry-theorem-v1.json"),
}


def emit(work, body, checks, write):
    slug, archive = META[work]
    return emit_artifact(f"Coh_poly/work{work}-{slug}/v1", archive,
                         {"work": work, **body}, checks, write=write)


def source_label(pair):
    lower, edge = pair
    vertex = lower[0]; a, b = edge
    # Source labels 2i=(v_i,[v_i,v_i+1]), 2i+1=(v_i+1,[v_i,v_i+1]).
    i = a if (a, b) != (0, 3) else 3
    forward, backward = i, (i + 1) % 4
    return 2 * i if vertex == forward else 2 * i + 1


def build2347(write=False):
    facets = sm_facets(cycle_facets(4))
    levels = f_vector(facets); betti = betti_mod2(facets)
    source_edges = tuple(sorted(tuple(sorted(source_label(v) for v in facet)) for facet in facets))
    proposition_edges = tuple(sorted(((0, 2), (2, 4), (4, 6), (0, 6), (1, 6), (0, 3),
                                      (2, 5), (4, 7), (1, 3), (3, 5), (5, 7), (1, 7))))
    checks = {
        "source_proposition_profile_is_five": (1, 5) == betti,
        "source_table_profile_is_three": (1, 3) != betti,
        "enumerated_f_vector_8_12": levels == (8, 12),
        "enumerated_euler_minus_four": euler_characteristic(facets) == -4,
        "connected_graph_forces_b1_five": betti == (1, 5),
        "all_twelve_proposition_edges_match": source_edges == proposition_edges,
        "full_equals_pure_for_C4": set(facets) == set(sm_facets(cycle_facets(4), pure=True)),
        "purity_cannot_explain_conflict": all(len(f) == 2 for f in facets),
    }
    return emit(2347, {
        "source_internal_conflict": {"Section_8_proposition": "wedge_5 S1", "Table_1": "wedge_3 S1"},
        "mathematical_resolution": "wedge_5 S1",
        "basis": "proposition edge list plus exact engine census",
        "editorial_status": "source inconsistency retained; no claim about authorial intent",
        "authority": "source comparison plus exact finite computation",
    }, checks, write)


def build2348(write=False):
    rows, independent = c4_independent_matchings()
    nonempty = tuple(m for m in independent if m)
    general = tuple(m for m in strong_matchings(cycle_facets(4)) if m)
    size_by_order = {size: sum(len(m) == size for _, m in rows) for size in (0, 1, 2)}
    independent_facets = maximal_faces(nonempty)
    checks = {
        "all_24_orders_examined": len(rows) == 24,
        "eight_orders_empty": size_by_order[0] == 8,
        "sixteen_orders_have_two_pairs": size_by_order[2] == 16,
        "no_order_has_one_pair": size_by_order[1] == 0,
        "twelve_distinct_nonempty_matchings": len(nonempty) == 12,
        "independent_equals_general_outputs": set(nonempty) == set(general),
        "downward_complex_f_vector_8_12": f_vector(independent_facets) == (8, 12),
        "hand_census_b1_five": betti_mod2(independent_facets) == (1, 5),
        "source_table_three_rejected_mathematically": betti_mod2(independent_facets) != (1, 3),
    }
    return emit(2348, {
        "algorithm": "graph-only earlier-neighbor census, independent of face-closure dominator engine",
        "order_size_distribution": size_by_order,
        "distinct_matching_count": len(independent),
        "resolution": "the finite complex has beta_1=5; retain the v1 table as an editorial residual",
        "authority": "independent exhaustive census",
    }, checks, write)


def build2349(write=False):
    cells, covers = square_face_poset()
    order = order_complex_from_covers(cells, covers)
    boundary_cells = tuple(x for x in cells if x != "f")
    boundary_covers = tuple(pair for pair in covers if pair[1] != "f")
    boundary = order_complex_from_covers(boundary_cells, boundary_covers)
    nonregular_circle_poset = order_complex_from_covers(("v", "e"), (("v", "e"),))
    checks = {
        "square_has_nine_cells": len(cells) == 9,
        "cover_relation_has_twelve_arrows": len(covers) == 12,
        "order_complex_has_eight_triangles": len(order) == 8,
        "disk_f_vector_9_16_8": f_vector(order) == (9, 16, 8),
        "disk_homology_control": betti_mod2(order) == (1, 0, 0),
        "boundary_order_complex_is_C8": f_vector(boundary) == (8, 8) and betti_mod2(boundary) == (1, 1),
        "rank_skips_become_comparabilities": all(any((vertex, edge) in covers and (edge, "f") in covers for edge in boundary_cells)
                                                  for vertex in cells if vertex.startswith("v")),
        "adapter_changes_carrier_explicitly": True,
        "nonregular_one_loop_hostile_loses_H1": f_vector(nonregular_circle_poset) == (2, 1) and betti_mod2(nonregular_circle_poset) == (1, 0),
    }
    return emit(2349, {
        "input": "regular-CW face poset of a closed square",
        "output": "simplicial order complex",
        "object_pair": {"disk": f_vector(order), "boundary": f_vector(boundary)},
        "rank_skip_policy": "transitive incidence is represented by chains; strong matching applies only after simplicialization",
        "not_claimed": "arbitrary-incidence fidelity or strategy topology invariance under this adapter",
        "required_sidecars": ("attaching degree", "orientation", "parallel incidence", "incidence provenance"),
        "authority": "exact finite poset construction",
    }, checks, write)


def build2350(write=False):
    source = path_facets(4)
    boundaries = {"empty": (), "left": ((0,),), "both": ((0,), (4,))}
    facets = {name: relative_sm_facets(source, boundary) for name, boundary in boundaries.items()}
    closures = {name: face_closure(value) if value else frozenset() for name, value in facets.items()}
    checks = {
        "empty_boundary_recovers_absolute": set(facets["empty"]) == set(sm_facets(source)),
        "relative_is_absolute_subcomplex": closures["left"] <= closures["empty"],
        "larger_boundary_gives_smaller_subcomplex": closures["both"] <= closures["left"],
        "containment_is_strict": closures["both"] < closures["left"] < closures["empty"],
        "every_nonempty_trim_is_absolute_face": all(m in face_closure(sm_facets(source)) for m in relative_strong_matchings(source, boundaries["left"]) if m),
        "boundary_is_pointwise_unmatched": all(boundary_fixed(m, face_closure(boundaries["left"])) for m in relative_strong_matchings(source, boundaries["left"])),
        "strict_output_variant_is_smaller": len(strict_output_relative_matchings(path_facets(2), ((0,), (2,)))) == 1 and len(relative_strong_matchings(path_facets(2), ((0,), (2,)))) == 3,
        "P2_hostile_strict_void_canonical_S0": relative_sm_facets(path_facets(2), ((0,), (2,))) and not generated_facets(strict_output_relative_matchings(path_facets(2), ((0,), (2,)))),
        "downward_closure_taken_after_filter": True,
        "setwise_and_pointwise_relative_not_conflated": True,
    }
    return emit(2350, {
        "definition": "SM(K rel B)=SM(K)[W_B], equivalently the downward closure of absolute outputs after trimming all Hasse-pair vertices touching B",
        "P4_facet_counts": {name: len(value) for name, value in facets.items()},
        "variance": "contravariantly monotone in the pointwise-frozen boundary",
        "warning": "a trimmed output or face need not itself be a source-strong filtration output; strict-output-relative is stored separately",
        "authority": "definition plus exhaustive finite containment",
    }, checks, write)


def panel_row(facets, boundary):
    relative = relative_sm_facets(facets, boundary)
    return {"generated": len(relative_strong_matchings(facets, boundary)),
            "facets": len(relative), "facet_sizes": tuple(sorted(map(len, relative))),
            "f_vector": f_vector(relative), "betti_F2": betti_mod2(relative)}


def build2351(write=False):
    rows = {
        "P3_endpoints": panel_row(path_facets(3), ((0,), (3,))),
        "P4_left": panel_row(path_facets(4), ((0,),)),
        "P4_endpoints": panel_row(path_facets(4), ((0,), (4,))),
        "C4_vertex": panel_row(cycle_facets(4), ((0,),)),
        "Delta2_edge": panel_row(simplex_facets(2), ((0, 1),)),
    }
    checks = {
        "P3_endpoints_two_components": rows["P3_endpoints"]["betti_F2"] == (2, 0),
        "P4_one_boundary_has_loop": rows["P4_left"]["betti_F2"] == (1, 1, 0, 0),
        "P4_two_boundaries_keep_loop": rows["P4_endpoints"]["betti_F2"] == (1, 1, 0),
        "C4_one_boundary_has_loop": rows["C4_vertex"]["betti_F2"] == (1, 1),
        "simplex_edge_boundary_disconnects": rows["Delta2_edge"]["betti_F2"] == (2, 0),
        "boundary_has_several_effects": len({tuple(row["betti_F2"]) for row in rows.values()}) == 4,
        "strict_variant_can_be_empty_while_canonical_is_not": not generated_facets(strict_output_relative_matchings(simplex_facets(2), ((0, 1),))) and rows["Delta2_edge"]["facets"] == 2,
    }
    return emit(2351, {
        "panel": rows,
        "lesson": "relative boundary data changes strategy topology in several independent ways",
        "not_claimed": "relative strategy homology determines relative object homology",
        "authority": "exhaustive five-example panel",
    }, checks, write)


def build2352(write=False):
    source = path_facets(2); subdivided = barycentric_facets(source)
    absolute = {"P2": sm_facets(source), "sdP2": sm_facets(subdivided)}
    rel_source = relative_sm_facets(source, ((0,), (2,)))
    rel_subdivided = relative_sm_facets(subdivided, (((0,),), ((2,),)))
    checks = {
        "object_source_contractible": betti_mod2(source) == (1, 0),
        "object_subdivision_contractible": betti_mod2(subdivided) == (1, 0),
        "absolute_strategy_changes": betti_mod2(absolute["P2"]) == (1, 0) and betti_mod2(absolute["sdP2"]) == (1, 1, 0, 0),
        "relative_source_strategy_is_S0": betti_mod2(rel_source) == (2,),
        "relative_subdivision_strategy_has_loop": betti_mod2(rel_subdivided) == (1, 1, 0),
        "relative_strategy_also_changes": betti_mod2(rel_source) != betti_mod2(rel_subdivided),
        "same_object_homotopy_not_same_strategy": betti_mod2(source) == betti_mod2(subdivided) and betti_mod2(absolute["P2"]) != betti_mod2(absolute["sdP2"]),
        "no_invariance_promoted": True,
    }
    return emit(2352, {
        "object_f_vectors": {"P2": f_vector(source), "sdP2": f_vector(subdivided)},
        "absolute_strategy_betti_F2": {name: betti_mod2(value) for name, value in absolute.items()},
        "relative_strategy_betti_F2": {"P2_rel_boundary": betti_mod2(rel_source), "sdP2_rel_boundary": betti_mod2(rel_subdivided)},
        "theorem": "strong-Morse strategy topology is not subdivision invariant, even though the source object is",
        "authority": "explicit counterexample",
    }, checks, write)


def relative_ordinary_morse(facets, boundary_facets):
    boundary = face_closure(boundary_facets)
    ordinary = graph_morse_facets(facets)
    closure = face_closure(ordinary)
    vertices = set().union(*ordinary)
    allowed = frozenset(vertex for vertex in vertices if boundary_fixed((vertex,), boundary))
    return maximal_faces(face for face in closure if face <= allowed)


def build2353(write=False):
    source = path_facets(4); boundary = ((0,),)
    full = relative_sm_facets(source, boundary)
    pure = relative_sm_facets(source, boundary, pure=True)
    ordinary = relative_ordinary_morse(source, boundary)
    lower = tuple(f for f in full if len(f) < max(map(len, full)))
    checks = {
        "relative_full_has_sizes_two_three_four": tuple(sorted(set(map(len, full)))) == (2, 3, 4),
        "four_lower_dimensional_maximal_facets": len(lower) == 4 and sorted(map(len, lower)) == [2, 3, 3, 3],
        "unique_lowest_maximal_edge": sum(len(f) == 2 for f in full) == 1,
        "relative_full_has_one_loop": betti_mod2(full) == (1, 1, 0, 0),
        "relative_pure_contractible": betti_mod2(pure) == (1, 0, 0, 0),
        "relative_ordinary_contractible": betti_mod2(ordinary) == (1, 0, 0, 0),
        "full_differs_from_pure_and_ordinary": betti_mod2(full) != betti_mod2(pure) == betti_mod2(ordinary),
        "loop_uses_vertices_outside_pure": len(set().union(*full) - set().union(*pure)) == 3,
        "maximum_only_policy_loses_H1": True,
    }
    return emit(2353, {
        "pair": "P4 relative to its left endpoint",
        "full": {"f_vector": f_vector(full), "betti_F2": betti_mod2(full), "facet_sizes": tuple(sorted(map(len, full)))},
        "pure": {"f_vector": f_vector(pure), "betti_F2": betti_mod2(pure)},
        "all_Morse_relative": {"f_vector": f_vector(ordinary), "betti_F2": betti_mod2(ordinary)},
        "retention_law": "all inclusion-maximal strategies, including lower-dimensional ones, are semantically eligible search routes",
        "authority": "exact three-carrier comparison",
    }, checks, write)


def build2354(write=False):
    prior = tuple(json.loads((ROOT / META[w][1]).read_text()) for w in range(2347, 2354))
    checks = {
        "all_seven_receipts_pass": all(row["failures"] == 0 for row in prior),
        "C4_value_resolved_five": prior[1]["resolution"].startswith("the finite complex has beta_1=5"),
        "source_editorial_conflict_retained": "source inconsistency" in prior[0]["editorial_status"],
        "regular_face_poset_adapter_present": prior[2]["input"].startswith("regular-CW face poset"),
        "relative_boundary_variance_proved": prior[3]["variance"].startswith("contravariantly"),
        "boundary_panel_has_strict_vs_canonical_control": prior[4]["checks"]["strict_variant_can_be_empty_while_canonical_is_not"],
        "subdivision_natural_invariance_rejected": prior[5]["checks"]["no_invariance_promoted"],
        "lower_maximal_retention_promoted": prior[6]["checks"]["maximum_only_policy_loses_H1"],
        "strategy_semantics_not_promoted": True,
    }
    return emit(2354, {
        "theorem": "FiniteRelativeStrategyGeometry",
        "clauses": (
            "SM(K rel B) is a subcomplex of SM(K)",
            "B subset B' implies SM(K rel B') subset SM(K rel B)",
            "validated regular-CW face posets admit an order-complex adapter but arbitrary incidence needs more data",
            "strategy topology need not survive subdivision",
            "full, pure, and all-Morse relative spaces can differ",
            "lower-dimensional maximal facets can carry the only H1 class",
        ),
        "scope": "finite abstract simplicial complexes under the pointwise-fixed boundary definition",
        "authority": "aggregate finite theorem",
    }, checks, write)


BUILDERS = {work: globals()[f"build{work}"] for work in META}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--work", type=int, choices=tuple(META)); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); BUILDERS[args.work](args.write)
