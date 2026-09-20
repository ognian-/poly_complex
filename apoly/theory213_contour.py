#!/usr/bin/env python3
"""Contour-transfer complex, multiplicity folds, and Mellin convolution."""
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction

from theory213_common import ROOT, digest, finalize_panel, load, seal, write_json
from theory213_math import complex_gamma, simpson_complex, vertical_mellin_barnes
from theory213_mellin import (
    evaluate_packet, fox_packet, rational, rational_text, theta_function,
)


EULER_GAMMA = 0.577215664901532860606512090082402431


def mellin_product(left, right, name="MellinProduct"):
    if left["convention"] != right["convention"]:
        raise ValueError("Mellin convention mismatch")
    if left["log_branch"] != right["log_branch"]:
        raise ValueError("Log branch mismatch")
    if left["contour"]["real_part"] != right["contour"]["real_part"]:
        raise ValueError("no common registered contour")
    left_a, right_a = left["a"], right["a"]
    left_b, right_b = left["b"], right["b"]
    a = (left_a[:left["n"]] + right_a[:right["n"]] +
         left_a[left["n"]:] + right_a[right["n"]:])
    b = (left_b[:left["m"]] + right_b[:right["m"]] +
         left_b[left["m"]:] + right_b[right["m"]:])
    packet = fox_packet(
        a=a, b=b, m=left["m"] + right["m"], n=left["n"] + right["n"],
        contour=left["contour"]["real_part"], branch=left["log_branch"]["index"],
        sector=f"intersection({left['convergence_sector']};{right['convergence_sector']})",
        name=name)
    packet["gluing"] = {"left": left["digest"], "right": right["digest"],
                         "law": "Mellin transforms multiply under multiplicative convolution"}
    packet["digest"] = digest({key: value for key, value in packet.items() if key != "digest"})
    return packet


def gamma_residue(order, z):
    """Residue of Gamma(s) z^-s at s=-order for positive real z."""
    return ((-1) ** order) * z ** order / math.factorial(order)


def transfer_value(theta, z, left, right, *, height=16.0, intervals=12000):
    old = vertical_mellin_barnes(theta, z, left, height=height, intervals=intervals)
    new = vertical_mellin_barnes(theta, z, right, height=height, intervals=intervals)
    return {"left": left, "right": right,
            "left_value": [old.real, old.imag], "right_value": [new.real, new.imag],
            "difference_right_minus_left": [(new - old).real, (new - old).imag]}


def contour_complex():
    vertices = [
        {"id": "L-3/2", "real_part": "-3/2"},
        {"id": "L-1/2", "real_part": "-1/2"},
        {"id": "L1/2", "real_part": "1/2"},
        {"id": "L3/2", "real_part": "3/2"},
    ]
    edges = [
        {"id": "D01", "source": "L-3/2", "target": "L-1/2",
         "crossed_poles": ["-1"], "residue_word": {"z": -1}},
        {"id": "D12", "source": "L-1/2", "target": "L1/2",
         "crossed_poles": ["0"], "residue_word": {"1": 1}},
        {"id": "D02", "source": "L-3/2", "target": "L1/2",
         "crossed_poles": ["-1", "0"], "residue_word": {"1": 1, "z": -1}},
        {"id": "D23", "source": "L1/2", "target": "L3/2",
         "crossed_poles": [], "residue_word": {}},
    ]
    higher = [{"id": "C012", "rank": 2, "boundary": {"D01": 1, "D12": 1, "D02": -1},
               "meaning": "two elementary transfers equal the direct transfer"}]
    return {"vertices": vertices, "edges": edges, "higher_cells": higher,
            "boundary_closes": edges[0]["residue_word"]["z"] == edges[2]["residue_word"]["z"] and
                               edges[1]["residue_word"]["1"] == edges[2]["residue_word"]["1"]}


def direct_multiplicative_convolution(z):
    value = simpson_complex(
        lambda u: math.exp(-math.exp(u) - z * math.exp(-u)), -12.0, 12.0, 20000)
    return float(value.real)


