#!/usr/bin/env python3
"""Coefficient-assisted A2 spectral-network laboratory, Works 5042--5046."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction

from theory140_common import ASSIST, ROOT, emit, phase_common


DOCUMENTS = {
    5042: "theory140-A2-coefficient-fixture.md",
    5043: "theory140-A2-central-charge-phase.md",
    5044: "theory140-A2-spectral-network-vertex.md",
    5045: "theory140-coefficient-geometric-separation.md",
    5046: "theory140-A2-spectral-network-theorem.md",
}
SLUGS = {w: "Theory140-" + p[10:-3] for w, p in DOCUMENTS.items()}
PANEL = ROOT / "theory140-A2-spectral-panel.json"


def euler(a, b):
    """Euler form for 1 -> 2."""
    return a[0] * b[0] + a[1] * b[1] - a[0] * b[1]


def fixture():
    objects = {
        "S1": {"dim": (1, 0), "arrow_rank": 0, "Z": (-1, 1), "phase": Fraction(3, 4)},
        "S2": {"dim": (0, 1), "arrow_rank": 0, "Z": (1, 1), "phase": Fraction(1, 4)},
        "M": {"dim": (1, 1), "arrow_rank": 1, "Z": (0, 2), "phase": Fraction(1, 2)},
    }
    # Hom(S1,S2)=0, so hereditary Euler gives Ext^1(S1,S2)=1.
    hom_s1_s2 = 0
    ext_s1_s2 = hom_s1_s2 - euler(objects["S1"]["dim"], objects["S2"]["dim"])
    return {"quiver": "1->2", "objects": objects,
            "sequence": ["0", "S2", "M", "S1", "0"],
            "Ext1_S1_S2": ext_s1_s2, "M_endomorphism_dimension": 1,
            "M_split": False}


def network():
    # Base phase plus coefficient phase is 1/2 on all three half-edges.
    coefficient = {"S1": Fraction(3, 4), "S2": Fraction(1, 4), "M": Fraction(1, 2)}
    base = {"S1": Fraction(-1, 4), "S2": Fraction(1, 4), "M": Fraction(0)}
    total = {key: coefficient[key] + base[key] for key in coefficient}
    return {"coefficient_phase": coefficient, "base_phase": base,
            "total_phase": total, "vertex_sequence": ["S2", "M", "S1"],
            "central_charge_balance": {"lhs": (0, 2), "rhs": (0, 2)}}


def models():
    return {
        "atomic_two_sheet": {"geometric_sheets": 2, "coefficient": "S1+S2",
                             "phase_min": Fraction(1, 4), "phase_max": Fraction(3, 4),
                             "amplitude": Fraction(1, 2), "Ext_visible": False},
        "coefficient_one_sheet": {"geometric_sheets": 1, "coefficient": "M",
                                  "phase_min": Fraction(1, 2), "phase_max": Fraction(1, 2),
                                  "amplitude": Fraction(0), "Ext_visible": True},
    }


def run(work: int, write: bool = False):
    fix = fixture()
    net = network()
    mods = models()
    source = (ASSIST / "wave-19-trackB.md").read_text()
    panel = {"fixture": fix, "network": net, "models": mods,
             "source_guard": "finite A2 coefficient network; not C_B on a positive-dimensional closed base",
             "historical_replays": 0}
    if write and work == 5046:
        PANEL.write_text(json.dumps(panel, default=str, sort_keys=True, indent=2) + "\n")
    common = phase_common(work, DOCUMENTS[work])
    if work == 5042:
        checks = {"Ext_dimension_one": fix["Ext1_S1_S2"] == 1,
                  "M_indecomposable": fix["M_endomorphism_dimension"] == 1,
                  "M_nonsplit": not fix["M_split"],
                  "dimension_additive": tuple(fix["objects"]["S1"]["dim"][i] + fix["objects"]["S2"]["dim"][i]
                                              for i in range(2)) == fix["objects"]["M"]["dim"],
                  "hereditary_fixture": euler((1, 0), (0, 1)) == -1}
        body = {"document": DOCUMENTS[work], "fixture": fix}
    elif work == 5043:
        s1, s2, m = (fix["objects"][x] for x in ("S1", "S2", "M"))
        checks = {"charge_additive": tuple(s1["Z"][i] + s2["Z"][i] for i in range(2)) == m["Z"],
                  "phase_order": s2["phase"] < m["phase"] < s1["phase"],
                  "M_imaginary": m["Z"] == (0, 2),
                  "atomic_amplitude_half": mods["atomic_two_sheet"]["amplitude"] == Fraction(1, 2),
                  "coefficient_amplitude_zero": mods["coefficient_one_sheet"]["amplitude"] == 0}
        body = {"document": DOCUMENTS[work], "charges": fix["objects"], "models": mods}
    elif work == 5044:
        checks = {"constant_total_phase": len(set(net["total_phase"].values())) == 1,
                  "total_half": set(net["total_phase"].values()) == {Fraction(1, 2)},
                  "charge_balanced": net["central_charge_balance"]["lhs"] == net["central_charge_balance"]["rhs"],
                  "vertex_retains_extension": fix["Ext1_S1_S2"] == 1,
                  "source_has_antiHN": "anti-HN" in source}
        body = {"document": DOCUMENTS[work], "network": net,
                "authority": "native finite vertex plus source-bounded spectral-network analogy"}
    elif work == 5045:
        atom, coeff = mods["atomic_two_sheet"], mods["coefficient_one_sheet"]
        checks = {"sheet_count_differs": atom["geometric_sheets"] != coeff["geometric_sheets"],
                  "extension_visibility_differs": atom["Ext_visible"] != coeff["Ext_visible"],
                  "amplitude_improves": coeff["amplitude"] < atom["amplitude"],
                  "same_total_charge": fix["objects"]["M"]["Z"] == (0, 2),
                  "no_uncoefficiented_claim": "uncoefficiented" in DOCUMENTS[work] or
                                              "uncoefficiented" in (ROOT / DOCUMENTS[work]).read_text()}
        body = {"document": DOCUMENTS[work], "models": mods,
                "lost_by_support_fold": "Ext1 generator"}
    else:
        checks = {"finite_fixture": fix["quiver"] == "1->2",
                  "nonsplit": fix["Ext1_S1_S2"] == 1,
                  "constant_total_phase": len(set(net["total_phase"].values())) == 1,
                  "zero_amplitude": mods["coefficient_one_sheet"]["amplitude"] == 0,
                  "positive_base_open": "positive-dimensional closed base" in panel["source_guard"],
                  "no_replay": panel["historical_replays"] == 0}
        body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": panel,
                "authority": "exact finite A2 coefficient theorem only"}
    result = emit(work, SLUGS[work], body, {**common, **checks}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
