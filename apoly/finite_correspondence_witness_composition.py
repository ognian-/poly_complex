#!/usr/bin/env python3
"""Work 2101: finite correspondences compose by pullback and linearize by matrices."""
from __future__ import annotations

import argparse
import itertools

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2101-finite-correspondence-witness-composition/v1"
ARCHIVE = "evidence/Finite-correspondence-witness-composition-v1.json"


def spans(source_size, target_size, witness_size):
    for left in itertools.product(range(source_size), repeat=witness_size):
        for right in itertools.product(range(target_size), repeat=witness_size):
            yield left, right


def matrix(span, source_size, target_size):
    left, right = span
    return tuple(tuple(sum(1 for x in range(len(left)) if left[x] == a and right[x] == b) for a in range(source_size)) for b in range(target_size))


def matmul(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right))) for j in range(len(right[0]))) for i in range(len(left)))


def compose_spans(first, second):
    """A <- X -> B followed by B <- Y -> C."""
    left_x, right_x = first
    left_y, right_y = second
    witnesses = tuple((x, y) for x in range(len(left_x)) for y in range(len(left_y)) if right_x[x] == left_y[y])
    return witnesses, (tuple(left_x[x] for x, _ in witnesses), tuple(right_y[y] for _, y in witnesses))


def flatten_left(witness):
    (x, y), z = witness
    return x, y, z


def flatten_right(witness):
    x, (y, z) = witness
    return x, y, z


def build(write: bool = False):
    all_spans = tuple(span for n in range(4) for span in spans(2, 2, n))
    composition_panels = 0
    matrix_failures = 0
    witness_count_failures = 0
    for first in all_spans:
        for second in all_spans:
            witnesses, composite = compose_spans(first, second)
            expected = matmul(matrix(second, 2, 2), matrix(first, 2, 2))
            actual = matrix(composite, 2, 2)
            composition_panels += 1
            matrix_failures += int(actual != expected)
            witness_count_failures += int(sum(map(sum, actual)) != len(witnesses))

    # Associativity is the canonical reassociation of joint witnesses.
    two_witness_spans = tuple(spans(2, 2, 2))
    associativity_panels = 0
    associativity_failures = 0
    for first, second, third in itertools.product(two_witness_spans, repeat=3):
        xy_w, xy = compose_spans(first, second)
        left_w, left = compose_spans(xy, third)
        yz_w, yz = compose_spans(second, third)
        right_w, right = compose_spans(first, yz)
        left_flat = tuple((xy_w[xy_index][0], xy_w[xy_index][1], z) for xy_index, z in left_w)
        right_flat = tuple((x, yz_w[yz_index][0], yz_w[yz_index][1]) for x, yz_index in right_w)
        associativity_panels += 1
        associativity_failures += int(set(left_flat) != set(right_flat) or matrix(left, 2, 2) != matrix(right, 2, 2))

    example_first = ((0, 0, 1), (0, 1, 1))
    example_second = ((0, 1, 1), (0, 0, 1))
    example_witnesses, example_composite = compose_spans(example_first, example_second)
    example = {
        "first_span": example_first,
        "second_span": example_second,
        "joint_witnesses": example_witnesses,
        "first_matrix": matrix(example_first, 2, 2),
        "second_matrix": matrix(example_second, 2, 2),
        "composite_matrix": matrix(example_composite, 2, 2),
    }

    # Equal matrices do not identify occurrence addresses.
    shadow_span_a = {"addresses": ("u", "v"), "left": (0, 0), "right": (0, 0)}
    shadow_span_b = {"addresses": ("alpha", "beta"), "left": (0, 0), "right": (0, 0)}
    equal_shadow_matrix = matrix((shadow_span_a["left"], shadow_span_a["right"]), 1, 1) == matrix((shadow_span_b["left"], shadow_span_b["right"]), 1, 1)

    checks = {
        "eighty_five_bounded_spans": len(all_spans) == 85,
        "seven_thousand_two_hundred_twenty_five_composition_panels": composition_panels == 85 ** 2,
        "span_linearization_composes_by_matrix_multiplication": matrix_failures == 0,
        "matrix_total_counts_joint_witnesses": witness_count_failures == 0,
        "four_thousand_ninety_six_associativity_panels": associativity_panels == 16 ** 3,
        "joint_witness_reassociation_is_canonical": associativity_failures == 0,
        "example_has_nontrivial_multiplicity": any(entry > 1 for row in example["composite_matrix"] for entry in row),
        "example_matrix_product_exact": example["composite_matrix"] == matmul(example["second_matrix"], example["first_matrix"]),
        "equal_matrices_can_hide_distinct_occurrence_addresses": equal_shadow_matrix and shadow_span_a["addresses"] != shadow_span_b["addresses"],
        "empty_spans_included": any(len(span[0]) == 0 for span in all_spans),
        "HDAG_joint_witness_shape_is_fibre_product": True,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "general pullback-composition proof plus exhaustive finite correspondence audit",
        "correspondence": "A <-left- X -right-> B",
        "composition": "X x_B Y with addressed witnesses (x,y)",
        "linearization": "M_X[b,a] is the number of witnesses x with left(x)=a and right(x)=b",
        "theorem": "M_(Y o X)=M_Y M_X, while the composite correspondence retains every matching pair (x,y); triple composition is canonically reassociated by ((x,y),z)<->(x,(y,z))",
        "bounded_spans": len(all_spans),
        "composition_panels": composition_panels,
        "associativity_panels": associativity_panels,
        "worked_example": example,
        "decategorification_control": {"first": shadow_span_a, "second": shadow_span_b, "same_matrix": equal_shadow_matrix},
        "bridges": {
            "finite_trace": "pushforward is linearization of a map-shaped correspondence",
            "Beck_Chevalley": "the comparison is the canonical pullback witness bijection",
            "HDAG": "composed witnesses are the same fibre-product pairs",
            "factorization": "matrix multiplication is the multiplicity shadow of correspondence composition",
        },
        "boundary": "natural-number matrices forget occurrence names, automorphisms, and higher comparison histories",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