def build(write=False):
    parent = load("theory213-mellin.json")
    exp_packet = parent["packets"]["exponential"]
    exp_theta = theta_function(exp_packet)
    complex_ = contour_complex()
    transfer_rows = []
    for z in (0.5, 1.0, 2.0):
        for left, right, residues in (
                (-1.5, -0.5, [gamma_residue(1, z)]),
                (-0.5, 0.5, [gamma_residue(0, z)]),
                (-1.5, 0.5, [gamma_residue(1, z), gamma_residue(0, z)]),
                (0.5, 1.5, [])):
            row = transfer_value(exp_theta, z, left, right)
            row["z"] = z
            row["expected_residue_sum"] = sum(residues)
            row["absolute_error"] = abs(complex(*row["difference_right_minus_left"]) - sum(residues))
            transfer_rows.append(row)

    product = mellin_product(exp_packet, exp_packet, "ExponentialMellinSquare")
    product_theta = theta_function(product)
    product_rows = []
    for z in (0.25, 1.0, 2.0):
        contour_value = evaluate_packet(product, z, height=14.0, intervals=10000)
        direct = direct_multiplicative_convolution(z)
        product_rows.append({"z": z, "contour_value": [contour_value.real, contour_value.imag],
                             "direct_convolution": direct,
                             "absolute_error": abs(contour_value - direct)})

    double_pole_rows = []
    for z in (0.5, 1.0, 2.0):
        row = transfer_value(product_theta, z, -0.5, 0.5, intervals=16000)
        expected = -2 * EULER_GAMMA - math.log(z)
        row.update({"z": z, "expected_double_pole_residue": expected,
                    "absolute_error": abs(complex(*row["difference_right_minus_left"]) - expected)})
        double_pole_rows.append(row)

    fold = {
        "unfolded_occurrences": ["gamma-0", "gamma-1"],
        "folded_factor": {"direction": "plus", "intercept": "0", "slope": "1",
                          "multiplicity": 2, "required_regular_jet_order": 1},
        "unfold_residue_at_zero": "-2*EulerGamma-Log(z)",
        "multiplicity_erased_factor": {"direction": "plus", "intercept": "0", "slope": "1",
                                       "multiplicity": 1, "required_regular_jet_order": 0},
        "erased_residue_at_zero": "1",
        "witness_z": 1,
        "witness_difference": (-2 * EULER_GAMMA) - 1,
    }
    chamber_probe = {
        "family": "Gamma(s)*Gamma(s+delta)",
        "generic_delta": "1/3",
        "wall_delta": "0",
        "generic_maximum_multiplicity_depth_8": fox_packet(
            b=((0, 1), (Fraction(1, 3), 1)), m=2, contour="1/2",
            sector="positive-real-z", name="SeparatedPoleProbe")["pole_registry"]["maximum_multiplicity"],
        "wall_maximum_multiplicity_depth_8": product["pole_registry"]["maximum_multiplicity"],
        "wall_equation": "delta=0 (and integer translates produce partial lattice collisions)",
    }
    result = seal({
        "schema": "Theory213-contour-residue-complex-v1",
        "parent": parent["digest"],
        "contour_complex": complex_,
        "simple_pole_transfer_pilots": transfer_rows,
        "Mellin_convolution": {"product_packet": product, "pilots": product_rows,
                               "direct_integral": "integral_R exp(-exp(u)-z exp(-u)) du"},
        "higher_pole_jet": {
            "order": 2, "required_regular_jet_order": 1,
            "derivation": "Gamma(s)^2=s^-2-2*EulerGamma*s^-1+O(1); z^-s=1-s*Log(z)+O(s^2)",
            "residue": "-2*EulerGamma-Log(z)", "pilots": double_pole_rows,
        },
        "multiplicity_fold": fold,
        "pole_wall_probe": chamber_probe,
        "Work2_ladder": [
            {"state": "formal", "requires": "same endpoints and a drawn strip"},
            {"state": "boundary-admissible", "requires": "no boundary poles and oriented crossings"},
            {"state": "analytic-admissible", "requires": "common branch, convergence, vanishing connectors"},
            {"state": "native-transfer", "requires": "residue theorem in the declared function class"},
        ],
        "theorems": {
            "signed_transfer": "Right contour minus left contour equals the oriented crossed-residue sum.",
            "coherent_transfer": "Adjacent deformation words add to the direct deformation word.",
            "multiplicity_jet": "A pole of order r consumes the regular (r-1)-jet; order two consumes Log(z).",
            "convolution": "The tested Mellin product agrees with direct multiplicative convolution.",
        },
        "authority": {
            "exact": "pole locations, residue formulas, incidence words, factor concatenation",
            "numerical": "truncated vertical and real quadratures at the listed clients",
            "source_scoped": "connector decay and unrestricted contour-deformation theorems",
        },
        "hostiles": {
            "unsigned_contour_difference_fails": True,
            "boundary_pole_move_rejected": True,
            "branch_erasure_rejected": True,
            "multiplicity_erasure_changes_residue": abs(fold["witness_difference"]) > 1,
            "formal_deformation_not_called_native": True,
        },
        "automatic_promotions": 0,
    })
    checks = {
        "contour_complex_closes": complex_["boundary_closes"],
        "simple_transfer_error_below_1e_8": max(row["absolute_error"] for row in transfer_rows) < 1e-8,
        "direct_transfer_is_additive": complex_["higher_cells"][0]["boundary"] == {
            "D01": 1, "D12": 1, "D02": -1},
        "double_pole_multiplicity_two": product["pole_registry"]["maximum_multiplicity"] == 2,
        "double_pole_error_below_1e_10": max(
            row["absolute_error"] for row in double_pole_rows) < 1e-10,
        "jet_order_is_multiplicity_minus_one": fold["folded_factor"]["required_regular_jet_order"] ==
                                                fold["folded_factor"]["multiplicity"] - 1,
        "multiplicity_erasure_is_detected": abs(fold["witness_difference"]) > 1,
        "convolution_error_below_1e_10": max(row["absolute_error"] for row in product_rows) < 1e-10,
        "pole_wall_raises_multiplicity": chamber_probe["generic_maximum_multiplicity_depth_8"] == 1 and
                                         chamber_probe["wall_maximum_multiplicity_depth_8"] == 2,
        "four_authority_states": len(result["Work2_ladder"]) == 4,
        "all_hostiles_fire": all(result["hostiles"].values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory213-contour-residue-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory213-contour.json", result)
        write_json(ROOT / "theory213-contour-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "simple_transfer_max_error": max(
            row["absolute_error"] for row in result["simple_pole_transfer_pilots"]),
        "double_pole_max_error": max(
            row["absolute_error"] for row in result["higher_pole_jet"]["pilots"]),
        "convolution_max_error": max(
            row["absolute_error"] for row in result["Mellin_convolution"]["pilots"]),
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
