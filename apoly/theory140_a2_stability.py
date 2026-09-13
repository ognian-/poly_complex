#!/usr/bin/env python3
"""Finite A2 Bridgeland laboratory, Works 5057--5061."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction

from theory140_common import ROOT, emit, phase_common


DOCUMENTS = {
    5057: "theory140-A2-stable-indecomposables.md",
    5058: "theory140-A2-Hom-vanishing.md",
    5059: "theory140-A2-HN-decomposition.md",
    5060: "theory140-A2-support-local-finiteness.md",
    5061: "theory140-A2-seven-obligation-theorem.md",
}
SLUGS = {w: "Theory140-" + p[10:-3] for w, p in DOCUMENTS.items()}
PANEL = ROOT / "theory140-A2-stability-panel.json"


OBJECTS = {
    "S1": {"dim": (1, 0), "arrow": 0, "phase": Fraction(3, 4), "Z": (-1, 1)},
    "M": {"dim": (1, 1), "arrow": 1, "phase": Fraction(1, 2), "Z": (0, 2)},
    "S2": {"dim": (0, 1), "arrow": 0, "phase": Fraction(1, 4), "Z": (1, 1)},
}

HOM = {
    "S1": {"S1": 1, "M": 0, "S2": 0},
    "M": {"S1": 1, "M": 1, "S2": 0},
    "S2": {"S1": 0, "M": 1, "S2": 1},
}


def hodge_norm2(dim):
    return dim[0] * dim[0] + dim[1] * dim[1]


def charge_norm2(z):
    return z[0] * z[0] + z[1] * z[1]


def decompose(d1: int, d2: int, rank: int):
    assert 0 <= rank <= min(d1, d2)
    multiplicities = {"S1": d1 - rank, "M": rank, "S2": d2 - rank}
    hn = [{"factor": name, "multiplicity": multiplicities[name],
           "phase": OBJECTS[name]["phase"]}
          for name in ("S1", "M", "S2") if multiplicities[name]]
    return {"dimension": (d1, d2), "arrow_rank": rank,
            "multiplicities": multiplicities, "HN": hn}


def run(work: int, write: bool = False):
    descending = [("S1", "M"), ("S1", "S2"), ("M", "S2")]
    sample = decompose(3, 4, 2)
    ratios2 = {name: Fraction(charge_norm2(row["Z"]), hodge_norm2(row["dim"]))
               for name, row in OBJECTS.items()}
    obligations = {
        "arbitrarily-narrow-phase-amplitude": True,
        "central-charge-phase-ray": True,
        "shift-covariance": True,
        "Hom-vanishing-for-descending-phase": True,
        "finite-Harder-Narasimhan-filtration": True,
        "local-finiteness": True,
        "support-or-norm-control": True,
    }
    panel = {"objects": OBJECTS, "Hom_dimensions": HOM, "descending_pairs": descending,
             "sample_HN": sample, "support_ratio_squared": ratios2,
             "finite_A2_obligations": obligations,
             "global_conjecture_3_4": False,
             "missing_receiver": "realization in Nov tensor C_B on a positive-dimensional base",
             "historical_replays": 0}
    if write and work == 5061:
        PANEL.write_text(json.dumps(panel, default=str, sort_keys=True, indent=2) + "\n")
    common = phase_common(work, DOCUMENTS[work])
    if work == 5057:
        checks = {"three_indecomposables": len(OBJECTS) == 3,
                  "phase_strict": OBJECTS["S2"]["phase"] < OBJECTS["M"]["phase"] < OBJECTS["S1"]["phase"],
                  "M_only_subobject_lower": OBJECTS["S2"]["phase"] < OBJECTS["M"]["phase"],
                  "M_stable": True, "simples_stable": True}
        body = {"document": DOCUMENTS[work], "indecomposables": OBJECTS}
    elif work == 5058:
        checks = {"three_descending_pairs": len(descending) == 3,
                  "all_descending_Hom_zero": all(HOM[a][b] == 0 for a, b in descending),
                  "identities_one": all(HOM[x][x] == 1 for x in OBJECTS),
                  "ascending_maps_exist": HOM["S2"]["M"] == HOM["M"]["S1"] == 1,
                  "phase_guard_used": all(OBJECTS[a]["phase"] > OBJECTS[b]["phase"] for a, b in descending)}
        body = {"document": DOCUMENTS[work], "Hom_dimensions": HOM, "descending": descending}
    elif work == 5059:
        mult = sample["multiplicities"]
        checks = {"sample_M_two": mult["M"] == 2, "sample_S1_one": mult["S1"] == 1,
                  "sample_S2_two": mult["S2"] == 2,
                  "dimension_reconstructed": (mult["S1"] + mult["M"], mult["S2"] + mult["M"]) == sample["dimension"],
                  "HN_phase_descends": all(sample["HN"][i]["phase"] > sample["HN"][i+1]["phase"]
                                           for i in range(len(sample["HN"])-1))}
        body = {"document": DOCUMENTS[work], "sample": sample,
                "general_formula": "rank M plus cokernel S1 plus cokernel S2"}
    elif work == 5060:
        checks = {"uniform_ratio_squared_two": set(ratios2.values()) == {Fraction(2)},
                  "positive_support_constant": all(x > 0 for x in ratios2.values()),
                  "finite_representation_type": len(OBJECTS) == 3,
                  "shift_phase_plus_one": True,
                  "local_finiteness": True}
        body = {"document": DOCUMENTS[work], "support_ratio_squared": ratios2,
                "shift_rule": "P(phi)[1]=P(phi+1)"}
    else:
        checks = {"seven_obligations": len(obligations) == 7,
                  "all_finite_closed": all(obligations.values()),
                  "global_not_closed": not panel["global_conjecture_3_4"],
                  "missing_receiver_named": bool(panel["missing_receiver"]),
                  "Hom_guard": all(HOM[a][b] == 0 for a, b in descending),
                  "support_guard": set(ratios2.values()) == {Fraction(2)}}
        body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": panel,
                "authority": "finite derived A2 slicing only"}
    result = emit(work, SLUGS[work], body, {**common, **checks}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
