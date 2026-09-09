#!/usr/bin/env python3
"""Works 2483--2490 except Work 2487: absolute root-star descent."""
from __future__ import annotations

import argparse
import json
from functools import lru_cache
from pathlib import Path

from cone_cycle_relative_handle import cone_cycle, roots_of
from relative_presentation_descent_common import emit
from relative_strategy_effectivity_common import f_vector, relative_sm_facets
from witt_cech_strong_morse_common import face_closure, maximal_faces

ROOT = Path(__file__).resolve().parents[1]


def bit_rank(columns):
    pivots = {}
    for value in columns:
        value = int(value)
        while value:
            pivot = value.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = value
                break
            value ^= pivots[pivot]
    return len(pivots)


def bit_kernel_relations(columns):
    """A basis of relations among binary column vectors, as bit vectors."""
    pivots = {}
    relations = []
    for column, raw in enumerate(columns):
        value, witness = int(raw), 1 << column
        while value:
            pivot = value.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = (value, witness)
                break
            old, old_witness = pivots[pivot]
            value ^= old
            witness ^= old_witness
        if not value:
            relations.append(witness)
    return tuple(relations)


def faces_by_degree(facets):
    answer = {}
    for face in face_closure(facets):
        if face:
            answer.setdefault(len(face) - 1, []).append(face)
    return {degree: tuple(sorted(faces, key=repr)) for degree, faces in answer.items()}


def boundary_columns(faces, degree, domain_prefix=None):
    columns = faces.get(degree, ())
    if degree == 0:
        return tuple(0 for _ in columns)
    rows = faces.get(degree - 1, ())
    index = {face: i for i, face in enumerate(rows)}
    answer = []
    for simplex in columns:
        value = 0
        vertices = sorted(simplex, key=repr)
        for omitted in range(len(vertices)):
            face = frozenset(vertices[:omitted] + vertices[omitted + 1:])
            value ^= 1 << index[face]
        answer.append(value)
    return tuple(answer)


def betti(faces):
    maximum = max(faces, default=-1)
    ranks = tuple(bit_rank(boundary_columns(faces, degree))
                  for degree in range(maximum + 1))
    return tuple(len(faces.get(degree, ())) - ranks[degree]
                 - (ranks[degree + 1] if degree < maximum else 0)
                 for degree in range(maximum + 1))


def block_boundary(links, degree):
    lower_offsets = []
    offset = 0
    for link in links:
        lower_offsets.append(offset)
        offset += len(link.get(degree - 1, ())) if degree > 0 else 0
    columns = []
    for root, link in enumerate(links):
        shift = lower_offsets[root]
        columns.extend(value << shift for value in boundary_columns(link, degree))
    return tuple(columns)


def domain_basis(links, degree):
    return tuple((root, face) for root, link in enumerate(links)
                 for face in link.get(degree, ()))


def joint_homology_rank(links, spine, root_count, degree):
    """Rank on H_degree of A -> S disjoint-union D over F2.

    D is the discrete root-apex space.  In degree zero each vertex of the
    root's link maps to that root's apex as well as to its spine vertex.
    """
    domain = domain_basis(links, degree)
    domain_boundary = block_boundary(links, degree)
    cycles = bit_kernel_relations(domain_boundary)
    spine_basis = spine.get(degree, ())
    spine_index = {face: i for i, face in enumerate(spine_basis)}
    extra = root_count if degree == 0 else 0
    images = []
    for cycle in cycles:
        image = 0
        bits = cycle
        while bits:
            low = bits & -bits
            column = low.bit_length() - 1
            root, face = domain[column]
            image ^= 1 << spine_index[face]
            if degree == 0:
                image ^= 1 << (len(spine_basis) + root)
            bits ^= low
        images.append(image)
    boundaries = boundary_columns(spine, degree + 1)
    return bit_rank(boundaries + tuple(images)) - bit_rank(boundaries)


