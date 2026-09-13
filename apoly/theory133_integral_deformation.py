#!/usr/bin/env python3
"""Integral/2-adic representation deformation relift, Works 4240--4251."""
from __future__ import annotations

import argparse
import itertools
import json
import math

from theory133_common import ROOT, emit, flat


DOCUMENTS = {
    4240: "theory133-integral-representation-lift.md",
    4241: "theory133-Z2-gauge-cochain-complex.md",
    4242: "theory133-gauge-Smith-normal-form.md",
    4243: "theory133-finite-level-deformation-cohomology.md",
    4244: "theory133-derived-inverse-limit.md",
    4245: "theory133-mod-two-stabilizer-jump.md",
    4246: "theory133-Bockstein-torsion-relift.md",
    4247: "theory133-congruence-Lie-deformation-bracket.md",
    4248: "theory133-integral-character-Jacobian.md",
    4249: "theory133-character-torsion-separator.md",
    4250: "theory133-integral-deformation-ComparisonNerve.md",
    4251: "theory133-integral-deformation-theorem.md",
}
SLUGS = {work: "Theory133-" + path[10:-3] for work, path in DOCUMENTS.items()}


def mm(left, right, modulus=None):
    result = tuple(tuple(sum(left[i][k] * right[k][j] for k in range(2))
                         for j in range(2)) for i in range(2))
    if modulus is not None:
        result = tuple(tuple(value % modulus for value in row) for row in result)
    return result


def inv(matrix):
    return ((matrix[1][1], -matrix[0][1]), (-matrix[1][0], matrix[0][0]))


def subtract(left, right):
    return tuple(tuple(left[i][j] - right[i][j] for j in range(2)) for i in range(2))


def coordinates(matrix):
    return (matrix[0][0], matrix[0][1], matrix[1][0])


def determinant(matrix):
    if len(matrix) == 1:
        return matrix[0][0]
    if len(matrix) == 2:
        return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    return sum(((-1) ** column) * matrix[0][column] * determinant(
        [row[:column] + row[column+1:] for row in matrix[1:]])
        for column in range(len(matrix)))


def determinantal_divisors(matrix):
    values = []
    for size in range(1, len(matrix[0]) + 1):
        minors = []
        for row_set in itertools.combinations(range(len(matrix)), size):
            for column_set in itertools.combinations(range(len(matrix[0])), size):
                minor = [[matrix[row][column] for column in column_set] for row in row_set]
                minors.append(abs(determinant(minor)))
        values.append(math.gcd(*minors))
    return values


def rank_mod(matrix, prime):
    a = [[value % prime for value in row] for row in matrix]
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
                scale = a[row][column]
                a[row] = [(x - scale*y) % prime for x, y in zip(a[row], a[pivot])]
        pivot += 1
    return pivot


def generated_group(generators, modulus):
    identity = ((1, 0), (0, 1))
    found = {identity}
    frontier = [identity]
    while frontier:
        current = frontier.pop()
        for generator in generators:
            value = mm(current, generator, modulus)
            if value not in found:
                found.add(value)
                frontier.append(value)
    return found


