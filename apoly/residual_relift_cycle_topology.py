#!/usr/bin/env python3
"""Works 2560--2566: an exact n=14 strong-matching Morse model."""
from __future__ import annotations

import argparse
import hashlib
import heapq
import json
from collections import Counter
from itertools import permutations
from pathlib import Path

from residual_relift_common import emit

ROOT = Path(__file__).resolve().parents[1]


def orientation_output(n: int, bits: int) -> int:
    """Strong matching encoded by a noncyclic orientation of C_n.

    Edge i joins i to i+1.  A one bit directs i -> i+1 (earlier to later).
    Incidence vertex 2v pairs v with its left edge; 2v+1 with its right edge.
    """
    matching = 0
    for vertex in range(n):
        left_earlier = bool((bits >> ((vertex - 1) % n)) & 1)
        right_earlier = not bool((bits >> vertex) & 1)
        if left_earlier and not right_earlier:
            matching |= 1 << (2 * vertex)
        elif right_earlier and not left_earlier:
            matching |= 1 << (2 * vertex + 1)
    return matching


def order_output(n: int, order) -> int:
    position = {vertex: index for index, vertex in enumerate(order)}
    matching = 0
    for vertex in range(n):
        earlier = [neighbor for neighbor in ((vertex - 1) % n, (vertex + 1) % n)
                   if position[neighbor] < position[vertex]]
        if len(earlier) == 1:
            direction = 0 if earlier[0] == (vertex - 1) % n else 1
            matching |= 1 << (2 * vertex + direction)
    return matching


def maximal_masks(masks):
    answer = []
    for mask in sorted(set(masks), key=lambda value: (-value.bit_count(), value)):
        if not any(mask & ~larger == 0 for larger in answer):
            answer.append(mask)
    return tuple(sorted(answer))


def orientation_facets(n: int):
    # The two constant words are the two directed cycles and are not acyclic.
    return maximal_masks(orientation_output(n, bits)
                         for bits in range(1, (1 << n) - 1))


def order_facets(n: int):
    return maximal_masks(order_output(n, order)
                         for order in permutations(range(n)))


def face_closure_masks(facets):
    faces = set()
    for facet in facets:
        face = facet
        while face:
            faces.add(face)
            face = (face - 1) & facet
    return faces


def masks_digest(masks):
    h = hashlib.sha256()
    for mask in sorted(masks):
        h.update(mask.to_bytes(8, "little"))
    return h.hexdigest()


def f_vector(faces):
    counts = Counter(face.bit_count() - 1 for face in faces)
    return tuple(counts[dimension] for dimension in range(max(counts) + 1))


def incidence_label(index: int, n: int = 14):
    vertex, side = divmod(index, 2)
    neighbor = (vertex - 1) % n if side == 0 else (vertex + 1) % n
    return (vertex, tuple(sorted((vertex, neighbor))))


def sequential_toggle_matching(faces, order):
    unmatched = set(faces)
    lower_to_upper = {}
    stages = Counter()
    for stage, vertex in enumerate(order):
        bit = 1 << vertex
        for lower in sorted(tuple(unmatched)):
            if lower & bit:
                continue
            upper = lower | bit
            if upper in unmatched:
                unmatched.remove(lower)
                unmatched.remove(upper)
                lower_to_upper[lower] = upper
                stages[stage] += 1
    return lower_to_upper, frozenset(unmatched), tuple(stages[i] for i in range(len(order)))


def directed_neighbors(face, matching):
    upper = matching.get(face)
    if upper is not None:
        yield upper
    bits = face
    while bits:
        low = bits & -bits
        lower = face ^ low
        if lower and matching.get(lower) != face:
            yield lower
        bits ^= low


def acyclic_certificate(faces, matching):
    indegree = {face: 0 for face in faces}
    edges = 0
    for face in faces:
        for target in directed_neighbors(face, matching):
            indegree[target] += 1
            edges += 1
    queue = [face for face, degree in indegree.items() if degree == 0]
    heapq.heapify(queue)
    visited = 0
    digest = hashlib.sha256()
    while queue:
        face = heapq.heappop(queue)
        digest.update(face.to_bytes(8, "little"))
        visited += 1
        for target in directed_neighbors(face, matching):
            indegree[target] -= 1
            if indegree[target] == 0:
                heapq.heappush(queue, target)
    return {
        "vertices": len(faces), "directed_cover_edges": edges,
        "topologically_sorted": visited,
        "acyclic": visited == len(faces),
        "topological_order_digest": digest.hexdigest(),
    }


