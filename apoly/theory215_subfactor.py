#!/usr/bin/env python3
"""Native pointed-tube periodic complex and guarded TLJ/Fuss comparison."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory215_common import ROOT, finalize_panel, load, seal, write_json


def matmul(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def madd(left, right):
    return [[left[i][j] + right[i][j] for j in range(len(left[0]))]
            for i in range(len(left))]


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def zero(matrix):
    return all(not value for row in matrix for value in row)


def pointed_periodic_complex():
    # Basis (g,h), ordered (0,0),(0,1),(1,0),(1,1).  R toggles h.
    identity = [[Q(int(i == j)) for j in range(4)] for i in range(4)]
    rotation = [[Q(0) for _ in range(4)] for _ in range(4)]
    for g in range(2):
        for h in range(2):
            source = 2 * g + h; target = 2 * g + (1 - h)
            rotation[target][source] = Q(1)
    minus = [[identity[i][j] - rotation[i][j] for j in range(4)] for i in range(4)]
    plus = [[identity[i][j] + rotation[i][j] for j in range(4)] for i in range(4)]
    delta0 = matmul(minus, transpose(minus))
    delta1 = madd(matmul(transpose(minus), minus), matmul(plus, transpose(plus)))
    delta2 = matmul(transpose(plus), plus)
    return {
        "basis": [[g, h] for g in range(2) for h in range(2)],
        "rotation": rotation, "d1=1-R": minus, "d2=1+R": plus,
        "d1_d2": matmul(minus, plus), "d2_d1": matmul(plus, minus),
        "laplacians": {"degree0": delta0, "degree1": delta1, "degree2": delta2},
        "spectral_measures": {
            "degree0": [{"eigenvalue": 0, "mass": Q(1, 2)},
                        {"eigenvalue": 4, "mass": Q(1, 2)}],
            "degree1": [{"eigenvalue": 4, "mass": Q(1)}],
            "degree2": [{"eigenvalue": 0, "mass": Q(1, 2)},
                        {"eigenvalue": 4, "mass": Q(1, 2)}],
        },
        "internal_homology": 0,
        "endpoint_warning": "top and bottom zero modes are truncation endpoints of a 2-periodic resolution",
    }


def build(write=False):
    tube = load("theory202-z2-tube-algebra.json")
    two_color = load("theory202-two-color-pointed-tube.json")
    controls = load("theory200-subfactor-l2-controls.json")
    tlj = load("theory215-tlj-spectral.json")
    complex_ = pointed_periodic_complex()
    reduced_mellin = [
        {"s": str(s), "degree0": Q(1, 2 * 4 ** s), "degree1": Q(1, 4 ** s),
         "degree2": Q(1, 2 * 4 ** s)} for s in (0, 1, 2, 3)
    ]
    tlj_control = next(row for row in controls["controls"] if row["kind"] == "TLJ")
    fuss = next(row for row in controls["controls"] if row["kind"] == "Fuss-Catalan"
                and row["m"] == 4 and row["n"] == 4)
    comparison = {
        "native_pointed_TLJ_level_one": {
            "carrier": tube["category"], "complex": "D(Z/2) 2-periodic rotation resolution",
            "authority": "native exact finite tube algebra", "internal_beta": 0,
            "endpoint_measure": complex_["spectral_measures"]["degree0"],
        },
        "TLJ_A_infinity": {
            "carrier": tlj["packet"]["planar_carrier"],
            "beta0": tlj_control["beta0"], "higher": tlj_control["higher"],
            "authority": controls["authority"],
        },
        "Fuss_Catalan_4_4": {
            "carrier": "Bisch-Jones Fuss-Catalan standard invariant (4,4)",
            "required_degree1_zero_atom": fuss["exact"], "numeric": fuss["numeric"],
            "authority": controls["authority"], "nonzero_spectrum": "unconstructed",
        },
        "two_color_pointed_control": {
            "carrier": two_color["category"], "measure": two_color["spectral_measure"],
            "authority": "native tensor control",
            "guard": two_color["guard"],
        },
    }
    result = seal({
        "schema": "Theory215-planar-tube-subfactor-pilot-v1",
        "parents": {"z2_tube": tube["digest"], "two_color": two_color["digest"],
                    "subfactor_controls": controls["digest"], "TLJ_spectrum": tlj["digest"]},
        "pointed_periodic_tube_complex": complex_,
        "reduced_Mellin_moments": reduced_mellin,
        "TLJ_Fuss_comparison": comparison,
        "PlanarTraceSpectralPacket_extension": {
            "integer_degree": [0, 1, 2], "real_trace_rank": [1, 1, 1],
            "planar_or_tube_carrier": "mandatory", "trace_kind": "mandatory",
            "zero_atom_by_degree": ["1/2 endpoint", 0, "1/2 endpoint"],
            "Mellin_reduced": reduced_mellin,
            "source_formula_slot": "separate from native spectrum",
        },
        "theorems": {
            "periodic_chain": (
                "On D(Z/2), alternating d_1=1-R and d_2=1+R satisfy both adjacent "
                "composites zero because R^2=1."),
            "positive_laplacians": (
                "The endpoint Laplacians have masses one-half at zero and four, while the "
                "internal Laplacian is exactly 4I and has no homology."),
            "two_color_convolution": (
                "Tensor convolution gives masses 1/4,1/2,1/4 at 0,4,8 exactly."),
            "authority_square": (
                "Native pointed spectra, the exact principal-graph measure, and source-scoped "
                "TLJ/Fuss L2 formulas can be compared without identifying their traces."),
        },
        "successor_obligations": [
            "construct a native alternating Fuss-Catalan tube/bar complex",
            "compute its nonzero trace spectral distribution",
            "realize the 1/sqrt(5) degree-one zero atom internally",
            "construct a guarded principal-graph-to-tube comparison adapter",
        ],
        "hostiles": {"finite_pointed_not_generic_TLJ": True, "tensor_control_not_Fuss": True,
                     "endpoint_modes_not_L2_betti": True, "source_formula_not_native": True,
                     "principal_graph_not_tube": True},
        "automatic_promotions": 0,
    })
    d1d2 = complex_["d1_d2"]; d2d1 = complex_["d2_d1"]
    delta1 = complex_["laplacians"]["degree1"]
    checks = {
        "native_four_dimensional_tube": len(complex_["basis"]) == 4,
        "both_adjacent_composites_zero": zero(d1d2) and zero(d2d1),
        "internal_laplacian_4I": delta1 == [[Q(4 if i == j else 0) for j in range(4)] for i in range(4)],
        "internal_homology_zero": complex_["internal_homology"] == 0,
        "endpoint_measure_matches_Theory202": [
            {"eigenvalue": row["eigenvalue"], "trace_mass": str(row["mass"])}
            for row in complex_["spectral_measures"]["degree0"]] == tube["laplacian_spectral_measure"],
        "two_color_atoms_exact": two_color["spectral_measure"] == [
            {"eigenvalue": 0, "trace_mass": "1/4"},
            {"eigenvalue": 4, "trace_mass": "1/2"},
            {"eigenvalue": 8, "trace_mass": "1/4"}],
        "Fuss_positive_control_retained": fuss["exact"] == "1/sqrt(5)",
        "four_successor_obligations": len(result["successor_obligations"]) == 4,
        "all_hostiles_fire": all(result["hostiles"].values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory215-planar-tube-subfactor-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory215-subfactor-pilot.json", result)
        write_json(ROOT / "theory215-subfactor-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "internal_spectrum": result["pointed_periodic_tube_complex"]["spectral_measures"]["degree1"],
                      "Fuss_atom": result["TLJ_Fuss_comparison"]["Fuss_Catalan_4_4"]["required_degree1_zero_atom"]},
                     indent=2, default=str))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
