#!/usr/bin/env python3
"""Work 2276: nontrivial 2-adic coefficients in sparse polynomial valuation."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact
from valued_apartment_common import poly_add, poly_mul, valued_initial

IDENTIFIER = "Coh_poly/work2276-two-adic-polynomial-valuation/v1"
ARCHIVE = "evidence/Two-adic-polynomial-valuation-v1.json"


def negate(p): return {e:-c for e,c in p.items()}


def build(write: bool = False):
    P={(1,0):1,(0,2):2}; Q={(1,0):2,(0,1):1}; weights=(1,0)
    R=poly_mul(P,Q); S=poly_add(P,{(1,0):-1,(0,2):2})
    vP,lP=valued_initial(P,weights); vQ,lQ=valued_initial(Q,weights)
    vR,lR=valued_initial(R,weights); vS,lS=valued_initial(S,weights)
    checks = {
        "P_has_coefficient_shifted_tie": vP == 1 and len(lP) == 2,
        "Q_has_unique_leader": vQ == 0 and len(lQ) == 1,
        "multiplication_adds_valuations": vR == vP+vQ,
        "product_is_exact_sparse_polynomial": R == {(2,0):2,(1,1):1,(1,2):4,(0,3):2},
        "addition_obeys_ultrametric_bound": vS >= min(vP,vP),
        "cancellation_is_strict": S == {(0,2):4} and vS == 2 > vP,
        "zero_sum_removed_exactly": poly_add(P,negate(P)) == {},
        "leading_fibre_retained": all(len(row) == 4 for row in lP+lQ+lR+lS),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteTwoAdicSparsePolynomialValuation",
        "valuation": "min(v2(coefficient)+weight dot exponent)",
        "multiplicative_witness": {"vP": str(vP), "vQ": str(vQ), "vPQ": str(vR)},
        "cancellation_witness": "(x+2y^2)+(-x+2y^2)=4y^2",
        "retained_initial_rows": lP,
        "scope": "exact selected sparse polynomials over Q with v2",
        "historical_work_replays": 0,
        "authority": "exact rational arithmetic",
    }, checks, write=write)


if __name__ == "__main__":
    parser=argparse.ArgumentParser(); parser.add_argument("--write",action="store_true")
    build(parser.parse_args().write)

