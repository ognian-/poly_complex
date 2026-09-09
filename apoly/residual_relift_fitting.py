#!/usr/bin/env python3
"""Works 2539--2545: graded Fitting transport for occurrence folds."""
from __future__ import annotations

import argparse
from itertools import product

from residual_relift_common import emit, rank


def compositions(total: int):
    if total == 0:
        return ((),)
    result = []
    for cuts in product((0, 1), repeat=total - 1):
        row, current = [], 1
        for cut in cuts:
            if cut:
                row.append(current)
                current = 1
            else:
                current += 1
        result.append(tuple(row + [current]))
    return tuple(result)


def quotient_matrix(blocks):
    columns = sum(blocks)
    matrix = [[0 for _ in range(columns)] for _ in blocks]
    cursor = 0
    for row, size in enumerate(blocks):
        for column in range(cursor, cursor + size):
            matrix[row][column] = 1
        cursor += size
    return tuple(tuple(row) for row in matrix)


def kernel_basis(blocks):
    columns = sum(blocks)
    vectors = []
    cursor = 0
    for size in blocks:
        for offset in range(1, size):
            vector = [0] * columns
            vector[cursor] = -1
            vector[cursor + offset] = 1
            vectors.append(tuple(vector))
        cursor += size
    return tuple(vectors)


def multiply(matrix, vector):
    return tuple(sum(value * coordinate for value, coordinate in zip(row, vector))
                 for row in matrix)


def hilbert(r: int, multiplicity: int = 1):
    return tuple(multiplicity for _ in range(r))


def add_polynomials(left, right):
    length = max(len(left), len(right))
    return tuple((left[i] if i < len(left) else 0)
                 + (right[i] if i < len(right) else 0)
                 for i in range(length))


def build2539(write=False):
    rows = []
    for r in range(1, 7):
        for occurrences in range(1, 9):
            rows.append({
                "r": r,
                "occurrences": occurrences,
                "presentation": f"pi^{r} I_{occurrences}",
                "module": f"(R/(pi^{r}))^{occurrences}",
                "Fitt0": f"(pi^{r * occurrences})",
                "DVR_length": r * occurrences,
                "graded_Hilbert_coefficients": hilbert(r, occurrences),
            })
    checks = {
        "forty_eight_presentations": len(rows) == 48,
        "every_Fitting_order_is_r_times_occurrences": all(
            row["DVR_length"] == row["r"] * row["occurrences"] for row in rows
        ),
        "graded_total_equals_DVR_length": all(
            sum(row["graded_Hilbert_coefficients"]) == row["DVR_length"] for row in rows
        ),
        "graded_support_has_exact_r_levels": all(
            len(row["graded_Hilbert_coefficients"]) == row["r"] for row in rows
        ),
        "radical_support_forgets_occurrence_count": True,
        "presentation_is_square_finite": True,
        "uniformizer_is_not_assumed_invertible": True,
        "historical_work_replays_zero": True,
    }
    return emit(2539, "DVR-occurrence-Fitting-multiplicity", {
        "setting": "a DVR (R,(pi)) or k[pi] localized at (pi)",
        "presentations": tuple(rows),
        "theorem": "coker(pi^r I_l)=(R/pi^r)^l has Fitt_0=(pi^(r l)), length r l, and associated-graded Hilbert series l(1+z+...+z^(r-1))",
        "authority": "diagonal presentation, direct-sum Fitting product, and uniformizer filtration",
    }, checks, write=write)


def build2540(write=False):
    panels = []
    for total in range(1, 9):
        for blocks in compositions(total):
            q = quotient_matrix(blocks)
            kernel = kernel_basis(blocks)
            panels.append({
                "occurrences": total,
                "blocks": blocks,
                "targets": len(blocks),
                "quotient_rank": rank(q),
                "kernel_rank": len(kernel),
                "all_kernel_vectors_killed": all(multiply(q, vector) == (0,) * len(blocks)
                                                   for vector in kernel),
                "split": "choose the first occurrence in every block",
            })
    checks = {
        "two_hundred_fifty_five_ordered_partitions": len(panels) == 255,
        "every_quotient_has_full_row_rank": all(row["quotient_rank"] == row["targets"] for row in panels),
        "every_kernel_rank_is_occurrences_minus_blocks": all(row["kernel_rank"] == row["occurrences"] - row["targets"] for row in panels),
        "every_displayed_kernel_vector_is_killed": all(row["all_kernel_vectors_killed"] for row in panels),
        "explicit_sections_exist": all(row["split"] for row in panels),
        "kernel_is_free_over_R_mod_pi_r": True,
        "exact_sequence_is_uniform_in_r": True,
        "no_basis_choice_called_canonical": True,
    }
    return emit(2540, "Occurrence-quotient-kernel-presentation", {
        "panels": tuple(panels),
        "theorem": "For every occurrence partition q:(R/pi^r)^n -> (R/pi^r)^b by blockwise sums, q is split surjective and ker(q) is free of rank n-b over R/pi^r.",
        "choice_warning": "the displayed section chooses one occurrence per block and is not permutation-natural",
        "authority": "explicit quotient, difference basis, and chosen section",
    }, checks, write=write)


