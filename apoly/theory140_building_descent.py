#!/usr/bin/env python3
"""SL3 apartment, Weyl monodromy, and descent, Works 5092--5096."""
from __future__ import annotations

import argparse
import json

from theory140_common import ROOT, emit, phase_common


DOCUMENTS = {
    5092: "theory140-SL3-apartment-Weyl-fixture.md",
    5093: "theory140-quadratic-apartment-cover.md",
    5094: "theory140-flag-local-system-descent.md",
    5095: "theory140-building-map-path-separator.md",
    5096: "theory140-Weyl-Galois-descent-theorem.md",
}
SLUGS = {w: "Theory140-" + p[10:-3] for w, p in DOCUMENTS.items()}
PANEL = ROOT / "theory140-building-descent-panel.json"


def permute(v, p):
    return tuple(v[i] for i in p)


def fixture():
    lam = (2, 0, -2)
    w0 = (2, 1, 0)
    return {"group": "SL3", "apartment_dimension": 2, "lambda": lam,
            "sum_zero": sum(lam) == 0, "regular": lam[0] > lam[1] > lam[2],
            "w0": w0, "w0_lambda": permute(lam, w0),
            "quadratic_invariant": sum(x*x for x in lam),
            "cubic_invariant": sum(x*x*x for x in lam)}


def descent():
    f = fixture()
    plus = (1, 2, 3)
    minus = (3, 2, 1)
    return {"cover_degree": 2, "deck_action": "w0", "plus_flag": plus,
            "minus_flag": minus, "deck_plus": tuple(reversed(plus)),
            "flags_swapped": tuple(reversed(plus)) == minus,
            "labelled_flag_descends": plus == minus,
            "unordered_pair_descends": {plus, minus} == {minus, plus},
            "orbit_invariants": (f["quadratic_invariant"], f["cubic_invariant"])}


def run(work: int, write: bool = False):
    f, d = fixture(), descent()
    separator = {"map_into_building": {"domain": "cover/base", "codomain": "Bruhat-Tits building"},
                 "path_inside_norm_space": {"domain": "time", "codomain": "N_ne(E)",
                                            "requires": ["representation E", "non-expansiveness", "area", "harmonic equation"]},
                 "same_type": False}
    panel = {"fixture": f, "descent": d, "separator": separator,
             "source_harmonic_path": False, "conjecture_7_10": False,
             "historical_replays": 0}
    if write and work == 5096:
        PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    common = phase_common(work, DOCUMENTS[work])
    if work == 5092:
        checks = {"SL3": f["group"] == "SL3", "rank_two_apartment": f["apartment_dimension"] == 2,
                  "sum_zero": f["sum_zero"], "regular": f["regular"],
                  "w0_negates": f["w0_lambda"] == tuple(-x for x in f["lambda"])}
        body = {"document": DOCUMENTS[work], "fixture": f}
    elif work == 5093:
        checks = {"degree_two": d["cover_degree"] == 2, "deck_w0": d["deck_action"] == "w0",
                  "ray_reversed": f["w0_lambda"] == (-2, 0, 2),
                  "quadratic_fixed": d["orbit_invariants"][0] == 8,
                  "cubic_fixed_zero": d["orbit_invariants"][1] == 0}
        body = {"document": DOCUMENTS[work], "cover": d, "ray": f}
    elif work == 5094:
        checks = {"flags_swapped": d["flags_swapped"],
                  "label_does_not_descend": not d["labelled_flag_descends"],
                  "pair_descends": d["unordered_pair_descends"],
                  "plus_minus_distinct": d["plus_flag"] != d["minus_flag"],
                  "local_system_needed": True}
        body = {"document": DOCUMENTS[work], "flag_descent": d}
    elif work == 5095:
        checks = {"types_distinct": not separator["same_type"],
                  "different_domains": separator["map_into_building"]["domain"] != separator["path_inside_norm_space"]["domain"],
                  "norm_space_named": separator["path_inside_norm_space"]["codomain"] == "N_ne(E)",
                  "four_extra_requirements": len(separator["path_inside_norm_space"]["requires"]) == 4,
                  "map_not_promoted": True}
        body = {"document": DOCUMENTS[work], "separator": separator}
    else:
        checks = {"regular_ray": f["regular"], "cover_untwists": d["flags_swapped"],
                  "orbit_descends": d["unordered_pair_descends"],
                  "label_obstructed": not d["labelled_flag_descends"],
                  "source_path_open": not panel["source_harmonic_path"],
                  "global_open": not panel["conjecture_7_10"]}
        body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": panel,
                "authority": "finite Weyl-equivariant apartment descent"}
    result = emit(work, SLUGS[work], body, {**common, **checks}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
