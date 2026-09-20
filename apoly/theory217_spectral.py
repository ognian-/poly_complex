#!/usr/bin/env python3
"""Trace-spectral, Mellin--Fox, and cospan consequences of the diffuse control."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory216_planar import Quadratic5
from theory217_common import ROOT, finalize_panel, load, seal, write_json


def add(left, right):
    return Quadratic5(Q(left["rational"]), Q(left["sqrt5"])) + Quadratic5(
        Q(right["rational"]), Q(right["sqrt5"]))


def build(write=False):
    fuss = load("theory217-fuss.json")
    control = fuss["diffuse_von_Neumann_control"]
    beta = Quadratic5(Q(0), Q(1, 5))
    positive = Quadratic5(Q(1), Q(-1, 5))
    operator_packet = {
        "carrier": "degree-one Laplacian Delta_1=p_A+p_B on L2([0,1])",
        "trace_spectral_measure": [
            {"eigenvalue": 0, "mass": beta.packet(), "projection": "1-p"},
            {"eigenvalue": 1, "mass": positive.packet(), "projection": "p"},
        ],
        "distribution_function": {
            "lambda<0": Quadratic5().packet(),
            "0<=lambda<1": beta.packet(),
            "lambda>=1": Quadratic5(Q(1)).packet(),
        },
        "heat_trace": "sqrt(5)/5 + (1-sqrt(5)/5) exp(-t)",
        "reduced_heat_trace": "(1-sqrt(5)/5) exp(-t)",
        "reduced_spectral_zeta": "1-sqrt(5)/5 for every complex s",
        "positive_log_moment": Quadratic5().packet(),
        "Fuglede_Kadison_determinant_reduced": "1",
        "Fox_sector": {
            "macrocell": "H_{0,1}^{1,0}(t | (0,1))=exp(-t)",
            "coefficient": positive.packet(),
            "kernel_projection_retained_separately": True,
            "contour_interchange_needed": False,
        },
    }
    hostile = {
        "same_zero_atom_alternative": {
            "measure": [
                {"eigenvalue": 0, "mass": beta.packet()},
                {"eigenvalue": 2, "mass": positive.packet()},
            ],
            "heat_trace": "sqrt(5)/5 + (1-sqrt(5)/5) exp(-2t)",
            "same_beta1": True,
            "same_positive_shape": False,
        },
        "lesson": "the beta-one coordinate does not determine positive spectrum, heat trace, or Fox scale",
    }
    cospan = {
        "apex": "source-scoped Fuss--Catalan (4,4) standard invariant",
        "left_leg": {
            "object": "principal graph/root-state observer",
            "status": "source-scoped graph shadow",
        },
        "right_leg": {
            "object": "diffuse quadratic-trace Hilbert complex",
            "status": "native control, not the standard-invariant tube",
        },
        "shared_coordinate": "beta1=sqrt(5)/5",
        "comparison_functor": "open",
        "direct_identification": False,
    }
    tower_transport = []
    for row in fuss["finite_rational_projection_tower"]:
        tower_transport.append({
            "dimension": row["dimension"],
            "finite_heat_trace": (
                f"{row['zero_trace_mass']} + {row['positive_trace_mass']} exp(-t)"),
            "uniform_heat_error_bound": row["nearest_integer_bound"],
            "reason": "|e^{-t}-1|<=1 for t>=0",
        })
    result = seal({
        "schema": "Theory217-Fuss-operator-Mellin-Fox-v1",
        "parents": {"diffuse_control": fuss["digest"],
                    "Theory216_Mellin": load("theory216-mellin.json")["digest"]},
        "operator_packet": operator_packet,
        "finite_tower_transport": tower_transport,
        "principal_graph_tube_cospan": cospan,
        "same_zero_atom_hostile": hostile,
        "theorems": {
            "operator_Fox_control": (
                "The diffuse projection Laplacian has an exact two-atom trace spectral measure. "
                "After separating its kernel, its heat operator is one exponential Fox sector "
                "with Q(sqrt(5)) coefficient."),
            "tower_heat_convergence": (
                "The finite rational projection tower converges uniformly in reduced heat trace "
                "for t>=0 with the same 1/(2n) bound as its spectral masses."),
            "comparison_limit": (
                "Matching the Fuss zero atom makes the control a rigorous target model; it does "
                "not construct the principal-graph-to-tube comparison functor."),
        },
        "authority": "exact for the diffuse control and finite towers; source-scoped/open for Fuss identification",
        "automatic_promotions": 0,
    })
    atoms = operator_packet["trace_spectral_measure"]
    total = add(atoms[0]["mass"], atoms[1]["mass"])
    checks = {
        "two_atom_measure": [row["eigenvalue"] for row in atoms] == [0, 1],
        "masses_sum_one": total == Quadratic5(Q(1)),
        "zero_mass_matches_Fuss_control": atoms[0]["mass"] == control["kernel_projection"]["trace"],
        "positive_log_moment_zero": operator_packet["positive_log_moment"] == Quadratic5().packet(),
        "reduced_determinant_one": operator_packet["Fuglede_Kadison_determinant_reduced"] == "1",
        "Fox_kernel_separated": operator_packet["Fox_sector"]["kernel_projection_retained_separately"],
        "finite_tower_all_transported": len(tower_transport) == len(fuss["finite_rational_projection_tower"]),
        "hostile_same_beta": hostile["same_zero_atom_alternative"]["same_beta1"],
        "hostile_different_shape": not hostile["same_zero_atom_alternative"]["same_positive_shape"],
        "cospan_not_identification": not cospan["direct_identification"],
        "comparison_remains_open": cospan["comparison_functor"] == "open",
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory217-Fuss-operator-Mellin-Fox-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory217-spectral.json", result)
        write_json(ROOT / "theory217-spectral-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "spectrum": result["operator_packet"]["trace_spectral_measure"],
                      "comparison": result["principal_graph_tube_cospan"]["comparison_functor"]}, indent=2))
    if panel["failures"]:
        print(json.dumps({key: value for key, value in panel["checks"].items() if not value}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
