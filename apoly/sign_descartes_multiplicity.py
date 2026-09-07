"""Work 1795: finite sign-hyperfield multiplicity and Descartes controls."""
from __future__ import annotations

import argparse
from functools import lru_cache
from itertools import product

from reflected_matrix_tropical_common import emit_artifact
from sign_hyperpolynomial_associativity import hyper_product
from sign_krasner_hyperfield_ladder import CARRIER

IDENTIFIER = "Coh_poly/work1795-sign-Descartes-multiplicity/v1"
ARCHIVE_PATH = "evidence/sign-Descartes-multiplicity-v1.json"


def sign(value):
    return 0 if value == 0 else (1 if value > 0 else -1)


def variations(coefficients):
    descending = tuple(sign(value) for value in reversed(coefficients) if value)
    return sum(a != b for a, b in zip(descending, descending[1:]))


def relational_quotients(polynomial, root_sign):
    if len(polynomial) <= 1:
        return ()
    factor = (-root_sign, 1)
    degree = len(polynomial) - 1
    return tuple(q for q in product(CARRIER, repeat=degree)
                 if q[-1] != 0 and polynomial in hyper_product(factor, q))


@lru_cache(maxsize=None)
def hyper_multiplicity(polynomial, root_sign):
    quotients = relational_quotients(polynomial, root_sign)
    return 0 if not quotients else 1 + max(hyper_multiplicity(q, root_sign)
                                           for q in quotients)


def row(name, coefficients, positive_real_multiplicity):
    signs = tuple(sign(value) for value in coefficients)
    return {
        "name": name,
        "integer_coefficients_low_to_high": coefficients,
        "sign_polynomial_low_to_high": signs,
        "sign_variations": variations(coefficients),
        "sign_hyperfield_multiplicity_at_positive": hyper_multiplicity(signs, 1),
        "positive_real_root_multiplicity": positive_real_multiplicity,
        "first_relational_quotients": relational_quotients(signs, 1),
    }


def build(write=False):
    exact = row("sharp-factorization", (2, -3, 0, 1), 2)  # (x-1)^2(x+2)
    strict = row("strict-Descartes-bound", (1, -1, 1), 0)  # x^2-x+1
    rows = (exact, strict)
    checks = {
        "sharp_integer_factorization": tuple(
            (x - 1) ** 2 * (x + 2) for x in (-3, -1, 0, 1, 2, 5)
        ) == tuple(
            2 - 3 * x + x ** 3 for x in (-3, -1, 0, 1, 2, 5)
        ),
        "sharp_panel_has_two_variations": exact["sign_variations"] == 2,
        "sharp_panel_hypermultiplicity_two": exact["sign_hyperfield_multiplicity_at_positive"] == 2,
        "sharp_panel_real_multiplicity_two": exact["positive_real_root_multiplicity"] == 2,
        "strict_panel_has_two_variations": strict["sign_variations"] == 2,
        "strict_panel_hypermultiplicity_two": strict["sign_hyperfield_multiplicity_at_positive"] == 2,
        "strict_panel_no_real_roots": strict["positive_real_root_multiplicity"] == 0 and (-1) ** 2 - 4 < 0,
        "sign_shadow_is_bound_not_factorization": strict["sign_hyperfield_multiplicity_at_positive"] > strict["positive_real_root_multiplicity"],
    }
    return emit_artifact(IDENTIFIER, ARCHIVE_PATH, {
        "theorem": "in both finite panels sign variation equals the recursively computed sign-hyperfield multiplicity; it can equal or strictly exceed positive-real root multiplicity",
        "models": rows,
        "recursion": "mult_a(p)=0 if no q satisfies p in (T-a)q, otherwise 1+max mult_a(q)",
        "source_boundary": "the general equality with sign variation is the Baker-Lorscheid theorem; only the two displayed panels are computed here",
        "factorization_boundary": "sign multiplicity is a coefficient-shadow bound and does not manufacture a real root or source factor",
    }, checks, write=write)


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv); build(args.write)


if __name__ == "__main__":
    main()
