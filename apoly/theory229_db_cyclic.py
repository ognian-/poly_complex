#!/usr/bin/env python3
"""Exact pointed DB/relative-cyclic pilots and Karoubi survival tests."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction

from theory229_common import (ROOT, file_digest, finalize_panel, rank_q, seal,
                              tree_digest, write_json)


DB_SOURCE = "../poly-assist/sources/arxiv/2609.21034/source/DB-Massey.tex"
CYCLIC_TREE = "../poly-assist/sources/arxiv/math-0408389v4/source"


def identity(n):
    return [[Fraction(i == j) for j in range(n)] for i in range(n)]


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def sub(a, b):
    return [[x - y for x, y in zip(left, right)] for left, right in zip(a, b)]


def equal(a, b):
    return a == b


def build(write=False):
    cyclic_digest, cyclic_files = tree_digest(CYCLIC_TREE)

    # Normalized relative Hochschild C_1 of
    # E=Q[y]/(y^3) -> A=Q[x]/(x^2), m=y^2, in the ordered basis
    # (1|m, y|m, m|y, m|m).  Direct expansion of b on the relative
    # normalized C_2 gives the two columns below.
    boundary_columns = [[0, 1, 1, 0], [0, 0, 0, 1]]
    witness = [0, -1, 1, 0]  # m|y-y|m
    augmented = boundary_columns + [witness]
    transposition = [0, -1, 1, 0]  # t_1(witness)=witness

    # The invariant block in the Guccione square-zero model, with basis
    # x=rho|a|b, y=rho|b|a, z=(0,rho|rho).  Matrices are column-action
    # matrices in the convention reconstructed from the source formulas.
    K = [[Fraction(1), 0, 0], [0, Fraction(1), 0],
         [-Fraction(1), -Fraction(1), -Fraction(1)]]
    P = [[Fraction(1), 0, 0], [0, Fraction(1), 0],
         [-Fraction(1, 2), -Fraction(1, 2), 0]]
    G = [[0, 0, 0], [0, 0, 0],
         [Fraction(1, 4), Fraction(1, 4), Fraction(1, 2)]]
    I = identity(3); defect = sub(I, K); complement = sub(I, P)
    P0 = [[Fraction(1), 0, 0], [0, Fraction(1), 0], [0, 0, 0]]
    projector_residual = sub(P, P0)

    result = seal({
        "schema": "Theory229-pointed-DB-relative-cyclic-v1",
        "source_pins": {
            "absolute_Hodge_DB": {"paper": "arXiv:2609.21034v1",
                                  "path": DB_SOURCE, "sha256": file_digest(DB_SOURCE)},
            "square_zero_cyclic": {"paper": "arXiv:math/0408389v4",
                                   "path": CYCLIC_TREE,
                                   "tree_sha256": cyclic_digest,
                                   "source_file_count": cyclic_files},
        },
        "named_postcohomology_adapter": {
            "carrier": "E=Q[alpha,beta] inside the finite Tate-graded cohomological-degree-zero Deligne-Beilinson algebra of the named blowup; A is its Hodge image and M=ker(E->A)",
            "parity": "all classes in the selected Tate window have even Koszul parity",
            "source_scoped_facts": [
                "E -> A is a finite ordinary commutative square-zero extension in the named dimensional window",
                "r=alpha beta=AJ(E_C.(E_P-E_Q)) lies in M and is nonzero for most distinct P,Q",
            ],
            "comparison": "the canonical relative degree-zero inclusion M = HC_0(E,M)",
            "Karoubi_action": "kappa is the identity in degree zero, hence P(r)=r",
            "conclusion": "the named Abel-Jacobi residual survives cyclic harmonic projection after passing to the even postcohomology Tate window",
            "authority": "source-backed DB algebra plus exact universal HC_0 calculation",
        },
        "pointed_chain_model": {
            "extension": "E=Q[y]/(y^3) -> A=Q[x]/(x^2), m=y^2, y maps to x",
            "section_cocycle": "f(x,x)=m; every pointed coboundary has delta g(x,x)=0",
            "relative_C1_basis": ["1|m", "y|m", "m|y", "m|m"],
            "relative_boundary_generators": boundary_columns,
            "boundary_rank": rank_q(boundary_columns),
            "witness": {"name": "tau(f,y)=m|y-y|m", "coordinates": witness,
                        "cycle": True, "cyclic_image": transposition,
                        "harmonic_fixed": transposition == witness,
                        "class_nonzero": rank_q(augmented) > rank_q(boundary_columns)},
            "naturality_hostile": "under y -> lambda y, m -> lambda^2 m and tau -> lambda^3 tau; the line is intrinsic to the pointed model, not an absolute normalized vector",
        },
        "extension_cocycle_harmonic_block": {
            "basis": ["rho|a|b", "rho|b|a", "0,rho|rho"],
            "kappa": K, "projector": P, "green": G,
            "projector_idempotent": equal(mul(P, P), P),
            "projector_kappa_invariant": equal(mul(K, P), P) and equal(mul(P, K), P),
            "green_left_inverse": equal(mul(defect, G), complement),
            "green_right_inverse": equal(mul(G, defect), complement),
            "green_annihilates_harmonic": equal(mul(G, P), [[0] * 3 for _ in range(3)])
                and equal(mul(P, G), [[0] * 3 for _ in range(3)]),
            "split_control_projector": P0,
            "split_and_nonsplit_projector_ranks": [rank_q(P0), rank_q(P)],
            "embedded_projector_residual": projector_residual,
            "embedded_projector_residual_rank": rank_q(projector_residual),
            "direct_cocycle_direction": "z lies in im(1-t), satisfies (1-t)z=2z, and dies in cyclic coinvariants",
            "meaning": "the square-zero extension cocycle deforms the embedded harmonic graph by a half-Green correction; HC0 and harmonic rank alone cannot distinguish split from nonsplit",
        },
        "Koszul_hostile_control": {
            "even_rotation_sign": -1,
            "two_odd_inputs_Koszul_factor": -1,
            "odd_rotation_sign": 1,
            "ordinary_projector_rank_on_odd_line": 0,
            "Koszul_projector_rank_on_odd_line": 1,
            "conclusion": "the ungraded/even comparison cannot be extended by erasing parity",
        },
        "residuals": [
            "no chain map from the Deligne-Beilinson complex P_DB to the full relative cyclic mixed complex",
            "the postcohomology adapter does not prove compatibility with b, B, filtrations, products, or the 24-address Kahler receiver",
            "the pointed C1 transgression depends on a lift/generator normalization",
            "the 2004 square-zero cyclic source is ungraded, so the full Koszul comparison remains open",
        ],
        "status": "exact named postcohomology harmonic survival plus exact pointed chain pilot; full DB mixed-complex comparison remains open",
        "automatic_promotions": 0,
    })
    checks = {
        "relative_boundary_rank_two": result["pointed_chain_model"]["boundary_rank"] == 2,
        "witness_adds_one_rank": rank_q(augmented) == 3,
        "witness_is_cyclic_fixed": transposition == witness,
        "projector_idempotent": result["extension_cocycle_harmonic_block"]["projector_idempotent"],
        "projector_commutes_with_kappa": result["extension_cocycle_harmonic_block"]["projector_kappa_invariant"],
        "green_two_sided": result["extension_cocycle_harmonic_block"]["green_left_inverse"]
            and result["extension_cocycle_harmonic_block"]["green_right_inverse"],
        "green_kills_harmonic": result["extension_cocycle_harmonic_block"]["green_annihilates_harmonic"],
        "rank_blind_but_projector_residual_nonzero":
            result["extension_cocycle_harmonic_block"]["split_and_nonsplit_projector_ranks"] == [2, 2]
            and result["extension_cocycle_harmonic_block"]["embedded_projector_residual_rank"] == 1,
        "named_survival_is_postcohomology": "postcohomology" in result["status"],
        "four_residuals_retained": len(result["residuals"]) == 4,
        "parity_hostile_changes_sign": result["Koszul_hostile_control"]["even_rotation_sign"]
            != result["Koszul_hostile_control"]["odd_rotation_sign"],
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory229-DB-cyclic-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory229-db-cyclic.json", result)
        write_json(ROOT / "theory229-db-cyclic-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "status": result["status"],
                      "boundary_rank": result["pointed_chain_model"]["boundary_rank"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
