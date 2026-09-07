#!/usr/bin/env python3
"""Work 1850: finite p-adic log/exp, norm-trace, and first-jet checks."""

from __future__ import annotations

import argparse

from finite_cyclotomic_residual_common import (
    INV2, ONE, PRINCIPAL_EXTENSION_UNITS as U, THREE_IDEAL as L, add,
    divide_lattice_by_three, elt, mul, norm, p_adic_eml, p_adic_exp,
    p_adic_log, p_adic_log_base, principal_inverse, sub, trace,
)
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1850-padic-eml-logarithmic-transfer/v1"
ARCHIVE = "evidence/padic-eml-logarithmic-transfer-v1.json"


def scale(c: int, x):
    return elt(c * x[0], c * x[1])


def exp_series_tangent(x, dx):
    r, s = divide_lattice_by_three(x), divide_lattice_by_three(dx)
    # Differentiate 1+3r+(9/2)r^2+(9/2)r^3 in a commutative ring.
    return add(scale(3, s), add(scale(9, mul(r, s)), scale(27 * INV2, mul(mul(r, r), s))))


def log_series_tangent(y, dy):
    r, s = divide_lattice_by_three(sub(y, ONE)), divide_lattice_by_three(dy)
    # Differentiate 3r-(9/2)r^2+9r^3.
    return add(scale(3, s), add(scale(-9, mul(r, s)), scale(27, mul(mul(r, r), s))))


def build(write: bool = False):
    exp_tangent = all(exp_series_tangent(x, dx) == mul(p_adic_exp(x), dx) for x in L for dx in L)
    log_tangent = all(log_series_tangent(y, dy) == mul(principal_inverse(y), dy) for y in U for dy in L)
    # A deterministic diagonal panel is enough for the combined EML jet once
    # its two component derivative identities have been exhausted above.
    jet_panel = tuple((L[i], U[(17 * i) % len(U)], L[(29 * i) % len(L)], L[(43 * i) % len(L)]) for i in range(len(L)))
    eml_jets = all(
        sub(exp_series_tangent(x, dx), log_series_tangent(y, dy))
        == sub(mul(p_adic_exp(x), dx), mul(principal_inverse(y), dy))
        for x, y, dx, dy in jet_panel
    )
    checks = {
        "each_sort_has_81_elements": len(set(L)) == len(set(U)) == 81,
        "exp_and_log_are_inverse": all(p_adic_exp(p_adic_log(u)) == u for u in U) and all(p_adic_log(p_adic_exp(x)) == x for x in L),
        "log_is_multiplicative_to_additive": all(p_adic_log(mul(u, v)) == add(p_adic_log(u), p_adic_log(v)) for u in U for v in U),
        "exp_is_additive_to_multiplicative": all(p_adic_exp(add(x, y)) == mul(p_adic_exp(x), p_adic_exp(y)) for x in L for y in L),
        "log_norm_equals_trace_log": all(p_adic_log_base(norm(u)) == trace(p_adic_log(u)) for u in U),
        "exp_tangent_formula_exhaustive": exp_tangent,
        "log_tangent_formula_exhaustive": log_tangent,
        "typed_EML_gate_lands_in_principal_units": all(p_adic_eml(x, y) in U for x in L for y in U),
        "typed_EML_jet_rule": eml_jets,
        "EML_output_cannot_feed_first_port_without_adapter": set(U).isdisjoint(L),
        "complex_and_padic_logarithms_not_identified": True,
        "functional_completeness_not_claimed": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "finite p-adic log and exp identify principal units with the additive 3-lattice, carry norm to trace, and admit the expected first-jet response",
        "sorts": {"L=3R": len(L), "U=1+3R": len(U)},
        "typed_gate": "E_3 : L x U -> U",
        "norm_trace_bridge": "log_A Nm(u) = Tr log_R(u)",
        "jet_panel": len(jet_panel),
        "sort_obstruction": "U and L are disjoint; E_3 output cannot enter its first port without log",
        "boundary": "finite 3-adic series shadow; no complex-branch identification or p-adic EML completeness",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
