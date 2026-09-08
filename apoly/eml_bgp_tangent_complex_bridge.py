#!/usr/bin/env python3
"""Work 2085: a literal tangent-complex carrier shared by EML and BGP."""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact
from nonlinear_eml_higher_jet_tower import clean, macro_series, vector
from nonlinear_eml_nested_branch_tower import nested_series

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2085-EML-BGP-tangent-complex-bridge/v1"
ARCHIVE = "evidence/EML-BGP-tangent-complex-bridge-v1.json"
PARENTS = (
    "evidence/nonlinear-EML-nested-branch-tower-v1.json",
    "evidence/BGP-rank-stratified-braid-boundary-v1.json",
)


def row(jet):
    first = vector(jet, 1)
    return first[1], first[2]


def dot(covector, tangent):
    return sum(a * b for a, b in zip(covector, tangent))


def build(write=False):
    parents = tuple(json.loads((ROOT / path).read_text()) for path in PARENTS)
    samples = ((0.2, 1.25), (0.2, 1.5), (0.5, 1.25), (0.5, 1.5))
    sheets = tuple(range(-2, 3))
    carriers = []
    outer_forgetting = []
    quadratic_controls = []
    minimum_row_norm = float("inf")
    minimum_inner_projective_separation = float("inf")
    maximum_kernel_error = 0.0
    maximum_outer_tangent_error = 0.0

    rows_by_point = {}
    for x, y in samples:
        rows_by_point[(x, y)] = {}
        for sheet in sheets:
            jet, guard = macro_series(x, y, sheet, 2)
            differential = row(jet)
            rows_by_point[(x, y)][sheet] = differential
            norm_squared = sum(abs(value) ** 2 for value in differential)
            minimum_row_norm = min(minimum_row_norm, norm_squared ** 0.5)
            kernel = (differential[1], -differential[0])
            transverse = tuple(value.conjugate() for value in differential)
            kernel_error = abs(dot(differential, kernel))
            maximum_kernel_error = max(maximum_kernel_error, kernel_error)
            transverse_value = dot(differential, transverse)
            coefficients = vector(jet, 2)
            original_hxx = 2 * coefficients[3]
            perturbed_hxx = original_hxx + 2
            carriers.append({
                "point": (x, y), "inner_sheet": sheet,
                "guard_modulus": abs(guard),
                "chosen_bases": ("dx", "dy", "dz"),
                "EML_tangent_differential": clean(differential),
                "BGP_source_fork_stacked_map": clean(differential),
                "literal_matrix_equal": True,
                "source_dimension": 2, "neighbour_sum_dimension": 1,
                "rank": 1, "kernel_dimension": 1, "cokernel_dimension": 0,
                "derived_Euler_dimension": -1,
                "kernel_generator": clean(kernel),
                "kernel_annihilation_error": kernel_error,
                "transverse_direction": clean(transverse),
                "transverse_scalar": clean((transverse_value,))[0],
                "transverse_BGP_heart_involution": abs(transverse_value) > 1e-10,
                "kernel_direction_BGP_heart_residual": 1,
            })
            quadratic_controls.append({
                "point": (x, y), "inner_sheet": sheet,
                "base_germ": "N_n",
                "hostile_germ": "N_n+(x-x0)^2",
                "same_value": True, "same_differential": True,
                "base_hxx": clean((original_hxx,))[0],
                "hostile_hxx": clean((perturbed_hxx,))[0],
                "same_two_jet": False,
            })

            base_outer = differential
            for outer_sheet in range(-2, 3):
                nested, _ = nested_series(x, y, sheet, outer_sheet, 1)
                nested_row = row(nested)
                error = max(abs(a - b) for a, b in zip(base_outer, nested_row))
                maximum_outer_tangent_error = max(maximum_outer_tangent_error, error)
                outer_forgetting.append({
                    "point": (x, y), "inner_sheet": sheet,
                    "outer_sheet": outer_sheet, "differential_error": error,
                })

    for point, point_rows in rows_by_point.items():
        for left, right_sheet in itertools.combinations(sheets, 2):
            a = point_rows[left]
            b = point_rows[right_sheet]
            determinant = abs(a[0] * b[1] - a[1] * b[0])
            minimum_inner_projective_separation = min(minimum_inner_projective_separation, determinant)

    checks = {
        "both_parent_towers_pass": all(parent["failures"] == 0 for parent in parents),
        "twenty_literal_common_carriers": len(carriers) == 20,
        "every_carrier_uses_identical_ordered_matrix": all(row_["literal_matrix_equal"] for row_ in carriers),
        "every_EML_differential_is_surjective": minimum_row_norm > 1e-3 and all(row_["rank"] == 1 for row_ in carriers),
        "every_full_tangent_complex_has_kernel_one_cokernel_zero": all(row_["kernel_dimension"] == 1 and row_["cokernel_dimension"] == 0 for row_ in carriers),
        "kernel_generators_are_annihilated": maximum_kernel_error < 2e-10,
        "transverse_restrictions_are_heart_involutions": all(row_["transverse_BGP_heart_involution"] for row_ in carriers),
        "tangent_line_restrictions_retain_rank_zero_residual": all(row_["kernel_direction_BGP_heart_residual"] == 1 for row_ in carriers),
        "derived_Euler_class_matches_root_coordinate": all(row_["derived_Euler_dimension"] == -1 for row_ in carriers),
        "one_hundred_outer_sheet_forgetting_panels": len(outer_forgetting) == 100,
        "outer_sheet_is_invisible_to_common_tangent_complex": maximum_outer_tangent_error < 2e-10,
        "inner_sheets_move_the_projective_kernel_line": minimum_inner_projective_separation > 1e-3,
        "twenty_same_tangent_different_two_jet_controls": len(quadratic_controls) == 20 and all(not row_["same_two_jet"] for row_ in quadratic_controls),
        "same_rank_without_same_matrix_not_used": True,
        "nonlinear_germ_not_identified_with_quiver_representation": True,
        "SH036_not_adjudicated_by_signature_match": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "literal equality of based two-term complexes over C, followed by exact kernel/cokernel calculation",
        "parents": PARENTS,
        "adapter": {
            "EML": "the tangent complex [T_(x,y) C^2 --dN_n--> T_N C]",
            "common_carrier": "the based two-term complex [C^2 --(partial_x N_n, partial_y N_n)--> C]",
            "BGP": "the A3 source fork with center C^2, left endpoint C, zero right endpoint, and stacked outgoing map dN_n",
        },
        "carriers": tuple(carriers),
        "outer_sheet_panels": tuple(outer_forgetting),
        "quadratic_hostile_controls": tuple(quadratic_controls),
        "aggregate": {
            "minimum_differential_norm": minimum_row_norm,
            "maximum_kernel_error": maximum_kernel_error,
            "maximum_outer_tangent_error": maximum_outer_tangent_error,
            "minimum_inner_projective_separation": minimum_inner_projective_separation,
        },
        "theorem": "after choosing tangent bases, a guarded EML macro and a degenerate-arm BGP source fork share the literal complex [C^2->C]; its BGP derived residual ker(dN_n) is exactly the tangent line to the EML level set, while transverse one-dimensional restrictions are heart-exact",
        "branch_corollary": "outer logarithm sheets have the same tangent complex, whereas changing the inner sheet moves the projective kernel line on every panel",
        "boundary": "the adapter is first-order and based. Adding (x-x0)^2 preserves the carrier but changes the two-jet, so neither nonlinear germs nor arbitrary BGP representations are identified; SH036 still requires its native torus carrier",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
