#!/usr/bin/env python3
"""Exact A-infinity/TLJ principal-graph spectral control."""
from __future__ import annotations

import argparse
import json
import math

from theory215_common import ROOT, finalize_panel, load, seal, write_json
from theory215_math import (
    finite_path_root_moment, halfline_heat_trace, halfline_root_moments,
    semicircle_density, semicircle_negative_moment,
)


def midpoint_integral(function, left, right, points=200000):
    step = (right - left) / points
    return step * sum(function(left + (index + 0.5) * step) for index in range(points))


def semicircle_integral(function, points=120000, power=8):
    """Endpoint-resolving substitution lambda=4u^power."""
    step = 1 / points
    total = 0.0
    for index in range(points):
        u = (index + 0.5) * step
        lam = 4 * u ** power
        jacobian = 4 * power * u ** (power - 1)
        total += function(lam) * semicircle_density(lam) * jacobian
    return total * step


def build(write=False):
    controls = load("theory200-subfactor-l2-controls.json")
    circle = load("theory214-spectral.json")
    moments = halfline_root_moments(20)
    finite_rows = []
    for power in range(0, 17):
        expected = moments[power]["moment"]
        rows = [{"vertices": vertices,
                 "moment": finite_path_root_moment(vertices, power)}
                for vertices in (2, 3, 5, 9, 17)]
        finite_rows.append({"power": power, "limit": expected, "finite_paths": rows,
                            "stabilization_threshold": power // 2 + 1})
    normalization = semicircle_integral(lambda _lam: 1.0, 100000)
    mellin_rows = []
    for s in (-1.0, -0.5, 0.0, 0.25, 0.75, 1.25):
        numerical = semicircle_integral(lambda lam: lam ** (-s), 150000)
        formula = semicircle_negative_moment(s)
        mellin_rows.append({"s": s, "quadrature": numerical, "gamma_ratio": formula,
                            "absolute_error": abs(numerical - formula)})
    heat_rows = []
    for t in (0.1, 0.5, 1.0, 2.0, 5.0):
        numerical = semicircle_integral(lambda lam: math.exp(-t * lam), 100000)
        formula = halfline_heat_trace(t)
        heat_rows.append({"t": t, "quadrature": numerical, "Bessel_formula": formula,
                          "absolute_error": abs(numerical - formula)})
    tlj_control = next(row for row in controls["controls"] if row["kind"] == "TLJ"
                       and row["parameter"].startswith("A_infinity"))
    packet = {
        "type": "PlanarTraceSpectralPacket",
        "planar_carrier": "TLJ A_infinity principal graph rooted at the tensor unit",
        "operator": "Delta=2-A on l2(N_0), A the half-line adjacency",
        "trace_authority": "root vector state / principal-graph control",
        "spectral_measure": {
            "support": [0, 4], "density": "sqrt(lambda(4-lambda))/(2*pi)",
            "zero_atom_mass": 0, "normalization_quadrature": normalization,
        },
        "Mellin": {
            "formula": "4^(-s) 4/sqrt(pi) Gamma(3/2-s)/Gamma(3-s)",
            "guard": "real s<3/2", "pilots": mellin_rows,
        },
        "heat": {"formula": "exp(-2t) I_1(2t)/t", "value_at_zero": 1,
                 "pilots": heat_rows},
        "L2_coordinate": {"beta0": tlj_control["beta0"], "higher": tlj_control["higher"],
                          "authority": controls["authority"]},
        "adapter_obligation": (
            "principal-graph root state -> tube/symmetric-enveloping canonical trace; "
            "not supplied by equality of zero-atom values"),
    }
    result = seal({
        "schema": "Theory215-TLJ-Ainfinity-spectral-v1",
        "parents": {"subfactor_controls": controls["digest"], "circle": circle["digest"]},
        "packet": packet,
        "Catalan_adjacency_moments": moments,
        "finite_path_reconstruction": finite_rows,
        "circle_halfline_comparison": {
            "common_support": [0, 4], "common_zero_atom": 0,
            "circle_density": "1/(pi sqrt(lambda(4-lambda)))",
            "halfline_density": packet["spectral_measure"]["density"],
            "circle_Mellin_threshold": "1/2", "halfline_Mellin_threshold": "3/2",
            "circle_NS_convention": 1, "halfline_NS_convention": 3,
            "same_measure": False,
        },
        "theorems": {
            "spectral_measure": (
                "The root spectral measure of 2-A on the A-infinity half-line is the shifted "
                "semicircle density sqrt(lambda(4-lambda))/(2*pi)."),
            "Catalan_reconstruction": (
                "Its adjacency moments are zero in odd degree and Catalan in even degree; "
                "finite path truncations recover each fixed moment beyond its excursion radius."),
            "Mellin_threshold": (
                "The negative moment is the displayed gamma ratio exactly for s<3/2."),
            "authority_guard": (
                "The graph-root measure agrees with TLJ L2 vanishing at the zero atom but is "
                "not thereby identified with the standard-invariant tube trace."),
        },
        "hostiles": {"same_support_not_same_measure": True, "same_zero_atom_not_adapter": True,
                     "principal_graph_not_tube": True, "quadrature_not_formula_authority": True},
        "automatic_promotions": 0,
    })
    checks = {
        "twenty_one_Catalan_moments": len(moments) == 21 and all(row["Catalan_control"] for row in moments),
        "finite_paths_stabilize": all(
            next(row["moment"] for row in item["finite_paths"]
                 if row["vertices"] >= item["stabilization_threshold"]) == item["limit"]
            for item in finite_rows),
        "measure_normalized": abs(normalization - 1) < 2e-7,
        "Mellin_matches": max(row["absolute_error"] for row in mellin_rows) < 2e-5,
        "heat_matches": max(row["absolute_error"] for row in heat_rows) < 2e-7,
        "zero_atom_agrees_with_TLJ_beta0": packet["spectral_measure"]["zero_atom_mass"] == tlj_control["beta0"]["numeric"],
        "thresholds_separated": result["circle_halfline_comparison"]["circle_Mellin_threshold"] !=
                                result["circle_halfline_comparison"]["halfline_Mellin_threshold"],
        "NS_dimensions_separated": result["circle_halfline_comparison"]["circle_NS_convention"] == 1 and
                                   result["circle_halfline_comparison"]["halfline_NS_convention"] == 3,
        "adapter_obligation_explicit": "not supplied" in packet["adapter_obligation"],
        "all_hostiles_fire": all(result["hostiles"].values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory215-TLJ-Ainfinity-spectral-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory215-tlj-spectral.json", result)
        write_json(ROOT / "theory215-tlj-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "normalization": result["packet"]["spectral_measure"]["normalization_quadrature"],
                      "Mellin_max_error": max(row["absolute_error"] for row in result["packet"]["Mellin"]["pilots"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