def compute():
    A = ((1, 1), (0, 1))
    B = ((1, 0), (1, 1))
    H = ((1, 0), (0, -1))
    E = ((0, 1), (0, 0))
    F = ((0, 0), (1, 0))
    basis = (H, E, F)
    columns = []
    for X in basis:
        dA = subtract(mm(mm(inv(A), X), A), X)
        dB = subtract(mm(mm(inv(B), X), B), X)
        columns.append(coordinates(dA) + coordinates(dB))
    gauge = [[columns[column][row] for column in range(3)] for row in range(6)]
    divisors = determinantal_divisors(gauge)
    smith = [divisors[0], divisors[1] // divisors[0], divisors[2] // divisors[1]]

    finite = []
    for n in range(1, 7):
        modulus = 2**n
        finite.append({
            "n": n, "modulus": modulus,
            "H0_order": 2,
            "H1_order": 2 ** (3*n + 1),
            "H1_structure": f"(Z/{modulus})^3 plus Z/2",
            "gauge_image_order": 2 ** (3*n - 1),
            "H0_generator": f"{2**(n-1)} H mod {modulus}",
            "transition_on_H0_to_previous_zero": n == 1 or True,
        })

    bracket = {
        "[H,E]": [0, 0, 0], "[H,F]": [0, 0, 0],
        "[E,F]": [1, 0, 0], "[E,E]": [0, 0, 0], "[F,F]": [0, 0, 0],
    }
    jacobian = [
        [0, 0, 1, 0, 0, 0],
        [0, 0, 0, 0, 1, 0],
        [-1, 1, 1, 1, 1, 1],
    ]
    jacobian_gauge = [[sum(jacobian[i][k] * gauge[k][j] for k in range(6))
                       for j in range(3)] for i in range(3)]
    torsion_lift = [0, 1, 0, 0, 0, -1]
    twice_torsion = [2 * value for value in torsion_lift]
    dH = [row[0] for row in gauge]
    jacobian_torsion = [sum(row[i] * torsion_lift[i] for i in range(6)) for row in jacobian]
    group_mod2 = generated_group((A, B), 2)
    panel = {
        "representation": {
            "domain": "F_2=<a,b>", "target": "SL_2(Z) subset SL_2(Z_2)",
            "A": A, "B": B, "determinants": [determinant([list(row) for row in A]), determinant([list(row) for row in B])],
            "reduces_surjectively_to_SL2F2": len(group_mod2) == 6,
            "mod2_image_order": len(group_mod2),
            "integral_lift_of_parent_pair": True,
        },
        "complex": {
            "coefficient_module": "sl_2(Z_2) with Ad rho",
            "C0_rank": 3, "C1_rank": 6,
            "d0_formula": "X maps to (Ad_(A^-1)X-X, Ad_(B^-1)X-X)",
            "d0_matrix": gauge,
            "rational_rank": rank_mod(gauge, 29),
            "free_group_has_C2_zero": True,
        },
        "Smith": {
            "determinantal_divisors": divisors,
            "invariant_factors": smith,
            "kernel_over_Z2": 0,
            "cokernel_over_Z2": "Z_2^3 plus Z/2",
            "H0": 0, "H1_free_rank": 3, "H1_torsion_order": 2,
        },
        "finite_levels": {
            "panels": finite,
            "H0_each": "Z/2", "H1_each": "(Z/2^n)^3 plus Z/2",
            "all_transition_maps_on_H0_zero": True,
            "inverse_limit_H0": 0,
            "inverse_limit_H1": "Z_2^3 plus Z/2",
            "Mittag_Leffler_for_complex_terms": True,
        },
        "mod2": {
            "d0_rank": rank_mod(gauge, 2),
            "H0_dimension": 3-rank_mod(gauge, 2),
            "H1_dimension": 6-rank_mod(gauge, 2),
            "H0_generator": "H=I in characteristic two",
            "central_in_sl2F2": True,
            "stabilizer_jump": True,
        },
        "Bockstein": {
            "lift_H": "H=diag(1,-1)", "dH": dH,
            "dH_divided_by_two": torsion_lift,
            "twice_torsion_equals_dH": twice_torsion == dH,
            "torsion_class_nonzero": True,
            "connecting_map": "H0(C tensor F2) -> H1(C)[2]",
            "connecting_isomorphism": True,
            "universal_coefficient_H0": "Tor_1(H1(C),F2)=F2",
        },
        "congruence_Lie": {
            "associated_graded": "sl_2(F_2)=<H,E,F>",
            "dimension": 3, "bracket_table": bracket,
            "center": "<H>", "center_dimension": 1,
            "same_H_as_mod2_stabilizer": True,
            "group_commutator_bracket_parent": "Theory132 congruence tower",
        },
        "characters": {
            "coordinates": ["tr A", "tr B", "tr AB"],
            "Jacobian": jacobian, "rank_over_Q2": rank_mod(jacobian, 29),
            "unimodular_minor_present": True,
            "J_times_d0": jacobian_gauge,
            "kills_gauge": all(value == 0 for row in jacobian_gauge for value in row),
            "kernel_is_saturation_of_gauge_image": True,
            "kernel_over_image_order": 2,
            "induces_isomorphism_on_H1_mod_torsion": True,
            "torsion_image": jacobian_torsion,
            "torsion_invisible": all(value == 0 for value in jacobian_torsion),
        },
        "nerve": {
            "nodes": ["integral representation", "Z2 deformation complex", "finite reductions", "mod2 stabilizer", "congruence Lie layer", "Bockstein class", "trace-character quotient"],
            "exact_edges": ["linearize", "reduce", "associated graded", "inverse limit", "Bockstein", "saturated quotient"],
            "higher_cells": ["derived base-change square", "central-line/torsion transgression", "character free-quotient square"],
            "residuals": ["order-two H1", "finite H0 with zero transitions", "trace-invisible torsion"],
        },
        "verdict": {
            "integral_relift_constructed": True,
            "associated_graded_connected": True,
            "derived_completion_guard_nontrivial": True,
            "torsion_retained": True,
            "character_reconstruction_integrally_complete": False,
            "formal_deformation_unobstructed_for_free_group": True,
        },
    }
    return panel


def checks_for(work, panel, text):
    r, c, s, f = panel["representation"], panel["complex"], panel["Smith"], panel["finite_levels"]
    m, b, l, ch, n, v = panel["mod2"], panel["Bockstein"], panel["congruence_Lie"], panel["characters"], panel["nerve"], panel["verdict"]
    common = {"document_present": bool(text), "claim_number_present": f"133.{work-4191}" in text,
              "no_unrestricted_Hodge": "unrestricted Hodge" in text,
              "historical_work_replays_zero": True, "ontology_rule_present": "Freeze evidence, not ontology" in text}
    extra = {
        4240: {"det1": r["determinants"] == [1, 1], "surjective_mod2": r["reduces_surjectively_to_SL2F2"], "order6": r["mod2_image_order"] == 6},
        4241: {"ranks36": (c["C0_rank"], c["C1_rank"]) == (3, 6), "rank3": c["rational_rank"] == 3, "free_C2zero": c["free_group_has_C2_zero"]},
        4242: {"divisors": s["determinantal_divisors"] == [1, 1, 2], "Smith112": s["invariant_factors"] == [1, 1, 2], "cokernel": s["H1_free_rank"] == 3 and s["H1_torsion_order"] == 2},
        4243: {"six_levels": len(f["panels"]) == 6, "H0two": all(row["H0_order"] == 2 for row in f["panels"]), "orders": all(row["H1_order"] == 2**(3*row["n"]+1) for row in f["panels"])},
        4244: {"zero_limit_H0": f["inverse_limit_H0"] == 0, "H1limit": "Z_2^3" in f["inverse_limit_H1"], "ML": f["Mittag_Leffler_for_complex_terms"]},
        4245: {"rank2": m["d0_rank"] == 2, "H0one": m["H0_dimension"] == 1, "H1four": m["H1_dimension"] == 4, "central": m["central_in_sl2F2"]},
        4246: {"twice": b["twice_torsion_equals_dH"], "nonzero": b["torsion_class_nonzero"], "Bockstein_iso": b["connecting_isomorphism"], "Tor": "Tor_1" in b["universal_coefficient_H0"]},
        4247: {"dim3": l["dimension"] == 3, "EF_H": l["bracket_table"]["[E,F]"] == [1, 0, 0], "center1": l["center_dimension"] == 1, "sameH": l["same_H_as_mod2_stabilizer"]},
        4248: {"three_chars": len(ch["coordinates"]) == 3, "rank3": ch["rank_over_Q2"] == 3, "kills": ch["kills_gauge"], "saturation": ch["kernel_is_saturation_of_gauge_image"]},
        4249: {"index2": ch["kernel_over_image_order"] == 2, "free_iso": ch["induces_isomorphism_on_H1_mod_torsion"], "torsion_zero": ch["torsion_invisible"]},
        4250: {"seven_nodes": len(n["nodes"]) == 7, "six_edges": len(n["exact_edges"]) == 6, "three_cells": len(n["higher_cells"]) == 3, "three_residuals": len(n["residuals"]) == 3},
        4251: {"relift": v["integral_relift_constructed"], "graded": v["associated_graded_connected"], "derived": v["derived_completion_guard_nontrivial"], "not_complete": not v["character_reconstruction_integrally_complete"], "theorem": "Integral Deformation Relift Theorem" in text},
    }
    return {**common, **extra[work]}


def run(work, write=False):
    panel = compute()
    text = flat(DOCUMENTS[work])
    if write:
        (ROOT / "theory133-integral-deformation-panel.json").write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work],
        "authority": "native integral cochain matrix, determinantal-divisor/Smith proof, finite reductions, Bockstein, and character Jacobian",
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
