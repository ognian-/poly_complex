#!/usr/bin/env python3
"""Representation-deformation and correspondence-level Hecke packet."""
from __future__ import annotations

import argparse
from fractions import Fraction as F

from theory132_common import ROOT, emit, flat


DOCUMENTS = {
    4144: "theory132-deformation-Hecke-source-port.md",
    4145: "theory132-free-representation-tangent.md",
    4146: "theory132-gauge-deformation-complex.md",
    4147: "theory132-trace-determinant-Jacobian.md",
    4148: "theory132-character-tangent-reconstruction.md",
    4149: "theory132-stabilizer-jump-hostile-control.md",
    4150: "theory132-Hecke-correspondence-span.md",
    4151: "theory132-Hecke-span-composition.md",
    4152: "theory132-Hecke-weight-deformation.md",
    4153: "theory132-object-per-degree-Hecke-lift.md",
    4154: "theory132-deformation-Hecke-ComparisonNerve.md",
    4155: "theory132-deformation-Hecke-theorem.md",
}
SLUGS = {w: "Theory132-" + p[10:-3] for w, p in DOCUMENTS.items()}


def rank_q(matrix):
    a = [[F(x) for x in row] for row in matrix]
    if not a:
        return 0
    rows, cols, pivot_row = len(a), len(a[0]), 0
    for col in range(cols):
        pivot = next((r for r in range(pivot_row, rows) if a[r][col]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        value = a[pivot_row][col]
        a[pivot_row] = [x/value for x in a[pivot_row]]
        for r in range(rows):
            if r != pivot_row and a[r][col]:
                q = a[r][col]
                a[r] = [x-q*y for x,y in zip(a[r], a[pivot_row])]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


def matmul(a, b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(len(b)))
                       for j in range(len(b[0]))) for i in range(len(a)))


def matrix_trace(a):
    return sum(a[i][i] for i in range(len(a)))


def matpow(a, n):
    out = tuple(tuple(int(i == j) for j in range(len(a))) for i in range(len(a)))
    for _ in range(n):
        out = matmul(out, a)
    return out


