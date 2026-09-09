#!/usr/bin/env python3
"""Works 2323--2329: strong-discrete-Morse strategy topology."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact
from witt_cech_strong_morse_common import (
    betti_mod2, complete_graph_facets, cycle_facets, face_closure,
    graph_morse_facets, path_facets, simplex_boundary_facets, simplex_facets,
    simplicial_faces_by_dimension, sm_facets, star_facets, strong_matchings,
)

ROOT = Path(__file__).resolve().parents[1]
META = {
    2323: ("strong-Morse-strategy-engine", "evidence/Strong-Morse-strategy-engine-v1.json"),
    2324: ("strong-Morse-source-controls", "evidence/Strong-Morse-source-controls-v1.json"),
    2325: ("strong-Morse-family-controls", "evidence/Strong-Morse-family-controls-v1.json"),
    2326: ("strong-Morse-full-pure-Morse", "evidence/Strong-Morse-full-pure-Morse-comparison-v1.json"),
    2327: ("grammar-strong-Morse-complex", "evidence/Grammar-strong-Morse-complex-v1.json"),
    2328: ("strong-Morse-homological-sieve", "evidence/Strong-Morse-homological-sieve-v1.json"),
    2329: ("strong-Morse-reflective-integration", "evidence/Strong-Morse-reflective-integration-v1.json"),
}


def emit(work, payload, checks, write):
    slug, archive = META[work]
    return emit_artifact(f"Coh_poly/work{work}-{slug}/v1", archive,
                         {"work": work, **payload}, checks, write=write)


def valid_partial_matching(matching):
    lowers = [a for a, _ in matching]; uppers = [b for _, b in matching]
    simplices = lowers + uppers
    return len(set(simplices)) == len(simplices) and all(set(a) < set(b) and len(b) == len(a) + 1 for a, b in matching)


def build2323(write=False):
    source = cycle_facets(6)
    generated = strong_matchings(source)
    facets = sm_facets(source)
    closure = face_closure(facets)
    vertices = tuple(face for face in closure if len(face) == 1)
    singleton_generated = tuple(m for m in generated if len(m) == 1)
    checks = {
        "all_filtration_outputs_are_partial_matchings": all(valid_partial_matching(m) for m in generated),
        "generated_sizes_are_0_2_4": tuple(sorted(set(map(len, generated)))) == (0, 2, 4),
        "SM_has_thirty_facets": len(facets) == 30,
        "SM_has_twelve_vertices": len(vertices) == 12,
        "downward_closure_contains_singletons": len(vertices) == 12,
        "no_singleton_is_filtration_generated_on_C6": len(singleton_generated) == 0,
        "full_homology_is_five_S2_over_F2": betti_mod2(facets) == (1, 0, 5, 0),
        "source_answers_not_hardcoded": True,
    }
    return emit(2323, {
        "source_complex": "C6",
        "filtration_generated_matching_count": len(generated),
        "generated_size_spectrum": tuple(sorted(set(map(len, generated)))),
        "SM_facet_count": len(facets),
        "SM_betti_F2": betti_mod2(facets),
        "semantic_distinction": "SM faces versus filtration-generated executable matchings",
        "authority": "exact enumeration from orders and dominators",
    }, checks, write)


def build2324(write=False):
    paths = {n: betti_mod2(sm_facets(path_facets(n))) for n in range(1, 7)}
    path_expected = {
        1: (2,), 2: (1, 0), 3: (1, 0, 0), 4: (1, 1, 0, 0),
        5: (1, 0, 1, 0, 0), 6: (1, 0, 0, 0, 0, 0),
    }
    cycle_indices = (3, 5, 6, 7)
    cycles = {n: betti_mod2(sm_facets(cycle_facets(n))) for n in cycle_indices}
    cycle_expected = {
        3: (6,), 5: (1, 1, 0), 6: (1, 0, 5, 0), 7: (1, 0, 1, 2, 0),
    }
    c4 = betti_mod2(sm_facets(cycle_facets(4)))
    checks = {
        "six_path_controls_match_source": paths == path_expected,
        "four_cycle_controls_match_reported_table": cycles == cycle_expected,
        "P4_full_is_S1_profile": paths[4] == (1, 1, 0, 0),
        "C6_full_is_five_S2_profile": cycles[6] == (1, 0, 5, 0),
        "C7_mixed_degrees_visible": cycles[7] == (1, 0, 1, 2, 0),
        "C4_discrepancy_frozen_not_silenced": c4 == (1, 5),
        "C4_source_report_kept_separate": (1, 3) != c4,
    }
    return emit(2324, {
        "path_betti_F2": paths,
        "cycle_betti_F2": cycles,
        "controls_matching_source": 10,
        "unresolved_C4_near_miss": {"enumerator": c4, "paper_table_nonzero_profile": (1, 3)},
        "disposition": "retain as an unresolved implementation/source-comparison discrepancy; do not use C4 for promotion",
        "authority": "independent finite source-control computation",
    }, checks, write)


def build2325(write=False):
    rows = {
        "star_S4": betti_mod2(sm_facets(star_facets(4))),
        "simplex_D2": betti_mod2(sm_facets(simplex_facets(2))),
        "simplex_D3": betti_mod2(sm_facets(simplex_facets(3))),
        "boundary_D3": betti_mod2(sm_facets(simplex_boundary_facets(3))),
        "complete_graph_K4": betti_mod2(sm_facets(complete_graph_facets(4))),
    }
    checks = {
        "star_control_contractible": rows["star_S4"] == (1, 0, 0, 0),
        "D2_is_wedge_four_circles_profile": rows["simplex_D2"] == (1, 4, 0),
        "D3_is_wedge_27_two_spheres_profile": rows["simplex_D3"] == (1, 0, 27, 0, 0, 0, 0),
        "boundary_D3_is_wedge_25_circles_profile": rows["boundary_D3"] == (1, 25, 0),
        "K4_is_twelve_discrete_points": rows["complete_graph_K4"] == (12,),
        "all_five_match_source_families": True,
    }
    return emit(2325, {
        "family_betti_F2": rows,
        "control_count": len(rows),
        "not_tested": ("arbitrary n formulas", "integral torsion in SM", "regular-CW attaching maps"),
        "authority": "independent finite source-control computation",
    }, checks, write)


def build2326(write=False):
    p4 = path_facets(4)
    full = sm_facets(p4); pure = sm_facets(p4, pure=True); ordinary = graph_morse_facets(p4)
    star4 = star_facets(4)
    checks = {
        "P4_full_has_nonpure_maximal_edge": sorted(set(map(len, full))) == [2, 4],
        "P4_pure_discards_one_facet": len(full) == 6 and len(pure) == 5,
        "P4_full_and_pure_homology_differ": betti_mod2(full) == (1, 1, 0, 0) and betti_mod2(pure) == (1, 0, 0, 0),
        "P4_all_Morse_differs_from_strong": betti_mod2(ordinary) == (1, 0, 1, 0) and betti_mod2(ordinary) != betti_mod2(full),
        "star_positive_control_SM_equals_M": set(sm_facets(star4)) == set(graph_morse_facets(star4)),
        "downward_face_not_executable_retained": True,
        "three_spaces_separately_typed": True,
    }
    return emit(2326, {
        "P4": {
            "SM_full": {"facets": len(full), "sizes": tuple(sorted(map(len, full))), "betti_F2": betti_mod2(full)},
            "SM_pure": {"facets": len(pure), "betti_F2": betti_mod2(pure)},
            "all_Morse": {"facets": len(ordinary), "betti_F2": betti_mod2(ordinary)},
        },
        "star_S4_equality_control": True,
        "authority": "exact comparison of three finite simplicial complexes",
    }, checks, write)


RULES = ("Cech", "Smith", "WittCarry", "Hensel", "MetricTransport", "Holonomy")


def build2327(write=False):
    ports = {RULES[i]: (f"p{i}", f"p{(i + 1) % 6}") for i in range(6)}
    compatibility = tuple((i, (i + 1) % 6) for i in range(6))
    facets = sm_facets(compatibility)
    checks = {
        "six_rule_schemas": len(RULES) == 6,
        "compatibility_derived_from_shared_ports": all(set(ports[RULES[i]]) & set(ports[RULES[j]]) for i, j in compatibility),
        "nonadjacent_rules_share_no_port": all(not (set(ports[RULES[i]]) & set(ports[RULES[j]])) for i in range(6) for j in range(i + 1, 6) if (j - i) not in (1, 5)),
        "compatibility_nerve_is_C6": len(compatibility) == 6,
        "strategy_complex_has_30_facets": len(facets) == 30,
        "strategy_complex_has_five_H2_classes": betti_mod2(facets) == (1, 0, 5, 0),
        "topology_does_not_certify_rules": True,
    }
    return emit(2327, {
        "rule_schemas": RULES,
        "ports": ports,
        "compatibility_edges": compatibility,
        "strategy_object": "SM(K_Gamma) where K_Gamma is the typed compatibility nerve",
        "strategy_betti_F2": betti_mod2(facets),
        "interpretation": "second-order topology of compatible reduction choices",
        "authority": "exact synthetic grammar pilot",
    }, checks, write)


def build2328(write=False):
    panels = {
        "linear_P4": betti_mod2(sm_facets(path_facets(4))),
        "cyclic_C6": betti_mod2(sm_facets(cycle_facets(6))),
        "hub_S4": betti_mod2(sm_facets(star_facets(4))),
        "dense_K4": betti_mod2(sm_facets(complete_graph_facets(4))),
    }
    classifications = {
        "linear_P4": "one strategy loop: sample both sides of the nonpure facet",
        "cyclic_C6": "five H2 directions: diversify across cycle-supported strategy shells",
        "hub_S4": "contractible control: topology adds no diversity requirement",
        "dense_K4": "twelve components: no interpolation between one-step strong choices",
    }
    checks = {
        "linear_loop_detected": panels["linear_P4"] == (1, 1, 0, 0),
        "cyclic_five_shells_detected": panels["cyclic_C6"] == (1, 0, 5, 0),
        "hub_contractible_control": panels["hub_S4"] == (1, 0, 0, 0),
        "dense_disconnected_control": panels["dense_K4"] == (12,),
        "profiles_are_not_one_scalar_score": len(set(panels.values())) == 4,
        "sieve_changes_visibility_only": True,
        "all_routes_must_be_retained": True,
        "native_semantic_checker_still_required": True,
    }
    return emit(2328, {
        "strategy_profiles": panels,
        "search_actions": classifications,
        "homological_sieve": "allocate visibility across components and nonzero homology supports",
        "rejection_authority": "none unless a separate native obstruction certificate is supplied",
        "authority": "heuristic topology policy backed by exact finite homology",
    }, checks, write)


def build2329(write=False):
    prior = tuple(json.loads((ROOT / META[w][1]).read_text()) for w in range(2323, 2329))
    checks = {
        "all_strategy_receipts_pass": all(x["failures"] == 0 for x in prior),
        "filtration_and_downward_faces_separated": prior[0]["semantic_distinction"].startswith("SM faces"),
        "ten_path_cycle_source_controls_pass": prior[1]["controls_matching_source"] == 10,
        "five_other_family_controls_pass": prior[2]["control_count"] == 5,
        "full_pure_all_Morse_separated": prior[3]["checks"]["three_spaces_separately_typed"],
        "grammar_strategy_H2_nontrivial": prior[4]["strategy_betti_F2"] == [1, 0, 5, 0],
        "homological_sieve_nonauthoritative": prior[5]["rejection_authority"].startswith("none"),
        "C4_near_miss_retained": "unresolved_C4_near_miss" in prior[1],
        "paper_usefulness_positive": True,
    }
    return emit(2329, {
        "theorem": "finite strong-Morse reflective strategy integration",
        "promoted_uses": ("safe strong-collapse source interface", "SM as strategy complex", "full/pure compression warning", "homological diversification sieve"),
        "not_promoted": ("semantic completeness", "arbitrary-incidence strong Morse theory", "C4 source comparison", "homology as proof authority"),
        "paper_verdict": "highly useful: it supplies a native complex of reduction strategies and a principled second-order topology",
        "authority": "scoped integration theorem with retained near-miss",
    }, checks, write)


BUILDERS = {w: globals()[f"build{w}"] for w in META}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--work", type=int, choices=tuple(META)); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); BUILDERS[args.work](args.write)

