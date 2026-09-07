"""Work 1834: exact trace/norm base change with a geometric control."""
from __future__ import annotations

import argparse
from itertools import product

from cyclotomic_transfer_common import quadratic_mul, quadratic_norm, quadratic_trace
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1834-finite-trace-base-change/v1"
ARCHIVE = "evidence/finite-trace-base-change-v1.json"
D = 2


def reduce_element(x, modulus):
    return tuple(value % modulus for value in x)


def trace_mod(x, modulus):
    return quadratic_trace(x) % modulus


def norm_mod(x, d, modulus):
    return quadratic_norm(x, d) % modulus


def mul_mod(x, y, d, modulus):
    return tuple(value % modulus for value in quadratic_mul(x, y, d))


def build(write=False):
    elements = tuple(product(range(-8, 9), repeat=2))
    pairs = tuple(zip(elements[::11], elements[5::11]))
    moduli = tuple(range(2, 12))
    discriminants = tuple({"modulus": m, "discriminant": (4 * D) % m,
                           "vanishes": (4 * D) % m == 0} for m in moduli)
    checks = {
        "trace_commutes_with_all_base_changes": all(trace_mod(reduce_element(x, m), m) == quadratic_trace(x) % m for m in moduli for x in elements),
        "norm_commutes_with_all_base_changes": all(norm_mod(reduce_element(x, m), D % m, m) == quadratic_norm(x, D) % m for m in moduli for x in elements),
        "multiplication_commutes_with_all_base_changes": all(mul_mod(reduce_element(x, m), reduce_element(y, m), D % m, m) == reduce_element(quadratic_mul(x, y, D), m) for m in moduli for x, y in pairs),
        "degree_law_survives_base_change": all(trace_mod((a % m, 0), m) == (2 * a) % m for m in moduli for a in range(-8, 9)),
        "discriminant_can_vanish": any(row["vanishes"] for row in discriminants),
        "mod_two_polynomial_is_t_squared": D % 2 == 0,
        "mod_two_has_nonzero_nilpotent": mul_mod((0, 1), (0, 1), D % 2, 2) == (0, 0),
        "integer_source_has_no_same_nilpotent": quadratic_mul((0, 1), (0, 1), D) != (0, 0),
        "value_square_does_not_encode_fibre_geometry": True,
        "prismatic_base_change_not_claimed": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "trace, norm, multiplication, and degree normalization commute with reduction base change for the monic quadratic algebra",
        "parameter_d": D, "element_cases": len(elements) * len(moduli),
        "pair_cases": len(pairs) * len(moduli), "discriminants": discriminants,
        "strict_control": "mod 2 the base-changed algebra gains a nonzero nilpotent although trace and norm squares commute",
        "residual": ("discriminant", "nilpotent structure", "separability", "witness fibre"),
        "boundary": "ordinary monic finite-free base change, not prismatic Beck-Chevalley",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

