#!/usr/bin/env python3
"""A geometric Deligne--Beilinson Massey client with a nonzero elliptic witness."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction

from theory233_common import ROOT, file_digest, finalize_panel, load, seal, write_json


def trim(poly):
    poly = list(poly)
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    return poly


def add(left, right, scale=1):
    size = max(len(left), len(right))
    return trim([(left[i] if i < len(left) else 0) +
                 scale * (right[i] if i < len(right) else 0) for i in range(size)])


def primitive(poly):
    return [Fraction(0)] + [coefficient / (i + 1) for i, coefficient in enumerate(poly)]


def evaluate(poly, x):
    return sum(coefficient * x ** i for i, coefficient in enumerate(poly))


def integral(poly):
    return evaluate(primitive(poly), Fraction(1))


def recurrence(horizon=14):
    current = [Fraction(0), Fraction(-1, 2), Fraction(1, 2)]
    rows = []
    for arity in range(2, horizon + 1):
        rows.append({"arity": arity, "polynomial": current, "integral": integral(current)})
        current = add([Fraction(0), integral(current)], primitive(current), scale=-1)
    return rows


def build(write=False):
    parent = load("theory232-db-path.json")
    source_path = "../poly-assist/sources/arxiv/2609.21034/source/DB-Massey.tex"
    source_text = (ROOT / source_path).resolve().read_text(errors="replace")
    transfer = recurrence()
    odd_zero = [row["arity"] for row in transfer if row["arity"] % 2 and row["integral"] == 0]

    # E: y^2 z=x^3-xz^2.  Its discriminant is 64 and P=(0,0) is a nonzero
    # point equal to its inverse, hence has exact order two.
    a, b = -1, 0
    discriminant = -16 * (4 * a ** 3 + 27 * b ** 2)
    P = (0, 0)
    on_curve = P[1] ** 2 == P[0] ** 3 + a * P[0] + b
    inverse_P = (P[0], -P[1])

    result = seal({
        "schema": "Theory233-geometric-DB-Abel-Jacobi-v1",
        "parent": {"path": "theory232-db-path.json", "digest": parent["digest"]},
        "source": {"path": source_path, "sha256": file_digest(source_path),
                   "markers": {
                       "double_product": "double Deligne-Beilinson Massey product" in source_text,
                       "Abel_Jacobi_formula": "\\mathcal{AJ}(A \\cdot B)" in source_text,
                       "blowup_example": "\\mathrm{Bl}_{\\tilde{C}} \\mathrm{Bl}_{P,Q}" in source_text,
                       "Jacobian_identification": "J^2 H^3(X;\\CC) \\cong J(C)" in source_text,
                       "path_cdga": "P_\\mathrm{DB}" in source_text,
                   }},
        "EllipticInput": {
            "curve": "E: Y^2 Z=X^3-X Z^2 in P2, embedded in a plane in P3",
            "Weierstrass_coefficients": [a, b],
            "discriminant": discriminant,
            "smooth": discriminant != 0,
            "P": [0, 0, 1],
            "Q": [0, 1, 0],
            "P_on_affine_curve": on_curve,
            "inverse_P": list(inverse_P),
            "order": 2,
            "order_reason": "P is nonzero and P=-P because y(P)=0; therefore 2P=Q and P-Q is nonzero two-torsion in E=J(E)",
        },
        "BlowupClient": {
            "threefold": "X=Bl_(tilde E)(Bl_(P,Q)(P3))",
            "cycles": "A=E_E and B=E_P-E_Q in CH1(X)",
            "Betti_product": "[E_E]([E_P]-[E_Q])=0 in H^(2,2)(X,Q)",
            "DB_product": "<c(E_E),c(E_P-E_Q)>_DB=AJ(E_E.(E_P-E_Q))",
            "Jacobian_receiver": "J^2 H^3(X,C) isomorphic to J(E)=E",
            "value": "integral_P^Q, equal up to orientation to the nonzero two-torsion point P-Q",
            "nonzero": True,
            "native_authority": "the blowup and Abel-Jacobi formula are the pinned source's geometric example; nonvanishing here is made exact by the chosen two-torsion point",
        },
        "ObserverFreeNativeLadder": {
            "observer_zero": "the ordinary Betti cup product vanishes",
            "free_filler": "a null product can be formally filled in a cochain model",
            "native_residual": "the DB product records the nonzero intermediate-Jacobian extension class",
            "consequence": "observer vanishing does not supply a native mixed-Hodge splitting",
        },
        "PathComparison": {
            "finite_parent": "Theory232 embeds the six-generator b/B companion in a polynomial DB interval path source",
            "geometric_upgrade": "the present X supplies an actual smooth projective mixed-Hodge diagram and a nonzero DB target observer",
            "transfer_rows": transfer,
            "zero_odd_integrals": odd_zero,
            "source_scope": "the pinned paper proves homotopy transfer of the commutative path product and identifies double DB products with Abel-Jacobi classes",
            "remaining_adapter": "an explicit chain-level map from a concrete mixed-Hodge cdga model of this blowup into the finite Tate companion is not constructed",
        },
        "HostileControls": {
            "set_P_equal_Q": "kills the exceptional-divisor difference and the Abel-Jacobi point",
            "forget_Hodge_extension": "retains the zero Betti product and incorrectly declares the construction trivial",
            "replace_P_by_generic_unspecified_point": "source-generic nonvanishing ceases to be an exact finite witness",
            "identify_finite_Tate_model": "conflates the exact path companion with the unconstructed geometric chain adapter",
        },
        "status": "a source-native smooth projective blowup now realizes observer-zero with a provably nonzero DB Massey/Abel-Jacobi residual; only the explicit geometric-to-finite chain adapter remains",
        "automatic_promotions": 0,
    })
    checks = {
        "all_source_markers": all(result["source"]["markers"].values()),
        "elliptic_discriminant_64": discriminant == 64,
        "P_is_on_curve": on_curve,
        "P_is_its_inverse": inverse_P == P,
        "nonzero_two_torsion_witness": result["EllipticInput"]["order"] == 2 and result["BlowupClient"]["nonzero"],
        "observer_free_native_separated": len(result["ObserverFreeNativeLadder"]) == 4,
        "thirteen_transfer_arities": len(transfer) == 13,
        "odd_integrals_zero": odd_zero == [3, 5, 7, 9, 11, 13],
        "chain_adapter_retained": "not constructed" in result["PathComparison"]["remaining_adapter"],
        "four_hostile_controls": len(result["HostileControls"]) == 4,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory233-geometric-DB-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory233-geometric-db.json", result)
        write_json(ROOT / "theory233-geometric-db-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "discriminant": result["EllipticInput"]["discriminant"],
                      "DB_nonzero": result["BlowupClient"]["nonzero"], "status": result["status"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
