#!/usr/bin/env python3
"""Full assurance and scoped synthesis, Works 6500--6501."""
from __future__ import annotations

import argparse
import json

from theory148_common import ROOT, emit, materialize, phase_common
from theory148_assurance import compute as assurance_compute
from theory148_atlas import load_attested_panel
from theory148_integration import compute as integration_compute


ENTRIES = {
    6500: ("theory148-full-campaign-assurance.md", "Theory 148 full campaign assurance", r"""
The complete pre-synthesis prefix, Works 6302--6499, has 198 unique
sequential commits and digest-valid zero-failure receipts.  Native chart,
cycle, Fermat, multiscale, K2, Morita, polar, Fox, and reflection panels agree
with ninety-three read-free reconstructions, eighty warning-free Lean
shadows, 128 hostile rejections, append-only atlas digests, SQLite parity,
and both cumulative integration documents.  No historical Work was replayed.
"""),
    6501: ("theory-148.md", "Theory 148 synthesis", ""),
}
SLUGS = {6500: "Theory148-full-campaign-assurance", 6501: "Theory148-synthesis"}
PANEL = ROOT / "theory148-full-assurance-panel.json"
SYNTHESIS = ROOT / "theory148-synthesis-panel.json"


def load(name):
    return json.loads((ROOT / name).read_text())


def native_summary():
    chart = load("theory148-stable-chart-panel.json")
    cycle = load("theory148-cycle-certificate-panel.json")
    fermat = load("theory148-Fermat-proof-generator-panel.json")
    scale = load("theory148-multiscale-engine-panel.json")
    k2 = load("theory148-K2-cap-panel.json")
    orthogonal = load("theory148-orthogonal-client-panel.json")
    reflection = load("theory148-reflection-panel.json")
    return {
        "chart": {"betti": chart["cech_deRham"]["betti"],
                  "D_square": chart["cech_deRham"]["D_square_nonzero_entries"],
                  "refinement": all(chart["refinement"][x] for x in
                                    ("A_chain", "B_chain", "homotopy_degree0", "homotopy_degree1")),
                  "metric_stable": chart["metric"]["small_same_nerve"]},
        "cycle": {"codimension": cycle["plane"]["X_codimension"],
                  "projective_monomials": cycle["projective_cover"]["monomial_count"],
                  "descent": cycle["descent"]["all_exact"],
                  "saturated": cycle["plane"]["homogeneous_saturated"]},
        "Fermat": {"rational": fermat["census"]["rational_count"],
                   "orbits": fermat["census"]["orbit_count"],
                   "primitive_rank": fermat["primitive_basis_rank"],
                   "total_rank": fermat["total_rank"],
                   "receivers": fermat["receivers"]["independent_count"],
                   "Fourier": fermat["Fourier"]["all_exact"]},
        "multiscale": {"nodes": scale["engine_counts"]["node"],
                       "records": scale["persistence"]["written"]["records"],
                       "refinements": scale["engine_counts"]["refinement"],
                       "benchmark_agrees": scale["benchmark"]["all_outcomes_agree"]},
        "K2": {"absolute_cap": k2["verdict"]["absolute_cap_found"],
               "bounded_no_go": k2["verdict"]["bounded_no_go"],
               "global_no_go": k2["verdict"]["global_nonexistence_claimed"],
               "graph_boundary": k2["graphs"]["weighted_boundary_equals_R"]},
        "orthogonal": {"Morita_corner_index": orthogonal["Morita"]["corner_index"],
                       "Morita_positive": orthogonal["Morita"]["positive_primitive_count"],
                       "polar_interval": orthogonal["polar"]["interval_certified"],
                       "full_Kahler": orthogonal["polar"]["full_fixture"]["sign_certified"],
                       "Fox_edgewise": orthogonal["Fox"]["edgewise_continuum_adapter"],
                       "Fox_surface": orthogonal["Fox"]["surface_Corlette_map_constructed"]},
        "reflection": {"promoted": reflection["search"]["strict_count"],
                       "open": reflection["search"]["near_count"],
                       "rejected": reflection["search"]["negative_count"],
                       "external_checker": reflection["reflectivity"]["external_native_checker_required"]},
    }


