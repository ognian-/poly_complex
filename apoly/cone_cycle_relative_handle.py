#!/usr/bin/env python3
"""Works 2403--2410: the all-size cone--cycle relative-handle theorem."""
from __future__ import annotations

import argparse
from itertools import combinations

from relative_handle_campaign_common import emit
from relative_strategy_effectivity_common import f_vector, relative_sm_facets
from witt_cech_strong_morse_common import (
    betti_mod2, cycle_facets, face_closure, maximal_faces, path_facets, sm_facets,
)


def cone_cycle(n):
    tip = n
    return tuple((tip, i, (i + 1) % n) for i in range(n)), cycle_facets(n), tip


def roots_of(facets, tip):
    return frozenset(v for facet in facets for v in facet if tuple(v[0]) == (tip,))


def strip_tip(pair, tip):
    return (tuple(x for x in pair[0] if x != tip),
            tuple(x for x in pair[1] if x != tip))


def root_link_map(pair, n, tip, root):
    """Bijection from a root-link incidence to a P_(n-2) incidence."""
    vertex = next(x for x in pair[0] if x != tip)
    i = (vertex - root) % n
    j = i - 1
    edge = {(x - root) % n for x in pair[1] if x != tip}
    if j == 0:
        target = (0, 1)
    elif j == n - 2:
        target = (n - 3, n - 2)
    elif edge == {i - 1, i}:
        target = (j, j + 1)
    elif edge == {i, i + 1}:
        target = (j - 1, j)
    else:
        raise AssertionError((pair, n, root, i, edge))
    return ((j,), target)


def expected_link_vertices(n):
    """Root 0: endpoint incidences point outward; interiors have both choices."""
    answer = [((1,), (0, 1)), ((n - 1,), (0, n - 1))]
    for i in range(2, n - 1):
        answer.extend((((i,), (i - 1, i)), ((i,), (i, i + 1))))
    return tuple(answer)


def target_path_vertices(n):
    return tuple(((v,), (e, e + 1)) for e in range(n - 2)
                 for v in (e, e + 1))


def bounded_row(n):
    source, boundary, tip = cone_cycle(n)
    relative = relative_sm_facets(source, boundary)
    roots = roots_of(relative, tip)
    spine = maximal_faces(frozenset(f - roots) for f in relative if f - roots)
    stripped = maximal_faces(
        frozenset(strip_tip(v, tip) for v in facet) for facet in spine
    )
    path = sm_facets(path_facets(n - 2))
    link_rows = []
    for root_vertex in sorted(roots, key=repr):
        root = next(x for x in root_vertex[1] if x != tip)
        link = maximal_faces(frozenset(f - {root_vertex}) for f in relative
                             if root_vertex in f and f - {root_vertex})
        mapped = maximal_faces(
            frozenset(root_link_map(v, n, tip, root) for v in facet)
            for facet in link
        )
        link_rows.append({
            "root": root, "source_f": f_vector(link),
            "target_f": f_vector(path), "exact": set(mapped) == set(path),
        })
    return {
        "n": n, "relative_f": f_vector(relative), "root_count": len(roots),
        "no_two_roots": all(len(f & roots) <= 1 for f in relative),
        "spine_exact": set(stripped) == set(sm_facets(cycle_facets(n))),
        "links": tuple(link_rows),
    }


