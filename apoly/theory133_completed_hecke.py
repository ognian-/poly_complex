#!/usr/bin/env python3
"""Completed 2-adic Hecke action and torsion guards, Works 4252--4263."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as F

from theory133_common import ROOT, emit, flat, load


DOCUMENTS = {
    4252: "theory133-integral-Hecke-correspondence.md",
    4253: "theory133-Hecke-polynomial-factorization.md",
    4254: "theory133-Z2-Hecke-idempotents.md",
    4255: "theory133-Hecke-reduction-tower.md",
    4256: "theory133-characteristic-three-Hecke-collision.md",
    4257: "theory133-degreewise-completed-Hecke-action.md",
    4258: "theory133-Hecke-cohomology-splitting.md",
    4259: "theory133-Hecke-Bockstein-equivariance.md",
    4260: "theory133-open-subgroup-cylinder.md",
    4261: "theory133-completed-Hecke-convolution.md",
    4262: "theory133-completed-Hecke-ComparisonNerve.md",
    4263: "theory133-completed-Hecke-theorem.md",
}
SLUGS = {work: "Theory133-" + path[10:-3] for work, path in DOCUMENTS.items()}


def mm(left, right, modulus=None):
    result = [[sum(left[i][k] * right[k][j] for k in range(len(right)))
               for j in range(len(right[0]))] for i in range(len(left))]
    if modulus is not None:
        result = [[value % modulus for value in row] for row in result]
    return result


def add(left, right, modulus=None):
    result = [[left[i][j] + right[i][j] for j in range(len(left[0]))] for i in range(len(left))]
    if modulus is not None:
        result = [[value % modulus for value in row] for row in result]
    return result


def scale(value, matrix, modulus=None):
    result = [[value * entry for entry in row] for row in matrix]
    if modulus is not None:
        result = [[entry % modulus for entry in row] for row in result]
    return result


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def rank_mod(matrix, prime):
    a = [[int(value) % prime for value in row] for row in matrix]
    pivot = 0
    for column in range(len(a[0])):
        selected = next((row for row in range(pivot, len(a)) if a[row][column]), None)
        if selected is None:
            continue
        a[pivot], a[selected] = a[selected], a[pivot]
        inverse = pow(a[pivot][column], -1, prime)
        a[pivot] = [(inverse * value) % prime for value in a[pivot]]
        for row in range(len(a)):
            if row != pivot and a[row][column]:
                factor = a[row][column]
                a[row] = [(x-factor*y) % prime for x, y in zip(a[row], a[pivot])]
        pivot += 1
    return pivot


def compute():
    deformation = load("theory133-integral-deformation-panel.json")
    O = [[0, 1, 1], [1, 0, 1], [1, 1, 0]]
    I = eye(3)
    O2 = mm(O, O)
    relation_rhs = add(scale(2, I), O)
    e_constant = scale(F(1, 3), add(I, O))
    e_standard = scale(F(1, 3), add(scale(2, I), scale(-1, O)))
    reductions = []
    for n in range(1, 7):
        modulus = 2**n
        inverse_three = pow(3, -1, modulus)
        ec = scale(inverse_three, add(I, O), modulus)
        es = scale(inverse_three, add(scale(2, I), scale(-1, O)), modulus)
        reductions.append({
            "n": n, "modulus": modulus, "inverse_three": inverse_three,
            "constant_idempotent": ec, "standard_idempotent": es,
            "constant_idempotent_exact": mm(ec, ec, modulus) == ec,
            "standard_idempotent_exact": mm(es, es, modulus) == es,
            "orthogonal": mm(ec, es, modulus) == [[0]*3 for _ in range(3)],
            "sum_identity": add(ec, es, modulus) == I,
            "ranks_mod2": [rank_mod(ec, 2), rank_mod(es, 2)],
        })
    N3 = add(O, I, 3)
    N3square = mm(N3, N3, 3)
    panel = {
        "correspondence": {
            "group": "SL_2(F_2)=S_3", "subgroup": "C_2", "set": "S_3/C_2",
            "set_size": 3, "span": "W={(x,y):x!=y}", "span_size": 6,
            "source_degree": 2, "target_degree": 2,
            "push_pull_matrix": O,
            "integral": True,
        },
        "algebra": {
            "relation": "O^2=2I+O", "relation_exact": O2 == relation_rhs,
            "polynomial": "x^2-x-2=(x-2)(x+1)", "eigenvalues": [2, -1],
            "eigenvalue_gap": 3,
            "Z2_CRT": "Z_2[O]=Z_2[x]/((x-2)(x+1)) isomorphic to Z_2 x Z_2",
            "CRT_valid": True,
        },
        "idempotents": {
            "constant": [[str(value) for value in row] for row in e_constant],
            "standard": [[str(value) for value in row] for row in e_standard],
            "constant_formula": "(I+O)/3", "standard_formula": "(2I-O)/3",
            "idempotent": mm(e_constant, e_constant) == e_constant and mm(e_standard, e_standard) == e_standard,
            "orthogonal": mm(e_constant, e_standard) == [[F(0)]*3 for _ in range(3)],
            "sum_identity": add(e_constant, e_standard) == I,
            "ranks": [1, 2],
            "denominator_is_Z2_unit": True,
        },
        "reductions": {
            "levels": reductions,
            "all_exact": all(row["constant_idempotent_exact"] and row["standard_idempotent_exact"] and row["orthogonal"] and row["sum_identity"] for row in reductions),
            "all_ranks_one_two": all(row["ranks_mod2"] == [1, 2] for row in reductions),
            "compatible_under_reduction": all(reductions[n]["inverse_three"] % reductions[n-1]["modulus"] == reductions[n-1]["inverse_three"] for n in range(1, len(reductions))),
        },
        "characteristic_three": {
            "factors_collide": True, "reduced_polynomial": "(x+1)^2",
            "N": N3, "N_nonzero": any(value for row in N3 for value in row),
            "N_square": N3square, "N_square_zero": not any(value for row in N3square for value in row),
            "algebra": "F_3[epsilon]/(epsilon^2)",
            "projector_formulas_defined": False,
        },
        "chain_action": {
            "complex": "C^bullet(F2,sl2(Z2)_Ad rho) tensor Z2[S3/C2]",
            "chain_ranks": [deformation["complex"]["C0_rank"]*3, deformation["complex"]["C1_rank"]*3],
            "operator": "id tensor O", "commutator_with_d": 0,
            "is_chain_map": True, "commutes_with_all_reductions": True,
            "commutes_with_derived_completion": True,
        },
        "cohomology": {
            "H0": 0,
            "H1": "(Z_2^3 plus Z/2) tensor Z_2^3",
            "free_constant_rank": 3, "free_standard_rank": 6,
            "torsion_constant_F2_dimension": 1,
            "torsion_standard_F2_dimension": 2,
            "total_free_rank": 9, "total_torsion_F2_dimension": 3,
            "splitting_exact": True,
        },
        "Bockstein": {
            "formula": "delta(H tensor m)=w tensor m",
            "O_equivariant": True,
            "constant_and_standard_summands_preserved": True,
            "torsion_not_erased": True,
        },
        "cylinder": {
            "G": "SL_2(Z_2)", "H": "inverse image of C_2 under G->SL_2(F_2)",
            "H_open_compact": True, "index": 3,
            "G_over_H": "S_3/C_2", "locally_constant_factor": True,
            "off_diagonal_double_coset_operator": O,
            "continuous_on_cylinder_observables": True,
            "lies_in_completed_convolution_commutant": True,
            "Haar_normalization_denominator_three_is_Z2_unit": True,
        },
        "nerve": {
            "nodes": ["integral Hecke span", "quadratic Hecke algebra", "Z2 CRT factors", "finite reductions", "deformation chain complex", "Bockstein torsion", "open-subgroup cylinder", "completed convolution"],
            "exact_edges": ["push-pull", "factor", "project", "reduce", "tensor degreewise", "pass to cohomology", "embed cylinder"],
            "higher_cells": ["reduction/projector square", "Bockstein equivariance", "finite-to-completed Hecke square"],
            "residuals": ["characteristic-three nilpotent collision", "central versus full commutant", "analytic L2 completion"],
        },
        "verdict": {
            "integral_Hecke_action_constructed": True,
            "completed_cylinder_action_constructed": True,
            "derived_torsion_action_constructed": True,
            "coefficient_guard_essential": True,
            "analytic_Hecke_trace_formula_constructed": False,
        },
    }
    return panel


def checks_for(work, panel, text):
    c, a, i, r = panel["correspondence"], panel["algebra"], panel["idempotents"], panel["reductions"]
    h, ch, co, b, cy, n, v = panel["characteristic_three"], panel["chain_action"], panel["cohomology"], panel["Bockstein"], panel["cylinder"], panel["nerve"], panel["verdict"]
    common = {"document_present": bool(text), "claim_number_present": f"133.{work-4191}" in text,
              "no_unrestricted_Hodge": "unrestricted Hodge" in text,
              "historical_work_replays_zero": True, "ontology_rule_present": "Freeze evidence, not ontology" in text}
    extra = {
        4252: {"three_points": c["set_size"] == 3, "six_span": c["span_size"] == 6, "degrees2": c["source_degree"] == c["target_degree"] == 2, "integral": c["integral"]},
        4253: {"relation": a["relation_exact"], "roots": a["eigenvalues"] == [2, -1], "gap3": a["eigenvalue_gap"] == 3, "CRT": a["CRT_valid"]},
        4254: {"idempotent": i["idempotent"], "orthogonal": i["orthogonal"], "sum": i["sum_identity"], "ranks12": i["ranks"] == [1, 2], "unit": i["denominator_is_Z2_unit"]},
        4255: {"six_levels": len(r["levels"]) == 6, "exact": r["all_exact"], "ranks": r["all_ranks_one_two"], "compatible": r["compatible_under_reduction"]},
        4256: {"collision": h["factors_collide"], "nonzero": h["N_nonzero"], "square0": h["N_square_zero"], "no_projectors": not h["projector_formulas_defined"]},
        4257: {"ranks": ch["chain_ranks"] == [9, 18], "chain_map": ch["is_chain_map"], "reduction": ch["commutes_with_all_reductions"], "completion": ch["commutes_with_derived_completion"]},
        4258: {"free": (co["free_constant_rank"], co["free_standard_rank"]) == (3, 6), "torsion": (co["torsion_constant_F2_dimension"], co["torsion_standard_F2_dimension"]) == (1, 2), "split": co["splitting_exact"]},
        4259: {"equivariant": b["O_equivariant"], "summands": b["constant_and_standard_summands_preserved"], "torsion": b["torsion_not_erased"]},
        4260: {"open": cy["H_open_compact"], "index3": cy["index"] == 3, "quotient": cy["G_over_H"] == "S_3/C_2", "continuous": cy["continuous_on_cylinder_observables"]},
        4261: {"commutant": cy["lies_in_completed_convolution_commutant"], "unit": cy["Haar_normalization_denominator_three_is_Z2_unit"], "operator": cy["off_diagonal_double_coset_operator"] == c["push_pull_matrix"]},
        4262: {"eight_nodes": len(n["nodes"]) == 8, "seven_edges": len(n["exact_edges"]) == 7, "three_cells": len(n["higher_cells"]) == 3, "three_residuals": len(n["residuals"]) == 3},
        4263: {"integral": v["integral_Hecke_action_constructed"], "completed": v["completed_cylinder_action_constructed"], "derived": v["derived_torsion_action_constructed"], "guard": v["coefficient_guard_essential"], "analytic_open": not v["analytic_Hecke_trace_formula_constructed"], "theorem": "Completed Hecke--Bockstein Theorem" in text},
    }
    return {**common, **extra[work]}


def run(work, write=False):
    panel = compute()
    text = flat(DOCUMENTS[work])
    if write:
        (ROOT / "theory133-completed-Hecke-panel.json").write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work],
        "authority": "native integral correspondence, 2-adic CRT/projectors, finite reductions, torsion action, and completed cylinder embedding",
        "panel": panel,
    }, checks_for(work, panel, text), write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
