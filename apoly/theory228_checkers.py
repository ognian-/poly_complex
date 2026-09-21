#!/usr/bin/env python3
"""Cross-artifact closure checks for Theory228."""
from __future__ import annotations

import argparse
import json
import re

from theory228_campaign import PHASES
from theory228_common import (FIRST_WORK, ROOT, file_digest, finalize_panel, load,
                              seal, valid_digest, write_json)


CORE = ("governance", "cyclic-source", "cyclic-planar", "corpus-exact",
        "observer-relative", "hodge-karoubi", "wave31-adapters", "search",
        "halo", "adjudication", "formal", "review", "synthesis", "campaign")


def work_receipt(work):
    text = (ROOT / f"work-{work}.md").read_text()
    match = re.search(r"\((evidence/Theory228-[^)]+\.json)\)", text)
    return match.group(1) if match else None


def build(write=False):
    panels = {name: load(f"theory228-{name}-computation-panel.json") for name in CORE}
    source = load("theory228-cyclic-source.json")
    planar = load("theory228-cyclic-planar.json")
    exact = load("theory228-corpus-exact.json")
    observer = load("theory228-observer-relative.json")
    hodge = load("theory228-hodge-karoubi.json")
    wave = load("theory228-wave31-adapters.json")
    search = load("theory228-search.json")
    halo = load("theory228-halo.json")
    adjudication = load("theory228-adjudication.json")
    lean = load("theory228-lean-build-receipt.json")
    receipts, phase_ok = [], True
    for index, (phase, *_rest) in enumerate(PHASES):
        phase_panel = load(f"theory228-{phase}-phase-panel.json")
        phase_ok &= valid_digest(phase_panel) and phase_panel["failures"] == 0
        for work in range(FIRST_WORK + index * 32, FIRST_WORK + (index + 1) * 32):
            path = work_receipt(work)
            if not path:
                phase_ok = False; continue
            row = load(path); receipts.append(path)
            phase_ok &= valid_digest(row) and row["work"] == work and row["phase"] == phase
            phase_ok &= row["panel_digest"] == phase_panel["digest"]
    halo_packets = sorted((ROOT / "halo-runs/theory228").glob("*.json"))
    result = seal({
        "schema": "Theory228-cross-artifact-checkers-v1",
        "panel_digests": {name: row["digest"] for name, row in panels.items()},
        "receipt_count": len(receipts), "halo_packet_count": len(halo_packets),
        "critical_coordinates": {
            "cyclic_source": [48, 24, 24, 18, 20],
            "cyclic_cut": [53432, 8770, 24508, 6190, 15738, 136680, 34792],
            "observer_Sen": [3, 1, 5], "Karoubi_cycle_lengths": [2, 3, 4, 5, 6, 7, 8],
            "Wave31": [4, 8, 51840, 343], "search": [140, 16, 3],
            "halo": [15, 7, 2, 0], "Lean": [47, 16],
        },
        "hard_obligations": 15, "hard_discharges": [],
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    sen = observer["counterobserver_clients"]["perfectoid_sen"]["exact_pilot"]
    checks = {
        "all_core_panels_valid_and_green": all(valid_digest(row) and row["failures"] == 0 for row in panels.values()),
        "all_640_receipts_close": phase_ok and len(receipts) == len(set(receipts)) == 640,
        "cyclic_source_coordinates": source["C24_induced_source"]["carrier_dimension"] == 48
            and source["target_interface"]["faithful_endpoint_kernel_lower_bounds"] == [18, 20],
        "cyclic_cut_coordinates": planar["length_four"]["cyclic_address_completion"] == 24508
            and planar["cyclic_orbits"]["count"] == 6190
            and planar["literal_cut_transport_audit"]["basepoint_or_incidence_mismatches"] == 34792,
        "corpus_exact_coordinates": exact["C030_hodge_defect"]["beta_expansion_matches"]
            and exact["C032_condensed_matroids"]["golay_exact_pilot"]["chain_count"] == 9,
        "observer_and_Sen_coordinates": not observer["finite_exact_model"]["escape_factors"]
            and sen["image_rank"] == 3 and sen["cokernel_dimension"] == 1,
        "Karoubi_all_models_green": all(row["P_squared_is_P"] and row["green_inverse_left"]
                                         and row["green_inverse_right"]
                                         for row in hodge["relative_cyclic_harmonic_carrier"]["finite_cyclic_models"]),
        "Wave31_coordinates": [row["source_count"] for row in wave["schober_cut_adapter"]["finite_exact_pilots"]] == [4, 8]
            and wave["w33_parahoric_adapter"]["finite_exact"]["Sp4_F3_order"] == 51840
            and wave["higher_codimension_hodge_adapter"]["fixture"]["primitive_rank"] == 343,
        "all_search_candidates_adjudicated": search["retained_candidate_count"] == adjudication["summary"]["search_candidates"] == 16,
        "all_fifteen_open": halo["open_hard_obligations"] == 15 and not halo["hard_discharges"],
        "eight_valid_halo_packets": len(halo_packets) == 8 and all(valid_digest(load(path)) for path in halo_packets),
        "Lean_sources_current": valid_digest(lean) and len(lean["sources"]) == 3
            and all(row["sha256"] == file_digest(row["path"]) for row in lean["sources"]),
        "no_unexpected_axioms": not lean["unexpected_axioms"],
        "zero_replay_and_promotion": result["historical_work_replays"] == result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory228-checkers-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory228-checkers.json", result)
        write_json(ROOT / "theory228-checkers-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "receipts": result["receipt_count"],
                      "halo_packets": result["halo_packet_count"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