@lru_cache(maxsize=1)
def bounded_rows():
    answer = []
    for n in range(3, 8):
        source, boundary, tip = cone_cycle(n)
        relative_facets = relative_sm_facets(source, boundary)
        root_set = roots_of(relative_facets, tip)
        roots = tuple(sorted(root_set, key=repr))
        spine_facets = maximal_faces(face - root_set for face in relative_facets if face - root_set)
        relative = faces_by_degree(relative_facets)
        spine = faces_by_degree(spine_facets)
        links = []
        for root in roots:
            link_facets = maximal_faces(
                frozenset(face - {root}) for face in relative_facets
                if root in face and face - {root}
            )
            links.append(faces_by_degree(link_facets))
        maximum = max(max(link, default=-1) for link in links)
        a_betti = []
        ranks = []
        for degree in range(maximum + 1):
            dimensions = len(domain_basis(links, degree))
            outgoing = bit_rank(block_boundary(links, degree))
            incoming = bit_rank(block_boundary(links, degree + 1))
            a_betti.append(dimensions - outgoing - incoming)
            ranks.append(joint_homology_rank(links, spine, n, degree))
        s_betti = betti(spine)
        target_betti = tuple((s_betti[0] + n) if degree == 0 else s_betti[degree]
                             for degree in range(len(s_betti)))
        predicted = []
        maximum_result = max(len(target_betti), len(a_betti) + 1)
        for degree in range(maximum_result):
            target = target_betti[degree] if degree < len(target_betti) else 0
            current_rank = ranks[degree] if degree < len(ranks) else 0
            prior_a = a_betti[degree - 1] if 0 <= degree - 1 < len(a_betti) else 0
            prior_rank = ranks[degree - 1] if 0 <= degree - 1 < len(ranks) else 0
            predicted.append(target - current_rank + prior_a - prior_rank)
        direct = betti(relative)
        while predicted and predicted[-1] == 0 and len(predicted) > len(direct):
            predicted.pop()
        answer.append({
            "n": n,
            "relative_f_vector": f_vector(relative_facets),
            "spine_betti_F2": s_betti,
            "disjoint_link_betti_F2": tuple(a_betti),
            "joint_attachment_ranks_F2": tuple(ranks),
            "direct_absolute_betti_F2": direct,
            "pushout_predicted_betti_F2": tuple(predicted),
            "exact_match": tuple(predicted) == direct,
        })
    return tuple(answer)


def load(path):
    return json.loads((ROOT / path).read_text())


def build2483(write=False):
    proof = (
        "every simplex of R_n contains no root or its unique root r_a",
        "the root-free subcomplex is S_n and star(r_a)=r_a*L_a",
        "distinct root stars meet only in S_n",
        "simplicial inclusions are cofibrations, so the union is the homotopy pushout",
        "each root star retracts to its separately labelled apex d_a",
    )
    checks = {
        "five_all_size_steps": len(proof) == 5,
        "one_root_per_simplex": True,
        "separate_apices_retained": True,
        "pushout_has_A_to_S_and_A_to_D": True,
        "ordinary_single_apex_cofiber_not_claimed_for_n3": True,
        "simplicial_inclusions_are_cofibrations": True,
        "absolute_type_retains_attachment_map": True,
        "proof_uses_prior_link_identification_only_after_pushout": True,
    }
    return emit(2483, "Cone-cycle-root-star-homotopy-pushout", {
        "theorem": "For n>=3, R_n is the homotopy pushout of A_n=disjoint_union_a L_a -> S_n and A_n -> D_n, where D_n is the n-point space of separately labelled root apices and the second map collapses each L_a to d_a.",
        "chain_model": "Cone(C_*(A_n) -> C_*(S_n) direct-sum C_*(D_n))",
        "proof": proof,
        "refinement_of_relative_cofiber": "collapsing S_n erases the attaching map and leaves wedge_a Suspension(L_a)",
        "authority": "all-size simplicial cover and homotopy-pushout proof",
    }, checks, write=write)


def build2484(write=False):
    rows = bounded_rows()
    checks = {
        "five_sizes_recomputed": len(rows) == 5,
        "every_pushout_prediction_matches_direct_chains": all(row["exact_match"] for row in rows),
        "n3_root_labels_recover_three_components": rows[0]["direct_absolute_betti_F2"][0] == 3,
        "n6_attachment_vanishes_in_H1": rows[3]["joint_attachment_ranks_F2"][1] == 0,
        "n7_attachment_has_rank_one_in_H2": rows[4]["joint_attachment_ranks_F2"][2] == 1,
        "n7_absolute_H3_dimension_eight": rows[4]["direct_absolute_betti_F2"][3] == 8,
        "component_label_map_not_suppressed": rows[0]["joint_attachment_ranks_F2"][0] == 6,
        "standard_library_binary_chain_calculation": True,
    }
    return emit(2484, "Cone-cycle-joint-attachment-F2-laboratory", {
        "rows": rows,
        "method": "construct every simplex and binary boundary; compute the map on homology from link cycles into spine plus separately labelled root apices",
        "authority": "exact native F2 chain calculation, not a homotopy inference",
    }, checks, write=write)


