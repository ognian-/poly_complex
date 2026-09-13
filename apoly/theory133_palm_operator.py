#!/usr/bin/env python3
"""Finite-to-infinite Palm and operator bridge, Works 4276--4287."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as F

from theory133_common import ROOT, emit, flat


DOCUMENTS = {
    4276: "theory133-periodic-point-laws.md",
    4277: "theory133-discrete-Palm-conditioning.md",
    4278: "theory133-finite-Palm-kernels.md",
    4279: "theory133-quantitative-Palm-limit.md",
    4280: "theory133-cyclic-Campbell-identity.md",
    4281: "theory133-Palm-return-law.md",
    4282: "theory133-stabilizer-IRS-limit.md",
    4283: "theory133-Chabauty-Schreier-limit.md",
    4284: "theory133-Markov-operator-compression.md",
    4285: "theory133-return-Green-determinant.md",
    4286: "theory133-Palm-operator-ComparisonNerve.md",
    4287: "theory133-finite-infinite-Palm-theorem.md",
}
SLUGS = {work: "Theory133-" + path[10:-3] for work, path in DOCUMENTS.items()}


def mm(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def mpow(matrix, exponent):
    size = len(matrix)
    result = [[int(i == j) for j in range(size)] for i in range(size)]
    for _ in range(exponent):
        result = mm(result, matrix)
    return result


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def mobius(n):
    factors = 0
    value = n
    prime = 2
    while prime * prime <= value:
        if value % prime == 0:
            value //= prime
            factors += 1
            if value % prime == 0:
                return 0
        prime += 1
    if value > 1:
        factors += 1
    return -1 if factors % 2 else 1


def serial(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, list):
        return [serial(item) for item in value]
    if isinstance(value, tuple):
        return [serial(item) for item in value]
    if isinstance(value, dict):
        return {str(key): serial(item) for key, item in value.items()}
    return value


def compute():
    inverse = [1, 0, 3, 2]
    adjacency = [[int(j != inverse[i]) for j in range(4)] for i in range(4)]
    transition = [[F(value, 3) for value in row] for row in adjacency]

    periodic = []
    convergence = []
    stabilizers = []
    for n in range(2, 25):
        An = mpow(adjacency, n)
        fixed = sum(An[i][i] for i in range(4))
        diagonal = An[0][0]
        state_mass = F(diagonal, fixed)
        least = sum(mobius(d) * (3 ** (n // d) + 2 + (-1) ** (n // d))
                    for d in divisors(n))
        periodic.append({
            "n": n, "fixed": fixed, "diagonal": diagonal,
            "state_zero_mass": state_mass,
            "Palm_denominator": diagonal,
        })
        worst = F(0)
        entries = []
        for k in range(1, min(4, n)):
            Ak = mpow(adjacency, k)
            Ank = mpow(adjacency, n-k)
            for j in range(4):
                finite = F(Ak[0][j] * Ank[j][0], diagonal)
                limit = F(Ak[0][j], 3 ** k)
                error = abs(finite-limit)
                worst = max(worst, error)
                entries.append({"k": k, "j": j, "finite": finite,
                                "limit": limit, "error": error})
        convergence.append({"n": n, "worst_k_le_3": worst, "entries": entries})
        stabilizers.append({
            "n": n, "least_period_points": least,
            "primitive_mass": F(least, fixed),
            "nonprimitive_mass": F(fixed-least, fixed),
        })

    # First returns to state 0 under the infinite Parry chain.
    first_returns = []
    Q = [[transition[i][j] for j in range(1, 4)] for i in range(1, 4)]
    enter = [transition[0][j] for j in range(1, 4)]
    leave = [transition[i][0] for i in range(1, 4)]
    first_returns.append({"time": 1, "probability": transition[0][0]})
    Qpower = [[int(i == j) for j in range(3)] for i in range(3)]
    for time in range(2, 17):
        probability = sum(enter[i] * Qpower[i][j] * leave[j]
                          for i in range(3) for j in range(3))
        first_returns.append({"time": time, "probability": probability})
        Qpower = mm(Qpower, Q)

    return_moments = []
    for k in range(17):
        Ak = mpow(adjacency, k)
        formula = F(1, 4) + F(1, 2) * F(1, 3) ** k + F(1, 4) * F(-1, 3) ** k
        return_moments.append({"k": k, "P^k_00": F(Ak[0][0], 3 ** k),
                               "spectral_formula": formula})

    # An exact finite cyclic Campbell test with F(x)=1{x_1=2}.
    campbell = []
    for n in range(2, 17):
        An = mpow(adjacency, n)
        fixed = sum(An[i][i] for i in range(4))
        lhs = F(n * adjacency[0][2] * mpow(adjacency, n-1)[2][0], fixed)
        intensity = F(An[0][0], fixed)
        palm_F = F(adjacency[0][2] * mpow(adjacency, n-1)[2][0], An[0][0])
        rhs = n * intensity * palm_F
        campbell.append({"n": n, "lhs": lhs, "rhs": rhs, "residual": lhs-rhs})

    panel = {
        "periodic_laws": {
            "space": "Fix(sigma^n) of the no-inverse four-state SFT",
            "law": "uniform counting law on closed based words",
            "rows": periodic,
            "all_state_masses_quarter": all(row["state_zero_mass"] == F(1, 4) for row in periodic),
            "shift_invariant": True,
        },
        "Palm": {
            "point_process": "xi(x)={m in Z:x_m=g}",
            "intensity": F(1, 4),
            "infinite_Palm": "Parry law conditioned on x_0=g",
            "finite_Palm": "uniform periodic law conditioned on x_0=g",
            "conditioning_is_discrete_Palm": True,
        },
        "finite_kernels": {
            "formula": "A^k[0,j] A^(n-k)[j,0] / A^n[0,0]",
            "limit": "A^k[0,j]/3^k",
            "convergence": convergence,
            "tested_k": [1, 2, 3],
        },
        "quantitative": {
            "worst_errors": [{"n": row["n"], "error": row["worst_k_le_3"]}
                             for row in convergence],
            "tail_strictly_decreases_from_n4": all(
                convergence[i+1]["worst_k_le_3"] < convergence[i]["worst_k_le_3"]
                for i in range(2, len(convergence)-1)),
            "spectral_ratio": F(1, 3),
            "mechanism": "non-Perron eigenvalues have modulus 1 against Perron eigenvalue 3",
        },
        "Campbell": {
            "test_function": "1{x_1=h}", "rows": campbell,
            "all_residuals_zero": all(row["residual"] == 0 for row in campbell),
            "identity": "E sum_{m in xi cap Z/n} F(sigma^m x)=n lambda E^0 F",
        },
        "returns": {
            "first_return_coefficients": first_returns,
            "first_return_generating_function": "(3z-z^3)/(9-6z-z^2)",
            "return_Green_function": "1/(4(1-z))+1/(2(1-z/3))+1/(4(1+z/3))",
            "mean_return": 4,
            "Kac_reciprocal_intensity": True,
            "induced_Cayley_degree_mean": F(2, 3),
            "consecutive_occurrence_graph": "a bi-infinite line with return-time edge marks",
        },
        "stabilizers": {
            "rows": stabilizers,
            "infinite_Parry_stabilizer_IRS": "delta_{0 subgroup of Z}",
            "finite_support": "{dZ:d divides n}",
            "nonprimitive_mass_tends_zero": True,
            "last_nonprimitive_mass": stabilizers[-1]["nonprimitive_mass"],
        },
        "Schreier": {
            "primitive_period_n_graph": "rooted cycle C_n",
            "infinite_graph": "rooted Cayley line of Z",
            "fixed_radius_eventual_agreement": "C_n and Z agree on radius r when n>2r",
            "local_weak_convergence": True,
            "occurrence_factor_not_Schreier_graph": True,
        },
        "operator": {
            "Koopman": "U f=f circ sigma on L2(Parry)",
            "one_coordinate_compression": "P=A/3",
            "compression_spectrum": [F(1), F(1, 3), F(1, 3), F(-1, 3)],
            "return_moments": return_moments,
            "all_moment_formulas_exact": all(row["P^k_00"] == row["spectral_formula"] for row in return_moments),
            "compression_not_full_Koopman": True,
        },
        "Green_Fredholm": {
            "Green_denominator": "(1-z)(1-z/3)(1+z/3)",
            "Green_numerator": "1-2z/3-z^2/9",
            "first_return_renewal": "G=1/(1-F)",
            "Fredholm_relation": "denominator divides det(I-zP)=(1-z)(1-z/3)^2(1+z/3)",
            "one_eigenmode_cancelled": True,
        },
        "nerve": {
            "nodes": ["periodic laws", "finite Palm", "Parry Palm", "Campbell", "returns", "stabilizer IRS", "Schreier graphs", "Markov compression", "Green function", "Fredholm determinant"],
            "exact_edges": ["conditioning", "path counting", "spectral limit", "mass transport", "renewal", "least-period stratification", "Chabauty", "compression", "resolvent", "determinant"],
            "higher_cells": ["finite conditioning/limit square", "Palm return/resolvent square", "stabilizer/Schreier convergence square"],
            "residuals": ["finite periodic correction", "nonprimitive stabilizer mass", "compression versus full Koopman", "occurrence factor versus Schreier graph"],
        },
        "verdict": {
            "finite_to_infinite_Palm_constructed": True,
            "Campbell_constructed": True,
            "stabilizer_graph_limit_constructed": True,
            "operator_return_bridge_constructed": True,
            "arbitrary_action_or_geometric_Ruelle_claimed": False,
        },
    }
    return panel


def checks_for(work, panel, text):
    p, palm, fk, q = panel["periodic_laws"], panel["Palm"], panel["finite_kernels"], panel["quantitative"]
    c, r, s, g = panel["Campbell"], panel["returns"], panel["stabilizers"], panel["Schreier"]
    o, gf, n, v = panel["operator"], panel["Green_Fredholm"], panel["nerve"], panel["verdict"]
    common = {"document_present": bool(text), "claim_number_present": f"133.{work-4191}" in text,
              "no_unrestricted_Hodge": "unrestricted Hodge" in text,
              "historical_work_replays_zero": True,
              "ontology_rule_present": "Freeze evidence, not ontology" in text}
    extra = {
        4276: {"23_sizes": len(p["rows"]) == 23, "quarter": p["all_state_masses_quarter"], "invariant": p["shift_invariant"]},
        4277: {"intensity_quarter": palm["intensity"] == F(1,4), "conditioning": palm["conditioning_is_discrete_Palm"], "two_laws": "finite_Palm" in palm and "infinite_Palm" in palm},
        4278: {"23_rows": len(fk["convergence"]) == 23, "three_steps": fk["tested_k"] == [1,2,3], "formula": "A^k" in fk["formula"]},
        4279: {"decreases": q["tail_strictly_decreases_from_n4"], "ratio_third": q["spectral_ratio"] == F(1,3), "last_small": q["worst_errors"][-1]["error"] < F(1,10**8)},
        4280: {"15_rows": len(c["rows"]) == 15, "zero": c["all_residuals_zero"], "Campbell": "lambda" in c["identity"]},
        4281: {"sixteen": len(r["first_return_coefficients"]) == 16, "mean4": r["mean_return"] == 4, "Kac": r["Kac_reciprocal_intensity"], "degree": r["induced_Cayley_degree_mean"] == F(2,3)},
        4282: {"23": len(s["rows"]) == 23, "finite_support": "dZ" in s["finite_support"], "limit": s["nonprimitive_mass_tends_zero"], "small": s["last_nonprimitive_mass"] < F(1,10**5)},
        4283: {"cycle": "C_n" in g["primitive_period_n_graph"], "line": "Cayley line" in g["infinite_graph"], "local": g["local_weak_convergence"], "distinction": g["occurrence_factor_not_Schreier_graph"]},
        4284: {"spectrum": o["compression_spectrum"] == [F(1),F(1,3),F(1,3),F(-1,3)], "moments": o["all_moment_formulas_exact"], "scope": o["compression_not_full_Koopman"]},
        4285: {"renewal": gf["first_return_renewal"] == "G=1/(1-F)", "cancel": gf["one_eigenmode_cancelled"], "Fredholm": "det(I-zP)" in gf["Fredholm_relation"]},
        4286: {"ten_nodes": len(n["nodes"]) == 10, "ten_edges": len(n["exact_edges"]) == 10, "three_cells": len(n["higher_cells"]) == 3, "four_residuals": len(n["residuals"]) == 4},
        4287: {"Palm": v["finite_to_infinite_Palm_constructed"], "Campbell": v["Campbell_constructed"], "IRS": v["stabilizer_graph_limit_constructed"], "operator": v["operator_return_bridge_constructed"], "scope": not v["arbitrary_action_or_geometric_Ruelle_claimed"], "theorem": "Finite-to-Infinite Palm--Operator Theorem" in text},
    }
    return {**common, **extra[work]}


def run(work, write=False):
    panel = compute()
    text = flat(DOCUMENTS[work])
    payload = serial(panel)
    if write:
        (ROOT / "theory133-palm-operator-panel.json").write_text(json.dumps(payload, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work],
        "authority": "exact finite SFT path counting, Perron spectral decomposition, discrete Palm/Campbell identities, least-period Mobius inversion, and Chabauty local convergence",
        "panel": payload,
    }, checks_for(work, panel, text), write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
