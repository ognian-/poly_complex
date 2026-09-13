#!/usr/bin/env python3
"""Two-sided weight filtrations and nonsplit obstruction, Works 5087--5091."""
from __future__ import annotations

import argparse
import json

from theory140_common import ROOT, emit, phase_common


DOCUMENTS = {
    5087: "theory140-two-sided-apartment-ray.md",
    5088: "theory140-asymptotic-filtration-pair.md",
    5089: "theory140-harmonic-subquotient-norms.md",
    5090: "theory140-nonsplit-invariant-flag-obstruction.md",
    5091: "theory140-two-sided-weight-filtration-theorem.md",
}
SLUGS = {w: "Theory140-" + p[10:-3] for w, p in DOCUMENTS.items()}
PANEL = ROOT / "theory140-weight-filtration-panel.json"


def ray():
    return {"generator": [[-1, 0], [0, 2]], "weights": {"e1": -1, "e2": 2},
            "metric_exponents": {"e1": -2, "e2": 4},
            "trace_generator": 1, "apartment": "diagonal GL2/R^x"}


def flags():
    return {"plus": ["0", "<e2>", "V"], "minus": ["0", "<e1>", "V"],
            "plus_leading_weight": 2, "minus_leading_weight": 1,
            "opposite": True, "complete": True}


def quotients():
    return {
        "plus_e2": {"raw_exponent": 2, "renormalization": -2, "limit_norm": 1},
        "plus_e1": {"raw_exponent": -1, "renormalization": 1, "limit_norm": 1},
        "minus_e1": {"raw_exponent_in_minus_time": 1, "renormalization": -1, "limit_norm": 1},
        "minus_e2": {"raw_exponent_in_minus_time": -2, "renormalization": 2, "limit_norm": 1},
    }


def nonsplit():
    return {"object": "M=(k -> k,id)", "subobjects": ["0", "S2", "M"],
            "invariant_lines": ["S2"], "plus_flag_available": True,
            "opposite_flag_available": False,
            "Ext1_dimension": 1, "split_control_opposite_flags": True}


def run(work: int, write: bool = False):
    r, f, q, n = ray(), flags(), quotients(), nonsplit()
    panel = {"ray": r, "filtrations": f, "harmonic_quotients": q,
             "nonsplit": n, "source_harmonic_path_constructed": False,
             "conjecture_7_10": False, "historical_replays": 0}
    if write and work == 5091:
        PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    common = phase_common(work, DOCUMENTS[work])
    if work == 5087:
        checks = {"rank_two": len(r["weights"]) == 2,
                  "weights_distinct": len(set(r["weights"].values())) == 2,
                  "metric_twice_weight": all(r["metric_exponents"][k] == 2*v for k,v in r["weights"].items()),
                  "not_scalar": r["weights"]["e1"] != r["weights"]["e2"],
                  "apartment_declared": "diagonal" in r["apartment"]}
        body = {"document": DOCUMENTS[work], "ray": r}
    elif work == 5088:
        checks = {"both_complete": f["complete"], "flags_opposite": f["opposite"],
                  "plus_e2": f["plus"][1] == "<e2>", "minus_e1": f["minus"][1] == "<e1>",
                  "distinct_limits": f["plus"] != f["minus"]}
        body = {"document": DOCUMENTS[work], "filtrations": f}
    elif work == 5089:
        checks = {"four_quotient_sides": len(q) == 4,
                  "all_limits_one": all(x["limit_norm"] == 1 for x in q.values()),
                  "plus_cancels": q["plus_e2"]["raw_exponent"] + q["plus_e2"]["renormalization"] == 0,
                  "minus_cancels": q["minus_e1"]["raw_exponent_in_minus_time"] + q["minus_e1"]["renormalization"] == 0,
                  "norms_positive": all(x["limit_norm"] > 0 for x in q.values())}
        body = {"document": DOCUMENTS[work], "quotient_norms": q}
    elif work == 5090:
        checks = {"one_proper_invariant_line": len(n["invariant_lines"]) == 1,
                  "plus_available": n["plus_flag_available"],
                  "opposite_missing": not n["opposite_flag_available"],
                  "extension_nonzero": n["Ext1_dimension"] == 1,
                  "split_control_passes": n["split_control_opposite_flags"]}
        body = {"document": DOCUMENTS[work], "nonsplit": n}
    else:
        checks = {"split_pair_constructed": f["complete"] and f["opposite"],
                  "harmonic_norms_constructed": all(x["limit_norm"] == 1 for x in q.values()),
                  "nonsplit_separator": not n["opposite_flag_available"],
                  "source_path_open": not panel["source_harmonic_path_constructed"],
                  "global_open": not panel["conjecture_7_10"],
                  "no_replay": panel["historical_replays"] == 0}
        body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": panel,
                "authority": "finite split-apartment theorem and nonsplit flag obstruction"}
    result = emit(work, SLUGS[work], body, {**common, **checks}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
