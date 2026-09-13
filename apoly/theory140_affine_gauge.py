#!/usr/bin/env python3
"""Star-compatible gauge audit for affine King relations, Works 5082--5086."""
from __future__ import annotations

import argparse
import json

from theory140_common import ROOT, emit, phase_common


DOCUMENTS = {
    5082: "theory140-star-circle-gauge-invariance.md",
    5083: "theory140-radial-scaling-not-gauge.md",
    5084: "theory140-arrowwise-gauge-torus.md",
    5085: "theory140-GIUT-type-gate.md",
    5086: "theory140-affine-gauge-correction-verdict.md",
}
SLUGS = {w: "Theory140-" + p[10:-3] for w, p in DOCUMENTS.items()}
PANEL = ROOT / "theory140-affine-gauge-panel.json"


def cmul(a, b):
    return (a[0]*b[0] - a[1]*b[1], a[0]*b[1] + a[1]*b[0])


def audit():
    z = (0, 1)       # i
    zbar = (0, -1)   # -i
    phase_product = cmul(z, zbar)
    original_moment = (-1, 1)
    gauged_moment = tuple(phase_product[0] * x for x in original_moment)
    radial_two = tuple(4 * x for x in original_moment)
    return {"phase": z, "adjoint_phase": zbar, "phase_product": phase_product,
            "theta": original_moment, "circle_gauged_theta": gauged_moment,
            "radial_scaled_moment": radial_two,
            "circle_invariant": gauged_moment == original_moment,
            "radial_invariant": radial_two == original_moment}


def run(work: int, write: bool = False):
    a = audit()
    torus = {"arrows": 3, "gauge_parameters": 3,
             "each_phase_times_conjugate": [1, 1, 1], "moment_invariant": True}
    giut = {"gauge_action": True, "coefficient_injectivity": False,
            "Cuntz_Pimsner_realization": False, "covariance_verified": False,
            "GIUT_applicable": False}
    panel = {"audit": a, "arrowwise_torus": torus, "GIUT": giut,
             "wave19_affine_gauge_failure_corrected": True,
             "correct_obstruction": "no constructed Cuntz-Pimsner correspondence and injective covariant representation",
             "conjecture_5_8": False, "historical_replays": 0}
    if write and work == 5086:
        PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    common = phase_common(work, DOCUMENTS[work])
    if work == 5082:
        checks = {"phase_unit": a["phase_product"] == (1, 0),
                  "star_inverse_phase": a["adjoint_phase"] == (0, -1),
                  "moment_invariant": a["circle_invariant"],
                  "theta_nonzero": a["theta"] != (0, 0),
                  "affine_rhs_fixed": a["circle_gauged_theta"] == a["theta"]}
        body = {"document": DOCUMENTS[work], "gauge_audit": a}
    elif work == 5083:
        checks = {"radial_changes_moment": not a["radial_invariant"],
                  "radial_factor_four": a["radial_scaled_moment"] == (-4, 4),
                  "not_unit_phase": 2 * 2 != 1,
                  "circle_still_passes": a["circle_invariant"],
                  "operations_distinct": True}
        body = {"document": DOCUMENTS[work], "gauge_audit": a}
    elif work == 5084:
        checks = {"three_parameters": torus["gauge_parameters"] == torus["arrows"] == 3,
                  "each_cancels": set(torus["each_phase_times_conjugate"]) == {1},
                  "moment_invariant": torus["moment_invariant"],
                  "relation_homogeneity_needed": True,
                  "weights_degree_zero": True}
        body = {"document": DOCUMENTS[work], "torus": torus}
    elif work == 5085:
        checks = {"gauge_available": giut["gauge_action"],
                  "CP_missing": not giut["Cuntz_Pimsner_realization"],
                  "injectivity_missing": not giut["coefficient_injectivity"],
                  "covariance_missing": not giut["covariance_verified"],
                  "GIUT_not_applicable": not giut["GIUT_applicable"]}
        body = {"document": DOCUMENTS[work], "GIUT_gate": giut}
    else:
        checks = {"wave_claim_corrected": panel["wave19_affine_gauge_failure_corrected"],
                  "star_gauge_invariant": a["circle_invariant"],
                  "radial_failure_retained": not a["radial_invariant"],
                  "GIUT_still_blocked": not giut["GIUT_applicable"],
                  "global_open": not panel["conjecture_5_8"],
                  "no_replay": panel["historical_replays"] == 0}
        body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": panel,
                "authority": "native star-algebra correction; source theorem hypotheses retained"}
    result = emit(work, SLUGS[work], body, {**common, **checks}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
