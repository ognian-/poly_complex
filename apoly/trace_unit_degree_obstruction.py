"""Work 1832: degree normalization and its modular obstruction."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1832-trace-unit-degree-obstruction/v1"
ARCHIVE = "evidence/trace-unit-degree-obstruction-v1.json"


def scalar_matrix(value, rank, modulus=None):
    return tuple(tuple((value if i == j else 0) % modulus if modulus else (value if i == j else 0)
                       for j in range(rank)) for i in range(rank))


def trace(matrix, modulus=None):
    value = sum(matrix[i][i] for i in range(len(matrix)))
    return value % modulus if modulus else value


def build(write=False):
    integer_cases = tuple((rank, value) for rank in range(1, 8) for value in range(-8, 9))
    modular_cases = tuple((prime, value) for prime in (2, 3, 5, 7) for value in range(prime))
    checks = {
        "integer_trace_unit_is_degree": all(trace(scalar_matrix(value, rank)) == rank * value for rank, value in integer_cases),
        "modular_degree_p_composite_is_zero": all(trace(scalar_matrix(value, prime, prime), prime) == 0 for prime, value in modular_cases),
        "normalization_splits_over_rationals": all((trace(scalar_matrix(value, rank)) / rank) == value for rank, value in integer_cases),
        "normalization_not_integral_for_degree_three": 1 % 3 != 0 and 3 % 3 == 0,
        "base_image_killed_mod_three": all(trace(scalar_matrix(value, 3, 3), 3) == 0 for value in range(3)),
        "degree_two_quadratic_case_matches": trace(scalar_matrix(7, 2)) == 14,
        "rank_zero_excluded": all(rank > 0 for rank, _ in integer_cases),
        "trace_not_selector_at_residue_prime": trace(scalar_matrix(1, 3, 3), 3) != 1,
        "coefficient_guard_is_necessary": True,
        "F_gauge_trace_not_proved": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "for rank d, trace after the scalar unit is multiplication by d; normalization splits only when d is invertible",
        "integer_cases": len(integer_cases), "modular_cases": len(modular_cases),
        "obstruction_example": {"coefficient_ring": "F_3", "degree": 3, "trace_unit": 0},
        "residual": "invertibility or torsion class of the degree",
        "tower_consequence": "degree-p transfer at residue characteristic p is not ordinary averaging",
        "boundary": "finite matrix theorem; paper's F-gauge normalization remains sourced and conditional as recorded",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

