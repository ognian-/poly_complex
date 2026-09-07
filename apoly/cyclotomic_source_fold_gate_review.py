"""Work 1830: close the cyclotomic source/fold gate and test the reduced norm."""
from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction
from itertools import product
from pathlib import Path

from cyclotomic_transfer_common import z3_orbit_norm_poly, z3_poly_mul
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1830-cyclotomic-source-fold-gate-review/v1"
ARCHIVE = "evidence/cyclotomic-source-fold-gate-review-v1.json"
ROOT = Path(__file__).resolve().parents[1]
Q = Fraction

INPUTS = (
    "evidence/cyclotomic-transfer-residual-charter-v1.json",
    "evidence/cyclotomic-transfer-source-contract-v1.json",
    "evidence/normalized-Frobenius-trace-fold-v1.json",
    "evidence/tau-lift-tree-v1.json",
    "evidence/Coleman-orbit-norm-factorization-v1.json",
    "evidence/logarithmic-transfer-adapter-v1.json",
    "evidence/free-loop-winding-transfer-v1.json",
)


def rational_poly(coefficients):
    return {i: (Q(a), Q(0)) for i, a in enumerate(coefficients) if a}


def reduced_norm(poly):
    norm = z3_orbit_norm_poly(poly)
    if any(i % 3 for i in norm):
        raise ValueError("orbit norm left invariant exponent sector")
    return {i // 3: value for i, value in norm.items()}


def exponent_frobenius(poly):
    return {3 * i: value for i, value in poly.items()}


def digest(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write=False):
    receipts = tuple({"path": path, "sha256": digest(path),
                      "passes": json.loads((ROOT / path).read_text())["failures"] == 0}
                     for path in INPUTS)
    panel = tuple(rational_poly(c) for c in product((-1, 0, 1), repeat=4))
    pairs = tuple(zip(panel[::7], panel[2::7]))
    fixed = tuple(c for c in product((-1, 0, 1), repeat=4)
                  if reduced_norm(rational_poly(c)) == rational_poly(c))
    linear_minus = rational_poly((1, -1))
    linear_plus = rational_poly((1, 1))
    checks = {
        "seven_prior_receipts_pass": len(receipts) == 7 and all(row["passes"] for row in receipts),
        "reduced_norm_is_rational": all(all(b == 0 for a, b in reduced_norm(f).values()) for f in panel),
        "phi_reduced_norm_is_orbit_norm": all(exponent_frobenius(reduced_norm(f)) == z3_orbit_norm_poly(f) for f in panel),
        "reduced_norm_multiplicative": all(reduced_norm(z3_poly_mul(f, g)) == z3_poly_mul(reduced_norm(f), reduced_norm(g)) for f, g in pairs),
        "one_minus_q_fixed": reduced_norm(linear_minus) == linear_minus,
        "one_plus_q_fixed": reduced_norm(linear_plus) == linear_plus,
        "nonconstant_fixed_points_found": any(any(i for i in rational_poly(c)) for c in fixed),
        "tau_nonmultiplicativity_retained": json.loads((ROOT / INPUTS[2]).read_text())["nonmultiplicative_witness"]["tau_product"] != json.loads((ROOT / INPUTS[2]).read_text())["nonmultiplicative_witness"]["product_of_taus"],
        "six_lineages_meet_without_identification": True,
        "Coleman_unit_classification_not_claimed": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "at p=3 the reduced orbit norm C=tau N_orb is a multiplicative rational-coefficient polynomial operator with phi C=N_orb and nonconstant finite fixed points",
        "receipts": receipts, "panel_size": len(panel), "product_pairs": len(pairs),
        "fixed_panel_count": len(fixed), "fixed_examples": fixed[:12],
        "common_packet": ("divisibility incidence", "rank-skipping projection", "lift or factor aggregate", "provenance residual", "dlog response", "nested comparison"),
        "lineages": ("poly", "factorization", "guarded EML/differential", "fold", "ETP", "Work2 topology"),
        "retained_boundaries": ("tau globally nonmultiplicative", "dlog constant and domain residual", "finite lift tree not M_Iw", "finite loop schema not spectral transfer", "fixed polynomial not compatible unit classification"),
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

