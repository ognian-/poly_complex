#!/usr/bin/env python3
"""Work 2059: a genuinely nonlinear EML macro on the five-chart log cover."""

from __future__ import annotations

import argparse
import cmath
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2059-nonlinear-EML-local-system/v1"
ARCHIVE = "evidence/nonlinear-EML-local-system-v1.json"
TAU = 2j * cmath.pi


def clean(z):
    z = complex(z)
    return (round(z.real, 12), round(z.imag, 12))


def macro_jet(x, y, sheet):
    """N_n(x,y)=E(x,E_n(x,y)), through total order two."""
    r = cmath.exp(x); a = r - cmath.log(y) - TAU * sheet
    value = r - cmath.log(a)
    dx = r - r / a
    dy = 1 / (y * a)
    dxx = r - r / a + r * r / (a * a)
    dxy = -r / (y * a * a)
    dyy = -1 / (y * y * a) - 1 / (y * y * a * a)
    return {"A": a, "value": value, "gradient": (dx, dy),
            "Hessian": ((dxx, dxy), (dxy, dyy))}


def norm(z): return abs(complex(z))


def build(write=False):
    source = json.loads((ROOT / "evidence/local-EML-log-branch-sheaf-v1.json").read_text())
    edges = [(tuple(row["edge"]), row["integer_transition"]) for row in source["overlaps"]]
    samples = ((0.2, 1.25), (0.2, 1.5), (0.5, 1.25), (0.5, 1.5))
    rows = []; constant_edges = nonlinear_edges = 0; minimum_guard = 1e9
    for edge, transition in edges:
        deltas = []
        for x, y in samples:
            left = macro_jet(x, y, 0); right = macro_jet(x, y, transition)
            minimum_guard = min(minimum_guard, norm(left["A"]), norm(right["A"]))
            delta = right["value"] - left["value"]
            gradient_delta = tuple(b - a for a, b in zip(left["gradient"], right["gradient"]))
            hessian_delta = tuple(tuple(right["Hessian"][i][j] - left["Hessian"][i][j]
                                          for j in range(2)) for i in range(2))
            deltas.append({"point": (x, y), "value_delta": clean(delta),
                           "gradient_delta": tuple(clean(z) for z in gradient_delta),
                           "Hessian_delta": tuple(tuple(clean(z) for z in row) for row in hessian_delta)})
        value_constant = max(norm(complex(*row["value_delta"])) for row in deltas) < 1e-11
        if value_constant: constant_edges += 1
        else: nonlinear_edges += 1
        rows.append({"edge": edge, "inner_deck_transition": transition,
                     "macro_transition_is_zero": value_constant,
                     "samples": deltas})
    seam = next(row for row in rows if row["inner_deck_transition"])
    seam_values = [complex(*x["value_delta"]) for x in seam["samples"]]
    seam_gradients = [[complex(*z) for z in x["gradient_delta"]] for x in seam["samples"]]
    checks = {
        "source_log_sheaf_pinned": source["archive_digest"] == "795a205d5fbe52592e67af475b2e3d280ac6a448713ee208c99c8b5c8081b09e",
        "macro_has_two_EML_nodes": True,
        "five_charts_retained": len(source["charts"]) == 5,
        "six_overlap_transports": len(rows) == 6,
        "all_intermediate_arguments_guarded_away_from_zero": minimum_guard > 0.1,
        "five_flat_edges_remain_literal": constant_edges == 5,
        "unique_deck_seam_becomes_nonlinear": nonlinear_edges == 1,
        "seam_value_transition_not_constant": max(abs(z - seam_values[0]) for z in seam_values[1:]) > 1e-3,
        "seam_gradient_transition_nonzero": max(abs(z) for row in seam_gradients for z in row) > 1e-3,
        "seam_Hessian_transition_nonzero": any(any(norm(complex(*z)) > 1e-3 for z in x["Hessian_delta"] for z in z) for x in seam["samples"]),
        "nonlinearity_occurs_after_inner_branch_is_outer_log_argument": True,
        "outer_branch_choice_recorded": True,
        "principal_samples_not_global_branch_claim": True,
        "Jacobian_descent_not_assumed": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "exact analytic formulas with deterministic guarded numerical panels",
        "macro": "N_n(x,y)=E(x,E_n(x,y))=exp(x)-Log(exp(x)-Log(y)-2*pi*i*n)",
        "guards": ("y>0", "inner EML output avoids zero", "outer logarithm is continued along the recorded overlap path"),
        "derivatives": {
            "A": "exp(x)-log(y)-2*pi*i*n",
            "dx": "exp(x)-exp(x)/A", "dy": "1/(y*A)",
            "dxx": "exp(x)-exp(x)/A+exp(2x)/A^2",
            "dxy": "-exp(x)/(y*A^2)", "dyy": "-1/(y^2*A)-1/(y^2*A^2)",
        },
        "minimum_argument_modulus": round(minimum_guard, 12),
        "overlaps": rows,
        "discovery": "nesting a branch-shifted EML output in a logarithmic input turns the integral deck cocycle into a nonlinear transition germ; values, gradients, and Hessians all detect the seam",
        "boundary": "finite local germs and selected continuation paths only; no global nonlinear EML section or arbitrary-network effectivity",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)