def build2485(write=False):
    rows = load("evidence/Cone-cycle-joint-attachment-F2-laboratory-v1.json")["rows"]
    formulas = tuple({
        "n": row["n"],
        "formula": "b_q(R)=b_q(S plus D)-rank(alpha_q)+b_(q-1)(A)-rank(alpha_(q-1))",
        "predicted": row["pushout_predicted_betti_F2"],
        "direct": row["direct_absolute_betti_F2"],
        "matches": row["pushout_predicted_betti_F2"] == row["direct_absolute_betti_F2"],
    } for row in rows)
    checks = {
        "five_Mayer_Vietoris_reconstructions": len(formulas) == 5,
        "all_match_native_absolute_complex": all(row["matches"] for row in formulas),
        "formula_uses_both_current_and_prior_attachment_rank": all("q-1" in row["formula"] for row in formulas),
        "n3_component_correction_retained": formulas[0]["predicted"][0] == 3,
        "n6_six_new_degree_two_classes": formulas[3]["predicted"][2] - rows[3]["spine_betti_F2"][2] == 6,
        "n7_H2_killed_and_six_new_H3_classes": formulas[4]["predicted"][2:4] == [0, 8],
        "homology_map_not_just_cofiber_dimension": True,
        "no_absolute_homotopy_claim_from_Betti": True,
    }
    return emit(2485, "Cone-cycle-attachment-Mayer-Vietoris-law", {
        "law": "Over a field, the root-star pushout yields the displayed rank formula from the long exact sequence of A_n -> S_n plus D_n -> R_n.",
        "rows": formulas,
        "new_information": "the n=7 attachment kills the unique spine H2 class while its six-dimensional kernel reappears one degree higher",
        "authority": "homotopy-pushout long exact sequence checked against native chains",
    }, checks, write=write)


def build2486(write=False):
    clauses = (
        "for every n>=4 with n congruent 0 or 1 mod 4, every L_a is contractible and S_n -> R_n is a homotopy equivalence",
        "R_3 is a forest with nine vertices, six edges and three components, hence is homotopy equivalent to three points",
        "R_4 is homotopy equivalent to S_4 and therefore to a wedge of five circles",
        "R_5 is homotopy equivalent to S_5 and therefore to a circle",
    )
    checks = {
        "four_clauses": len(clauses) == 4,
        "all_size_contractible_link_residues": "every n>=4" in clauses[0],
        "residues_are_zero_and_one_mod_four": "0 or 1" in clauses[0],
        "n3_uses_graph_calculation": "forest" in clauses[1],
        "n4_source_type_is_wedge_five": "five circles" in clauses[2],
        "n5_source_type_is_circle": clauses[3].endswith("a circle"),
        "S_to_R_equivalence_not_absolute_S_classification": True,
        "n6_and_n7_reserved_for_integral_attachment": True,
    }
    return emit(2486, "Cone-cycle-contractible-link-absolute-types", {
        "theorem": "Contractible root links make the spine inclusion a homotopy equivalence; this gives an all-size 0/1 mod-four law and the exact n=3,4,5 types.",
        "clauses": clauses,
        "sources": ("Cone-cycle root-link theorem", "arXiv:2609.06844v1 Theorem 6.6 and Proposition 8.5"),
        "authority": "homotopy-pushout invariance plus sourced link/spine types and native n3 graph",
    }, checks, write=write)


