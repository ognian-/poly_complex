#!/usr/bin/env python3
"""Work 2248: positive-real EML identities and complementary clipping jets."""
from __future__ import annotations

import argparse
import math
from fractions import Fraction

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2248-eml-positive-log-weight-wall-jet/v1"
ARCHIVE = "evidence/EML-positive-log-weight-wall-jet-v1.json"


def E(x, y): return math.exp(x) - math.log(y)
def jet(x, y, dx, dy): return E(x, y), math.exp(x) * dx - dy / y
def wall_jet(r):
    if r < 1: return Fraction(1), Fraction(0)
    if r > 1: return Fraction(0), Fraction(1)
    return None


def build(write: bool = False):
    betas = (-2.0, -0.5, 0.0, 0.5, 2.0)
    alphas = tuple(math.exp(b) for b in betas)
    exp_identity = all(E(b, 1.0) == math.exp(b) for b in betas)
    log_identity = all(abs((1 - E(0.0, a)) - math.log(a)) < 1e-14 for a in alphas)
    rs = tuple(Fraction(i, 4) for i in range(9) if i != 4)
    complementary = all(sum(wall_jet(r), Fraction(0)) == 1 for r in rs)
    value, tangent = jet(0.0, 2.0, 3.0, 4.0)
    checks = {
        "EML_exp_macro_exact_at_samples": exp_identity,
        "EML_log_recovery_at_positive_samples": log_identity,
        "all_log_inputs_positive": all(a > 0 for a in alphas),
        "first_jet_formula_sample": abs(value - (1 - math.log(2))) < 1e-14 and tangent == 1.0,
        "clip_and_excess_jets_complement_away_from_wall": complementary,
        "left_and_right_wall_jets_differ": wall_jet(Fraction(3, 4)) != wall_jet(Fraction(5, 4)),
        "ordinary_derivative_withheld_at_wall": wall_jet(Fraction(1)) is None,
        "complex_branch_claim_excluded": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "PositiveEMLLogWeightAndComplementaryWallJet",
        "identities": ("exp(beta)=E(beta,1)", "log(alpha)=1-E(0,alpha)"),
        "cell_jet": "(E, exp(x) dx-dy/y)",
        "wall_jets": {"left": (1, 0), "right": (0, 1), "sum": 1},
        "authority": "positive-real analytic identity plus exact rational piecewise jets",
        "excluded": ("complex branch descent", "smoothness at clipping wall"),
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

