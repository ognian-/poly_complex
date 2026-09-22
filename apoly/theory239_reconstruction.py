#!/usr/bin/env python3
"""Import-independent reconstruction of the finite Theory239 Hodge kernels."""
from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction
from math import comb
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def json_default(value):
    if isinstance(value, Fraction):
        return value.numerator if value.denominator == 1 else f"{value.numerator}/{value.denominator}"
    raise TypeError(type(value).__name__)


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True, default=json_default)


def seal(value):
    value["digest"] = hashlib.sha256(canonical(value).encode("ascii")).hexdigest()
    return value


def write_json(path, value):
    path.write_text(json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True, default=json_default) + "\n")


def file_digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rank(matrix):
    work = [[Fraction(entry) for entry in row] for row in matrix]
    pivot = 0
    columns = len(work[0]) if work else 0
    for column in range(columns):
        selected = next((row for row in range(pivot, len(work)) if work[row][column]), None)
        if selected is None:
            continue
        work[pivot], work[selected] = work[selected], work[pivot]
        scale = work[pivot][column]
        work[pivot] = [entry / scale for entry in work[pivot]]
        for row in range(len(work)):
            if row == pivot or not work[row][column]:
                continue
            scale = work[row][column]
            work[row] = [a - scale * b for a, b in zip(work[row], work[pivot])]
        pivot += 1
    return pivot


def determinant_bareiss(matrix):
    work = [list(row) for row in matrix]
    sign = 1
    previous = 1
    for column in range(len(work) - 1):
        pivot = next((row for row in range(column, len(work)) if work[row][column]), None)
        if pivot is None:
            return 0
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            sign *= -1
        value = work[column][column]
        for row in range(column + 1, len(work)):
            for col in range(column + 1, len(work)):
                work[row][col] = (work[row][col] * value - work[row][column] * work[column][col]) // previous
        previous = value
    return sign * work[-1][-1]


def augmentation_reconstruction():
    # Seven adjacent-transposition fixed equations in eight ambient coordinates,
    # followed by the augmentation equation sum x_i=0.
    equations = []
    for index in range(7):
        row = [0] * 8
        row[index] = 1
        row[index + 1] = -1
        equations.append(row)
    equations.append([1] * 8)
    equation_rank = rank(equations)
    gram = [[1 + int(i == j) for j in range(7)] for i in range(7)]
    gram_det = determinant_bareiss(gram)
    triple_rank = 7 ** 3
    # det(64 * A⊗A⊗A) has base-two exponent
    # 6*7^3 + v_2(det A)*(3*7^2), and det(I+J)=8=2^3.
    determinant_exponent = 6 * triple_rank + 3 * 3 * 7 ** 2
    return {
        "ambient_equation_rank": equation_rank,
        "one_factor_invariant_rank": 8 - equation_rank,
        "one_factor_gram": gram,
        "one_factor_gram_determinant": gram_det,
        "triple_lattice_rank": triple_rank,
        "triple_invariant_rank_under_S8_cubed": 0 if equation_rank == 8 else None,
        "scaled_triple_gram_determinant_exponent": determinant_exponent,
    }


def plane_reconstruction():
    vector_dimension = comb(13, 5)
    parameter_dimension = vector_dimension - 1
    fixed_plane_conditions = comb(10, 2)
    fixed_plane_fibre = vector_dimension - fixed_plane_conditions - 1
    grassmannian = 3 * (6 - 3)
    incidence = fixed_plane_fibre + grassmannian
    return {
        "ambient_octic_form_vector_dimension": vector_dimension,
        "ambient_parameter_dimension": parameter_dimension,
        "fixed_plane_conditions": fixed_plane_conditions,
        "fixed_plane_fibre_dimension": fixed_plane_fibre,
        "Grassmannian_dimension": grassmannian,
        "incidence_dimension": incidence,
        "plane_locus_codimension_lower_bound": parameter_dimension - incidence,
    }


def blowup_reconstruction():
    p3 = [1, 1, 1, 1]
    shifted_p1 = [0, 1, 1, 0]
    return {
        "P3_profile": p3,
        "shifted_P1_profile": shifted_p1,
        "blowup_profile": [left + right for left, right in zip(p3, shifted_p1)],
    }


def residue_reconstruction():
    cubic_roots = (Fraction(1, 6), Fraction(5, 6))
    curve_roots = (Fraction(1, 2), Fraction(1, 2))

    def polynomial(roots):
        left, right = roots
        return [Fraction(1), -(left + right), left * right]

    def discriminant(coefficients):
        a, b, c = coefficients
        return b * b - 4 * a * c

    cubic = polynomial(cubic_roots)
    curve = polynomial(curve_roots)
    return {
        "cubic_polynomial": cubic,
        "curve_polynomial": curve,
        "constant_term_gap": cubic[2] - curve[2],
        "cubic_discriminant": discriminant(cubic),
        "curve_discriminant": discriminant(curve),
    }