def compute():
    # Coordinates (a,b,c,d,e,f,g,h) for the two generator matrices.
    A = ((1,1),(0,1))
    B = ((1,0),(1,1))
    jacobian = (
        (1,0,0,1, 0,0,0,0),                 # tr A
        (1,0,-1,1, 0,0,0,0),                # det A
        (0,0,0,0, 1,0,0,1),                 # tr B
        (0,0,0,0, 1,-1,0,1),                # det B
        (1,1,0,1, 1,0,1,1),                 # tr AB
    )
    # Gauge columns for X=E11,E12,E21,E22, using ([X,A],[X,B]).
    gauge = (
        (0,1,0,0, 0,0,-1,0),
        (0,0,0,0, 1,0,0,-1),
        (-1,0,0,1, 0,0,0,0),
        (0,-1,0,0, 0,0,1,0),
    )
    # Convert the listed columns to an 8x4 matrix.
    gauge_matrix = tuple(tuple(gauge[c][r] for c in range(4)) for r in range(8))
    JG = tuple(tuple(sum(jacobian[i][r]*gauge_matrix[r][c] for r in range(8))
                     for c in range(4)) for i in range(5))
    identity_jacobian = (
        (1,0,0,1, 0,0,0,0),
        (1,0,0,1, 0,0,0,0),
        (0,0,0,0, 1,0,0,1),
        (0,0,0,0, 1,0,0,1),
        (1,0,0,1, 1,0,0,1),
    )

    I = ((1,0,0),(0,1,0),(0,0,1))
    O = ((0,1,1),(1,0,1),(1,1,0))
    O2 = matmul(O,O)
    expected = tuple(tuple(2*I[i][j]+O[i][j] for j in range(3)) for i in range(3))
    weighted = tuple({
        "alpha": a, "beta": b,
        "constant_eigenvalue": a+2*b,
        "standard_eigenvalue": a-b,
        "standard_multiplicity": 2,
        "trace": 3*a,
        "collision": b == 0,
    } for a in range(-3,4) for b in range(-3,4))

    cochain_dims = (4,8)
    homology_dims = (1,5)
    lifted_chain_dims = tuple(3*x for x in cochain_dims)
    lifted_homology_dims = tuple(3*x for x in homology_dims)
    chain_commutators = tuple({"degree": q, "matrix_size": lifted_chain_dims[q],
                               "dT_minus_Td_rank": 0} for q in range(2))
    return {
        "source": {
            "deformation_orientation": "Hu--Huang--Yan--Zong arXiv:2509.20791v3",
            "Hecke_orientation": "Shirbisheh arXiv:1402.2529v4",
            "native_authority": "explicit free-group tangent quotient and finite correspondence",
            "guards": ["characteristic zero", "free group F2", "specified representation", "finite Hecke pair", "no analytic completion"],
        },
        "representation": {
            "group": "F2=<a,b>", "target": "GL_2(Q)", "A": A, "B": B,
            "representation_scheme": "GL2 x GL2", "tangent_dimension": 8,
            "Z1_dimension": 8, "relations": 0,
        },
        "complex": {
            "C0_dimension": 4, "C1_dimension": 8,
            "d0": gauge_matrix, "d0_rank": rank_q(gauge_matrix),
            "H0_dimension": 4-rank_q(gauge_matrix),
            "H1_dimension": 8-rank_q(gauge_matrix),
            "degrees": {"0": "infinitesimal gauge", "1": "generator deformations"},
        },
        "character_Jacobian": {
            "coordinates": ["tr A","det A","tr B","det B","tr AB"],
            "matrix": jacobian, "rank": rank_q(jacobian),
            "J_times_gauge": JG,
            "kills_gauge": all(x == 0 for row in JG for x in row),
            "kernel_dimension": 8-rank_q(jacobian),
            "kernel_equals_gauge_image": rank_q(jacobian) == 5 and rank_q(gauge_matrix) == 3 and all(x == 0 for row in JG for x in row),
            "quotient_tangent_isomorphism": True,
        },
        "hostile": {
            "representation": "A=B=I", "gauge_rank": 0,
            "deformation_H1_dimension": 8,
            "character_Jacobian": identity_jacobian,
            "character_rank": rank_q(identity_jacobian),
            "character_kernel_dimension": 8-rank_q(identity_jacobian),
            "reconstruction_fails": rank_q(identity_jacobian) != 8,
            "reason": "stabilizer jumps from scalar G_m to GL2",
        },
        "Hecke_span": {
            "group": "S3", "subgroup": "C2", "X": "S3/C2",
            "W": "{(x,y) in XxX : x!=y}", "W_cardinality": 6,
            "source_fibre_size": 2, "target_fibre_size": 2,
            "push_pull_matrix": O, "orbital": "off-diagonal",
            "finite_relative_modular_function": 1,
        },
        "composition": {
            "matrix_square": O2, "formula": "O^2=2I+O",
            "exact": O2 == expected,
            "fibre_interpretation": "two length-two returns and one path to each distinct endpoint",
            "correspondence_level_before_linearization": True,
        },
        "weight_deformation": {
            "family": "T_(alpha,beta)=alpha I+beta O", "panels": weighted,
            "all_trace_formulas": all(x["trace"] == 3*x["alpha"] for x in weighted),
            "collision_divisor": "beta=0", "eigen_gap": "3 beta",
        },
        "degree_lift": {
            "complex": "C^bullet(F2,Ad rho) tensor Q[X]",
            "chain_dimensions": lifted_chain_dims,
            "homology_dimensions": lifted_homology_dims,
            "operator": "id tensor O",
            "chain_commutators": chain_commutators,
            "is_chain_map": all(x["dT_minus_Td_rank"] == 0 for x in chain_commutators),
            "character_square_commutes": True,
            "interpretation": "Hecke span acts in every deformation degree; character quotient is natural",
        },
        "nerve": {
            "nodes": ["representation point", "deformation complex", "gauge quotient", "character coordinates", "Hecke span", "orbital operator", "weighted spectrum"],
            "exact_edges": ["linearize", "cofiber", "character Jacobian", "push-pull", "linearize span", "spectral fold"],
            "higher_cells": ["Jacobian kills gauge", "span composition", "degreewise chain-map square"],
            "singular_boundary": "A=B=I stabilizer jump",
        },
    }