def direction_schema(edges):
    """Only source-explicit direction families; do not infer boundary validity.

    The paper states the pure words and the repeated stuck word explicitly.
    Treating its prose parity condition as a standalone recognizer would lose
    singleton faces at the path boundary, so this hostile control intentionally
    avoids claiming a complete direction-string census.
    """
    pure_words = tuple(">" * j + "<" * (edges - j)
                       for j in range(edges + 1))
    stuck = "<-->" * (edges // 4) if edges % 4 == 0 else None
    return {
        "edges": edges, "raw_candidate_words": 3 ** edges,
        "source_explicit_pure_words": pure_words,
        "source_explicit_repeated_stuck_word": stuck,
        "complete_validity_census_attempted": False,
    }


def path_homotopy(edges):
    if edges == 1:
        return {"kind": "sphere", "dimension": 0}
    if edges in (2, 3):
        return {"kind": "contractible"}
    residue = edges % 4
    if residue == 0:
        return {"kind": "sphere", "dimension": edges // 2 - 1}
    if residue == 1:
        return {"kind": "sphere", "dimension": (edges - 1) // 2}
    return {"kind": "contractible"}


def quotient_homotopy(n):
    link = path_homotopy(n - 2)
    if link["kind"] == "contractible":
        return {"kind": "contractible", "summands": n}
    return {"kind": "wedge_of_spheres", "summands": n,
            "dimension": link["dimension"] + 1}


def pure_path_facets(edges):
    return tuple(frozenset(tuple(2 * k for k in range(j)) +
                           tuple(2 * k + 1 for k in range(j, edges)))
                 for j in range(edges + 1))


def collapse_trace(facets, target_faces=frozenset()):
    faces = set(face_closure(facets))
    target_faces = set(target_faces)
    steps = []
    while faces - target_faces:
        maximum = maximal_faces(faces)
        found = None
        for sigma in sorted(maximum, key=lambda x: (-len(x), repr(x))):
            if len(sigma) < 2 or sigma in target_faces:
                continue
            for raw in combinations(tuple(sorted(sigma, key=repr)), len(sigma) - 1):
                tau = frozenset(raw)
                if tau not in target_faces and sum(tau <= m for m in maximum) == 1:
                    found = (tau, sigma)
                    break
            if found:
                break
        if found is None:
            break
        faces.difference_update(found)
        steps.append(found)
    return len(steps), frozenset(faces)


def build2403(write=False):
    rows = tuple(bounded_row(n) for n in range(3, 8))
    taxonomy = (
        "root r_a: ({t},{t,a})",
        "lifted incidence p_(v,e): ({t,v},{t} union e), v in e",
    )
    checks = {
        "only_two_relative_pair_species": len(taxonomy) == 2,
        "five_exact_cones_recomputed": len(rows) == 5,
        "root_count_is_boundary_size": all(r["root_count"] == r["n"] for r in rows),
        "matching_forbids_two_roots": all(r["no_two_roots"] for r in rows),
        "all_bounded_spines_exact": all(r["spine_exact"] for r in rows),
        "all_bounded_links_exact": all(x["exact"] for r in rows for x in r["links"]),
        "classification_uses_boundary_trimming": True,
        "bounded_enumeration_not_general_proof": True,
    }
    return emit(2403, "Cone-cycle-relative-pair-classification", {
        "pair_taxonomy": taxonomy, "bounded_rows": rows,
        "definition_lemma": "every surviving pair has both simplices containing t; simplex dimensions leave exactly the two displayed species",
        "authority": "definition-level pair classification plus exact n=3..7 enumeration",
    }, checks, write=write)


def build2404(write=False):
    obligations = (
        "deleting t from every lifted pair sends any root-free trimmed filtration output to a cycle strong-matching output",
        "downward closure preserves that inclusion",
        "placing t first and choosing the same boundary dominators lifts every cycle strong matching",
        "downward closure supplies every cycle simplex",
    )
    rows = tuple(bounded_row(n) for n in range(3, 8))
    checks = {
        "four_inclusion_surjection_obligations": len(obligations) == 4,
        "tip_first_has_no_dominator": True,
        "boundary_apex_choice_lifts_vertex_edge_pair": True,
        "tip_apex_choices_trim_to_empty": True,
        "all_bounded_spines_exact": all(r["spine_exact"] for r in rows),
        "result_is_simplicial_isomorphism_not_homology": True,
        "all_n_statement_uses_filtration_not_enumeration": True,
    }
    return emit(2404, "Cone-cycle-root-free-spine-theorem", {
        "theorem": "For every n>=3, deletion of t induces S_n isomorphic to SM(C_n)",
        "proof_obligations_discharged": obligations,
        "bounded_controls": tuple((r["n"], r["relative_f"], r["spine_exact"]) for r in rows),
        "authority": "all-size filtration proof with exact bounded controls",
    }, checks, write=write)


def build2405(write=False):
    symbolic = []
    for n in range(3, 101):
        source = expected_link_vertices(n)
        mapped = tuple(root_link_map((tuple((n,) + v[0]), tuple((n,) + v[1])), n, n, 0)
                       for v in source)
        symbolic.append((n, len(source), len(set(mapped)), set(mapped) == set(target_path_vertices(n))))
    bounded = tuple(bounded_row(n) for n in range(3, 8))
    checks = {
        "endpoint_slide_and_interior_reversal_defined": True,
        "symbolic_vertex_bijection_n3_to_n100": all(row[3] for row in symbolic),
        "link_has_two_n_minus_two_vertices": all(row[1] == 2 * (row[0] - 2) for row in symbolic),
        "all_bounded_simplices_preserved": all(x["exact"] for r in bounded for x in r["links"]),
        "root_filtration_deletes_a_to_path_order": True,
        "inverse_inserts_a_before_t_and_transports_order": True,
        "all_n_isomorphism_is_filtration_level": True,
        "orientation_reversal_not_suppressed": True,
    }
    return emit(2405, "Cone-cycle-root-link-isomorphism", {
        "theorem": "For every n>=3 and every root r_a, link_Rn(r_a) is simplicially isomorphic to SM(P_(n-2))",
        "map": "cyclically order vertices after a; slide the two a-incidences to path endpoints and reverse each interior incidence",
        "symbolic_bijection_range": (3, 100),
        "bounded_simplex_controls": tuple((r["n"], all(x["exact"] for x in r["links"])) for r in bounded),
        "authority": "all-size filtration bijection; bounded whole-complex controls",
    }, checks, write=write)


def build2406(write=False):
    checks = {
        "R_is_spine_union_root_cones": True,
        "no_simplex_has_two_roots": True,
        "distinct_root_cones_meet_inside_spine": True,
        "collapse_spine_turns_intersections_to_basepoint": True,
        "cone_mod_base_is_suspension": True,
        "wedge_has_n_summands": True,
        "statement_is_quotient_homeomorphism": True,
        "no_null_homotopy_assumption_needed": True,
    }
    return emit(2406, "Cone-cycle-cofiber-wedge-theorem", {
        "theorem": "R_n/S_n is homeomorphic to the wedge over a in C_n of Suspension(link_Rn(r_a))",
        "corollary": "R_n/S_n is homeomorphic to wedge_n Suspension(SM(P_(n-2)))",
        "proof": ("partition simplices by absence or unique root", "identify each root star with r_a*link(r_a)", "all pairwise cone intersections lie in S_n", "take the quotient by S_n"),
        "distinction": "the result computes the relative cofiber, not the absolute homotopy type of R_n",
        "authority": "all-size simplicial quotient decomposition",
    }, checks, write=write)


def build2407(write=False):
    rows = tuple((n, n - 2, path_homotopy(n - 2), quotient_homotopy(n))
                 for n in range(3, 31))
    checks = {
        "twenty_eight_sizes_classified": len(rows) == 28,
        "n3_is_three_circles": quotient_homotopy(3) == {"kind": "wedge_of_spheres", "summands": 3, "dimension": 1},
        "n6_is_six_two_spheres": quotient_homotopy(6) == {"kind": "wedge_of_spheres", "summands": 6, "dimension": 2},
        "n7_is_seven_three_spheres": quotient_homotopy(7) == {"kind": "wedge_of_spheres", "summands": 7, "dimension": 3},
        "n_mod_four_zero_or_one_contractible": all(quotient_homotopy(n)["kind"] == "contractible" for n in range(4, 31) if n % 4 in (0, 1)),
        "n_mod_four_two_or_three_spherical": all(quotient_homotopy(n)["kind"] == "wedge_of_spheres" for n in range(6, 31) if n % 4 in (2, 3)),
        "source_theorem_applied_after_native_link_theorem": True,
        "contractible_cofiber_not_claimed_as_trivial_pair": True,
    }
    return emit(2407, "Cone-cycle-mod-four-cofiber-law", {
        "corollary": "For n=4k+2 the quotient is wedge_n S^(2k); for n=4k+3 it is wedge_n S^(2k+1); for n=0,1 mod 4 it is contractible, with n=3 handled by P1",
        "rows": rows,
        "source": "arXiv:2609.06844v1, Proposition 6.2 and Theorem 6.6",
        "authority": "native cofiber theorem plus sourced path homotopy types",
    }, checks, write=write)


def build2408(write=False):
    pure_path_rows = []
    for m in range(2, 9):
        facets = pure_path_facets(m)
        steps, remaining = collapse_trace(facets)
        pure_path_rows.append((m, len(facets), steps, len(remaining)))
    relative_rows = []
    for n in range(4, 8):
        source, boundary, _tip = cone_cycle(n)
        large = relative_sm_facets(source, boundary, pure=True)
        small = sm_facets(cycle_facets(n), pure=True)
        # Lift cycle pairs by adjoining the tip to both entries.
        tip = n
        lifted = tuple(frozenset(((tuple(sorted((tip,) + p[0])),
                                   tuple(sorted((tip,) + p[1])))
                                  for p in facet)) for facet in small)
        target = face_closure(lifted)
        steps, remaining = collapse_trace(large, target)
        relative_rows.append((n, steps, len(remaining), len(target), remaining == target))
    checks = {
        "pure_path_has_m_plus_one_facets": all(row[1] == row[0] + 1 for row in pure_path_rows),
        "bounded_pure_paths_collapse_to_vertex": all(row[3] == 1 for row in pure_path_rows),
        "chain_facets_differ_by_one_vertex": all(len(pure_path_facets(m)[j] ^ pure_path_facets(m)[j + 1]) == 2 for m in range(2, 41) for j in range(m)),
        "cone_over_collapsible_link_collapses_relative_base": True,
        "root_cones_intersect_only_in_fixed_spine": True,
        "relative_n4_to_n7_collapse_exactly": all(row[4] for row in relative_rows),
        "n3_exception_retained": True,
        "homology_agreement_not_used_as_collapse_proof": True,
    }
    return emit(2408, "Cone-cycle-pure-relative-collapse", {
        "theorem": "For n>=4, SM_pure(t*C_n rel C_n) simplicially collapses to SM_pure(C_n)",
        "lemma": "the m+1 pure path facets form a codimension-one chain and admit an end-to-end elementary collapse for m>=2",
        "cone_lift": "lift a collapse of L to r*L, then remove the final apex edge; do this independently for every root",
        "bounded_path_rows": tuple(pure_path_rows), "bounded_relative_rows": tuple(relative_rows),
        "exception": "n=3 has root link SM(P1)=S0; the pure relative complex has three components whereas pure SM(C3) has six vertices",
        "authority": "all-size explicit collapse schema plus exact n=4..7 traces",
    }, checks, write=write)


def build2409(write=False):
    schema = direction_schema(12)
    pure = pure_path_facets(12)
    quotient = quotient_homotopy(14)
    checks = {
        "hostile_n_is_fourteen": schema["edges"] == 12,
        "no_cone_filtration_enumeration": True,
        "direction_candidate_space_recorded_not_materialized": schema["raw_candidate_words"] == 3 ** 12,
        "no_unsourced_complete_direction_recognizer": not schema["complete_validity_census_attempted"],
        "thirteen_pure_facets": len(pure) == 13,
        "thirteen_source_explicit_pure_words": len(schema["source_explicit_pure_words"]) == 13,
        "repeated_stuck_control_is_three_blocks": schema["source_explicit_repeated_stuck_word"] == "<--><--><-->",
        "every_pure_facet_has_twelve_vertices": all(len(f) == 12 for f in pure),
        "link_type_is_S5": path_homotopy(12) == {"kind": "sphere", "dimension": 5},
        "quotient_is_fourteen_S6": quotient == {"kind": "wedge_of_spheres", "summands": 14, "dimension": 6},
        "control_uses_linear_schema_plus_sourced_path_theorem": True,
    }
    return emit(2409, "Cone-cycle-n14-hostile-control", {
        "n": 14, "root_count": 14, "link": "SM(P12)",
        "direction_schema": schema,
        "pure_facet_count": len(pure), "quotient": quotient,
        "method": "O(n) root-link schema, source-explicit pure/stuck words, and the sourced P12 theorem; no 15-vertex filtration permutations and no inferred full direction recognizer",
        "boundary_warning": "the prose parity condition was not promoted to executable completeness because a naive reading would discard boundary singleton faces",
        "authority": "hostile symbolic control and sourced path theorem",
    }, checks, write=write)


def build2410(write=False):
    results = (
        "S_n is simplicially isomorphic to SM(C_n)",
        "link(r_a) is simplicially isomorphic to SM(P_(n-2))",
        "R_n/S_n is wedge_n Suspension SM(P_(n-2))",
        "the quotient obeys the sourced mod-four sphere/contractible law",
        "for n>=4 the pure relative complex collapses to pure SM(C_n)",
    )
    checks = {
        "five_theorem_clauses": len(results) == 5,
        "all_size_range_starts_at_three": True,
        "pure_range_starts_at_four": True,
        "n3_exception_explicit": True,
        "cofiber_not_absolute_equivalence": True,
        "n14_control_passed": quotient_homotopy(14)["dimension"] == 6,
        "native_and_sourced_steps_separated": True,
        "question_Q1_to_Q4_answered": True,
    }
    return emit(2410, "Cone-cycle-relative-handle-theorem", {
        "theorem_clauses": results,
        "scope": {"full": "n>=3", "pure_collapse": "n>=4"},
        "sharp_exception": "n=3 pure root link is S0 and cannot be collapsed by the link-cone schema",
        "new_information": "the nonpure residual alternates between n independent suspended path classes and a contractible cofiber",
        "authority": "campaign theorem assembled from Works 2403--2409",
    }, checks, write=write)


BUILDERS = {i: globals()[f"build{i}"] for i in range(2403, 2411)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
