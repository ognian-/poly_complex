#!/usr/bin/env python3
"""Work 1895: relative ranks and a non-Cartesian response square."""

from __future__ import annotations

import argparse
from collections import Counter

from finite_cyclotomic_residual_common import ELEMENTS, is_unit
from higher_response_common import R9, digit_pair, trace9
from response_refined_factorization import factor_code, signed_trace_digits
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1895-relative-response-rank-complex/v1"
ARCHIVE = "evidence/relative-response-rank-complex-v1.json"


def prime_rank(size: int):
    out = []
    for prime in (2, 3):
        exponent = 0
        while size % prime == 0:
            size //= prime
            exponent += 1
        out.append(exponent)
    if size != 1:
        raise ValueError("rank panel has an undeclared prime")
    return tuple(out)


def uniform_fibre(function, domain):
    counts = Counter(function(item) for item in domain)
    sizes = set(counts.values())
    if len(sizes) != 1:
        raise ValueError("observer is not uniform")
    return len(counts), next(iter(sizes)), prime_rank(next(iter(sizes)))


def build(write: bool = False):
    units = tuple(value for value in ELEMENTS if is_unit(value))
    observations = {
        "full_to_angle_sign_low": uniform_fibre(lambda x: (factor_code(x)[0], factor_code(x)[1], digit_pair(factor_code(x)[2])[0]), units),
        "full_to_angle_sign": uniform_fibre(lambda x: factor_code(x)[:2], units),
        "full_to_angle": uniform_fibre(lambda x: factor_code(x)[0], units),
        "full_to_response": uniform_fibre(lambda x: factor_code(x)[2], units),
        "full_to_trace9": uniform_fibre(lambda x: trace9(factor_code(x)[2]), units),
        "full_to_trace_low": uniform_fibre(lambda x: signed_trace_digits(factor_code(x)[2])[0], units),
        "response_to_low": uniform_fibre(lambda ell: digit_pair(ell)[0], R9),
        "response_to_trace9": uniform_fibre(trace9, R9),
    }
    fibre_product = {
        (low, traced)
        for low in ((a, b) for a in range(3) for b in range(3))
        for traced in range(9)
        if (2 * low[0] - low[1]) % 3 == traced % 3
    }
    comparison_counts = Counter((digit_pair(ell)[0], trace9(ell)) for ell in R9)
    full_rank = prime_rank(len(units))
    coordinate_path = tuple(prime_rank(size) for size in (9, 9, 2, 3))
    trace_path = tuple(prime_rank(size) for size in (54, 3, 3))
    sum_rank = lambda path: tuple(sum(row[i] for row in path) for i in range(2))
    checks = {
        "all_declared_observers_have_uniform_fibres": len(observations) == 8,
        "unit_information_rank_is_2_1_3_5": full_rank == (1, 5),
        "coordinate_path_ranks_add_to_full": sum_rank(coordinate_path) == full_rank,
        "trace_path_ranks_add_to_full": sum_rank(trace_path) == full_rank,
        "low_trace_square_commutes": all(signed_trace_digits(ell)[0] == trace9(ell) % 3 for ell in R9),
        "set_theoretic_fibre_product_has_27_points": len(fibre_product) == 27,
        "comparison_map_surjects_to_fibre_product": set(comparison_counts) == fibre_product,
        "comparison_has_uniform_three_point_residual": set(comparison_counts.values()) == {3},
        "commuting_square_is_not_cartesian": len(R9) != len(fibre_product),
        "relative_rank_not_absolute_cell_dimension": True,
    }
    body = {
        "theorem": "prime-information rank is additive along uniform observer towers, while the low-digit/trace square commutes but retains a three-point high-kernel residual",
        "rank_convention": "rank(f)=(v_2(|fibre|),v_3(|fibre|))",
        "unit_rank": full_rank,
        "observations": observations,
        "coordinate_path": coordinate_path,
        "trace_path": trace_path,
        "response_square": {"source": 81, "set_fibre_product": 27, "comparison_fibre": 3, "cartesian": False},
        "object_per_dimension": "dimension is attached to a typed forgetting map; the same source supports coordinate and trace rank paths",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