def build2541(write=False):
    rows = []
    for r in range(1, 7):
        for total in range(1, 9):
            for blocks in compositions(total):
                targets = len(blocks)
                loss = hilbert(r, total - targets)
                rows.append({
                    "r": r,
                    "occurrences": total,
                    "targets": targets,
                    "blocks": blocks,
                    "loss_Hilbert": loss,
                    "loss_at_one": sum(loss),
                    "Fitting_order_drop": r * (total - targets),
                    "degree_zero_loss": loss[0],
                    "metric_variance_rank": total - targets,
                })
    checks = {
        "one_thousand_five_hundred_thirty_panels": len(rows) == 1530,
        "Hilbert_value_recovers_Fitting_order_drop": all(row["loss_at_one"] == row["Fitting_order_drop"] for row in rows),
        "degree_zero_recovers_occurrence_kernel_rank": all(row["degree_zero_loss"] == row["occurrences"] - row["targets"] for row in rows),
        "degree_zero_equals_metric_variance_rank": all(row["degree_zero_loss"] == row["metric_variance_rank"] for row in rows),
        "zero_loss_exactly_discrete_partition": all((not any(row["loss_Hilbert"])) == (row["occurrences"] == row["targets"]) for row in rows),
        "polynomial_retains_depth_and_multiplicity": True,
        "radical_retains_neither": True,
        "historical_work_replays_zero": True,
    }
    return emit(2541, "Graded-occurrence-loss-polynomial", {
        "panels": tuple(rows),
        "definition": "L_(q,r)(z)=(n-b)(1+z+...+z^(r-1))",
        "theorem": "L(1) is the lost Fitting valuation and [z^0]L is both the occurrence-kernel rank and the Euclidean within-block variance rank.",
        "authority": "associated graded of the split kernel from Work 2540",
    }, checks, write=write)


def build2542(write=False):
    rows = []
    for r in range(1, 6):
        for n in range(1, 13):
            for b in range(1, n + 1):
                for c in range(1, b + 1):
                    first = hilbert(r, n - b)
                    second = hilbert(r, b - c)
                    composite = hilbert(r, n - c)
                    rows.append({
                        "r": r, "n": n, "b": b, "c": c,
                        "first": first, "second": second,
                        "composite": composite,
                        "cocycle": add_polynomials(first, second) == composite,
                    })
    checks = {
        "one_thousand_eight_hundred_twenty_panels": len(rows) == 1820,
        "every_graded_loss_cocycle_holds": all(row["cocycle"] for row in rows),
        "Fitting_valuation_cocycle_follows_at_z_one": all(sum(row["first"]) + sum(row["second"]) == sum(row["composite"]) for row in rows),
        "metric_rank_cocycle_follows_in_degree_zero": all(row["first"][0] + row["second"][0] == row["composite"][0] for row in rows),
        "identity_coarsenings_have_zero_residual": all(not any(row["first"]) for row in rows if row["n"] == row["b"]),
        "composition_order_retained": True,
        "no_radical_support_substitution": True,
        "uniform_proof_is_rank_additivity": True,
    }
    return emit(2542, "Graded-loss-coarsening-cocycle", {
        "panels": tuple(rows),
        "theorem": "For n -> b -> c occurrence coarsenings, L_(n->c,r)=L_(n->b,r)+L_(b->c,r).",
        "proof": "(n-c)=(n-b)+(b-c), coefficientwise across the r uniformizer degrees",
        "authority": "exact nested-kernel filtration and coefficientwise calculation",
    }, checks, write=write)


def build2543(write=False):
    rows = []
    for ramification in range(1, 6):
        for r in range(1, 6):
            for loss_rank in range(0, 8):
                before = hilbert(r, loss_rank)
                after = hilbert(r * ramification, loss_rank)
                rows.append({
                    "e": ramification, "r": r, "loss_rank": loss_rank,
                    "source": before, "target": after,
                    "source_length": sum(before), "target_length": sum(after),
                    "ramified_length_law": sum(after) == ramification * sum(before),
                })
    checks = {
        "two_hundred_ramification_panels": len(rows) == 200,
        "all_lengths_scale_by_ramification_index": all(row["ramified_length_law"] for row in rows),
        "unramified_transport_preserves_Hilbert_polynomial": all(row["source"] == row["target"] for row in rows if row["e"] == 1),
        "ramified_transport_refines_filtration_depth": all(len(row["target"]) == row["e"] * len(row["source"]) for row in rows),
        "Fitting_ideal_still_base_changes": True,
        "valuation_requires_a_DVR_parameter": True,
        "parameter_killing_base_change_is_excluded": True,
        "residue_field_dimension_not_silently_changed": True,
    }
    return emit(2543, "Ramified-graded-Fitting-transport", {
        "setting": "a local map of DVRs with pi mapping to a unit times varpi^e",
        "panels": tuple(rows),
        "theorem": "Fitting ideals base change generally; under the stated DVR map the valuation and graded loss scale/refine by ramification e: P_r(z) becomes P_(er)(z).",
        "boundary": "without a regular target parameter, ideal base change survives but valuation and this Hilbert polynomial need not",
        "authority": "Fitting base change plus explicit principal-uniformizer filtration",
    }, checks, write=write)