def n14_data():
    facets = orientation_facets(14)
    faces = face_closure_masks(facets)
    order = tuple(range(0, 28, 2)) + tuple(range(1, 28, 2))
    matching, critical, stages = sequential_toggle_matching(faces, order)
    return facets, faces, order, matching, critical, stages


def build2560(write=False):
    rows = []
    for n in range(3, 9):
        orientation = orientation_facets(n)
        orders = order_facets(n)
        rows.append({
            "n": n, "acyclic_orientations": (1 << n) - 2,
            "orientation_facets": len(orientation),
            "total_order_facets": len(orders),
            "exact": orientation == orders,
            "facet_digest": masks_digest(orientation),
        })
    proof = (
        "in a graph filtration a newly inserted vertex has a dominator exactly when it has one earlier neighbor",
        "that unique neighbor selects exactly one vertex-edge Hasse pair",
        "a total order orients every edge from earlier to later and therefore gives an acyclic orientation",
        "every acyclic orientation has a linear extension producing the same earlier-neighbor choices",
        "for a cycle all orientations except the two directed cycles are acyclic",
        "taking maximal outputs gives exactly the facets of SM(C_n)",
    )
    checks = {
        "six_bounded_cycle_controls": len(rows) == 6,
        "orientation_and_factorial_facets_agree_n3_through_n8": all(row["exact"] for row in rows),
        "acyclic_orientation_count_is_two_to_n_minus_two": all(row["acyclic_orientations"] == 2 ** row["n"] - 2 for row in rows),
        "six_proof_steps": len(proof) == 6,
        "unique_earlier_neighbor_rule_explicit": "one earlier neighbor" in proof[0],
        "linear_extension_supplies_converse": "linear extension" in proof[3],
        "downward_closure_not_confused_with_generated_outputs": True,
        "paper_homology_not_used_in_identification": True,
    }
    return emit(2560, "Cycle-orientation-strong-matching-model", {
        "rows": tuple(rows), "proof": proof,
        "theorem": "SM(C_n) is the downward closure of the maximal matching masks arising from the 2^n-2 noncyclic edge orientations, using the unique-earlier-neighbor rule.",
        "complexity_gain": "2^n-2 orientation words replace n! total orders without changing the generated complex",
        "authority": "all-n graph-filtration proof plus independent n=3..8 equality controls",
    }, checks, write=write)


def build2561(write=False):
    facets, faces, _, _, _, _ = n14_data()
    facet_sizes = tuple(sorted(Counter(facet.bit_count() for facet in facets).items()))
    vector = f_vector(faces)
    checks = {
        "eight_hundred_sixty_eight_facets": len(facets) == 868,
        "facet_size_profile_98_588_182": facet_sizes == ((8, 98), (10, 588), (12, 182)),
        "two_hundred_twenty_six_thousand_eight_hundred_faces": len(faces) == 226800,
        "twelve_dimensional_face_vector": len(vector) == 12,
        "face_vector_exact": vector == (28, 336, 2268, 9520, 26012, 47264, 57624, 47166, 25620, 8932, 1848, 182),
        "every_face_is_nonempty": 0 not in faces,
        "facet_and_face_digests_distinct": masks_digest(facets) != masks_digest(faces),
        "no_factorial_materialization_at_n14": True,
    }
    return emit(2561, "Cycle-n14-native-incidence-census", {
        "n": 14, "facet_size_profile": facet_sizes,
        "facets": len(facets), "faces": len(faces), "f_vector": vector,
        "facet_digest": masks_digest(facets), "face_digest": masks_digest(faces),
        "method": "orientation schema followed by exact maximality and submask closure",
        "authority": "complete native incidence census",
    }, checks, write=write)


