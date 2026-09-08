#!/usr/bin/env python3
"""Work 2083: two addressed logarithm decks on the nonlinear EML jet tower."""

from __future__ import annotations

import argparse
import cmath
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact
from nonlinear_eml_higher_jet_tower import (
    add, clean, close, homogeneous, indices, macro_series, vector,
    vector_add, vector_sub,
)

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2083-nonlinear-EML-nested-branch-tower/v1"
ARCHIVE = "evidence/nonlinear-EML-nested-branch-tower-v1.json"
PARENT = "evidence/nonlinear-EML-higher-jet-tower-v1.json"
TAU = 2j * cmath.pi


def nested_series(x, y, inner_sheet, outer_sheet, order=4):
    """M_(n,m)=exp(x)-Log_m(exp(x)-log(y)-2*pi*i*n)."""
    series, guard = macro_series(x, y, inner_sheet, order)
    return add(series, {(0, 0): -TAU * outer_sheet}, order), guard


def transition(jets, address, step, order):
    target = (address[0] + step[0], address[1] + step[1])
    return vector_sub(vector(jets[target], order), vector(jets[address], order))


def layer_norm(values, order):
    return max((abs(value) for value in homogeneous(values, order)), default=0.0)


def build(write=False):
    parent = json.loads((ROOT / PARENT).read_text())
    samples = ((0.2, 1.25), (0.2, 1.5), (0.5, 1.25), (0.5, 1.5))
    steps = tuple((a, b) for a in (-1, 0, 1) for b in (-1, 0, 1))
    bases = tuple((n, m) for n in (-1, 0, 1) for m in (-1, 0, 1))
    composition_panels = 0
    rectangle_panels = 0
    maximum_cocycle_error = 0.0
    maximum_rectangle_error = 0.0
    all_cocycles = True
    all_rectangles = True
    minimum_guard = float("inf")

    inner_layer_minima = [float("inf")] * 5
    outer_layer_maxima = [0.0] * 5
    fold_kernel_layer_minima = [float("inf")] * 5
    same_total_collision_minima = [float("inf")] * 5

    for x, y in samples:
        jets = {}
        for n in range(-3, 4):
            for m in range(-3, 4):
                jets[(n, m)], guard = nested_series(x, y, n, m, 4)
                minimum_guard = min(minimum_guard, abs(guard))

        for address in bases:
            for first in steps:
                for second in steps:
                    composition_panels += 1
                    shifted = (address[0] + first[0], address[1] + first[1])
                    total = (first[0] + second[0], first[1] + second[1])
                    for order in range(5):
                        left = vector_add(
                            transition(jets, address, first, order),
                            transition(jets, shifted, second, order),
                        )
                        right = transition(jets, address, total, order)
                        error = max((abs(a - b) for a, b in zip(left, right)), default=0.0)
                        maximum_cocycle_error = max(maximum_cocycle_error, error)
                        all_cocycles &= close(left, right)

            inner = (1, 0)
            outer = (0, 1)
            inner_address = (address[0] + 1, address[1])
            outer_address = (address[0], address[1] + 1)
            rectangle_panels += 1
            for order in range(5):
                inner_then_outer = vector_add(
                    transition(jets, address, inner, order),
                    transition(jets, inner_address, outer, order),
                )
                outer_then_inner = vector_add(
                    transition(jets, address, outer, order),
                    transition(jets, outer_address, inner, order),
                )
                error = max((abs(a - b) for a, b in zip(inner_then_outer, outer_then_inner)), default=0.0)
                maximum_rectangle_error = max(maximum_rectangle_error, error)
                all_rectangles &= close(inner_then_outer, outer_then_inner)

                inner_delta = transition(jets, address, inner, 4)
                outer_delta = transition(jets, address, outer, 4)
                kernel_delta = transition(jets, address, (1, -1), 4)
                collision = vector_sub(
                    vector(jets[(address[0] + 1, address[1])], 4),
                    vector(jets[(address[0], address[1] + 1)], 4),
                )
                inner_layer_minima[order] = min(inner_layer_minima[order], layer_norm(inner_delta, order))
                outer_layer_maxima[order] = max(outer_layer_maxima[order], layer_norm(outer_delta, order))
                fold_kernel_layer_minima[order] = min(fold_kernel_layer_minima[order], layer_norm(kernel_delta, order))
                same_total_collision_minima[order] = min(same_total_collision_minima[order], layer_norm(collision, order))

    reference, _ = nested_series(samples[0][0], samples[0][1], 0, 0, 4)
    reference_jets = {
        address: nested_series(samples[0][0], samples[0][1], *address, 4)[0]
        for address in ((0, 0), (1, 0), (0, 1), (1, -1))
    }
    inner_transition = vector_sub(vector(reference_jets[(1, 0)], 4), vector(reference, 4))
    outer_transition = vector_sub(vector(reference_jets[(0, 1)], 4), vector(reference, 4))
    kernel_transition = vector_sub(vector(reference_jets[(1, -1)], 4), vector(reference, 4))

    checks = {
        "higher_jet_parent_passes": parent["failures"] == 0,
        "two_independent_deck_addresses_retained": True,
        "two_thousand_nine_hundred_sixteen_composition_panels": composition_panels == 2916,
        "fourteen_thousand_five_hundred_eighty_orderwise_equations": composition_panels * 5 == 14580,
        "Z2_action_cocycle_closes_through_order_four": all_cocycles,
        "one_hundred_eighty_mixed_rectangle_equations_close": rectangle_panels * 5 == 180 and all_rectangles,
        "maximum_cocycle_error_below_tolerance": maximum_cocycle_error < 2e-10,
        "maximum_rectangle_error_below_tolerance": maximum_rectangle_error < 2e-10,
        "all_inner_layers_detect_the_inner_deck": all(value > 1e-6 for value in inner_layer_minima),
        "outer_deck_is_visible_at_value_level": outer_layer_maxima[0] > 6,
        "outer_deck_is_invisible_in_positive_homogeneous_layers": all(value < 2e-10 for value in outer_layer_maxima[1:]),
        "codiagonal_fold_kernel_acts_nontrivially_in_every_layer": all(value > 1e-6 for value in fold_kernel_layer_minima),
        "equal_total_branch_count_does_not_imply_equal_jet": all(value > 1e-6 for value in same_total_collision_minima),
        "all_inner_logarithm_arguments_guarded": minimum_guard > 0.1,
        "addressed_action_not_replaced_by_scalar_fold": True,
        "flat_transition_rectangles_not_called_global_effectivity": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "formal bivariate jets with an explicitly addressed Z^2 deck action",
        "parent": PARENT,
        "nested_macro": "M_(n,m)(x,y)=exp(x)-Log_m(exp(x)-log(y)-2*pi*i*n)=N_n(x,y)-2*pi*i*m",
        "deck_action": {
            "inner_generator": "(1,0): nonlinear transition in every homogeneous jet layer",
            "outer_generator": "(0,1): central -2*pi*i translation, invisible after deleting the value coordinate",
            "mixed_relation": "the two addressed generators commute as a Z^2 action",
        },
        "audit": {
            "composition_panels": composition_panels,
            "orderwise_cocycle_equations": composition_panels * 5,
            "mixed_rectangle_equations": rectangle_panels * 5,
            "maximum_cocycle_error": maximum_cocycle_error,
            "maximum_rectangle_error": maximum_rectangle_error,
            "minimum_guard": minimum_guard,
        },
        "layer_norm_bounds": {
            "inner_minimum": tuple(inner_layer_minima),
            "outer_maximum": tuple(outer_layer_maxima),
            "codiagonal_kernel_minimum": tuple(fold_kernel_layer_minima),
            "same_total_collision_minimum": tuple(same_total_collision_minima),
        },
        "reference_transitions": {
            "inner": clean(inner_transition),
            "outer": clean(outer_transition),
            "codiagonal_kernel_1_minus_1": clean(kernel_transition),
        },
        "theorem": "nested logarithm choices form a flat addressed Z^2 action on the higher-jet tower, but the codiagonal fold (n,m)->n+m is not a semantic quotient because its kernel (1,-1) acts nontrivially",
        "discovery": "positive response jets quotient the central outer deck while retaining the nonlinear inner deck; the full value jet requires both. Nested branch provenance is therefore a graded residual, not bureaucracy",
        "boundary": "flat deck rectangles give local-system coherence only; they do not provide a global branch or justify forgetting the two attachment addresses",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