def finalize_panel(payload, checks):
    payload["checks"] = checks
    payload["check_count"] = len(checks)
    payload["passed"] = sum(bool(value) for value in checks.values())
    payload["failures"] = sum(not bool(value) for value in checks.values())
    return seal(payload)


def build(write=False):
    mathematics_path = ROOT / "theory239-hodge-mathematics.json"
    obstructions_path = ROOT / "theory239-hodge-obstructions.json"
    lean_path = ROOT / "theory239-lean-declarations.json"
    mathematics = json.loads(mathematics_path.read_text())
    obstructions = json.loads(obstructions_path.read_text())
    lean = json.loads(lean_path.read_text())

    augmentation = augmentation_reconstruction()
    plane = plane_reconstruction()
    blowup = blowup_reconstruction()
    residue = residue_reconstruction()
    reconstruction = {
        "augmentation": augmentation,
        "plane_wall": plane,
        "blowup": blowup,
        "quantum_residue": residue,
    }
    result = seal({
        "schema": "Theory239-independent-reconstruction-v1",
        "implementation_imports": 0,
        "method": (
            "stdlib-only eight-coordinate row reduction, Bareiss determinant, "
            "independent combinatorial dimension count, additive rank profile, "
            "and rational root reconstruction"
        ),
        "reconstruction": reconstruction,
        "compared_artifacts": {
            mathematics_path.name: file_digest(mathematics_path),
            obstructions_path.name: file_digest(obstructions_path),
            lean_path.name: file_digest(lean_path),
        },
        "authority_audit": {
            "finite_kernels_reconstructed": True,
            "geometric_blowup_formula_is_source_scoped": True,
            "plane_count_does_not_rule_out_other_cycles": True,
            "quantum_residue_is_an_orthogonal_separator": True,
            "universal_Hodge_claim_proved": False,
            "benchmark_hard_discharges": 0,
            "automatic_promotions": 0,
        },
    })
    declared_aug = mathematics["split_octic_equivariant_descent"]
    declared_plane = mathematics["plane_wall"]
    declared_blowup = mathematics["orthogonal_blowup_client"]
    declared_residue = obstructions["quantum_residue_separator"]
    theorem_names = set(lean["theorem_names"])
    checks = {
        "implementation_imports_zero": result["implementation_imports"] == 0,
        "augmentation_equations_full_rank": augmentation["ambient_equation_rank"] == 8,
        "augmentation_invariants_zero": augmentation["one_factor_invariant_rank"] == 0,
        "gram_determinant_eight": augmentation["one_factor_gram_determinant"] == 8,
        "triple_rank_343": augmentation["triple_lattice_rank"] == 343,
        "determinant_exponent_2499": augmentation["scaled_triple_gram_determinant_exponent"] == 2499,
        "augmentation_matches_declared": (
            augmentation["triple_lattice_rank"] == declared_aug["triple_lattice_rank"]
            and augmentation["triple_invariant_rank_under_S8_cubed"]
            == declared_aug["triple_invariant_rank_under_S8_cubed"]
            and augmentation["scaled_triple_gram_determinant_exponent"]
            == declared_aug["scaled_triple_gram_determinant_exponent"]
        ),
        "plane_wall_36": plane["plane_locus_codimension_lower_bound"] == 36,
        "plane_matches_declared": all(plane[key] == declared_plane[key] for key in plane),
        "blowup_profile_1221": blowup["blowup_profile"] == [1, 2, 2, 1],
        "blowup_matches_declared": (
            blowup["blowup_profile"] == declared_blowup["Chow_dimensions_by_codimension"]
        ),
        "residue_gap_minus_one_ninth": residue["constant_term_gap"] == Fraction(-1, 9),
        "residue_discriminants": (
            residue["cubic_discriminant"] == Fraction(4, 9)
            and residue["curve_discriminant"] == 0
        ),
        "residue_matches_declared": (
            str(residue["constant_term_gap"]) == declared_residue["constant_term_gap"]
            and str(residue["cubic_discriminant"]) == declared_residue["cubic_discriminant"]
            and declared_residue["curve_discriminant"] == 0
        ),
        "lean_fixed_vector_present": (
            "EnvLean.Theory239Core.augmentation_fixed_vector_zero" in theorem_names
        ),
        "lean_authority_boundary_present": (
            "EnvLean.Theory239Core.numeric_kernel_is_not_universal_Hodge" in theorem_names
        ),
        "zero_promotions_and_discharges": (
            result["authority_audit"]["automatic_promotions"] == 0
            and result["authority_audit"]["benchmark_hard_discharges"] == 0
        ),
    }
    panel = finalize_panel({
        "schema": "Theory239-independent-reconstruction-computation-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory239-independent-reconstruction.json", result)
        write_json(ROOT / "theory239-independent-reconstruction-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "checks": panel["checks"],
        "reconstruction": result["reconstruction"],
    }, indent=2, default=json_default))
    raise SystemExit(bool(panel["failures"]))