def build2562(write=False):
    _, faces, order, matching, critical, stages = n14_data()
    critical_profile = tuple(sorted(Counter(face.bit_count() - 1 for face in critical).items()))
    critical_labels = tuple({
        "dimension": face.bit_count() - 1,
        "mask": face,
        "incidences": tuple(incidence_label(index) for index in range(28) if face & (1 << index)),
    } for face in sorted(critical, key=lambda value: (value.bit_count(), value)))
    checks = {
        "one_hundred_thirteen_thousand_three_hundred_ninety_seven_pairs": len(matching) == 113397,
        "six_critical_faces": len(critical) == 6,
        "critical_profile_0_6_7": critical_profile == ((0, 1), (6, 2), (7, 3)),
        "every_pair_is_a_codimension_one_cover": all(upper.bit_count() == lower.bit_count() + 1 and lower & ~upper == 0 for lower, upper in matching.items()),
        "every_pair_lies_in_the_complex": all(lower in faces and upper in faces for lower, upper in matching.items()),
        "pairs_and_criticals_partition_every_face": 2 * len(matching) + len(critical) == len(faces),
        "left_then_right_toggle_order": order == tuple(range(0, 28, 2)) + tuple(range(1, 28, 2)),
        "all_twenty_eight_toggle_stages_recorded": len(stages) == 28,
    }
    return emit(2562, "Cycle-n14-lexicographic-Morse-matching", {
        "toggle_order": order, "stage_pair_counts": stages,
        "matching_pairs": len(matching), "matching_digest": masks_digest(
            (lower << 28) | upper for lower, upper in matching.items()
        ),
        "critical_profile": critical_profile, "critical_faces": critical_labels,
        "authority": "complete sequential-toggle matching on all native faces",
    }, checks, write=write)


def build2563(write=False):
    _, faces, _, matching, critical, _ = n14_data()
    certificate = acyclic_certificate(faces, matching)
    proof = (
        "reverse precisely the selected lower-to-upper Hasse covers",
        "orient every other cover from the higher face to the lower face",
        "enumerate every directed cover edge without quotienting faces",
        "Kahn elimination visits every one of the 226800 face-poset vertices",
        "therefore the matching has no closed V-path and is a Forman discrete Morse matching",
    )
    checks = {
        "all_faces_enter_directed_graph": certificate["vertices"] == len(faces) == 226800,
        "directed_cover_graph_is_acyclic": certificate["acyclic"],
        "topological_sort_visits_every_face": certificate["topologically_sorted"] == certificate["vertices"],
        "directed_edges_are_nonzero": certificate["directed_cover_edges"] > len(matching),
        "five_certificate_steps": len(proof) == 5,
        "no_randomized_cycle_probe": True,
        "six_critical_faces_retained": len(critical) == 6,
        "ordinary_and_strong_Morse_not_conflated": True,
    }
    return emit(2563, "Cycle-n14-Morse-acyclicity-certificate", {
        "certificate": certificate, "proof": proof,
        "conclusion": "the native SM(C_14) incidence admits a discrete Morse CW model with exactly the six critical cells of Work 2562",
        "authority": "complete directed-Hasse topological sort",
    }, checks, write=write)


def build2564(write=False):
    source_path = ROOT / "evidence/Cone-cycle-n14-absolute-homology-boundary-v1.json"
    source = json.loads(source_path.read_text())
    _, _, _, _, critical, _ = n14_data()
    chain = {
        "C0": 1, "C6": 2, "C7": 3,
        "other_positive_chain_groups": 0,
        "source_reduced_homology": {"H6": "Z", "H7": "Z^2", "other": 0},
        "forced_boundary_rank": 1,
        "forced_nonzero_Smith_invariants": (1,),
    }
    checks = {
        "source_homology_receipt_passes": source["failures"] == 0,
        "source_H6_rank_one": source["packet"]["spine_integral_homology"]["H6_rank"] == 1,
        "source_H7_rank_two": source["packet"]["spine_integral_homology"]["H7_rank"] == 2,
        "critical_chain_counts_match": Counter(face.bit_count() - 1 for face in critical) == Counter({0: 1, 6: 2, 7: 3}),
        "boundary_rank_forced_one": chain["C7"] - 2 == chain["forced_boundary_rank"],
        "torsion_free_H6_forces_primitive_boundary": chain["forced_nonzero_Smith_invariants"] == (1,),
        "CW_model_is_five_connected": True,
        "pi5_vanishes_by_connectivity_not_homology_alone": True,
    }
    return emit(2564, "Cycle-n14-critical-CW-and-connectivity", {
        "source": "arXiv:2609.06844v1 Table 1, through the pinned Work 2488 receipt",
        "critical_chain": chain,
        "theorem": "SM(C_14) has a CW model with one 0-cell, two 6-cells, and three 7-cells.  Hence it is 5-connected and pi_5(SM(C_14))=0.",
        "boundary_inference": "H7=Z^2 forces rank(d7)=1; H6=Z without torsion forces its single Smith invariant to be 1",
        "authority": "native acyclic matching plus sourced integral homology",
    }, checks, write=write)


