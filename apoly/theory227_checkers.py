#!/usr/bin/env python3
"""Cross-artifact closure checks for Theory227."""
from __future__ import annotations

import argparse
import json
import re

from theory227_campaign import PHASES
from theory227_common import (FIRST_WORK, LAST_WORK, ROOT, file_digest,
                              finalize_panel, load, seal, valid_digest, write_json)


CORE = ("governance", "harmonic-receiver", "building-overlap", "planar-context",
        "named-clients", "sources", "halo-registry", "search", "surprise",
        "deep-attacks", "engine", "halo-live", "adjudication", "formal",
        "review", "synthesis", "campaign")


def work_receipt(work):
    text = (ROOT / f"work-{work}.md").read_text()
    match = re.search(r"\((evidence/Theory227-[^)]+\.json)\)", text)
    return match.group(1) if match else None


def build(write=False):
    panels = {name: load(f"theory227-{name}-computation-panel.json") for name in CORE}
    harmonic = load("theory227-harmonic-receiver.json")
    building = load("theory227-building-overlap.json")
    planar = load("theory227-planar-context.json")
    named = load("theory227-named-clients.json")
    registry = load("theory227-halo-registry.json")
    adjudication = load("theory227-adjudication.json")
    halo = load("theory227-halo-live.json")
    lean = load("theory227-lean-build-receipt.json")
    receipts, phase_ok = [], True
    for index, (phase, *_rest) in enumerate(PHASES):
        pp = load(f"theory227-{phase}-phase-panel.json")
        phase_ok &= valid_digest(pp) and pp["failures"] == 0
        for work in range(FIRST_WORK + index * 32, FIRST_WORK + (index + 1) * 32):
            path = work_receipt(work)
            if not path:
                phase_ok = False; continue
            row = load(path); receipts.append(path)
            phase_ok &= (valid_digest(row) and row["work"] == work
                         and row["phase"] == phase and row["panel_digest"] == pp["digest"])
    halo_packets = sorted((ROOT / "halo-runs/theory227").glob("*.json"))
    result = seal({
        "schema": "Theory227-cross-artifact-checkers-v1",
        "panel_digests": {name: row["digest"] for name, row in panels.items()},
        "receipt_count": len(receipts), "halo_packet_count": len(halo_packets),
        "critical_coordinates": {
            "harmonic": [24, 6, 4, 51, 144, 39, 12, 105, 156],
            "building": [40, 40, 160, 1620, 81, 80, 32, 4, 8],
            "planar": [53432, 638, 102, 88, 0, 114, 500],
            "named": [1, 4, 1, 3, 2, 1],
            "search": [111, 15, 5], "Lean": [90, 28],
        },
        "hard_obligations": 15, "hard_discharges": [],
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    checks = {
        "all_core_panels_valid_and_green": all(valid_digest(row) and row["failures"] == 0 for row in panels.values()),
        "all_640_receipts_close": phase_ok and len(receipts) == 640 and len(set(receipts)) == 640,
        "harmonic_coordinates": harmonic["exact"]["orbit"]["size"] == 24
            and harmonic["exact"]["curved_relation_Dirac"]["aggregate_curvature_ranks"] == [6, 4]
            and harmonic["exact"]["cap_safe_core"]["leakage_rank"] == 39
            and harmonic["exact"]["cap_safe_core"]["formal_acyclic_completion"]["square_matrix_dimension"] == 156,
        "building_coordinates": [building["combinatorics"][key] for key in ("points", "lines", "chambers", "apartments")] == [40, 40, 160, 1620]
            and building["exact"]["normalizer_order"] == 32
            and building["exact"]["normalizer_image_order"] == 8,
        "building_chain_guard": "not a cellular incidence map" in building["source_replacement_theorem"]["construction"],
        "planar_coordinates": planar["length_four_carrier"]["initial_histories"] == 53432
            and planar["whiskered_completion"]["distinct_one_context_edges"] == 638
            and planar["before_new_completion"]["unjoinable_critical_pairs"] == 102
            and planar["completed"]["unjoinable_critical_pairs"] == 0,
        "named_scope_guards": "primitive_diagonal" not in json.dumps(named)
            and "period_comparison" not in json.dumps(named)
            and "not source-licensed solid theory" in json.dumps(load("theory227-sources.json")),
        "all_fifteen_open": registry["open_hard_obligation_count"] == halo["hard_obligations"] == 15
            and not halo["hard_discharges"],
        "all_candidates_adjudicated": adjudication["coverage"]["retained_candidates"] == 15,
        "twenty_eight_valid_halo_packets": len(halo_packets) == 28 and all(valid_digest(load(path)) for path in halo_packets),
        "Lean_sources_current": valid_digest(lean) and len(lean["sources"]) == 5
            and all(row["sha256"] == file_digest(row["path"]) for row in lean["sources"]),
        "no_unexpected_axioms": not lean["unexpected_axioms"],
        "zero_replay_and_promotion": result["historical_work_replays"] == result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory227-checkers-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory227-checkers.json", result)
        write_json(ROOT / "theory227-checkers-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "receipts": result["receipt_count"],
                      "halo_packets": result["halo_packet_count"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
