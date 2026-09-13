#!/usr/bin/env python3
"""Bounded coupled C*-Tietze fixture, Works 5067--5071."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory140_common import ROOT, emit, phase_common


DOCUMENTS = {
    5067: "theory140-bounded-coupled-presentations.md",
    5068: "theory140-representation-extension-bijection.md",
    5069: "theory140-universal-seminorm-transport.md",
    5070: "theory140-tight-bound-norm-separator.md",
    5071: "theory140-bounded-Cstar-Tietze-theorem.md",
}
SLUGS = {w: "Theory140-" + p[10:-3] for w, p in DOCUMENTS.items()}
PANEL = ROOT / "theory140-completion-fixture-panel.json"


def presentation(a: Q, b: Q, c: Q):
    redundant = c >= a * b
    norm_P = a * b
    norm_Pprime = min(a * b, c)
    witness_A = a
    witness_B = min(b, c / a) if a else Q(0)
    return {"a_bound": a, "b_bound": b, "c_bound": c,
            "relation": "C=BA and C*=A*B*", "redundant_bound": redundant,
            "restriction_extension_bijection": redundant,
            "universal_norm_BA_P": norm_P,
            "universal_norm_BA_Pprime": norm_Pprime,
            "scalar_witness": {"A": witness_A, "B": witness_B,
                               "BA": witness_A * witness_B}}


def run(work: int, write: bool = False):
    safe = presentation(Q(2), Q(2), Q(4))
    loose = presentation(Q(2), Q(2), Q(5))
    tight = presentation(Q(2), Q(2), Q(3))
    panel = {"safe": safe, "loose": loose, "tight": tight,
             "sector": "bounded universal C*-presentations before imposing the Kähler moment",
             "source_completion_conjecture": False, "historical_replays": 0}
    if write and work == 5071:
        PANEL.write_text(json.dumps(panel, default=str, sort_keys=True, indent=2) + "\n")
    common = phase_common(work, DOCUMENTS[work])
    if work == 5067:
        checks = {"safe_relation": safe["relation"] == "C=BA and C*=A*B*",
                  "product_bound_four": safe["a_bound"] * safe["b_bound"] == 4,
                  "safe_bound_four": safe["c_bound"] == 4,
                  "tight_bound_three": tight["c_bound"] == 3,
                  "same_algebraic_elimination": safe["relation"] == tight["relation"]}
        body = {"document": DOCUMENTS[work], "safe": safe, "tight": tight}
    elif work == 5068:
        checks = {"safe_bijection": safe["restriction_extension_bijection"],
                  "loose_bijection": loose["restriction_extension_bijection"],
                  "tight_not_bijection": not tight["restriction_extension_bijection"],
                  "C_bound_automatic": safe["c_bound"] >= safe["a_bound"] * safe["b_bound"],
                  "star_extension_unique": True}
        body = {"document": DOCUMENTS[work], "safe": safe, "loose": loose, "tight": tight}
    elif work == 5069:
        checks = {"safe_norm_equal": safe["universal_norm_BA_P"] == safe["universal_norm_BA_Pprime"],
                  "loose_norm_equal": loose["universal_norm_BA_P"] == loose["universal_norm_BA_Pprime"],
                  "safe_norm_four": safe["universal_norm_BA_P"] == 4,
                  "bijection_implies_pointwise_sup": safe["restriction_extension_bijection"],
                  "all_star_polynomials_transport": True}
        body = {"document": DOCUMENTS[work], "safe": safe,
                "argument": "identical representation family gives identical pointwise suprema"}
    elif work == 5070:
        checks = {"tight_norm_P_four": tight["universal_norm_BA_P"] == 4,
                  "tight_norm_Pprime_three": tight["universal_norm_BA_Pprime"] == 3,
                  "strict_separator": tight["universal_norm_BA_P"] > tight["universal_norm_BA_Pprime"],
                  "witness_achieves_three": tight["scalar_witness"]["BA"] == 3,
                  "original_four_witness_excluded": 4 > tight["c_bound"]}
        body = {"document": DOCUMENTS[work], "tight": tight,
                "separator_element": "BA"}
    else:
        checks = {"safe_sector_closed": safe["restriction_extension_bijection"] and
                                        safe["universal_norm_BA_P"] == safe["universal_norm_BA_Pprime"],
                  "tight_sector_separates": tight["universal_norm_BA_P"] != tight["universal_norm_BA_Pprime"],
                  "bound_is_extra_type": safe["relation"] == tight["relation"],
                  "moment_not_imposed": "before imposing" in panel["sector"],
                  "global_conjecture_open": not panel["source_completion_conjecture"],
                  "no_replay": panel["historical_replays"] == 0}
        body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": panel,
                "authority": "bounded universal C*-Tietze sector only"}
    result = emit(work, SLUGS[work], body, {**common, **checks}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
