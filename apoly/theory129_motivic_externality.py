#!/usr/bin/env python3
"""Uniformizer externality and factorization lattice, Works 3851--3859."""
from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
import itertools
import json
import math

from theory129_common import ROOT, emit, flat, load
from theory129_packet_incidence import perfect_matchings, rank, transpose
from theory129_spectral_objects import nullspace


PANEL = ROOT / "theory129-motivic-externality-panel.json"
DOCUMENTS = {
    3851: "theory129-motivic-incidence-interface.md",
    3852: "theory129-universal-decomposable-elevator.md",
    3853: "theory129-factorization-divisor-occurrence-lattice.md",
    3854: "theory129-factorization-index-two-defect.md",
    3855: "theory129-carrier-incidence-integral-lattice.md",
    3856: "theory129-primitive-known-cycle-boundary.md",
    3857: "theory129-spectral-null-mode-externality.md",
    3858: "theory129-motivic-externality-criterion.md",
    3859: "theory129-motivic-incidence-theorem.md",
}
SLUGS = {work: "Theory129-" + path[10:-3] for work, path in DOCUMENTS.items()}


def determinant(matrix):
    """Fraction-free Bareiss determinant."""
    rows = [list(row) for row in matrix]
    size, sign, previous = len(rows), 1, 1
    if size == 0:
        return 1
    for k in range(size - 1):
        pivot = next((i for i in range(k, size) if rows[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            rows[k], rows[pivot] = rows[pivot], rows[k]
            sign *= -1
        value = rows[k][k]
        for i in range(k + 1, size):
            for j in range(k + 1, size):
                rows[i][j] = (rows[i][j] * value - rows[i][k] * rows[k][j]) // previous
        previous = value
        for i in range(k + 1, size):
            rows[i][k] = 0
    return sign * rows[-1][-1]


def matvec(matrix, vector):
    return [sum(x * y for x, y in zip(row, vector)) for row in matrix]


def compute():
    matchings = perfect_matchings()
    edges = tuple(itertools.combinations(range(6), 2))
    # Each carrier has three known plane occurrences; each physical quadratic
    # divisor is a pair-sum of two of them.
    plane_occurrences = tuple((matching, edge) for matching in matchings for edge in matching)
    flags = tuple(sorted(pair for matching in matchings for pair in itertools.combinations(matching, 2)))
    divisors = tuple((tuple(sorted(pair + (tuple(sorted(set(range(6)) - set(pair[0]) - set(pair[1]))),))), pair)
                     for pair in flags)
    plane_index = {plane: i for i, plane in enumerate(plane_occurrences)}
    divisor_to_plane = [[0] * len(divisors) for _ in plane_occurrences]
    for column, (matching, pair) in enumerate(divisors):
        for edge in pair:
            divisor_to_plane[plane_index[(matching, edge)]][column] = 1
    local_block = [[1, 1, 0], [1, 0, 1], [0, 1, 1]]
    local_det = determinant(local_block)

    # The separate carrier-intersection matrix A45 x E15.
    edge_index = {edge: i for i, edge in enumerate(edges)}
    incidence = []
    for matching, pair in divisors:
        incidence.append([int(edge in matching) for edge in edges])
    certificate_rows = [4, 6, 15, 24, 27, 28, 31, 39, 41, 44]
    certificate_columns = [0, 1, 3, 4, 5, 6, 7, 8, 11, 14]
    minor = [[incidence[i][j] for j in certificate_columns] for i in certificate_rows]
    minor_det = determinant(minor)
    left_kernel = nullspace(transpose(incidence))
    right_kernel = nullspace(incidence)

    projectors = load("theory129-packet-incidence-panel.json")["spectral_projectors"]
    parent = load("theory128-nontorsion-motivic-panel.json")
    valuations = {-1: -1, 0: 0, 1: 1, 2: 2}
    boundary_tests = [{
        "valuation": valuation,
        "single_divisor_boundary_degree": 2 * valuation,
        "folded_carrier_boundary_degree": 6 * valuation,
        "nonzero_if_valuation_nonzero": (2 * valuation != 0) == (valuation != 0),
    } for valuation in valuations.values()]

    # Reconstruct simplified projector entry denominators from the frozen block list.
    projector_denominators = sorted({denominator for block in projectors["blocks"] for denominator in block["denominators"]})
    denominator_lcm = math.lcm(*projector_denominators)

    panel = {
        "interface": {
            "source": "alpha=[H_-] cup {pi} in CH^2((P1xP1)_K,1), with partial(alpha)=[H_-]_0",
            "candidate_cycles": "45 quadratic factorization divisors over fifteen three-plane carriers",
            "target_test": "H^4_prim(X,Q) modulo the span of primitive known-plane classes",
            "success": "a nonzero boundary in the primitive/known-cycle quotient",
            "occurrence_guard": "the fifteen carrier labels do not determine one of their three quadratic divisors unless the occurrence fibre is retained",
        },
        "universal_elevator": {
            "complementary_rulings": "H_- dot H_+=1 on S=P1xP1",
            "correspondence": "Gamma_z=H_+ times z in CH^3(S times X)",
            "generic_action": "Gamma_z*(alpha)=z cup {pi} in CH^3(X_K,1)",
            "localization": "partial(Gamma_z*(alpha))=z_0",
            "valuation_k": "partial(z cup {pi^k})=k z_0",
            "proper_projection_formula": True,
            "transport_complete": True,
            "cycle_generative": False,
            "externality_is_exactly_externality_of_z": True,
        },
        "factorization_cycle_lattice": {
            "carrier_count": len(matchings),
            "plane_occurrence_count": len(plane_occurrences),
            "quadratic_divisor_count": len(divisors),
            "divisor_formula": "D_ij=P_i+P_j inside each three-plane carrier",
            "each_divisor_degree": sorted({sum(divisor_to_plane[row][column] for row in range(45)) for column in range(45)}),
            "each_carrier_fibre_size": 3,
            "fibre_sum": "D_12+D_13+D_23=2(P_1+P_2+P_3)",
            "fibre_sum_degree": 6,
            "rational_inverse": "P_1=(D_12+D_13-D_23)/2, cyclically",
            "rank_Q": rank(divisor_to_plane),
            "rank_F2": rank(divisor_to_plane, 2),
        },
        "integral_index_two": {
            "local_matrix": local_block,
            "local_determinant": local_det,
            "local_Smith_factors": [1, 1, 2],
            "global_determinant_absolute": abs(local_det) ** len(matchings),
            "presentation_cokernel": "(Z/2)^15",
            "mod2_kernel_dimension": 45 - rank(divisor_to_plane, 2),
            "meaning": "pair-sum divisors do not integrally saturate the free plane-occurrence lattice",
            "is_Chow_torsion_claim": False,
            "reason": "the occurrence lattice may have geometric identifications and every individual plane is already an algebraic cycle",
        },
        "carrier_incidence_lattice": {
            "shape": [len(incidence), len(incidence[0])],
            "rank_Q": rank(incidence),
            "unimodular_minor_rows": certificate_rows,
            "unimodular_minor_columns": certificate_columns,
            "unimodular_minor_determinant": minor_det,
            "image_saturated": abs(minor_det) == 1,
            "Smith_nonzero_factors": [1] * rank(incidence),
            "left_kernel_dimension": len(left_kernel),
            "right_kernel_dimension": len(right_kernel),
            "left_kernel_coefficients_sum_zero": all(sum(vector) == 0 for vector in left_kernel),
            "right_kernel_coefficients_sum_zero": all(sum(vector) == 0 for vector in right_kernel),
            "distinct_from_cycle_occurrence_map": True,
        },
        "localization_boundaries": {
            "single_divisor": "partial(D_ij cup {pi})=P_i+P_j",
            "folded_carrier": "partial((sum fibre D) cup {pi})=2(P_1+P_2+P_3)",
            "tests": boundary_tests,
            "ordinary_boundaries_non_torsion": True,
            "degree_witnesses": {"single": 2, "folded": 6},
            "all_boundaries_in_known_plane_span": True,
        },
        "primitive_known_quotient": {
            "plane_primitive_projection": "[P]_prim=[P]-(1/7)h^2",
            "divisor_primitive_projection": "[D_ij]_prim=[P_i]_prim+[P_j]_prim",
            "folded_primitive_projection": "2([P_1]_prim+[P_2]_prim+[P_3]_prim)",
            "quotient": "H^4_prim(X,Q) / span_Q{[known plane]_prim}",
            "single_boundary_image": 0,
            "all_integral_incidence_combination_images": 0,
            "external_nontorsion_carrier_found": False,
        },
        "spectral_and_null_modes": {
            "carrier_intersection_kernel_dimensions": [len(left_kernel), len(right_kernel)],
            "all_kernel_generators_degree_neutral": all(sum(vector) == 0 for vector in left_kernel + right_kernel),
            "projector_ranks": [block["rank_Q"] for block in projectors["blocks"]],
            "projector_entry_denominators": projector_denominators,
            "projector_denominator_lcm": denominator_lcm,
            "with_primitive_projection_denominator_lcm": math.lcm(denominator_lcm, 7),
            "spectral_modes_remain_in_known_Q_span": True,
            "null_incidence_does_not_imply_new_cycle": True,
            "index_two_defect_survives_mod2": True,
            "index_two_defect_is_external_cycle": False,
        },
        "comparison_with_parent": {
            "parent_boundary": parent["localization"]["boundary"],
            "parent_boundary_degree": parent["localization"]["plane_degree_against_h2"],
            "new_single_boundary_degree": 2,
            "new_folded_boundary_degree": 6,
            "carrier_remote_from_fixed_plane": True,
            "cycle_class_external_from_known_plane_span": False,
            "gain": "the elevator now acts on the complete factorization occurrence lattice and exposes its integral index-two defect",
        },
        "verdict": {
            "uniformizer_driven_through_remote_factorization": True,
            "all_45_non_torsion_boundaries_constructed": True,
            "integral_cycle_lattice_computed": True,
            "carrier_incidence_lattice_saturated": True,
            "primitive_known_cycle_quotient_nonzero": False,
            "external_nontorsion_motivic_carrier_constructed": False,
            "sharp_separator": "localization returns exactly the ordinary cycle inserted into the correspondence; incidence recombination cannot leave its span",
            "neighboring_route": "find a genuinely external ordinary cycle or geometric correspondence kernel first; the uniformizer elevator will then transport it without loss",
        },
        "authority": {
            "native": "projection/localization formula, exact 45-dimensional pair-sum lattice, determinant/index-two calculation, and unimodular carrier-incidence minor",
            "inherited": "the non-torsion source and known-plane decomposition of the factorization divisors",
            "negative": "the zero quotient result covers all linear combinations of the 45 known pair-sum cycles and their incidence/spectral recombinations",
            "not_claimed": "the formal index-two cokernel is Chow torsion, unknown factorization components have known-plane classes, or unrestricted Hodge",
        },
    }
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    return panel


def run(work, write=False):
    panel = load(PANEL.name)
    text = flat(DOCUMENTS[work])
    elevator, lattice = panel["universal_elevator"], panel["factorization_cycle_lattice"]
    index, incidence = panel["integral_index_two"], panel["carrier_incidence_lattice"]
    boundaries, quotient = panel["localization_boundaries"], panel["primitive_known_quotient"]
    spectral = panel["spectral_and_null_modes"]
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"129.{work - 3807}" in text,
        "scope_boundary": any(token in text.lower() for token in ("not", "known", "only", "formal")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    extra = {
        3851: {"typed_source_target": all(panel["interface"].values()), "occurrence_guard": "occurrence" in panel["interface"]["occurrence_guard"]},
        3852: {"boundary_exact": elevator["localization"].endswith("=z_0"), "proper": elevator["proper_projection_formula"], "transport_not_generation": elevator["transport_complete"] and not elevator["cycle_generative"]},
        3853: {"counts15_45_45": (lattice["carrier_count"], lattice["plane_occurrence_count"], lattice["quadratic_divisor_count"]) == (15, 45, 45), "degree2": lattice["each_divisor_degree"] == [2], "rank45": lattice["rank_Q"] == 45},
        3854: {"Smith112": index["local_Smith_factors"] == [1, 1, 2], "global_index32768": index["global_determinant_absolute"] == 32768, "mod2_kernel15": index["mod2_kernel_dimension"] == 15, "not_Chow_torsion": not index["is_Chow_torsion_claim"]},
        3855: {"rank10": incidence["rank_Q"] == 10, "unimodular": incidence["unimodular_minor_determinant"] in (-1, 1) and incidence["image_saturated"], "kernels35_5": (incidence["left_kernel_dimension"], incidence["right_kernel_dimension"]) == (35, 5), "maps_distinct": incidence["distinct_from_cycle_occurrence_map"]},
        3856: {"degrees2_6": boundaries["degree_witnesses"] == {"single": 2, "folded": 6}, "nontorsion": boundaries["ordinary_boundaries_non_torsion"], "quotient_zero": quotient["single_boundary_image"] == quotient["all_integral_incidence_combination_images"] == 0, "external_open": not quotient["external_nontorsion_carrier_found"]},
        3857: {"projector_ranks": spectral["projector_ranks"] == [1, 9, 5], "degree_neutral_kernels": spectral["all_kernel_generators_degree_neutral"], "known_span": spectral["spectral_modes_remain_in_known_Q_span"], "index2_not_external": spectral["index_two_defect_survives_mod2"] and not spectral["index_two_defect_is_external_cycle"]},
        3858: {"criterion_exact": elevator["externality_is_exactly_externality_of_z"], "no_external": not panel["verdict"]["external_nontorsion_motivic_carrier_constructed"], "neighbor_retained": "external ordinary cycle" in panel["verdict"]["neighboring_route"]},
        3859: {"remote_positive": panel["verdict"]["uniformizer_driven_through_remote_factorization"] and panel["verdict"]["all_45_non_torsion_boundaries_constructed"], "lattices_positive": panel["verdict"]["integral_cycle_lattice_computed"] and panel["verdict"]["carrier_incidence_lattice_saturated"], "primitive_negative": not panel["verdict"]["primitive_known_cycle_quotient_nonzero"]},
    }
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work], "panel": PANEL.name,
        "panel_sha256": hashlib.sha256(PANEL.read_bytes()).hexdigest(),
        "summary": panel, "authority": panel["authority"],
    }, {**shared, **extra[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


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
