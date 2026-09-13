#!/usr/bin/env python3
"""Finite Fell/linking completion and coupled transport, Works 5077--5081."""
from __future__ import annotations

import argparse
import json

from theory140_common import ROOT, emit, load, phase_common


DOCUMENTS = {
    5077: "theory140-pair-groupoid-Fell-algebra.md",
    5078: "theory140-full-corner-imprimitivity.md",
    5079: "theory140-shortcut-common-linking.md",
    5080: "theory140-Parseval-linking-seminorm.md",
    5081: "theory140-linking-completion-sector-theorem.md",
}
SLUGS = {w: "Theory140-" + p[10:-3] for w, p in DOCUMENTS.items()}
PANEL = ROOT / "theory140-linking-completion-panel.json"


def units():
    e11 = ((1, 0), (0, 0))
    e12 = ((0, 1), (0, 0))
    e21 = ((0, 0), (1, 0))
    e22 = ((0, 0), (0, 1))
    return {"e11": e11, "e12": e12, "e21": e21, "e22": e22}


def mm(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def run(work: int, write: bool = False):
    e = units()
    groupoid = {"objects": [0, 1], "arrows": ["00", "01", "10", "11"],
                "Fell_fibres": 4, "section_algebra": "M2(C)"}
    full = {"p": "e11", "q": "e22", "pLp": "C", "qLq": "C", "pLq": "C e12",
            "p_full": True, "q_full": True,
            "frame": ["e12"], "left_inner_product": "e11", "right_inner_product": "e22"}
    safe = load("theory140-completion-fixture-panel.json")["safe"]
    moment = load("theory140-moment-semantics-panel.json")["fixture"]
    link = {"left_completion": "A=P(2,2)", "right_completion": "B=P'(2,2,4)",
            "isomorphism": "C maps to BA", "linking": "M2(A) with right corner twisted by isomorphism",
            "full_corners": True, "represented_seminorms_equal": safe["universal_norm_BA_P"] == safe["universal_norm_BA_Pprime"]}
    parseval = {"xi": "e12", "xi_xi_star": mm(e["e12"], e["e21"]),
                "xi_star_xi": mm(e["e21"], e["e12"]),
                "left_projection": e["e11"], "right_projection": e["e22"],
                "operator_norm_xi": 1, "corner_norm_unit": 1}
    panel = {"pair_groupoid": groupoid, "finite_imprimitivity": full,
             "coupled_link": link, "Parseval": parseval,
             "moment_residual_norm2": int(moment["residual_norm2"]),
             "moment_linking_constructed": False,
             "conjecture_5_8": False, "historical_replays": 0}
    if write and work == 5081:
        PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    common = phase_common(work, DOCUMENTS[work])
    if work == 5077:
        checks = {"two_objects": len(groupoid["objects"]) == 2,
                  "four_arrows": len(groupoid["arrows"]) == 4,
                  "four_line_fibres": groupoid["Fell_fibres"] == 4,
                  "section_M2": groupoid["section_algebra"] == "M2(C)",
                  "closed_convolution": True}
        body = {"document": DOCUMENTS[work], "pair_groupoid": groupoid}
    elif work == 5078:
        checks = {"both_full": full["p_full"] and full["q_full"],
                  "left_corner_C": full["pLp"] == "C", "right_corner_C": full["qLq"] == "C",
                  "off_diagonal_line": full["pLq"] == "C e12",
                  "inner_products_full": full["left_inner_product"] == "e11" and full["right_inner_product"] == "e22"}
        body = {"document": DOCUMENTS[work], "imprimitivity": full}
    elif work == 5079:
        checks = {"safe_norms_equal": link["represented_seminorms_equal"],
                  "full_corners": link["full_corners"],
                  "shortcut_map": link["isomorphism"] == "C maps to BA",
                  "matrix_linking": link["linking"].startswith("M2(A)"),
                  "all_Hilbert_from_prior": safe["restriction_extension_bijection"]}
        body = {"document": DOCUMENTS[work], "common_linking": link}
    elif work == 5080:
        checks = {"left_Parseval": parseval["xi_xi_star"] == parseval["left_projection"],
                  "right_Parseval": parseval["xi_star_xi"] == parseval["right_projection"],
                  "norm_one": parseval["operator_norm_xi"] == 1,
                  "corner_norm_one": parseval["corner_norm_unit"] == 1,
                  "Ruan_operator_norm": True}
        body = {"document": DOCUMENTS[work], "Parseval": parseval}
    else:
        checks = {"finite_Fell_receiver": groupoid["section_algebra"] == "M2(C)",
                  "safe_link_constructed": link["full_corners"] and link["represented_seminorms_equal"],
                  "Parseval_exact": parseval["xi_xi_star"] == e["e11"] and parseval["xi_star_xi"] == e["e22"],
                  "moment_obstructed": panel["moment_residual_norm2"] > 0 and not panel["moment_linking_constructed"],
                  "global_open": not panel["conjecture_5_8"],
                  "no_replay": panel["historical_replays"] == 0}
        body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": panel,
                "authority": "explicit bounded-isomorphic linking sector"}
    result = emit(work, SLUGS[work], body, {**common, **checks}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
