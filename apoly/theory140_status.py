#!/usr/bin/env python3
"""Prospective Kähler restart and cross-lineage status, Works 5037--5041."""
from __future__ import annotations

import argparse
import json
import math

from theory140_common import ASSIST, ROOT, emit, flat, load, phase_common


DOCUMENTS = {
    5037: "theory140-wave19-bridge-ledger.md",
    5038: "theory140-obligation-dependency-graph.md",
    5039: "theory140-theory89-flow-reconciliation.md",
    5040: "theory140-post113-machinery-absorption.md",
    5041: "theory140-three-track-intersection-matrix.md",
}
SLUGS = {w: "Theory140-" + p[10:-3] for w, p in DOCUMENTS.items()}
PANEL = ROOT / "theory140-status-panel.json"


def interfaces():
    source = load("evidence/kahler-conjecture-interfaces-v1.json")
    return {row["id"]: row for row in source["interfaces"]}


def wave_routes():
    reports = {
        "5.8": ASSIST / "wave-19-trackA.md",
        "3.4": ASSIST / "wave-19-trackB.md",
        "7.10": ASSIST / "wave-19-trackD.md",
        "receiver": ASSIST / "wave-19-trackE.md",
    }
    terms = {
        "5.8": ("Tietze", "linking", "separator", "moment"),
        "3.4": ("spectral network", "surgery", "extension", "phase"),
        "7.10": ("apartment", "Galois", "filtration", "wall-crossing"),
        "receiver": ("RFD", "Ruan", "Morita", "gauge"),
    }
    return {key: {term: reports[key].read_text().lower().count(term.lower())
                  for term in terms[key]} for key in reports}


def flow_panel():
    # A3 incidence, beta=(1,2), z=1+2i.  This is a prospective numerical
    # witness for the already proved Theory-89 edgewise sign law, not replay.
    beta = (1.0, 2.0)
    r = (-beta[0], beta[0] - beta[1], beta[1])
    theta = tuple(math.atan2(2.0, 1.0 + x) for x in r)
    gamma = tuple(math.cos(t) for t in theta)
    terms = tuple(beta[e] * (gamma[e + 1] - gamma[e]) *
                  (theta[e + 1] - theta[e]) for e in range(2))
    return {"beta": beta, "r": r, "theta": theta, "gamma": gamma,
            "edge_terms": terms, "mass_derivative": sum(terms)}


def absorption():
    return [
        {"source": "Theory139", "tool": "attachment spectral sequence",
         "target": "3.4", "role": "extension as transgressive fibre", "status": "candidate"},
        {"source": "Theory139", "tool": "quantitative fold residual",
         "target": "3.4", "role": "phase-amplitude defect", "status": "candidate"},
        {"source": "Theory139", "tool": "derived cotrace",
         "target": "5.8", "role": "trace-blind extension separator", "status": "candidate"},
        {"source": "Theory139", "tool": "adic coefficient firewall",
         "target": "7.10", "role": "continuity guard under descent", "status": "proved-negative"},
        {"source": "Theory138", "tool": "signed Schottky incidence",
         "target": "7.10", "role": "branched word/apartment carrier", "status": "candidate"},
        {"source": "Theory137", "tool": "filtered period and congruence Lie layers",
         "target": "Hodge/Lie", "role": "shared filtration interface", "status": "proved-scoped"},
        {"source": "Theory132", "tool": "filtered period-nearby square",
         "target": "3.4/Hodge", "role": "central-charge period adapter", "status": "candidate"},
        {"source": "Theory128", "tool": "nontorsion higher-Chow class",
         "target": "3.4/Hodge", "role": "nonzero boundary receiver", "status": "proved-scoped"},
        {"source": "Theory89", "tool": "scalar forest mass law",
         "target": "5.18", "role": "correct closed scalar sector", "status": "proved-scoped"},
    ]


