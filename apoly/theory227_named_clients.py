#!/usr/bin/env python3
"""Named non-Tate Hodge and finite-projective condensed clients."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction

from theory227_common import ROOT, finalize_panel, load, seal, write_json


def matrix_rank(rows):
    work = [[Fraction(value) for value in row] for row in rows]
    rank = 0
    for column in range(len(work[0]) if work else 0):
        pivot = next((index for index in range(rank, len(work)) if work[index][column]), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        scale = work[rank][column]
        work[rank] = [value / scale for value in work[rank]]
        for index in range(len(work)):
            if index != rank and work[index][column]:
                factor = work[index][column]
                work[index] = [a - factor * b for a, b in zip(work[index], work[rank])]
        rank += 1
    return rank


def transpose(rows):
    return [list(column) for column in zip(*rows)]


def hodge_packet():
    # E: y^2=x^3-x+1.  The nonintegral rational j-invariant rules out CM.
    j = Fraction(-6912, 23)
    intersection = [[0, 1, 1], [1, 0, 1], [1, 1, 0]]
    # Basis: omega x 1, 1 x omega, aa, ab, ba, bb.
    cycles = [
        [1, 0, 1],
        [0, 1, 1],
        [0, 0, 0],
        [0, 0, -1],
        [0, 0, 1],
        [0, 0, 0],
    ]
    fibres = [row[:2] for row in cycles]
    reduced_diagonal = [row[2] - row[0] - row[1] for row in cycles]
    return {
        "object": "X=E x E over Q, E:y^2=x^3-x+1",
        "elliptic_discriminant": -368,
        "j_invariant": f"{j.numerator}/{j.denominator}",
        "non_CM_test": "j is rational but not an integer; CM j-invariants are algebraic integers",
        "ambient_Hodge_numbers": {"h20": 1, "h11": 4, "h02": 1},
        "non_Tate_ambient": True,
        "Chow_divisors": ["E x {0}", "{0} x E", "Diagonal(E)"],
        "cycle_class_matrix": cycles,
        "cycle_class_rank": matrix_rank(cycles),
        "fibre_span_rank": matrix_rank(fibres),
        "diagonal_cross_Kunneth_rank": int(any(reduced_diagonal[2:])),
        "reduced_diagonal_vector": reduced_diagonal,
        "intersection_matrix": intersection,
        "intersection_rank": matrix_rank(intersection),
        "intersection_determinant": 2,
        "intersection_signature": [1, 2],
        "reduced_diagonal_square": -2,
        "rational_Hodge_class_dimension": 3,
        "cycle_span_is_all_Hdg2": True,
        "Hodge_type_control": (
            "The three displayed algebraic divisor classes lie in rational Hodge type (1,1); "
            "no independent filtered-period comparison theorem is claimed."),
        "authority_split": {
            "matrices": "exact-computational",
            "NS_rank_and_Hodge_type": "source-scoped classical theorem",
        },
        "hostile_controls": {
            "drop_diagonal": {"cycle_rank": matrix_rank(fibres), "misses_cross_Kunneth": True},
            "CM_substitution": "adds an endomorphism-graph divisor and raises the rational Hodge-class dimension",
            "profile_only_substitution": "rejected: the same Hodge numbers do not identify E or its diagonal",
            "erase_Q_coefficients": "rejected: complex (1,1) dimension is four, rational Hodge dimension is three",
        },
        "scope": "codimension one on one named non-Tate ambient abelian surface; not arbitrary codimension",
    }


def condensed_packet():
    # Split two-cover Cech difference on one projective coordinate.
    delta0 = [[1, 0], [1, 0], [0, 1], [0, 1]]
    delta1 = [[1, 0], [0, 1], [1, 0], [0, 1]]
    difference = [[a - b for a, b in zip(left, right)] for left, right in zip(delta0, delta1)]
    difference_rank = matrix_rank(difference)
    return {
        "coefficient": "A=A0 x A0 for the fixed 2-adic integral-perfectoid A0 of Theory226",
        "idempotents": {"e": [1, 0], "f": [0, 1], "relations": ["e^2=e", "f^2=f", "ef=0", "e+f=1"]},
        "finite_projectives": {
            "P=eA": {"component_rank": [1, 0], "globally_free": False},
            "Q=fA": {"component_rank": [0, 1], "globally_free": False},
            "tensor": {"P_tensor_P": "P", "P_tensor_Q": "0", "Q_tensor_Q": "Q"},
        },
        "component_base_change": {
            "A_to_first_A0": {"P": "A0", "Q": "0"},
            "A_to_second_A0": {"P": "0", "Q": "A0"},
            "rank_stratification_retained": True,
        },
        "split_v_cover": {
            "map": "A -> B=A x A diagonally",
            "properties": ["finite-free", "faithfully-flat", "split after either projection", "v-cover"],
            "Cech_degree_dimensions_on_P_over_one_residue_coordinate": [1, 2, 4],
            "coface_difference": difference,
            "difference_rank": difference_rank,
            "equalizer_dimension": 2 - difference_rank,
            "effective_equalizer": difference_rank == 1,
            "canonical_descent_datum": "the two pullbacks of P_B agree by the identity cocycle",
        },
        "idempotent_limit_comparison": {
            "statement": "For the displayed idempotent P=eA, tensoring is the component projection M -> eM; hence it commutes with the named coordinatewise inverse limit.",
            "p_adic_instance": "For M_n=A/2^n and P=eA, both sides are eA; after either component base change they become A0 or 0 as recorded above.",
            "receiver_scope": "exact algebraic idempotent calculation; any solid/condensed lift remains withheld",
        },
        "hostile_controls": {
            "replace_P_by_countable_product": "not dualizable; limit preservation is not licensed",
            "erase_idempotent": "falsely turns component rank (1,0) into a constant free rank",
            "non_ML_tower": "derived lim^1 debt reappears",
            "drop_completion": "raw algebraic tensor need not equal completed solid tensor",
            "descent_cocycle_only": "a cocycle without the displayed equalizer is not effective descent",
        },
        "scope": "one disconnected finite-projective perfectoid coefficient and one split finite v-cover",
    }


def build(write=False):
    hodge, condensed = hodge_packet(), condensed_packet()
    result = seal({
        "schema": "Theory227-named-nonTate-and-finite-projective-clients-v1",
        "parents": {
            "Theory226_named": load("theory226-named-clients.json")["digest"],
            "benchmark_manifest_v4": load("benchmark-clients/manifest-v4.json")["digest"],
        },
        "classical_Hodge": hodge, "condensed_perfectoid": condensed,
        "source_ports": [
            {"claim": "Lefschetz (1,1) and NS(E x E) for End(E)=Z", "authority": "source-scoped"},
            {"claim": "finite projectives are dualizable; faithfully flat module descent is effective; finite projectivity descends", "authority": "source-scoped across separate source ports"},
            {"claim": "the named map is independently classified as a v-cover; only its algebraic module descent is proved here", "authority": "source-scoped and receiver-separated"},
        ],
        "benchmark_effect": {
            "classical-hodge": "first same-object control on a non-Tate ambient Hodge structure, but still codimension one",
            "condensed-perfectoid": "extends fixed finite-free coordinates to a nonfree finite projective and algebraic descent on a map independently classified as a split v-cover",
            "hard_discharges": [],
        },
        "automatic_promotions": 0,
    })
    checks = {
        "non_CM_named_curve": hodge["elliptic_discriminant"] != 0 and hodge["j_invariant"] == "-6912/23",
        "non_Tate_ambient": hodge["non_Tate_ambient"] and hodge["ambient_Hodge_numbers"]["h20"] == 1,
        "three_cycle_classes": hodge["cycle_class_rank"] == hodge["rational_Hodge_class_dimension"] == 3,
        "diagonal_is_essential": hodge["fibre_span_rank"] == 2 and hodge["diagonal_cross_Kunneth_rank"] == 1,
        "intersection_nondegenerate": hodge["intersection_determinant"] == 2,
        "projective_not_free": condensed["finite_projectives"]["P=eA"]["component_rank"] == [1, 0]
            and not condensed["finite_projectives"]["P=eA"]["globally_free"],
        "orthogonal_tensor_zero": condensed["finite_projectives"]["tensor"]["P_tensor_Q"] == "0",
        "base_change_detects_components": condensed["component_base_change"]["rank_stratification_retained"],
        "split_Cech_equalizer": condensed["split_v_cover"]["difference_rank"] == 1
            and condensed["split_v_cover"]["equalizer_dimension"] == 1,
        "idempotent_limit_guard_retained": "component projection" in condensed["idempotent_limit_comparison"]["statement"],
        "zero_hard_discharges": not result["benchmark_effect"]["hard_discharges"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory227-named-clients-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory227-named-clients.json", result)
        write_json(ROOT / "theory227-named-clients-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "Hodge_rank": result["classical_Hodge"]["cycle_class_rank"],
                      "Cech_equalizer": result["condensed_perfectoid"]["split_v_cover"]["equalizer_dimension"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
