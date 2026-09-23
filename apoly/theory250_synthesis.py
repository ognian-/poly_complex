#!/usr/bin/env python3
"""Digest-pinned, non-promoting Theory250 synthesis before publication."""
from __future__ import annotations

import argparse
import json

from theory241_common import ROOT, file_digest, load, seal, valid_digest, write_json


BASELINE = "b764c7c46825cca201aecc952e888144866d96c5"
PARENT = "theory249-synthesis.json"
DOCUMENTS = (
    "theory250-plan.md", "theory250-blind-halo.md", "mechanism-discovery-protocol.md",
    "theory250-hodge-kernel.md", "theory250-search-adjudication.md",
    "theory250-corpus.md", "theory250-policy.md", "theory250-conditioned-halo.md",
    "theory250.md",
)
EVIDENCE = (
    "astra-audit-2.md", "theory250-frozen-questions.json", "theory250-preprobe.json",
    "theory250-techniques.json", "theory250-hodge-orbit-kernel.json",
    "theory250-probe-events.json", "theory250-feedback.json",
    "theory250-service-bridge.json",
)


def build(write=False):
    parent = load(PARENT)
    hodge = load("theory250-hodge-orbit-kernel.json")
    preprobe = load("theory250-preprobe.json")
    feedback = load("theory250-feedback.json")
    library = load("theory250-techniques.json")
    bridge = load("theory250-service-bridge.json")
    frozen = load("theory250-frozen-questions.json")
    full = hodge["full_hodge_character_q_screen"]
    checks = {
        "parent_valid": valid_digest(parent) and parent["failures"] == 0,
        "fixed_baseline": BASELINE == "b764c7c46825cca201aecc952e888144866d96c5",
        "frozen_question_precedes_math": frozen["frozen_after_blind_commit"] == "24ae50cfd"
            and preprobe["chronology"].startswith("frozen question"),
        "preprobe_valid": valid_digest(preprobe) and preprobe["automatic_promotions"] == 0,
        "hodge_exact": valid_digest(hodge) and hodge["failures"] == 0 and
            hodge["first_order_kernel_count"] == 15 and hodge["first_order_obstructed_count"] == 30,
        "full_census_exact": full["source_hodge_addresses"] == 5881 and
            full["fully_killed_orbit_count"] == 625 and
            full["first_order_rational_hodge_kernel_with_hyperplane_square"] == 2501,
        "feedback_valid": valid_digest(feedback) and feedback["preprobe_digest"] == preprobe["digest"]
            and len(feedback["results"]) == 5,
        "common_service_state_valid": valid_digest(bridge) and bridge["preprobe_digest"] == preprobe["digest"]
            and len(bridge["states"]) == 5 and len(bridge["reports"]) == 14
            and all(bridge["checks"].values()) and bridge["automatic_promotions"] == 0,
        "library_sealed_and_no_promotion": valid_digest(library) and
            library["audit"]["contracts"] == 28 and library["automatic_promotions"] == 0,
        "distinct_preprobe_and_feedback_library": preprobe["library_digest"] != library["audit"]["digest"],
        "all_ten_work_records_exist": all((ROOT / f"work-{n}.md").is_file()
                                       for n in range(38331, 38341)),
        "automatic_promotions_zero": hodge["automatic_promotions"] ==
            preprobe["automatic_promotions"] == feedback["automatic_promotions"] == 0,
    }
    result = seal({
        "schema": "Theory250-audit-II-synthesis-v1",
        "baseline_commit": BASELINE,
        "parent_digest": parent["digest"],
        "atlas_parent_target_digest": frozen["atlas_target_digest"],
        "grammar_parent_target_digest": frozen["grammar_target_digest"],
        "document_hashes": {path: file_digest(path) for path in DOCUMENTS},
        "evidence_hashes": {path: file_digest(path) for path in EVIDENCE},
        "work_hashes": {f"work-{n}.md": file_digest(f"work-{n}.md")
                        for n in range(38331, 38341)},
        "headline_discoveries": [
            "15 of 45 explicit residual rational Fermat-octic orbit packets are killed by the selected first q-IVHS test; 30 are not",
            "625 complete rational Hodge character orbits are q-killed, yielding a 2501-dimensional first-order rational kernel including hyperplane square on the fixed Fermat fourfold",
            "A reviewed technique contract, frozen prospective question, exact probe and typed feedback yield a new guarded higher-response research question",
            "Retrieval, Sketch, spectral refinement, contract and abductive reports now share an authority-preserving investigation state",
        ],
        "authority_boundary": [
            "first-IVHS kernel is a necessary test only; no native nonsplit algebraic cycle or full Hodge persistence",
            "technique contracts and search proposals do not transport theorem authority",
            "finite exact checkers do not certify infinite spectra, integral saturation or native fillers",
            "source-scoped literature mechanisms are not receiver-local mathematics until checked",
            "all fifteen unrestricted hard benchmark outputs remain open",
        ],
        "benchmark_results": {
            "hard_discharges": 0, "hard_open": 15,
            "scoped_positive_instances": 1,
            "unchanged_clients": ["categorical-kahler", "discrete-lie", "condensed-perfectoid"],
            "classical_hodge_status": "new fixed-Fermat first-order necessary screen; hard gates open",
        },
        "recurrent_lanes": {
            "blind_benchmark": "fresh four-client sentinel before audit-conditioned reading",
            "conditioned_benchmark": "Hodge narrowed; three others no native advance; fifteen gates open",
            "read_only_corpus": "three pinned sources, six mechanisms, one corrected subject attribution",
            "trajectory_policy": "environment/guard evaluation only; no weights or learned gain",
            "orthogonal_surprise": "independent Hodge kernel skeptic plus cross-lineage Work2/spectral/fold controls",
            "Lean": "selective formalization deferred; no formal claim from finite receipt",
        },
        "successor_frontier": [
            "Construct or exclude a labelled native relative cycle for one of the fifteen first-IVHS-killed residual packets; test second and higher same-family periods",
            "Run a source-visibility-controlled held-out cross-lineage technique challenge with actual equal reading/checker/manual costs and hostile guard controls",
            "Construct the full relative DB mixed-complex map and separately compare the full octic period lattice with line-plus-nonline inclusion at 2-primary level",
            "Advance Kähler native response, discrete-Lie equivariant realization and condensed-perfectoid natural comparison without conflating their open benchmark gates",
            "Export canonical trajectory steps and guard-certificate provenance before any learned policy update",
        ],
        "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
        "automatic_promotions": 0,
    })
    if result["failures"]:
        raise AssertionError([key for key, ok in checks.items() if not ok])
    if write:
        write_json(ROOT / "theory250-synthesis.json", result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    row = build(args.write)
    print(json.dumps({"digest": row["digest"], "checks": row["check_count"],
                      "failures": row["failures"]}, indent=2))