def compute(last):
    assurance = assurance_compute(last=last)
    atlas = load_attested_panel()
    integration = integration_compute()
    native = native_summary()
    return {
        "assurance": assurance,
        "atlas": atlas,
        "integration": integration,
        "native": native,
        "scope_stops": assurance["independent"]["excluded_scope_stops"],
        "historical_work_replays": 0,
        "authority": "native panels plus independent, formal, receipt, storage, and document assurance",
    }


def common_checks(work, data):
    assurance, atlas, native = data["assurance"], data["atlas"], data["native"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "all_prefix_receipts": assurance["chain"]["all_exact"],
        "independent93": assurance["independent"]["check_count"] == 93 and not assurance["independent"]["failures"],
        "formal80": assurance["formal"]["warning_free"] and assurance["formal"]["theorem_count"] == 80,
        "hostile128": assurance["prospective_hostile"]["hostile"] == 128 and assurance["prospective_hostile"]["all_rejected"],
        "prospective100": assurance["prospective_hostile"]["outcomes"] == 100 and assurance["prospective_hostile"]["all_resolved"],
        "atlas_attested": all(atlas["panel_attestation"].values()),
        "atlas_counts": atlas["atlas"]["global_counts"] == {"nodes": 6691, "edges": 7898,
            "higher_cells": 4498, "proof_routes": 148529, "residual_signatures": 2087},
        "grammar5997": atlas["grammar"]["target"] == 5997,
        "chart_kernel": native["chart"] == {"betti": [1, 0, 1], "D_square": 0,
            "refinement": True, "metric_stable": True},
        "cycle_kernel": native["cycle"] == {"codimension": 2, "projective_monomials": 153,
            "descent": True, "saturated": True},
        "Fermat_kernel": native["Fermat"] == {"rational": 1860, "orbits": 310,
            "primitive_rank": 1860, "total_rank": 1861, "receivers": 4, "Fourier": True},
        "K2_scoped": native["K2"] == {"absolute_cap": False, "bounded_no_go": True,
            "global_no_go": False, "graph_boundary": True},
        "orthogonal_scoped": native["orthogonal"] == {"Morita_corner_index": 2, "Morita_positive": 0,
            "polar_interval": True, "full_Kahler": False, "Fox_edgewise": True, "Fox_surface": False},
        "reflection_scoped": native["reflection"] == {"promoted": 8, "open": 6, "rejected": 6,
            "external_checker": True},
        "documents_integrated": all(data["integration"]["typed"].values()) and
                                all(data["integration"]["roadmap"].values()),
        "scope12": len(data["scope_stops"]) == 12,
        "no_replay": data["historical_work_replays"] == 0,
    }


def synthesis_checks(data):
    text = (ROOT / "theory-148.md").read_text()
    required = (
        "Claim 148.200", "Scoped synthesis theorem", "1,860", "310", "3,240", "1,380",
        "Ramanujan", "local-to-global", "multiscale", "bi-relative", "Morita", "Fox--Corlette",
        "classic Hodge conjecture remains open", "Freeze evidence, not ontology",
    )
    return {**common_checks(6501, data), "prefix199": data["assurance"]["chain"]["count"] == 199,
            "required_synthesis": all(x in text for x in required),
            "scope_stops_listed": all(x in text for x in
                ("integral saturation", "deformation transport", "absolute higher-Chow cap",
                 "full coupled Kähler", "primitive positive Morita", "surface Fox--Corlette"))}


def run(work, write=False):
    if write and work == 6500:
        materialize(work, ENTRIES, SLUGS)
    data = compute(last=work - 1)
    checks = common_checks(work, data) if work == 6500 else synthesis_checks(data)
    if work == 6500:
        checks["prefix198"] = data["assurance"]["chain"]["count"] == 198
    if write:
        (PANEL if work == 6500 else SYNTHESIS).write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    out = emit(work, SLUGS[work], {"document": ENTRIES[work][0],
               "panel": (PANEL if work == 6500 else SYNTHESIS).name,
               "result": data, "authority": data["authority"]}, checks, write=write)
    if out["failures"]:
        raise SystemExit({"work": work, "checks": out["checks"]})


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(6500, 6501), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