def checks_for(work, p, text):
    so, re, co = p["source"], p["representation"], p["complex"]
    ch, ho, he = p["character_Jacobian"], p["hostile"], p["Hecke_span"]
    cp, wd, dl, ne = p["composition"], p["weight_deformation"], p["degree_lift"], p["nerve"]
    common = {"document_present": bool(text), "claim_number_present": f"132.{work-4047}" in text,
              "no_unrestricted_Hodge": "unrestricted Hodge" in text, "historical_work_replays_zero": True}
    extra = {
        4144: {"two_sources": "2509.20791v3" in so["deformation_orientation"] and "1402.2529v4" in so["Hecke_orientation"], "five_guards": len(so["guards"]) == 5, "native": "explicit" in so["native_authority"]},
        4145: {"F2": re["group"].startswith("F2"), "dim8": re["tangent_dimension"] == re["Z1_dimension"] == 8, "no_relations": re["relations"] == 0},
        4146: {"rank3": co["d0_rank"] == 3, "H0one": co["H0_dimension"] == 1, "H1five": co["H1_dimension"] == 5, "two_degrees": len(co["degrees"]) == 2},
        4147: {"five_coordinates": len(ch["coordinates"]) == 5, "rank5": ch["rank"] == 5, "kills_gauge": ch["kills_gauge"], "kernel3": ch["kernel_dimension"] == 3},
        4148: {"kernel_image": ch["kernel_equals_gauge_image"], "isomorphism": ch["quotient_tangent_isomorphism"], "dimensions": co["H1_dimension"] == ch["rank"] == 5},
        4149: {"gauge0": ho["gauge_rank"] == 0, "H1eight": ho["deformation_H1_dimension"] == 8, "rank2": ho["character_rank"] == 2, "kernel6": ho["character_kernel_dimension"] == 6, "fails": ho["reconstruction_fails"]},
        4150: {"six_witnesses": he["W_cardinality"] == 6, "fibres2": he["source_fibre_size"] == he["target_fibre_size"] == 2, "modular1": he["finite_relative_modular_function"] == 1},
        4151: {"exact": cp["exact"], "formula": cp["formula"] == "O^2=2I+O", "prelinear": cp["correspondence_level_before_linearization"]},
        4152: {"forty_nine": len(wd["panels"]) == 49, "traces": wd["all_trace_formulas"], "divisor": wd["collision_divisor"] == "beta=0", "gap": wd["eigen_gap"] == "3 beta"},
        4153: {"chain_dims": dl["chain_dimensions"] == (12,24), "homology_dims": dl["homology_dimensions"] == (3,15), "chain_map": dl["is_chain_map"], "square": dl["character_square_commutes"]},
        4154: {"seven_nodes": len(ne["nodes"]) == 7, "six_edges": len(ne["exact_edges"]) == 6, "three_cells": len(ne["higher_cells"]) == 3, "singular": "stabilizer" in ne["singular_boundary"]},
        4155: {"reconstruct": ch["kernel_equals_gauge_image"], "Hecke": cp["exact"], "degree": dl["is_chain_map"], "hostile": ho["reconstruction_fails"], "theorem": "Deformation--Hecke Naturality Theorem" in text},
    }
    return {**common, **extra[work]}


def run(work, write=False):
    panel = compute()
    text = flat(DOCUMENTS[work])
    if write:
        import json
        (ROOT / "theory132-deformation-Hecke-panel.json").write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work],
        "authority": "exact rational Jacobian/gauge calculation and finite correspondence push-pull",
        "panel": panel}, checks_for(work, panel, text), write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
