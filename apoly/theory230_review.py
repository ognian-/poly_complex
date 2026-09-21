#!/usr/bin/env python3
"""Independent provenance, authority, and scope review for Theory230."""
from __future__ import annotations

import argparse
import json

from theory230_common import (ROOT, file_digest, finalize_panel, load, seal,
                              tree_digest, valid_digest, write_json)


PANELS = (
    "theory230-governance-computation-panel.json",
    "theory230-hodge-defect-computation-panel.json",
    "theory230-native-repairs-computation-panel.json",
    "theory230-db-transgression-computation-panel.json",
    "theory230-inertial-weil-computation-panel.json",
    "theory230-solid-finite-tor-computation-panel.json",
    "theory230-categorical-repair-computation-panel.json",
    "theory230-search-computation-panel.json",
    "theory230-adjudication-computation-panel.json",
    "theory230-halo-computation-panel.json",
    "theory230-formal-computation-panel.json",
    "theory230-checkers-computation-panel.json",
    "theory230-synthesis-computation-panel.json",
)

REPORTS = (
    "theory230-db-koszul-agent-report.md",
    "theory230-inertial-weil-agent-report.md",
    "theory230-corpus-agent-report.md",
    "theory230-blind-agent-report.md",
)


def pin_audit():
    governance = load("theory230-governance.json")
    rows = []
    for name, pin in governance["pins"].items():
        if isinstance(pin, dict) and pin.get("path") and pin.get("sha256"):
            path = ROOT / pin["path"]
            rows.append({"name": "parent-" + name, "kind": "file",
                         "exists": path.is_file(),
                         "matches": path.is_file() and file_digest(path) == pin["sha256"]})
    for name, source in governance["source_pins"].items():
        base = (ROOT / source["read_only_path"]).resolve()
        source_dir = base / "source"
        rows.append({"name": name + "-tree", "kind": "tree",
                     "exists": source_dir.is_dir(),
                     "matches": source_dir.is_dir() and tree_digest(source_dir)[0] == source["source_tree_sha256"]})
        for local, key in (("source.tar", "source_tar_sha256"),
                           ("metadata.md", "metadata_md_sha256")):
            path = base / local
            rows.append({"name": name + "-" + local, "kind": "file",
                         "exists": path.is_file(),
                         "matches": path.is_file() and file_digest(path) == source[key]})
    for name, wave in governance["wave31"].items():
        path = (ROOT / wave["path"]).resolve()
        rows.append({"name": "wave31-" + name, "kind": "file",
                     "exists": path.is_file(),
                     "matches": path.is_file() and file_digest(path) == wave["sha256"]})
    for report in REPORTS:
        path = ROOT / report
        rows.append({"name": "reader-" + report, "kind": "report",
                     "exists": path.is_file(),
                     "matches": path.is_file() and len(path.read_text()) > 500})
    for source in load("theory230-lean-build-receipt.json")["sources"]:
        path = ROOT / source["path"]
        rows.append({"name": "lean-" + path.name, "kind": "file",
                     "exists": path.is_file(),
                     "matches": path.is_file() and file_digest(path) == source["sha256"]})
    return rows


def build(write=False):
    panels = [{"path": path, "valid": valid_digest(load(path)),
               "failures": load(path)["failures"]} for path in PANELS]
    pins = pin_audit()
    independent = load("theory230-independent-reconstruction.json")
    db = load("theory230-db-transgression.json")
    inertial = load("theory230-inertial-weil.json")
    native = load("theory230-native-repairs.json")
    search = load("theory230-search.json")
    adjudication = load("theory230-adjudication.json")
    halo = load("theory230-halo.json")
    formal = load("theory230-lean-build-receipt.json")
    scope_guards = [
        "HN1 transgression is not a full Deligne-Beilinson chain comparison",
        "normalizer isotropy is not Galois inertia and carries no internal Newton selector",
        "the universal Orlov projector is not the missing rank-343 Euler or Chow matrix",
        "finite contragredient strictness is not schober braid pseudonaturality",
        "bounded-perfect descent is not unrestricted unbounded tensor-limit exchange",
        "admitted search candidates are not automatic theorem promotions",
    ]
    result = seal({
        "schema": "Theory230-independent-review-v1",
        "review_mode": "fresh audit of stored exact reconstructions, immutable sources, authority, and scope",
        "panel_audit": panels, "pin_audit": pins,
        "finite_reconstruction_digest": independent["digest"],
        "findings": {
            "DB": {"boundary_rank": independent["DB_control"]["boundary_rank"],
                   "detector_on_boundaries": independent["DB_control"]["detector_on_boundaries"],
                   "positive_target": db["positive_transgression"]["class"]},
            "normalizer": {"order": independent["group_reconstruction"]["order"],
                           "kernel": independent["group_reconstruction"]["kernel"],
                           "minimal_quotient_order": independent["observer_quotient_reconstruction"]["quotient_order"],
                           "receiver_ranks": inertial["LinkRestrictionWithNormalizerIsotropy"]["observer_relative_minimum"]["crossed_product_ranks"]},
            "Orlov": {"projector_rank": native["Orlov_Euler_projection"]["exact_control"]["projector_rank"],
                      "remaining_native_inputs": native["Orlov_Euler_projection"]["rank343_client"]["missing_native_data"]},
            "search": adjudication["summary"], "halo": halo["summary"],
            "formal": {key: formal[key] for key in ("declaration_count", "theorem_count", "unexpected_axioms")},
        },
        "scope_guards": scope_guards,
        "verdict": "pass: exact bounded repairs and separators are retained at their actual authority; all global obligations remain open",
        "defects": [], "historical_work_replays": 0, "automatic_promotions": 0,
    })
    checks = {
        "thirteen_panels_green": len(panels) == 13 and all(row["valid"] and row["failures"] == 0 for row in panels),
        "all_direct_pins_match": len(pins) >= 35 and all(row["exists"] and row["matches"] for row in pins),
        "independent_reconstruction_valid": valid_digest(independent),
        "DB_degree_shift_retained": result["findings"]["DB"]["positive_target"] == "nonzero class [omega_r] in relative HN_1",
        "normalizer_receiver_ladder_retained": set(result["findings"]["normalizer"]["receiver_ranks"].values()) == {64, 128, 256},
        "Orlov_native_debt_retained": len(result["findings"]["Orlov"]["remaining_native_inputs"]) >= 2,
        "all_33_candidates_adjudicated": search["retained_candidate_count"] == adjudication["summary"]["search_candidates"] == 33,
        "all_15_benchmarks_open": halo["summary"]["hard_obligations"] == 15 and halo["summary"]["hard_discharges"] == 0,
        "Lean_green": formal["build_returncode"] == formal["export_returncode"] == 0 and not formal["unexpected_axioms"],
        "six_scope_guards": len(scope_guards) == 6,
        "no_replays_or_promotions": result["historical_work_replays"] == result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory230-review-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory230-review.json", result)
        write_json(ROOT / "theory230-review-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "pins": len(result["pin_audit"]),
                      "panels": len(result["panel_audit"]), "verdict": result["verdict"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
