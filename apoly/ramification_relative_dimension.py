#!/usr/bin/env python3
"""Work 1853: exact ramification flag and rank-skipping trace."""

from __future__ import annotations

import argparse

from finite_cyclotomic_residual_common import (
    ELEMENTS, PI, elt, embed, mul, norm, pi_power_ideal, pi_valuation, power,
    trace, v3,
)
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1853-ramification-relative-dimension/v1"
ARCHIVE = "evidence/ramification-relative-dimension-v1.json"


def base_ideal(depth: int):
    if depth >= 3:
        return frozenset({0})
    return frozenset((3 ** depth * a) % 27 for a in range(27))


def coset(value, subgroup):
    return tuple(sorted({(value + h) % 27 for h in subgroup}))


def build(write: bool = False):
    ideals = [pi_power_ideal(k) for k in range(7)]
    trace_images = [frozenset(trace(x) for x in ideal) for ideal in ideals]
    expected_trace_images = [base_ideal((k + 1) // 2) for k in range(7)]

    graded_rows = []
    for k in range(6):
        source_size = len(ideals[k]) // len(ideals[k + 1])
        target_cosets = {coset(trace(x), trace_images[k + 1]) for x in ideals[k]}
        target_size = len(trace_images[k]) // len(trace_images[k + 1])
        graded_rows.append({
            "k": k,
            "source_graded_size": source_size,
            "target_graded_size": target_size,
            "image_size": len(target_cosets),
            "kernel_size": source_size // len(target_cosets),
            "behavior": "isomorphism" if source_size == target_size == len(target_cosets) else "zero",
        })

    ideal_products = {}
    product_law = True
    for i in range(7):
        for j in range(7):
            products = frozenset(mul(x, y) for x in ideals[i] for y in ideals[j])
            target = ideals[min(6, i + j)]
            product_law &= products == target
            ideal_products[f"{i},{j}"] = len(products)

    three_shift = all(
        frozenset(mul(embed(3), x) for x in ideals[k]) == ideals[k + 2]
        for k in range(5)
    )
    pi = elt(*PI)
    checks = {
        "pi_squared_is_minus_three_zeta": power(pi, 2) == elt(0, -3),
        "six_associated_grades_have_size_three": all(len(ideals[k]) // len(ideals[k + 1]) == 3 for k in range(6)),
        "ideal_multiplication_adds_relative_depth": product_law,
        "multiplication_by_three_skips_two_ranks": three_shift,
        "trace_ideal_formula": trace_images == expected_trace_images,
        "target_successive_sizes_alternate": [row["target_graded_size"] for row in graded_rows] == [3, 1, 3, 1, 3, 1],
        "even_graded_trace_is_isomorphism": all(row["behavior"] == "isomorphism" for row in graded_rows if row["k"] % 2 == 0),
        "odd_graded_trace_is_zero": all(row["behavior"] == "zero" and row["kernel_size"] == 3 for row in graded_rows if row["k"] % 2),
        "norm_has_distinct_rank_law": all(v3(norm(x)) == min(3, pi_valuation(x)) for x in ELEMENTS),
        "norm_and_trace_rank_maps_differ": any(v3(norm(x)) != (pi_valuation(x) + 1) // 2 for x in ELEMENTS),
        "relative_rank_not_absolute_CW_dimension": True,
        "Nygaard_identification_not_claimed": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "the pi-adic flag has six one-dimensional F3 grades; trace is an isomorphism on even grades and kills odd grades, while multiplication by 3 skips two ramification ranks",
        "ideal_sizes": [len(ideal) for ideal in ideals],
        "trace_image_sizes": [len(image) for image in trace_images],
        "graded_trace": graded_rows,
        "ideal_product_sizes": ideal_products,
        "relative_rank_axes": ("ramification", "base valuation", "norm valuation", "tower", "proof"),
        "boundary": "finite ideal filtration is a Nygaard-shaped adapter, not Nygaard filtration",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
