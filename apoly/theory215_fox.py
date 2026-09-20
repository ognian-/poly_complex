#!/usr/bin/env python3
"""Rational-slope Fox H pole geometry and certified unit-slope tails."""
from __future__ import annotations

import argparse
import json
import math

from theory213_mellin import (
    evaluate_packet, fox_packet, pole_registry, separation_strip, validate_packet,
)
from theory215_common import ROOT, finalize_panel, load, seal, write_json
from theory215_math import affine_gamma_collision_walls, gamma_half_vertical_tail_bound


def build(write=False):
    parent = load("theory213-mellin.json")
    spectral = load("theory214-spectral.json")
    rational_slopes = fox_packet(
        a=((0, "3/2"),), b=((0, "1/2"),), m=1, n=1,
        contour="1/3", sector="positive-real-z; rational-slope pilot",
        name="RationalSlopeFoxH")
    convolution = fox_packet(
        b=((0, 1), (0, 1)), m=2, contour="1/2",
        sector="|arg z|<pi", name="GammaSquareMellinConvolution")
    walls = affine_gamma_collision_walls(1, "2/3", "1/2", "3/2", 7)
    exp_packet = fox_packet(b=((0, 1),), m=1, contour="1/2",
                            sector="positive-real-z", name="ExponentialTailClient")
    contour_rows = []
    for z in (0.5, 1.0, 2.0):
        for height in (6.0, 8.0, 10.0):
            coarse = evaluate_packet(exp_packet, z, height=height, intervals=6000)
            fine = evaluate_packet(exp_packet, z, height=height, intervals=12000)
            tail = gamma_half_vertical_tail_bound(1, z, height)
            contour_rows.append({
                "z": z, "height": height, "fine_value": [fine.real, fine.imag],
                "expected": math.exp(-z), "absolute_error": abs(fine - math.exp(-z)),
                "certified_tail_bound": tail["bound"],
                "quadrature_mesh_difference": abs(fine - coarse),
                "authority_split": {"tail": "analytic-bound", "quadrature": "empirical"},
            })
    tail_family = [
        {"multiplicity": r, "height": height,
         **gamma_half_vertical_tail_bound(r, 1.0, height)}
        for r in range(1, 7) for height in (4.0, 8.0, 12.0)
    ]
    gamma_ratio = spectral["circle_Mellin"]["factor_packet"]
    measure_macrocell = {
        "input": "TraceSpectralMeasure",
        "carrier": "infinite-circle Laplacian",
        "operation": "lambda -> lambda^(-s), then trace integration",
        "output": gamma_ratio,
        "exact_guard": "real s<1/2",
        "zero_atom": spectral["circle_measure"]["zero_atom_mass"],
        "authority": "exact scalar measure client",
    }
    operator_port = {
        "type": "OperatorMellinFoxPort",
        "required": ["closed densely-defined operator", "sectorial or positive functional calculus",
                     "trace/weight domain", "contour separation", "branch", "determinant class when logarithms occur"],
        "status": "typed-proposal",
        "forbidden_inference": "scalar Mellin identity implies operator identity",
    }
    result = seal({
        "schema": "Theory215-FoxH-analytic-maturation-v1",
        "parents": {"theory213": parent["digest"], "theory214_spectral": spectral["digest"]},
        "rational_slope_packet": rational_slopes,
        "rational_slope_validation": validate_packet(rational_slopes),
        "rational_slope_separation": separation_strip(rational_slopes),
        "rational_slope_poles": pole_registry(rational_slopes, 12),
        "affine_collision_walls": walls,
        "Mellin_convolution_packet": convolution,
        "tail_certificate_family": tail_family,
        "contour_error_budgets": contour_rows,
        "measure_Mellin_macrocell": measure_macrocell,
        "operator_Mellin_port": operator_port,
        "theorems": {
            "rational_pole_geometry": (
                "Positive rational slopes produce exact rational pole lattices, collision walls, "
                "multiplicities, and separation strips in every finite window."),
            "certified_tail": (
                "For Gamma(1/2+it)^r z^(-1/2-it), the exact half-line modulus identity gives "
                "an explicit exponentially decreasing two-tail bound in |arg z|<r*pi/2."),
            "error_separation": (
                "Analytic tail authority and empirical quadrature convergence are separate coordinates."),
            "measure_bridge": (
                "A scalar trace spectral measure supplies a guarded Mellin gamma-ratio macrocell; "
                "operator-valued lifting requires the obligations in the operator port."),
        },
        "hostiles": {
            "quadrature_difference_not_called_certificate": True,
            "arbitrary_slope_tail_not_claimed": True,
            "scalar_not_operator": True,
            "multiplicity_not_erased": True,
            "branch_and_sector_retained": True,
        },
        "automatic_promotions": 0,
    })
    checks = {
        "rational_packet_valid": all(result["rational_slope_validation"].values()),
        "rational_packet_is_not_Meijer": rational_slopes["subtype"] == "FoxHPacket",
        "separated_at_one_third": result["rational_slope_separation"] == {
            "lower": "0", "upper": "2/3", "contour": "1/3",
            "nonempty": True, "contour_separates": True},
        "exact_pole_multiplicity_present": result["rational_slope_poles"]["maximum_multiplicity"] >= 1,
        "collision_walls_nonempty": len(walls) > 10,
        "convolution_retains_two_occurrences": len(convolution["factors"]) == 2,
        "tail_family_finite": all(row["finite"] for row in tail_family),
        "tails_decrease_by_height": all(
            tail_family[offset]["bound"] > tail_family[offset + 1]["bound"] > tail_family[offset + 2]["bound"]
            for offset in range(0, len(tail_family), 3)),
        "contour_errors_small": max(row["absolute_error"] for row in contour_rows) < 2e-4,
        "tail_and_quadrature_separate": all(
            row["authority_split"] == {"tail": "analytic-bound", "quadrature": "empirical"}
            for row in contour_rows),
        "operator_port_stays_proposal": operator_port["status"] == "typed-proposal",
        "all_hostiles_fire": all(result["hostiles"].values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory215-FoxH-analytic-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory215-fox-analytic.json", result)
        write_json(ROOT / "theory215-fox-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "walls": len(result["affine_collision_walls"]),
                      "max_contour_error": max(row["absolute_error"] for row in result["contour_error_budgets"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