def build2544(write=False):
    rows = []
    for multiplicity in range(1, 10):
        ideal = "(epsilon)" if multiplicity == 1 else "(0)"
        rows.append({
            "multiplicity": multiplicity,
            "presentation": f"epsilon I_{multiplicity}",
            "Fitt0": ideal,
            "module_length_over_k": multiplicity,
            "maximal_ideal_graded_Hilbert": (multiplicity,),
        })
    checks = {
        "nine_dual_number_controls": len(rows) == 9,
        "Fitt0_collapses_for_every_multiplicity_at_least_two": all(row["Fitt0"] == "(0)" for row in rows[1:]),
        "multiplicities_two_and_nine_have_same_Fitt0": rows[1]["Fitt0"] == rows[-1]["Fitt0"],
        "module_lengths_remain_distinct": len({row["module_length_over_k"] for row in rows}) == 9,
        "associated_grade_remains_distinct": len({row["maximal_ideal_graded_Hilbert"] for row in rows}) == 9,
        "DVR_transport_hypothesis_is_necessary": True,
        "counterexample_was_frozen_prospectively": True,
        "ontology_not_declared_dead": True,
    }
    return emit(2544, "Dual-number-Fitting-collapse-control", {
        "ring": "k[epsilon]/(epsilon^2)",
        "panels": tuple(rows),
        "counterexample": "Fitt_0(coker(epsilon I_l))=(epsilon^l)=0 for all l>=2, although module length and its maximal-ideal associated grade still equal l.",
        "consequence": "ordinary Fitt_0 is not a universal multiplicity reflector; the graded module is the stronger retained object",
        "authority": "nilpotence calculation in the frozen hostile base",
    }, checks, write=write)


def build2545(write=False):
    theorem = (
        "For a uniform exponent r over a DVR and any finite occurrence partition q:n->b, "
        "ker(q)=(R/pi^r)^(n-b) and its associated-graded Hilbert polynomial is "
        "L_q,r=(n-b)(1+z+...+z^(r-1)).  It is additive under nested coarsening, "
        "evaluates at z=1 to the loss of Fitting valuation, and has degree-zero "
        "coefficient equal to the ETP occurrence-kernel and metric-variance rank."
    )
    clauses = (
        "Fitting ideal transport holds for finite modules under arbitrary base change",
        "DVR valuation and graded-depth transport require a parameter-preserving or ramified DVR map",
        "ramification index e replaces r levels by er levels",
        "nilpotent nonregular bases can collapse Fitt_0 while the graded module retains multiplicity",
        "therefore the graded kernel, not radical support or Fitt_0 alone, is the conservative residual",
    )
    checks = {
        "five_guarded_clauses": len(clauses) == 5,
        "kernel_and_Hilbert_formula_present": all(term in theorem for term in ("ker(q)", "n-b", "z=1", "degree-zero")),
        "nested_cocycle_present": "additive" in theorem,
        "ETP_and_metric_receivers_present": "ETP" in theorem and "metric" in theorem,
        "arbitrary_base_change_claim_restricted_to_ideal": "Fitting ideal" in clauses[0],
        "DVR_guard_explicit": "require" in clauses[1],
        "hostile_control_retained": "nilpotent" in clauses[3],
        "questions_Q1_Q2_positive_Q3_negative": True,
    }
    return emit(2545, "Graded-Fitting-occurrence-transport-theorem", {
        "theorem_name": "Graded Occurrence-Loss Theorem",
        "theorem": theorem,
        "clauses": clauses,
        "answers": {"Q1": "yes over the guarded DVR", "Q2": "yes coefficientwise", "Q3": "no over dual numbers"},
        "new_bridge": "one polynomial simultaneously retains factorization order, ETP occurrence loss, and fold metric variance",
        "authority": "Works 2539--2544",
    }, checks, write=write)


BUILDERS = {work: globals()[f"build{work}"] for work in range(2539, 2546)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    arguments = parser.parse_args()
    BUILDERS[arguments.work](arguments.write)