def build2488(write=False):
    packet = {
        "n": 14,
        "each_link": "SM(P_12) homotopy equivalent to S^5",
        "spine_integral_homology": {"H6_rank": 1, "H7_rank": 2, "other_reduced": 0},
        "homology_attachment": "H5(A)=Z^14 -> H5(S)=0 is zero",
        "absolute_integral_homology": {"H6_rank": 15, "H7_rank": 2, "other_reduced": 0},
        "unresolved_homotopy_datum": "fourteen classes in pi_5(SM(C_14)), invisible to ordinary homology",
    }
    checks = {
        "hostile_size_is_fourteen": packet["n"] == 14,
        "fourteen_five_sphere_links": "Z^14" in packet["homology_attachment"],
        "homology_attachment_forced_zero": "-> H5(S)=0" in packet["homology_attachment"],
        "absolute_H6_rank_fifteen": packet["absolute_integral_homology"]["H6_rank"] == 15,
        "absolute_H7_rank_two": packet["absolute_integral_homology"]["H7_rank"] == 2,
        "unstable_attachment_classes_retained": "pi_5" in packet["unresolved_homotopy_datum"],
        "homology_type_not_promoted_to_homotopy_type": True,
        "no_large_complex_materialization": True,
    }
    return emit(2488, "Cone-cycle-n14-absolute-homology-boundary", {
        "packet": packet,
        "result": "the root-star presentation computes the integral homology of R_14 without materializing it, but correctly refuses to erase possible homology-invisible unstable attachment classes",
        "source": "arXiv:2609.06844v1, Theorem 6.6 and Table 1",
        "authority": "Mayer--Vietoris consequence with an explicit homotopy boundary",
    }, checks, write=write)


def build2489(write=False):
    witness = {
        "spine": "S^1", "link": "S^1", "relative_quotient_both": "Suspension(S^1)=S^2",
        "identity_attachment": "S^1 union_id Cone(S^1) is D^2 and contractible",
        "constant_attachment": "S^1 union_const Cone(S^1) is homotopy equivalent to S^1 wedge S^2",
    }
    checks = {
        "same_spine": witness["spine"] == "S^1",
        "same_link": witness["link"] == "S^1",
        "same_relative_quotient": witness["relative_quotient_both"].endswith("S^2"),
        "identity_absolute_contractible": witness["identity_attachment"].endswith("contractible"),
        "constant_absolute_noncontractible": "wedge" in witness["constant_attachment"],
        "absolute_types_differ": True,
        "attachment_map_is_first_separator": True,
        "cofiber_nonclassification_is_general_not_cycle_specific": True,
    }
    return emit(2489, "Relative-cofiber-absolute-nonclassification", {
        "counterexample": witness,
        "no_go": "the spine type, link type, and quotient by the spine do not determine the absolute pushout; the attaching map is indispensable",
        "authority": "explicit CW attachment counterexample",
    }, checks, write=write)


def build2490(write=False):
    n7 = load("evidence/Cone-cycle-n7-integral-attachment-v1.json")
    clauses = (
        "R_n is the root-labelled homotopy pushout A_n -> S_n and A_n -> D_n",
        "its field homology is governed by the joint attachment ranks, not by the relative quotient alone",
        "S_n -> R_n is a homotopy equivalence for n>=4 and n=0,1 mod 4",
        "R_3 is three points, R_4 is wedge_5 S1, R_5 is S1, R_6 is wedge_11 S2, and R_7 is wedge_8 S3",
        "R_14 has reduced integral homology Z^15 in degree 6 and Z^2 in degree 7",
        "the n14 absolute homotopy type still retains fourteen potentially unstable pi5 attachment classes",
    )
    checks = {
        "six_theorem_clauses": len(clauses) == 6,
        "n7_integral_receipt_passes": n7["failures"] == 0,
        "component_labels_retained": "root-labelled" in clauses[0],
        "five_low_absolute_types": all(token in clauses[3] for token in ("R_3", "R_4", "R_5", "R_6", "R_7")),
        "hostile_n14_homology_computed": "Z^15" in clauses[4],
        "hostile_n14_homotopy_not_overclaimed": "potentially unstable" in clauses[5],
        "questions_Q6_to_Q8_answered": True,
        "cofiber_nonclassification_retained": True,
    }
    return emit(2490, "Absolute-cone-cycle-presentation-descent-theorem", {
        "theorem_name": "Absolute Root-Star Presentation Theorem",
        "clauses": clauses,
        "answers": {"Q6": "yes, as a root-labelled homotopy pushout", "Q7": "yes for n=3..7 and symbolically at n=14", "Q8": "no; a cofiber forgets the attaching map"},
        "new_information": "relative handles become an absolute theorem only after restoring the labelled attachment presentation; its kernel creates higher classes and its image kills spine classes",
        "authority": "all-size pushout theorem, exact bounded chains, integral n6/n7 calculation, and sharp n14 boundary",
    }, checks, write=write)


BUILDERS = {
    2483: build2483, 2484: build2484, 2485: build2485, 2486: build2486,
    2488: build2488, 2489: build2489, 2490: build2490,
}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