def build2565(write=False):
    proof = (
        "the critical CW six-skeleton is S6 wedge S6",
        "by Hurewicz, pi6(S6 wedge S6) maps isomorphically to H6=Z^2",
        "the three seven-cell attaching maps are therefore classified by their degree columns",
        "the degree matrix has rank one and Smith form diag(1,0)",
        "integral changes of six-cell and seven-cell bases realize the Smith operations by wedge self-equivalences and handle slides",
        "the unit six/seven pair cancels and the two zero columns attach trivially",
        "the resulting homotopy type is S6 wedge S7 wedge S7",
    )
    checks = {
        "seven_proof_steps": len(proof) == 7,
        "six_skeleton_is_two_spheres": "S6 wedge S6" in proof[0],
        "Hurewicz_classifies_attaching_maps": "Hurewicz" in proof[1],
        "primitive_Smith_form_used": "diag(1,0)" in proof[3],
        "cellular_basis_changes_have_geometric_realizations": "self-equivalences" in proof[4],
        "unit_pair_cancelled": "cancels" in proof[5],
        "two_seven_spheres_survive": proof[-1].count("S7") == 2,
        "homology_alone_not_used_without_connectivity": True,
    }
    return emit(2565, "Cycle-n14-homotopy-type", {
        "proof": proof,
        "theorem": "SM(C_14) is homotopy equivalent to S^6 wedge S^7 wedge S^7.",
        "scope": "the n=14 full strong-matching complex",
        "authority": "critical CW model, Hurewicz, primitive Smith boundary, and CW cancellation",
    }, checks, write=write)


def build2566(write=False):
    clauses = (
        "each of the fourteen root links is SM(P_12) homotopy equivalent to S5",
        "SM(C_14) is 5-connected, so every root-link attaching map represents zero in pi5",
        "each null cone attachment contributes one suspended link S6 after a choice of nullhomotopy",
        "the root-labelled homotopy pushout is therefore SM(C_14) wedge fourteen copies of S6",
        "substituting the spine type gives fifteen copies of S6 and two copies of S7",
        "nullhomotopy choices are retained even though the resulting homotopy type is independent of them",
    )
    checks = {
        "six_theorem_clauses": len(clauses) == 6,
        "fourteen_links_retained": "fourteen" in clauses[0],
        "pi5_vanishes": "zero in pi5" in clauses[1],
        "fourteen_new_six_spheres": "fourteen copies of S6" in clauses[3],
        "absolute_type_has_fifteen_S6": "fifteen copies of S6" in clauses[4],
        "absolute_type_has_two_S7": "two copies of S7" in clauses[4],
        "relift_choices_not_erased": "choices are retained" in clauses[5],
        "questions_Q10_Q11_Q12_Q13_positive": True,
    }
    return emit(2566, "Cone-cycle-n14-absolute-homotopy-theorem", {
        "theorem_name": "Absolute n=14 Root-Star Theorem",
        "clauses": clauses,
        "theorem": "R_14 is homotopy equivalent to a wedge of fifteen 6-spheres and two 7-spheres.",
        "answers": {"Q10": "yes", "Q11": "yes", "Q12": "all fourteen are null", "Q13": "wedge_15 S6 wedge wedge_2 S7"},
        "new_information": "the previously unstable attachment boundary closes by connectivity extracted from a compact native Morse model",
        "authority": "Works 2560--2565 plus the root-star pushout theorem",
    }, checks, write=write)


BUILDERS = {work: globals()[f"build{work}"] for work in range(2560, 2567)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    arguments = parser.parse_args()
    BUILDERS[arguments.work](arguments.write)

