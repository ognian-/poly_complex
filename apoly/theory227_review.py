#!/usr/bin/env python3
"""Freeze independent exactness and provenance reviews of Theory227."""
from __future__ import annotations

import argparse
import json

from theory227_common import ROOT, file_digest, finalize_panel, load, seal, valid_digest, write_json


CORE = ("governance", "harmonic-receiver", "building-overlap", "planar-context",
        "named-clients", "sources", "halo-registry", "search", "surprise",
        "deep-attacks", "engine", "adjudication", "formal", "halo-live")


def build(write=False):
    panels = {name: load(f"theory227-{name}-computation-panel.json") for name in CORE}
    harmonic, building, planar, named, sources, search, surprise, engine = (
        load(f"theory227-{name}.json") for name in
        ("harmonic-receiver", "building-overlap", "planar-context", "named-clients",
         "sources", "search", "surprise", "engine"))
    registry = load("theory227-halo-registry.json")
    lean = load("theory227-lean-build-receipt.json")
    exact = {
        "role": "fresh skeptical exact reviewer", "agent_instance": "t227_exact_reviewer",
        "verdict_after_repairs": "pass",
        "independently_reconstructed": {
            "harmonic": {"checks": 16, "result_digest": harmonic["digest"],
                         "scratch_sage_sha256": "d48df5cc9d2b3cac23bcaf78e45f40892b6fe2f940ec75a04ddb276462560d27",
                         "scratch_json_sha256": "20f8984a2754bc79fcf9c91cf19145d236941fbf9e3ec4cfbaa8288797212963"},
            "building": {"checks": 16, "result_digest": building["digest"],
                         "scratch_json_sha256": "562298e14dae5e32a312d9688670b00e0223e4198371a2fc1bfe4778f13e2975"},
            "planar": {"checks": 15, "result_digest": planar["digest"],
                       "scratch_json_sha256": "f74707c7a9f80e3991a52ebaccad2268aacb12f478e93d3e212c9a362f57b39c"},
        },
        "repairs_required_and_applied": [
            "induced D8 replacement classified as chain correspondence, not cellular map",
            "88 completion edges classified as evaluator-generated bounded edges, not source-licensed rules",
            "intermediate normalizer-kernel event classified as guard-and-continue, not an unresolved stop",
        ],
        "scope_stops": [
            "formal completion is not native filling", "finite building overlap is not measurable globalization",
            "bounded planar confluence is not presentation completeness", "matrix exactness is not source authority",
        ],
        "raw_transport_log_retained": False,
    }
    provenance = {
        "role": "fresh provenance and authority reviewer", "agent_instance": "t227_provenance_reviewer",
        "verdict_after_repairs": "pass",
        "repairs_required_and_applied": [
            "all baseline readers use immutable benchmark manifest-v4",
            "governance seals the pre-frontier construction boundary rather than mutable HEAD",
            "reduced diagonal is not described as a hard primitive Hodge class",
            "no independent filtered-period comparison is claimed",
            "Stacks 058Q property descent is separated from 023N effective module descent",
            "ordinary-module duality does not license solid tensor-limit theory",
            "algebraic split descent is separated from v-cover classification and solid descent",
            "harmonic candidate name states that source license is required",
        ],
        "authority_partition": {
            "safe": ["exact finite matrices and ranks", "kernel-checked reusable algebra",
                     "claim-local source consequences", "bounded manually adjudicated candidates"],
            "withheld": ["source-native harmonic receiver", "higher-codimension Hodge theorem",
                         "filtered-period comparison", "solid or nonsplit v-descent",
                         "measurable building rigidity", "unbounded planar presentation"],
        },
        "raw_transport_log_retained": False,
    }
    result = seal({
        "schema": "Theory227-independent-review-v1", "exact_review": exact,
        "provenance_review": provenance,
        "reviewed_panel_digests": {name: row["digest"] for name, row in panels.items()},
        "Lean_receipt": lean["digest"], "hard_obligations": 15,
        "hard_discharges": [], "automatic_promotions": 0,
        "publication_verdict": "pass after incorporated terminology, lineage, source, and automaton repairs",
    })
    unified = engine["three_automata_and_meta_grammar"]["unified_events"]
    checks = {
        "all_core_panels_valid_and_green": all(valid_digest(row) and row["failures"] == 0 for row in panels.values()),
        "building_is_chain_not_cellular": "not a cellular incidence map" in building["source_replacement_theorem"]["construction"],
        "completion_not_source_licensed": any("not source-licensed rules" in row["observation"] for row in surprise["surprises"]),
        "normalizer_guard_continues": next(row for row in unified if row["occurrence_automaton"] == "retain-normalizer-kernel")["prospective_automaton"] == "guard-and-continue",
        "manual_stops_are_terminal": all(row["step"] == 4 for row in unified if row["prospective_automaton"] == "request-manual-input"),
        "harmonic_source_license_absent": harmonic["source_license_verdict"]["status"] == "not supplied",
        "harmonic_search_name_safe": "HarmonicReceiverCandidateRequiringSourceLicense" in json.dumps(search),
        "Hodge_primitive_and_period_overclaims_absent": "primitive_diagonal" not in json.dumps(named) and "period_comparison" not in json.dumps(named),
        "idempotent_limit_is_local": "not source-licensed solid theory" in next(row for row in sources["sources"] if row["id"] == "FINITE-PROJECTIVE-DUAL")["use"],
        "seven_claim_local_sources": len(sources["sources"]) == 7,
        "fifteen_open_zero_discharge": registry["open_hard_obligation_count"] == 15 and not result["hard_discharges"],
        "Lean_receipt_valid_and_current": valid_digest(lean) and all(row["sha256"] == file_digest(row["path"]) for row in lean["sources"]),
        "no_unexpected_axioms": not lean["unexpected_axioms"],
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory227-review-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory227-review.json", result)
        write_json(ROOT / "theory227-review-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "verdict": result["publication_verdict"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
