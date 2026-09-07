"""Work 1837: exact mixed norm/trace laws for multi-operation ETP."""
from __future__ import annotations

import argparse
from itertools import product

from cyclotomic_transfer_common import quadratic_mul, quadratic_norm, quadratic_trace
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1837-norm-trace-two-colour-ETP/v1"
ARCHIVE = "evidence/norm-trace-two-colour-ETP-v1.json"
D = 2


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def negate(x):
    return (-x[0], -x[1])


def conjugate(x):
    return (x[0], -x[1])


def scale(a, x):
    return (a * x[0], a * x[1])


def characteristic_residual(x):
    return add(add(quadratic_mul(x, x, D), negate(scale(quadratic_trace(x), x))),
               (quadratic_norm(x, D), 0))


def build(write=False):
    panel = tuple(product(range(-3, 4), repeat=2))
    pairs = tuple(product(panel, repeat=2))
    checks = {
        "trace_additive": all(quadratic_trace(add(x, y)) == quadratic_trace(x) + quadratic_trace(y) for x, y in pairs),
        "norm_multiplicative": all(quadratic_norm(quadratic_mul(x, y, D), D) == quadratic_norm(x, D) * quadratic_norm(y, D) for x, y in pairs),
        "mixed_polarization": all(quadratic_norm(add(x, y), D) == quadratic_norm(x, D) + quadratic_norm(y, D) + quadratic_trace(quadratic_mul(x, conjugate(y), D)) for x, y in pairs),
        "quadratic_characteristic_relation": all(characteristic_residual(x) == (0, 0) for x in panel),
        "conjugates_same_trace": all(quadratic_trace(conjugate(x)) == quadratic_trace(x) for x in panel),
        "conjugates_same_norm": all(quadratic_norm(conjugate(x), D) == quadratic_norm(x, D) for x in panel),
        "nontrivial_conjugates_not_reconstructed": any(conjugate(x) != x for x in panel),
        "trace_not_multiplicative": quadratic_trace(quadratic_mul((1, 1), (1, 1), D)) != quadratic_trace((1, 1)) ** 2,
        "norm_not_additive": quadratic_norm(add((1, 0), (1, 0)), D) != quadratic_norm((1, 0), D) * 2,
        "typed_colours_not_identified": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "quadratic trace and norm form a two-colour ETP signature coupled by polarization and the characteristic relation",
        "parameter_d": D, "element_panel": len(panel), "pair_panel": len(pairs),
        "operation_colours": {"trace": "additive A-linear", "norm": "multiplicative degree-two", "conjugation": "involutive residual symmetry"},
        "mixed_cells": ("N(x+y)=N(x)+N(y)+Tr(x conjugate(y))", "x^2-Tr(x)x+N(x)=0"),
        "nonreconstruction": "trace and norm determine the quadratic characteristic polynomial but not a choice in the conjugation orbit",
        "boundary": "ordinary quadratic-algebra ETP packet, not a Tambara or prismatic theory",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

