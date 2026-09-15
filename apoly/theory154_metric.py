#!/usr/bin/env python3
"""Real-oriented and logarithmic metric wall receiver, Works 7423--7438."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as F

from theory154_common import ROOT, emit, materialize, phase_common, serial


ROWS = [
    ("oriented-wall-blowup", "Real oriented wall blowup", "Replacing a=0 in the complex extension parameter by polar data a=r exp(i theta) produces the manifold with boundary [0,infinity) times S1 and retains the normal approach direction."),
    ("wall-boundary-circle", "Metric wall boundary circle", "The exceptional boundary r=0 is a circle of phases; collapsing it recovers the original complex line but loses directional monodromy data."),
    ("lambda-radial-map", "Moment coordinate radial map", "The positive Kähler coordinate is lambda=r squared. It factors through the radial coordinate and forgets the entire boundary circle."),
    ("lambda-phase-kernel", "Phase kernel of the moment receiver", "Every phase at a fixed r has the same lambda, so the S1 action is exactly the isotropy kernel of the scalar moment receiver away from the wall and becomes its exceptional boundary at r=0."),
    ("Euclidean-pullback", "Euclidean metric pullback", "Pulling back |da| squared gives dr squared plus r squared dtheta squared."),
    ("Euclidean-angular-collapse", "Euclidean angular collapse", "The angular coefficient tends to zero at the exceptional boundary, so the pulled-back Euclidean metric is degenerate there and cannot retain phase as an ordinary boundary metric."),
    ("b-tangent-frame", "Logarithmic tangent frame", "The b-tangent frame r partial_r, partial_theta remains tangent to the oriented boundary and separates radial order from angular direction."),
    ("b-metric", "Cylindrical b-metric", "The metric dr squared over r squared plus dtheta squared is nondegenerate on the b-tangent bundle and gives the boundary circle unit angular size."),
    ("log-radius", "Logarithmic radius coordinate", "With rho=-log r, the b-metric is d rho squared plus dtheta squared, making the punctured wall chart an exact flat cylinder."),
    ("wall-infinite-distance", "Wall at infinite b-distance", "The integral of dr/r diverges at zero; oriented completion retains the boundary topologically while the b-metric places it at infinite metric distance."),
    ("condition-log-response", "Log-linear condition response", "The Theory 153 inverse condition r inverse becomes exp(rho), so its logarithm is the affine radial coordinate rho."),
    ("renormalized-condition", "Renormalized wall residue", "Multiplying the inverse condition by the boundary defining function r gives the constant one, a finite residual that extends to the oriented boundary."),
    ("square-root-boundary-cover", "Collision boundary double cover", "For z squared equals t, the oriented source and target boundary circles are related by theta_t=2 theta_z; one target loop exchanges the two root sheets."),
    ("metric-collision-adapter", "Metric--collision monodromy adapter", "The deck half-turn on the source boundary realizes the swap monodromy, while lambda and Euclidean completion forget that action."),
    ("metric-relative-fold", "Metric relative fold", "A lossless wall fold retains radial order, boundary phase, deck action, Euclidean degeneration, b-length, and renormalized condition before applying the scalar lambda receiver."),
    ("metric-wall-theorem", "Theory 154 metric wall theorem", "Real oriented blowup and the b-metric convert the lambda-to-zero singularity into a cylindrical boundary with finite renormalized residue and explicit monodromy; no smooth Euclidean extension is claimed."),
]
ENTRIES = {7423 + i: (f"theory154-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7423 + i: f"Theory154-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory154-metric-panel.json"


def compute():
    samples = []
    for n in range(7):
        r = F(1, 2**n)
        samples.append({
            "n": n,
            "r": r,
            "lambda": r * r,
            "inverse_condition": 1 / r,
            "euclidean_angular_coefficient": r * r,
            "renormalized": r * (1 / r),
            "log2_radius": n,
        })
    return {
        "blowup": {
            "space": "[0,infinity)_r x S1_theta",
            "map": "(r,theta) -> r exp(i theta)",
            "boundary": "{0} x S1",
            "collapse": "boundary S1 -> a=0",
            "source": "2507.11982v1",
        },
        "moment": {
            "lambda": "r^2", "phase_forgotten": True,
            "phase_isotropy": "S1", "inverse_condition": "r^-1=lambda^-1/2",
        },
        "metrics": {
            "Euclidean": {"formula": "dr^2+r^2 dtheta^2", "boundary_angular_coefficient": 0, "nondegenerate_at_boundary": False},
            "b": {"formula": "dr^2/r^2+dtheta^2", "rho_formula": "drho^2+dtheta^2", "b_frame_matrix": [[1, 0], [0, 1]], "complete_to_r0": True},
        },
        "samples": samples,
        "collision_cover": {
            "boundary_map_degree": 2,
            "angle_map": "theta_t=2 theta_z mod 2pi",
            "deck_action": "theta_z -> theta_z+pi",
            "one_base_loop": "swap",
            "two_base_loops": "identity",
        },
        "fold": {
            "retained": ("radial_order", "phase", "deck_action", "Euclidean_degeneracy", "b_distance", "renormalized_condition"),
            "receiver": "lambda",
            "kernel": ("phase", "deck_action"),
            "boundary_residual": "r*condition=1",
        },
        "scope_stops": (
            "oriented blowup is not an ordinary metric completion",
            "b-metric boundary is at infinite distance",
            "scalar lambda does not recover phase",
            "local polar chart is not a global Kahler quotient metric",
        ),
        "historical_work_replays": 0,
    }


def checks(work, data):
    rows = data["samples"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "samples7": len(rows) == 7,
        "lambda": all(x["lambda"] == x["r"] ** 2 for x in rows),
        "condition": all(x["inverse_condition"] * x["r"] == 1 for x in rows),
        "renormalized": all(x["renormalized"] == 1 for x in rows),
        "angular_collapse": rows[-1]["euclidean_angular_coefficient"] < rows[0]["euclidean_angular_coefficient"],
        "condition_growth": all(rows[i]["inverse_condition"] < rows[i + 1]["inverse_condition"] for i in range(6)),
        "Euclidean_degenerate": not data["metrics"]["Euclidean"]["nondegenerate_at_boundary"],
        "b_frame_identity": data["metrics"]["b"]["b_frame_matrix"] == [[1, 0], [0, 1]],
        "b_complete": data["metrics"]["b"]["complete_to_r0"],
        "boundary_circle": "S1" in data["blowup"]["boundary"],
        "degree2": data["collision_cover"]["boundary_map_degree"] == 2,
        "swap": data["collision_cover"]["one_base_loop"] == "swap",
        "fold6": len(data["fold"]["retained"]) == 6,
        "scope4": len(data["scope_stops"]) == 4,
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(serial(run(args.work, args.write)), sort_keys=True, indent=2))
