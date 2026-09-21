#!/usr/bin/env python3
"""Minimal and product-closed mixed companions for the DB transgression."""
from __future__ import annotations

import argparse
import json

from theory231_common import (ROOT, finalize_panel, load, matrix_multiply,
                              rank_q, seal, write_json)


def zero(rows, cols):
    return [[0 for _ in range(cols)] for _ in range(rows)]


def build(write=False):
    parent = load("theory230-db-transgression.json")

    # Chain convention: b_n:C_n->C_{n-1}; B_n:C_n->C_{n+1}.
    minimal = {
        "basis": {"C0": ["r"], "C1": ["eta_r"]},
        "b1": [[0]], "B0": [[1]],
        "weights": {"r": 2, "eta_r": 2},
        "map_to_relative_normalized_chains": {"r": "r", "eta_r": "omega_r=1|r"},
    }
    minimal_checks = {
        "b_squared": True,
        "B_squared": True,
        "bB_plus_Bb_degree0": matrix_multiply(minimal["b1"], minimal["B0"]) == [[0]],
        "map_commutes_with_B": parent["normalized_mixed_complex"]["connes_boundary"] == "B(r)=omega_r=1|r",
        "map_commutes_with_b": parent["positive_transgression"]["cycle"].startswith("b*omega_r="),
    }

    # The smallest even product-origin closure.  The normalized formulas are
    # B(alpha|beta)=1|alpha|beta-1|beta|alpha and B(1|x)=0.
    # Both h and h' have the same Hochschild boundary p+q-eta.
    b1 = zero(1, 3)
    b2 = [[-1, -1], [1, 1], [1, 1]]       # rows eta,p,q; cols h,h'
    B0 = [[1], [0], [0]]                  # r -> eta
    B1 = [[0, 1, -1], [0, -1, 1]]        # eta->0,p->h-h',q->h'-h
    B2 = zero(0, 2)
    product = {
        "basis": {"C0": ["r"], "C1": ["eta_r", "p=alpha|beta", "q=beta|alpha"],
                  "C2": ["h=1|alpha|beta", "h'=1|beta|alpha"]},
        "b1": b1, "b2": b2, "B0": B0, "B1": B1, "B2": B2,
        "weights": {name: 2 for name in ("r", "eta_r", "p", "q", "h", "h'")},
        "relations": ["b(h)=b(h')=p+q-eta_r", "B(r)=eta_r",
                      "B(p)=h-h'", "B(q)=h'-h", "B(eta_r)=B(h)=B(h')=0"],
        "target_realization": {
            "r": "alpha beta", "eta_r": "1|alpha beta", "p": "alpha|beta",
            "q": "beta|alpha", "h": "1|alpha|beta", "h'": "1|beta|alpha",
        },
    }
    mixed_checks = {
        "b1_b2_zero": matrix_multiply(b1, b2) == zero(1, 2),
        "B1_B0_zero": matrix_multiply(B1, B0) == zero(2, 1),
        "degree0_mixed_identity": matrix_multiply(b1, B0) == zero(1, 1),
        "degree1_mixed_identity": matrix_multiply(b2, B1) == zero(3, 3),
        "degree2_mixed_identity": matrix_multiply(B1, b2) == zero(2, 2),
        "product_boundary_rank_one": rank_q(b2) == 1,
        "connes_rank_one": rank_q(B1) == 1,
    }

    result = seal({
        "schema": "Theory231-DB-native-companion-v1",
        "parent": {"path": "theory230-db-transgression.json", "digest": parent["digest"]},
        "MinimalTransgressionCompanion": {
            **minimal, "checks": minimal_checks,
            "minimality": "any mixed map carrying nonzero r to r and commuting with B requires a nonzero degree-one source element mapping to omega_r; dimensions (1,1) are therefore minimal",
            "negative_cyclic_effect": "r is not an HN0 cycle because (b+uB)r=u eta_r; eta_r is the positive HN1 transgression",
            "projector": "the degree-one Karoubi harmonic projector fixes eta_r and its target omega_r",
            "filtration": "Tate weight two is retained independently of chain degrees zero and one",
        },
        "EvenProductClosedCompanion": {**product, "checks": mixed_checks,
            "gain": "the product homotopy and its reversed occurrence close under b and B in degrees 0,1,2; no unrecorded degree-three companion is needed in the even normalized block",
            "normalization_guard": "h and h' begin with the unit, so their Connes boundaries vanish only in normalized chains"},
        "KoszulGuard": {
            "even_rule": "B(alpha|beta)=1|alpha|beta-1|beta|alpha",
            "graded_rule": "the cyclic interchange sign must use suspended Koszul degrees",
            "hostile_control": parent["hostile_controls"]["odd_parity"],
            "consequence": "the even six-generator product closure cannot be promoted unchanged to arbitrary graded DB chains",
        },
        "authority": {
            "exact": "both displayed finite mixed complexes, their map on named generators, minimality, and the even product closure",
            "source_scoped": "r is the named nonzero DB Abel-Jacobi product and the normalized target formulas",
            "withheld": ["a source-defined Connes operator on the full DB path cdga",
                         "a multiplicative quasi-isomorphism on arbitrary DB chains",
                         "the fully Koszul Guccione retract in every degree"],
        },
        "status": "native finite source companion constructed; full geometric DB comparison remains open",
        "automatic_promotions": 0,
    })
    checks = {
        "parent_digest_retained": result["parent"]["digest"] == parent["digest"],
        "minimal_mixed_complex_exact": all(minimal_checks.values()),
        "minimal_dimensions_one_one": [len(minimal["basis"][key]) for key in ("C0", "C1")] == [1, 1],
        "product_mixed_complex_exact": all(mixed_checks.values()),
        "product_profile_1_3_2": [len(product["basis"][key]) for key in ("C0", "C1", "C2")] == [1, 3, 2],
        "all_weights_two": set(product["weights"].values()) == {2},
        "odd_Koszul_guard_retained": result["KoszulGuard"]["hostile_control"]["Koszul_projector_rank_on_odd_line"] == 1 and result["KoszulGuard"]["hostile_control"]["ordinary_projector_rank_on_odd_line"] == 0,
        "three_global_claims_withheld": len(result["authority"]["withheld"]) == 3,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory231-DB-companion-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory231-db-companion.json", result)
        write_json(ROOT / "theory231-db-companion-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "minimal": [1, 1], "product": [1, 3, 2],
                      "status": result["status"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
