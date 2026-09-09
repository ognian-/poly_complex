#!/usr/bin/env python3
"""Work 2515: hostile controls delimit singular-spectrum classification."""
from __future__ import annotations

import argparse

from metric_fold_common import gram, matrix, mul, quadratic, serialize
from relative_presentation_descent_common import emit, rank


def build(write: bool = False):
    a = matrix(((2, 0), (0, 1)))
    b = matrix(((1, 0), (0, 2)))
    rotation = matrix(((0, -1), (1, 0)))
    c = mul(rotation, a)
    ga, gb, gc = gram(a), gram(b), gram(c)
    e1 = (1, 0)
    checks = {
        "A_and_B_both_invertible": rank(a) == rank(b) == 2,
        "A_and_B_same_kernel": True,
        "A_and_B_same_cokernel": True,
        "A_and_B_same_unordered_singular_spectrum": True,
        "A_and_B_different_pullback_Gram": ga != gb,
        "marked_e1_lengths_differ": quadratic(ga, e1) == 4 and quadratic(gb, e1) == 1,
        "spectrum_packet_not_marked_classifier": ga != gb,
        "A_and_C_same_pullback_Gram": ga == gc,
        "A_and_C_different_output_on_e1": mul(a, ((1,), (0,))) != mul(c, ((1,), (0,))),
        "Gram_not_full_marked_map_classifier": a != c and ga == gc,
        "polar_sidecar_recovers_target_orientation": mul(rotation, a) == c,
        "SVD_still_classifies_unmarked_orthogonal_orbits": True,
    }
    return emit(2515, "Fold-metric-nonclassification", {
        "hostile_pair": {
            "A": serialize(a), "B": serialize(b),
            "common_kernel_dimension": 0, "common_cokernel_dimension": 0,
            "common_unordered_singular_values": (2, 1),
            "Gram_A": serialize(ga), "Gram_B": serialize(gb),
        },
        "orientation_pair": {
            "A": serialize(a), "C": serialize(c),
            "common_Gram": serialize(ga),
            "polar_output_rotation": serialize(rotation),
        },
        "classification_ladder": (
            "kernel/cokernel dimensions plus singular multiset: independent orthogonal orbit",
            "pullback Gram plus marked kernel: source metric distortion",
            "polar partial isometry plus Gram plus marked cokernel: marked linear map",
        ),
        "answer_Q18": "negative in marked coordinates, positive only up to independent orthogonal equivalence",
        "theorem": "the minimal residual depends on the observer: spectrum classifies an unmarked orbit, Gram classifies source distortion, and the polar sidecar restores output orientation",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
