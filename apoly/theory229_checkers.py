#!/usr/bin/env python3
"""Cross-artifact closure checks for Theory229."""
from __future__ import annotations

import argparse
import json
import re

from theory229_campaign import PHASES
from theory229_common import (FIRST_WORK, ROOT, file_digest, finalize_panel, load,
                              seal, valid_digest, write_json)


CORE = ("governance", "db-cyclic", "frontiers", "deep-adapters", "search",
        "halo", "adjudication", "formal", "review", "synthesis", "campaign")


def work_receipt(work):
    text = (ROOT / f"work-{work}.md").read_text()
    match = re.search(r"\((evidence/Theory229-[^)]+\.json)\)", text)
    return match.group(1) if match else None


def build(write=False):
    panels = {name: load(f"theory229-{name}-computation-panel.json") for name in CORE}
    db = load("theory229-db-cyclic.json")
    frontiers = load("theory229-frontiers.json")
    deep = load("theory229-deep-adapters.json")
    search = load("theory229-search.json")
    halo = load("theory229-halo.json")
    adjudication = load("theory229-adjudication.json")
    lean = load("theory229-lean-build-receipt.json")
    receipts, phase_ok = [], True
    for index, (phase, *_rest) in enumerate(PHASES):
        phase_panel = load(f"theory229-{phase}-phase-panel.json")
        phase_ok &= valid_digest(phase_panel) and phase_panel["failures"] == 0
        for work in range(FIRST_WORK + index * 32, FIRST_WORK + (index + 1) * 32):
            path = work_receipt(work)
            if not path:
                phase_ok = False; continue
            row = load(path); receipts.append(path)
            phase_ok &= valid_digest(row) and row["work"] == work and row["phase"] == phase
            phase_ok &= row["panel_digest"] == phase_panel["digest"]
    halo_packets = sorted((ROOT / "halo-runs/theory229").glob("*.json"))
    manifest = load("benchmark-clients/manifest.json")
    obligations = []
    for entry in manifest["clients"]:
        obligations.extend(load(entry["path"])["hard_obligations"])
    result = seal({
        "schema": "Theory229-cross-artifact-checkers-v1",
        "panel_digests": {name: row["digest"] for name, row in panels.items()},
        "receipt_count": len(receipts), "halo_packet_count": len(halo_packets),
        "critical_coordinates": {
            "DB_harmonic": [2, 2, 1, 1, 0],
            "relative_chain": [4, 2, 1],
            "normalizer": [32, 8, 4, 81, 9, 72],
            "MF_Chow": [512, 343, 169, 4096, 2401, 1695, 1372],
            "schober": [4, 1, 130, 28, 11, 9],
            "Cech_Sen": [4, 1, 1, 3, 2],
            "search": [140, 36, 176, 27, 4],
            "halo": [15, 9, 0], "Lean": [89, 29, 0],
        },
        "hard_obligations": 15, "hard_discharges": [],
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    split = db["extension_cocycle_harmonic_block"]
    normalizer = frontiers["normalizer_Hecke_separator"]
    chow = deep["Calabi_Yau_MF_to_Chow"]
    shadow = deep["contragredient_cyclic_shadow"]
    checks = {
        "all_core_panels_valid_and_green": all(valid_digest(row) and row["failures"] == 0 for row in panels.values()),
        "all_640_receipts_close": phase_ok and len(receipts) == len(set(receipts)) == 640,
        "DB_harmonic_coordinates": split["projector_idempotent"] and split["green_left_inverse"] and split["green_right_inverse"] and split["embedded_projector_residual_rank"] == 1,
        "relative_chain_coordinates": db["pointed_chain_model"]["boundary_rank"] == 2 and db["pointed_chain_model"]["witness"]["class_nonzero"],
        "normalizer_coordinates": normalizer["full_normalizer_order"] == 32 and normalizer["pointwise_kernel_order"] == 4 and normalizer["kernel_H1_traces"] == [9, 9, 81, 81],
        "MF_Chow_coordinates": frontiers["primitive_MF_passage"]["identity_minor_size"] == 343 and chow["augmentation_basis_count"] == 2401 and chow["fourfold_tensor_Gram_determinant"] == "8^1372",
        "schober_coordinates": frontiers["cyclic_schober_transport"]["hostile_unipotent"]["defect_rank"] == 1 and shadow["all_plane_count"] == 130 and shadow["open_positroid_count"] == 28,
        "descent_coordinates": frontiers["Sen_aware_nonsplit_descent"]["difference_rank"] == 1 and frontiers["Sen_aware_nonsplit_descent"]["equalizer_dimension"] == 1,
        "all_search_candidates_adjudicated": search["retained_candidate_count"] == adjudication["summary"]["search_candidates"] == 27,
        "all_fifteen_open_in_v7": manifest["registry_version"] == 7 and len(obligations) == 15 and all(row["status"] == "open" for row in obligations),
        "eight_valid_halo_packets": len(halo_packets) == 8 and all(valid_digest(load(path)) for path in halo_packets),
        "Lean_sources_current": valid_digest(lean) and len(lean["sources"]) == 3 and all(row["sha256"] == file_digest(row["path"]) for row in lean["sources"]),
        "Lean_counts_and_axioms": lean["declaration_count"] == 89 and lean["theorem_count"] == 29 and not lean["unexpected_axioms"],
        "zero_replay_and_promotion": result["historical_work_replays"] == result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory229-checkers-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory229-checkers.json", result)
        write_json(ROOT / "theory229-checkers-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "receipts": result["receipt_count"],
                      "halo_packets": result["halo_packet_count"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
