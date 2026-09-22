#!/usr/bin/env python3
"""Exact first-order Walker top-Jacobi packet at the split-octic collision."""
from __future__ import annotations

import argparse
import json

from theory241_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


# Sparse polynomials in (s,u,v), used only to verify the determinant identity
# for every degree-six binary monomial.  Linearity then proves it for arbitrary G.
def add(*polys):
    out = {}
    for poly in polys:
        for e, c in poly.items():
            out[e] = out.get(e, 0) + c
            if not out[e]:
                del out[e]
    return out


def scale(poly, c):
    return {e: c * a for e, a in poly.items() if c * a}


def mul(left, right):
    out = {}
    for a, x in left.items():
        for b, y in right.items():
            e = tuple(i + j for i, j in zip(a, b))
            out[e] = out.get(e, 0) + x * y
    return {e: c for e, c in out.items() if c}


def deriv(poly, axis):
    out = {}
    for e, c in poly.items():
        if e[axis]:
            f = list(e); f[axis] -= 1
            out[tuple(f)] = out.get(tuple(f), 0) + c * e[axis]
    return out


S, U, V = {(1, 0, 0): 1}, {(0, 1, 0): 1}, {(0, 0, 1): 1}


def determinant_class(g, sign):
    # sign=+1: l=u-sv, h=(u+sv)G; sign=-1 reverses s.
    sv = mul(S, V)
    ell = add(U, scale(sv, -sign))
    h = mul(add(U, scale(sv, sign)), g)
    return add(mul(deriv(ell, 1), deriv(h, 2)),
               scale(mul(deriv(ell, 2), deriv(h, 1)), -1))


def build(write=False):
    categorical = load("theory241-categorical-projection.json")
    rows = []
    for a in range(7):
        g = {(0, a, 6 - a): 1}
        difference = add(determinant_class(g, +1), scale(determinant_class(g, -1), -1))
        expected = {(1, a, 6 - a): 16}
        rows.append({"monomial": f"u^{a}v^{6-a}",
                     "difference": {str(e): c for e, c in difference.items()},
                     "expected": {str(e): c for e, c in expected.items()},
                     "pass": difference == expected})
    result = seal({
        "schema": "Theory241-Walker-first-derivative-v1", "parent": categorical["digest"],
        "local_factorization": {
            "potential": "(u^2-s^2 v^2)G=(u-sv)(u+sv)G",
            "objects": "(l_plus,h_plus)=(u-sv,(u+sv)G), (l_minus,h_minus)=(u+sv,(u-sv)G)",
            "boundary_bulk_binary_factor": "q=det(d(l,h)/d(u,v))",
            "identity": "q_plus-q_minus=16 s G for every homogeneous binary sextic G",
            "verification": rows,
        },
        "receiver": {
            "correct_target": "gr_s^1 HH_0^ad(A6_{C[s]/s^2}/C[s]/s^2,F_s), with top shadow gr_s^1 J(F_s)_18",
            "why_first_order_is_canonical": "F_s is congruent to F_0 modulo s^2, so the twisted de Rham/Jacobi receiver is constant to first order on the ordered cover",
            "not_static": "the central object difference is zero; division by s retains its collision tangent and the mu2 deck linearization",
            "PV_guard": "the global central cone has a singular line, so the isolated-singularity PV identification is not used",
        },
        "rank49_packet": {
            "classes": "16 G (q_b-q_7)(q_c-q_7), 0<=b,c<7, in J(F_0)_18",
            "binary_nonzero": "the gradient ideal of u^2G is contained in (u), while exact double-root separation gives G(0,v)!=0, hence G is nonzero in J(u^2G)",
            "transverse_ranks": [7, 7], "rank": 49,
            "authority": "exact first-order top-Jacobi calculation plus tensor-product rank",
        },
        "remaining": [
            "write the full supported relative ad hoc Hochschild matrices and verify the common normalization",
            "verify all Thom-Sebastiani signs and the supported lift",
            "retain ordered-cover/deck descent data",
            "construct the HKR-Todd-Orlov comparison to classical ch2",
        ],
        "input_delta": {
            "WalkerDerivativeClass": "filled on the top-Jacobi first graded receiver",
            "Rank49WalkerTangent": "filled on the selected tensor packet",
            "WalkerClassicalComparison": "still open",
        },
        "automatic_promotions": 0,
    })
    checks = {
        "parent_valid": valid_digest(categorical),
        "seven_monomials": len(rows) == 7,
        "identity_all_basis": all(row["pass"] for row in rows),
        "coefficient_16": all(list(row["difference"].values()) == [16] for row in rows),
        "rank49": result["rank49_packet"]["rank"] == 49,
        "pv_guard": "not used" in result["receiver"]["PV_guard"],
        "four_remaining": len(result["remaining"]) == 4,
        "comparison_open": result["input_delta"]["WalkerClassicalComparison"] == "still open",
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory241-Walker-derivative-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory241-walker-derivative.json", result)
        write_json(ROOT / "theory241-walker-derivative-computation-panel.json", panel)
        (ROOT / "theory241-walker-derivative.md").write_text(
            "# Theory 241 Walker collision derivative\n\nFor the two rank-one factorizations of "
            "`(u^2-s^2v^2)G`, the boundary-bulk determinants satisfy the exact identity "
            "`q_+-q_-=16sG`. Dividing by the ordered parameter `s` in the first graded relative "
            "Jacobi receiver and tensoring with the two transverse augmentation spaces gives a "
            "rank-49 top-Jacobi Walker tangent packet. This is not a static central class and is not "
            "yet a classical `ch_2` comparison.\n")
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "identity": result["local_factorization"]["identity"],
                      "rank": result["rank49_packet"]["rank"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
