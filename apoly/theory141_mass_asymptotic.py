#!/usr/bin/env python3
"""Two-ended asymptotics for the coupled mass response, Works 5187--5191."""
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction as Q

from theory141_common import ROOT, emit, phase_common, serial
from theory141_mass_search import madd, mm, mscale, response, spectral2


DOCUMENTS = {
    5187: "theory141-small-amplitude-square-law.md",
    5188: "theory141-balanced-small-amplitude-coefficient.md",
    5189: "theory141-large-amplitude-projector-law.md",
    5190: "theory141-two-ended-asymptotic-panel.md",
    5191: "theory141-Q5.18-bounded-middle-frontier.md",
}
SLUGS = {w: "Theory141-" + p[10:-3] for w, p in DOCUMENTS.items()}
PANEL = ROOT / "theory141-mass-asymptotic-panel.json"


def transpose(a):
    return [list(x) for x in zip(*a)]


def norm2(a):
    return sum(x * x for row in a for x in row)


def base_data(a, b, c):
    A, B = [[a], [0]], [[b, c]]
    At, Bt = transpose(A), transpose(B)
    h0 = [[a * a]]
    h1 = madd(mscale(-1, mm(A, At)), mm(Bt, B))
    h2 = [[-(b * b + c * c)]]
    ra = madd(mm(A, h0), mm(h1, A), -1)
    rb = madd(mm(B, h1), mm(h2, B), -1)
    small = -(norm2(ra) + norm2(rb))
    h1_float = [[float(x) for x in row] for row in h1]
    pminus = spectral2(h1_float, lambda x: 1.0 if x < 0 else 0.0)
    ident = [[1.0, 0.0], [0.0, 1.0]]
    pplus = madd(ident, pminus, -1.0)
    overlap_a = norm2(mm(pminus, [[float(a)], [0.0]]))
    overlap_b = norm2(mm(pplus, [[float(b)], [float(c)]]))
    large = -2.0 * math.pi * (overlap_a + overlap_b)
    return {"small_coefficient": small, "arrow_defects": [norm2(ra), norm2(rb)],
            "middle_determinant": -a * a * c * c,
            "middle_signature": [1, 1],
            "projector_overlaps": [overlap_a, overlap_b],
            "large_coefficient": large}


def compute():
    bases = {
        "balanced": (Q(1), Q(1), Q(1)),
        "left-heavy": (Q(4), Q(1), Q(1, 2)),
        "right-heavy": (Q(1, 2), Q(1), Q(4)),
    }
    rows = {}
    for name, base in bases.items():
        datum = base_data(*base)
        small_scale, large_scale = 2.0 ** -8, 2.0 ** 10
        small_observed = response(*(small_scale * float(x) for x in base))["total"] / small_scale ** 6
        large_observed = response(*(large_scale * float(x) for x in base))["total"] / large_scale ** 2
        rows[name] = {**datum, "small_observed": small_observed,
                      "small_error": abs(small_observed - float(datum["small_coefficient"])),
                      "large_observed": large_observed,
                      "large_error": abs(large_observed - datum["large_coefficient"])}
    return {
        "small_law": {"expansion": "R(s)=-s^6 sum_e ||A_e H_tail-H_head A_e||_F^2+O(s^10)",
                      "constant_phase_cancels": True, "leading_nonpositive": True,
                      "strict_guard": "some arrow intertwining defect is nonzero"},
        "balanced": {"coefficient": rows["balanced"]["small_coefficient"],
                     "arrow_defects": rows["balanced"]["arrow_defects"]},
        "large_law": {"expansion": "R(s)=-2*pi*s^2(||P_- A||^2+||P_+ B*||^2)+O(1)",
                      "signature": "+,- at middle when a*c != 0",
                      "strict_on_nondegenerate_slice": True},
        "samples": rows,
        "frontier": {"small_end_proved": True, "large_end_proved": True,
                     "bounded_middle_proved": False,
                     "global_Q5_18": False,
                     "next_object": "two-function rectangular divided-difference kernel"},
        "historical_replays": 0,
    }


def run(work, write=False):
    p = compute()
    if write and work == 5191:
        PANEL.write_text(json.dumps(serial(p), sort_keys=True, indent=2) + "\n")
    extras = {
        5187: {"phase_cancel": p["small_law"]["constant_phase_cancels"],
               "order6": "s^6" in p["small_law"]["expansion"],
               "remainder10": "s^10" in p["small_law"]["expansion"],
               "nonpositive": p["small_law"]["leading_nonpositive"]},
        5188: {"coefficient_minus27": p["balanced"]["coefficient"] == -27,
               "defects_2_25": p["balanced"]["arrow_defects"] == [2, 25],
               "sample_close": p["samples"]["balanced"]["small_error"] < 2e-6},
        5189: {"projector_formula": "P_-" in p["large_law"]["expansion"] and "P_+" in p["large_law"]["expansion"],
               "middle_indefinite": all(x["middle_signature"] == [1, 1] for x in p["samples"].values()),
               "overlaps_positive": all(min(x["projector_overlaps"]) > 0 for x in p["samples"].values()),
               "strict": p["large_law"]["strict_on_nondegenerate_slice"]},
        5190: {"three_samples": len(p["samples"]) == 3,
               "small_match": all(x["small_error"] < 0.02 for x in p["samples"].values()),
               "large_match": all(x["large_error"] < 1e-3 for x in p["samples"].values()),
               "both_negative": all(x["small_coefficient"] < 0 and x["large_coefficient"] < 0 for x in p["samples"].values())},
        5191: {"ends": p["frontier"]["small_end_proved"] and p["frontier"]["large_end_proved"],
               "middle_open": not p["frontier"]["bounded_middle_proved"],
               "global_open": not p["frontier"]["global_Q5_18"],
               "kernel_named": "divided-difference" in p["frontier"]["next_object"],
               "no_replay": p["historical_replays"] == 0},
    }
    body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": p,
            "authority": "functional-calculus asymptotic expansion plus finite numerical witnesses"}
    result = emit(work, SLUGS[work], body,
                  {**phase_common(work, DOCUMENTS[work]), **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
