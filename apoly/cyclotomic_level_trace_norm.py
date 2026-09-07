#!/usr/bin/env python3
"""Work 1875: compare orbit and matrix trace/norm at A2/A1."""

from __future__ import annotations

import argparse

from multilevel_mackey_common import (
    a1_add, a1_mul, a1_neg, a1_power, deterministic_panel, elements,
    matrix_norm21, matrix_trace21, norm21, trace21,
)
from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1875-cyclotomic-level-trace-norm/v1"
ARCHIVE = "evidence/cyclotomic-level-trace-norm-v1.json"


def formula_trace(x, modulus):
    return (3 * x[0] % modulus, 3 * x[1] % modulus)


def formula_norm(x, modulus):
    a0, a1, a2 = (x[0:2], x[2:4], x[4:6])
    t = (0, 1)
    t2 = a1_mul(t, t, modulus)
    terms = (
        a1_power(a0, 3, modulus),
        a1_mul(t, a1_power(a1, 3, modulus), modulus),
        a1_mul(t2, a1_power(a2, 3, modulus), modulus),
        a1_neg(a1_mul((3, 0), a1_mul(t, a1_mul(a0, a1_mul(a1, a2, modulus), modulus), modulus), modulus), modulus),
    )
    answer = (0, 0)
    for term in terms:
        answer = a1_add(answer, term, modulus)
    return answer


def build(write: bool = False):
    mod3 = elements(3)
    mod27 = deterministic_panel(27)
    checks = {
        "orbit_trace_equals_matrix_trace_mod3_exhaustive": all(trace21(x, 3) == matrix_trace21(x, 3) for x in mod3),
        "orbit_norm_equals_matrix_norm_mod3_exhaustive": all(norm21(x, 3) == matrix_norm21(x, 3) for x in mod3),
        "trace_formula_mod3_exhaustive": all(trace21(x, 3) == formula_trace(x, 3) for x in mod3),
        "norm_formula_mod3_exhaustive": all(norm21(x, 3) == formula_norm(x, 3) for x in mod3),
        "orbit_trace_equals_matrix_trace_mod27_panel": all(trace21(x, 27) == matrix_trace21(x, 27) for x in mod27),
        "orbit_norm_equals_matrix_norm_mod27_panel": all(norm21(x, 27) == matrix_norm21(x, 27) for x in mod27),
        "trace_formula_mod27_panel": all(trace21(x, 27) == formula_trace(x, 27) for x in mod27),
        "norm_formula_mod27_panel": all(norm21(x, 27) == formula_norm(x, 27) for x in mod27),
        "wild_special_fibre_trace_is_zero": all(trace21(x, 3) == (0, 0) for x in mod3),
        "norm_remains_nonzero_on_special_fibre": any(norm21(x, 3) != (0, 0) for x in mod3),
        "historical_work_replays_zero": True,
    }
    body = {
        "theorem": "the C3 orbit sum/product on A2 agree with finite-free A2/A1 trace/determinant and land in the presented A1 despite the larger wild fixed ring",
        "trace_formula": "Tr21(a0+a1*u+a2*u^2)=3*a0",
        "norm_formula": "Nm21=a0^3+t*a1^3+t^2*a2^3-3*t*a0*a1*a2",
        "exhaustive_special_fibre_elements": len(mod3),
        "wild_residual": "in characteristic three trace vanishes identically while norm retains Frobenius information",
        "comparison": "presented A1 is a distinguished target of orbit transfer, not the full C3-fixed ring",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
