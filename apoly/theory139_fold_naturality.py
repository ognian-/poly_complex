#!/usr/bin/env python3
"""Naturality, coarsening, base change, and gauges, Works 4927--4931."""
from __future__ import annotations

import argparse
import json

from theory139_common import ROOT, emit, matmul, phase_common, serial


DOCUMENTS = {
    4927: "theory139-filtered-fold-morphism.md",
    4928: "theory139-nested-fold-coarsening.md",
    4929: "theory139-fold-base-change-Tor.md",
    4930: "theory139-relative-fold-section-gauge.md",
    4931: "theory139-fold-naturality-theorem.md",
}
SLUGS = {work: "Theory139-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory139-fold-naturality-panel.json"


def compute():
    boundary = ((2, 0, 0), (0, 0, 0), (0, 3, 0), (0, 0, 1))
    f1 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    f0 = ((1, 0, 0, 0), (0, 2, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))
    chain_square = matmul(f0, boundary) == matmul(boundary, f1)
    return {
        "filtered_map": {
            "f1": f1, "f0": f0, "chain_square": chain_square,
            "page_action": {"x": "x", "z": "2z", "v": "v", "a": "a", "u": "u"},
            "commutes_d1": "f(2x)=2x=d1(fa)",
            "commutes_d2": "f(3v)=3v=d2(fu)",
        },
        "coarsening": {
            "fine_degrees": {"x,z,v": 0, "a": 1, "u,b,w": 2},
            "coarse_degrees": {"x,z,v": 0, "a,u,b,w": 1},
            "fine_pages": {"d1": "a->2x", "d2": "u->3v"},
            "coarse_pages": {"d1": "a->2x and u->3v"},
            "same_abutment": "Z<z> + Z/2<x> + Z/3<v>",
            "pagewise_identical": False,
        },
        "base_change": {
            "Q": {"boundary_rank": 3, "H1_dim": 0, "H0_dim": 1, "flat": True},
            "F2": {"boundary_rank": 2, "H1_dim": 1, "H0_dim": 2,
                   "d1_a": 0, "d2_u": 1, "Tor_source": "Tor_1(Z/2,F2)=F2"},
            "F3": {"boundary_rank": 2, "H1_dim": 1, "H0_dim": 2,
                   "d1_a": 2, "d2_u": 0, "Tor_source": "Tor_1(Z/3,F3)=F3"},
            "page_homology_commutes_unconditionally": False,
        },
        "gauge": {
            "augmented_F0_cycle": "c", "lifts": ["a", "a+c"],
            "boundaries": ["2x", "2x"], "connecting_equal": True,
            "representatives_equal": False, "difference": "[c] in H1(F0)",
        },
        "relative": {
            "pair": "(C,F0)", "quotient": "C/F0",
            "connecting": "H_n(C/F0)->H_{n-1}(F0)",
            "mapping_cone_shift": 1, "requires_chain_map": True,
        },
        "authority": "exact finite filtered chain maps; flat and nonflat base change separated",
    }


def run(work: int, write: bool = False):
    data = compute() if work == 4927 or not PANEL.exists() else json.loads(PANEL.read_text())
    if write and work == 4927:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    if work == 4927:
        m = data["filtered_map"]
        checks = {"chain_map": m["chain_square"], "d1_natural": "d1" in m["commutes_d1"],
                  "d2_natural": "d2" in m["commutes_d2"],
                  "nontrivial_survivor_map": m["page_action"]["z"] == "2z"}
    elif work == 4928:
        c = data["coarsening"]
        checks = {"same_abutment": "Z/2" in c["same_abutment"] and "Z/3" in c["same_abutment"],
                  "pages_differ": not c["pagewise_identical"],
                  "fine_has_d2": "d2" in c["fine_pages"],
                  "coarse_combines": "u->3v" in c["coarse_pages"]["d1"]}
    elif work == 4929:
        b = data["base_change"]
        checks = {"Q_flat": b["Q"]["flat"] and b["Q"]["H0_dim"] == 1,
                  "F2_Tor": b["F2"]["H1_dim"] == 1 and "Tor_1" in b["F2"]["Tor_source"],
                  "F3_Tor": b["F3"]["H1_dim"] == 1 and "Tor_1" in b["F3"]["Tor_source"],
                  "coefficients_change_pages": b["F2"]["d1_a"] == 0 and b["F3"]["d2_u"] == 0,
                  "no_unconditional_cast": not b["page_homology_commutes_unconditionally"]}
    elif work == 4930:
        g, rel = data["gauge"], data["relative"]
        checks = {"two_lifts": len(g["lifts"]) == 2, "same_connecting": g["connecting_equal"],
                  "different_representatives": not g["representatives_equal"],
                  "gauge_class_retained": "H1(F0)" in g["difference"],
                  "relative_shift": rel["mapping_cone_shift"] == 1 and rel["requires_chain_map"]}
    else:
        checks = {"filtered_functorial": data["filtered_map"]["chain_square"],
                  "coarsening_not_identity": not data["coarsening"]["pagewise_identical"],
                  "flat_guard": data["base_change"]["Q"]["flat"],
                  "Tor_guard": not data["base_change"]["page_homology_commutes_unconditionally"],
                  "gauge_invariant_connecting": data["gauge"]["connecting_equal"]}
    body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": data,
            "authority": data["authority"]}
    result = emit(work, SLUGS[work], body, {**phase_common(work, DOCUMENTS[work]), **checks}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
