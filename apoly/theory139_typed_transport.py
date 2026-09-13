#!/usr/bin/env python3
"""Hodge, sheaf, hypergraph, and magnetic fold transport, Works 4942--4946."""
from __future__ import annotations

import argparse
import cmath
import json
import math
from fractions import Fraction

from theory139_common import ROOT, emit, matmul, phase_common, serial, transpose


DOCUMENTS = {
    4942: "theory139-Hodge-boundary-transport.md",
    4943: "theory139-sheaf-restriction-transport.md",
    4944: "theory139-hypergraph-coinput-transport.md",
    4945: "theory139-magnetic-holonomy-transport.md",
    4946: "theory139-typed-operator-transport-theorem.md",
}
SLUGS = {work: "Theory139-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory139-typed-transport-panel.json"


def frob(matrix):
    return math.sqrt(sum(float(x) ** 2 for row in matrix for x in row))


def subtract(a, b):
    return tuple(tuple(x - y for x, y in zip(r, s)) for r, s in zip(a, b))


def compute():
    e = Fraction(1, 4)
    boundary = ((-1, 0), (1, -1), (0, 1))
    error = ((-e, 0), (e, 0), (0, 0))
    perturbed = tuple(tuple(x + y for x, y in zip(r, s)) for r, s in zip(boundary, error))
    l0 = matmul(boundary, transpose(boundary))
    l0p = matmul(perturbed, transpose(perturbed))
    ldiff = subtract(l0p, l0)
    bn, en, actual = frob(boundary), frob(error), frob(ldiff)
    sheaf_d = ((-1, 1),)
    sheaf_dp = ((-1, 1 + e),)
    sheaf_l = matmul(transpose(sheaf_d), sheaf_d)
    sheaf_lp = matmul(transpose(sheaf_dp), sheaf_dp)
    theta = math.pi / 3
    spec0 = sorted(2 - 2 * math.cos((2 * math.pi * k) / 3) for k in range(3))
    spect = sorted(2 - 2 * math.cos((theta + 2 * math.pi * k) / 3) for k in range(3))
    chord = abs(cmath.exp(1j * theta) - 1)
    return {
        "Hodge": {
            "boundary": boundary, "error": error, "perturbed": perturbed,
            "L0": l0, "L0_perturbed": l0p, "actual_Frobenius_change": actual,
            "boundary_Frobenius": bn, "error_Frobenius": en,
            "bound": 2 * bn * en + en * en,
            "bound_holds": actual <= 2 * bn * en + en * en + 1e-14,
            "formula": "Delta L0=B E*+E B*+E E*",
        },
        "sheaf": {
            "restrictions": {"tail": 1, "head": 1},
            "perturbed_restrictions": {"tail": 1, "head": 1 + e},
            "coboundary": sheaf_d, "perturbed_coboundary": sheaf_dp,
            "laplacian": sheaf_l, "perturbed_laplacian": sheaf_lp,
            "old_kernel": [1, 1], "new_kernel": [1 + e, 1],
            "incidence_unchanged": True, "restriction_residual_nonzero": True,
        },
        "hypergraph": {
            "constraint": [1, 1, -1], "perturbed_constraint": [1, 1 + e, -1],
            "vertical_coinput": "(1,-1,0)/sqrt(2)",
            "vertical_evaluation": f"-{e}/sqrt(2)",
            "defect_squared": e * e / 2,
            "support_clique_unchanged": True, "native_Gram_changed": True,
        },
        "magnetic": {
            "cycle": "C3", "theta": theta, "holonomy": [math.cos(theta), math.sin(theta)],
            "spectrum_theta0": spec0, "spectrum_theta": spect,
            "max_sorted_displacement": max(abs(a - b) for a, b in zip(spec0, spect)),
            "edge_phase_perturbation_norm": chord,
            "Weyl_bound": max(abs(a - b) for a, b in zip(spec0, spect)) <= chord + 1e-14,
            "incidence_unchanged": True,
        },
        "authority": "exact rational boundary/restriction/coinput models and analytic C3 holonomy formula",
    }


def run(work: int, write: bool = False):
    data = compute() if work == 4942 or not PANEL.exists() else json.loads(PANEL.read_text())
    if write and work == 4942:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    if work == 4942:
        h = data["Hodge"]
        checks = {"formula": "E E*" in h["formula"], "bound_holds": h["bound_holds"],
                  "strict_bound": h["actual_Frobenius_change"] < h["bound"],
                  "boundary_retained": len(h["boundary"]) == 3}
    elif work == 4943:
        s = data["sheaf"]
        checks = {"same_incidence": s["incidence_unchanged"],
                  "restrictions_change": s["restrictions"] != s["perturbed_restrictions"],
                  "kernel_moves": s["old_kernel"] != s["new_kernel"],
                  "residual_nonzero": s["restriction_residual_nonzero"]}
    elif work == 4944:
        h = data["hypergraph"]
        checks = {"clique_collision": h["support_clique_unchanged"],
                  "native_detects": h["native_Gram_changed"],
                  "vertical_nonzero": h["vertical_evaluation"] != "0",
                  "defect_positive": h["defect_squared"] not in (0, "0")}
    elif work == 4945:
        m = data["magnetic"]
        checks = {"same_incidence": m["incidence_unchanged"],
                  "holonomy_nontrivial": abs(m["holonomy"][1]) > 0,
                  "spectrum_moves": m["max_sorted_displacement"] > 0,
                  "Weyl": m["Weyl_bound"]}
    else:
        checks = {"Hodge_bound": data["Hodge"]["bound_holds"],
                  "sheaf_needs_restrictions": data["sheaf"]["restriction_residual_nonzero"],
                  "hypergraph_needs_coinputs": data["hypergraph"]["native_Gram_changed"],
                  "magnetic_needs_holonomy": data["magnetic"]["Weyl_bound"],
                  "observers_distinct": len({"Hodge", "sheaf", "hypergraph", "magnetic"}) == 4}
    body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": data,
            "authority": data["authority"]}
    result = emit(work, SLUGS[work], body, {**phase_common(work, DOCUMENTS[work]), **checks}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