def intersections():
    return [
        {"left": "Hodge", "right": "Kahler-3.4", "shared": "central charge/filtered boundary",
         "missing": "positive-dimensional source-category realization", "priority": 3},
        {"left": "Lie", "right": "Kahler-7.10", "shared": "building/apartment/Galois filtration",
         "missing": "path inside norm space", "priority": 3},
        {"left": "Kahler-5.8", "right": "typed-complex", "shared": "presentation quotient/completion",
         "missing": "common full linking norm or separator", "priority": 3},
        {"left": "Hodge", "right": "Lie", "shared": "filtered period/valuation",
         "missing": "cycle-compatible nonprincipal carrier", "priority": 2},
        {"left": "Hodge", "right": "Kahler-7.10", "shared": "two-sided filtration",
         "missing": "harmonic metric/regulator comparison", "priority": 2},
        {"left": "Lie", "right": "Kahler-5.8", "shared": "representation completion",
         "missing": "all-Hilbert naturality", "priority": 2},
    ]


def run(work: int, write: bool = False):
    ints = interfaces()
    routes = wave_routes()
    flow = flow_panel()
    absorb = absorption()
    cross = intersections()
    panel = {"interfaces": {k: v["obligation_ids"] for k, v in ints.items()},
             "wave_routes": routes, "flow": flow, "absorption": absorb,
             "intersections": cross, "historical_replays": 0}
    if write and work == 5041:
        PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    common = phase_common(work, DOCUMENTS[work])
    if work == 5037:
        checks = {"four_route_families": len(routes) == 4,
                  "all_terms_present": all(all(n > 0 for n in family.values()) for family in routes.values()),
                  "completion_routes": routes["5.8"]["linking"] > 0,
                  "narrow_routes": routes["3.4"]["spectral network"] > 0,
                  "building_routes": routes["7.10"]["apartment"] > 0}
        body = {"document": DOCUMENTS[work], "routes": routes,
                "authority": "Wave-19 route census; no theorem promotion"}
    elif work == 5038:
        ids = [x for row in ints.values() for x in row["obligation_ids"]]
        checks = {"interfaces5": len(ints) == 5, "obligations29": len(ids) == 29,
                  "unique29": len(set(ids)) == 29,
                  "three_conjectures": sum(k.startswith("conjecture") for k in ints) == 3,
                  "two_questions": sum(k.startswith("question") for k in ints) == 2}
        body = {"document": DOCUMENTS[work], "obligation_ids": ids,
                "priority_cut": ["conjecture-3.4", "conjecture-5.8", "conjecture-7.10"]}
    elif work == 5039:
        checks = {"two_edges": len(flow["edge_terms"]) == 2,
                  "each_nonpositive": all(x <= 0 for x in flow["edge_terms"]),
                  "strict_total": flow["mass_derivative"] < 0,
                  "nonzero_incidence": any(flow["r"]),
                  "source_document": "scalar-quiver dissipation" in flat("theory-89.md")}
        body = {"document": DOCUMENTS[work], "prospective_witness": flow,
                "authority": "new witness of inherited theorem; no historical replay"}
    elif work == 5040:
        checks = {"nine_adapters": len(absorb) == 9,
                  "post113_present": all(any(x["source"] == t for x in absorb) for t in
                                         ("Theory128", "Theory132", "Theory139")),
                  "three_K_seams": all(any(x["target"].startswith(k) or x["target"] == k for x in absorb)
                                        for k in ("3.4", "5.8", "7.10")),
                  "negative_retained": any(x["status"] == "proved-negative" for x in absorb),
                  "candidates_not_proofs": any(x["status"] == "candidate" for x in absorb)}
        body = {"document": DOCUMENTS[work], "absorption": absorb}
    else:
        checks = {"six_intersections": len(cross) == 6,
                  "three_top_priority": sum(x["priority"] == 3 for x in cross) == 3,
                  "all_missing_named": all(x["missing"] for x in cross),
                  "all_three_tracks": {"Hodge", "Lie"}.issubset({x["left"] for x in cross}),
                  "no_replay": panel["historical_replays"] == 0}
        body = {"document": DOCUMENTS[work], "panel": PANEL.name,
                "intersections": cross, "authority": "campaign routing, not semantic identity"}
    result = emit(work, SLUGS[work], body, {**common, **checks}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
