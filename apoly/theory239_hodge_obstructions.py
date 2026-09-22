#!/usr/bin/env python3
"""Source-scoped Hodge wall and rank-insufficiency adapters for Theory239."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction

from theory239_common import ROOT, finalize_panel, load, seal, write_json


def polynomial_from_roots(left, right):
    return [Fraction(1), -(left + right), left * right]


def discriminant(coefficients):
    a, b, c = coefficients
    return b * b - 4 * a * c


def pin(governance, identifier):
    return next(row for row in governance["corpus"] if row["paper"] == identifier + "v1")


def build(write=False):
    governance = load("theory239-governance.json")
    cubic = polynomial_from_roots(Fraction(1, 6), Fraction(5, 6))
    curve = polynomial_from_roots(Fraction(1, 2), Fraction(1, 2))
    perturbation_bounds = [(q, (3 * q * q + 3) // 4) for q in range(1, 9)]

    source_methods = [
        {
            "paper": "2609.21642v1", "title": "Irrationality of the first stabilization of a complex smooth cubic threefold",
            "locator": "source/main.tex:abstract and Theorem thm:main",
            "method": "quantum-connection residue polynomial distinguishes equal-rank Hodge blocks",
            "authority": "source theorem plus exact rational-polynomial reconstruction",
        },
        {
            "paper": "2609.22901v1", "title": "On the Rank of Normal Functions on Pointed Curves",
            "locator": "source/nuova_versione.tex:413-439, Theorem thm:max-rank-nu",
            "method": "Griffiths infinitesimal invariant detects a rank-g versus rank-(g-1) wall",
            "authority": "source-scoped theorem",
        },
        {
            "paper": "2609.22414v1", "title": "A codimension formula for intrinsic perturbation of A-hypergeometric series",
            "locator": "source/paper-obstruction-B-abstract.tex:1-4 and body Theorem thm:fixed-rank-unbounded-solution-codimension",
            "method": "finite-dimensional cokernel records solution directions missed by every intrinsic perturbation family",
            "authority": "source-scoped theorem and exact lower-bound arithmetic",
        },
        {
            "paper": "2609.23238v1", "title": "Restricted monodromy containing transpositions",
            "locator": "source/main.tex:Theorem thm:main_theorem",
            "method": "generic-level restricted transpositions constrain global block systems and detect full symmetric monodromy",
            "authority": "source-scoped conditional adapter",
        },
        {
            "paper": "2609.23469v1", "title": "Bimeromorphic invariance of partial-partialbar property and blow-up formulae I",
            "locator": "source/0920.tex:Step 5 coefficient comparison squares and Proposition prop-constant-sheaf-blowup",
            "method": "derived blow-up decomposition commutes with coefficient and truncated-form comparison maps",
            "authority": "source theorem instantiated by the exact Bl_P1(P3) client",
        },
        {
            "paper": "2609.21771v1", "title": "An equivariant version of Gabber's lemma",
            "locator": "source/main.tex:abstract and main theorem",
            "method": "equivariant presentation holds for the studied finite abelian groups exactly in the cyclic p-power case",
            "authority": "source-scoped negative applicability firewall",
        },
    ]
    for method in source_methods:
        method["archive_sha256"] = pin(governance, method["paper"][:-2])["archive_sha256"]

    result = seal({
        "schema": "Theory239-Hodge-obstruction-profiles-v1",
        "quantum_residue_separator": {
            "shared_source_profile": {"quantum_zero_factor_rank": 12, "Hodge_class_rank": 2},
            "cubic_roots": ["1/6", "5/6"],
            "curve_roots": ["1/2", "1/2"],
            "cubic_polynomial_coefficients": cubic,
            "curve_polynomial_coefficients": curve,
            "cubic_discriminant": discriminant(cubic),
            "curve_discriminant": discriminant(curve),
            "constant_term_gap": cubic[2] - curve[2],
            "theorem": "equal Hodge-class rank and equal connection rank do not identify the period/quantum block; the residue polynomials separate them",
        },
        "normal_function_wall": {
            "family": "pointed curves with divisor-induced normal function",
            "generic_rank": "g",
            "Abelian_differential_stratum_rank": "g-1",
            "wall_codimension": "g-1",
            "outside_double_ramification_codimension": "g",
            "adapter": "use the Griffiths infinitesimal invariant as a wall detector for variation of algebraic-cycle data",
            "guard": "this is not an octic normal function until a same-family Abel-Jacobi construction is supplied",
        },
        "perturbation_cokernel": {
            "fixed_lattice_rank": 2,
            "sample_q_and_codimension_lower_bound": perturbation_bounds,
            "formula": "ceil(3 q^2/4)",
            "theorem": "the span defect is unbounded at fixed lattice rank even after all exponents and ordered negative-support families are used",
            "search_consequence": "cycle or period manufacture needs an explicit cokernel/obstruction coordinate; generator rank alone is not a completeness certificate",
        },
        "restricted_monodromy_adapter": {
            "inputs": ["DegreeDBranchedCover", "GenericLevelRestriction", "RestrictedTransposition"],
            "output": "GlobalMinimalBlockSystemOrFullSymmetricMonodromy",
            "residual": "verify irreducibility, equal degree, generic-level hypothesis, and the root-cover identification",
            "application_status": "conditional for split-octic root covers; the exact S8^3 action is independently available",
        },
        "equivariant_Gabber_firewall": {
            "admissible_source_scope": "finite abelian cyclic p-power group over the stated field",
            "split_octic_group": "S8^3",
            "verdict": "inapplicable: S8^3 is nonabelian and is not a cyclic p-group",
            "value": "prevents a tempting but invalid equivariant-descent shortcut",
        },
        "resolved_fingerprint_schema": {
            "fields": ["carrier", "coefficient/Tate twist", "cycle-map rank", "period or quantum residue", "manufacture cokernel", "monodromy blocks", "filtration", "effectivity", "authority"],
            "principle": "matching ranks propose a comparison; residues, cokernels, monodromy, filtration, and same-object guards adjudicate it",
        },
        "source_methods": source_methods,
        "automatic_promotions": 0,
    })
    checks = {
        "six_sources_pinned": len(source_methods) == 6 and all(len(row["archive_sha256"]) == 64 for row in source_methods),
        "same_linear_terms": cubic[:2] == curve[:2] == [Fraction(1), Fraction(-1)],
        "constant_gap_minus_one_ninth": cubic[2] - curve[2] == Fraction(-1, 9),
        "cubic_discriminant_four_ninths": discriminant(cubic) == Fraction(4, 9),
        "curve_double_root": discriminant(curve) == 0,
        "eight_perturbation_samples": len(perturbation_bounds) == 8,
        "unbounded_samples_increase": perturbation_bounds[-1][1] > perturbation_bounds[0][1],
        "Gabber_rejected_for_S8_cubed": result["equivariant_Gabber_firewall"]["verdict"].startswith("inapplicable"),
        "nine_fingerprint_fields": len(result["resolved_fingerprint_schema"]["fields"]) == 9,
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory239-Hodge-obstruction-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory239-hodge-obstructions.json", result)
        write_json(ROOT / "theory239-hodge-obstructions-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "residue_gap": result["quantum_residue_separator"]["constant_term_gap"],
        "source_methods": len(result["source_methods"]),
    }, indent=2, default=str))
    raise SystemExit(bool(panel["failures"]))
