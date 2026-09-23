#!/usr/bin/env python3
"""Seal the bounded Theory249 mathematical synthesis and evidence hashes."""
from __future__ import annotations

import argparse

from theory241_common import ROOT, file_digest, load, seal, valid_digest, write_json


DOCUMENTS = (
    "theory249.md", "theory249-plan.md", "theory249-blind-halo.md",
    "theory249-lean-correction.md", "theory249-hodge-agent.md",
    "theory249-surface-gram.md", "theory249-db-boundary.md",
    "theory249-corpus-surprise-agent.md", "theory249-filtered-spc-agent.md",
    "theory249-filtered-spc.md", "theory249-search.md",
    "theory249-policy.md", "theory249-independent-review.md",
    "theory249-conditioned-halo.md",
    "global-relation-complex-roadmap.md",
)
EVIDENCE = (
    "theory249-hodge-agent.json", "theory249-surface-gram.json",
    "theory249-filtered-clients.json", "theory249-search.json",
    "theory249-policy.json", "theory249-policy-trajectories.json",
)
LEAN = (
    "env-lean/EnvLean/Theory248Tangent249.lean",
    "env-lean/EnvLean/FilteredSPC249.lean",
)


def build(write=False):
    parent = load("theory248-synthesis.json")
    checks = {
        "parent_valid": valid_digest(parent) and parent["failures"] == 0,
        "all_evidence_valid": all(valid_digest(load(path)) and
                                  load(path).get("failures", 0) == 0
                                  for path in EVIDENCE),
        "all_document_hashes": all(bool(file_digest(path)) for path in DOCUMENTS),
        "both_Lean_sources_present": all(bool(file_digest(path)) for path in LEAN),
        "hodge_exact": load("theory249-hodge-agent.json")["check_count"] == 15,
        "gram_exact": load("theory249-surface-gram.json")["check_count"] == 10,
        "filtered_clients_exact": load("theory249-filtered-clients.json")["check_count"] == 10,
        "search_guarded": load("theory249-search.json")["automatic_promotions"] == 0,
        "policy_no_update": not load("theory249-policy.json")["model_update"],
        "hard_gates_still_open": parent["benchmark_results"]["hard_open"] == 15,
    }
    if not all(checks.values()):
        raise AssertionError([k for k, v in checks.items() if not v])
    result = seal({
        "schema": "Theory249-Hodge-FilteredSPC-synthesis-v1",
        "baseline_commit": "d14b34c0554c6759b9b65bfc15932b0b74a807f9",
        "parent_digest": parent["digest"],
        "headline_discoveries": [
            "selected Theory248 flat class has reduced split-axis Hodge locus in one explicit nonsplit two-parameter octic slice",
            "t=plus-or-minus-2 curve factors have explicit semistable genus-three tails and factor-level elliptic limit; fourfold Chow remains open",
            "presented two-class nonline Fermat-surface Gram block has Smith factors 8 and 24, without full-lattice saturation",
            "FilteredSPC has a finite-target theorem and Lean-checked finite kernel; two unlike exact clients pass, ETP proof fibres remain a no-certified-grade instance",
        ],
        "benchmark_results": {
            "hard_open": 15, "hard_discharges": 0,
            "scoped_positive_instances": 3,
            "scoped_negative_separators": 2,
            "unchanged_clients": ["categorical-kahler", "discrete-lie",
                                  "condensed-perfectoid"],
        },
        "authority_boundary": [
            "receiver-local restricted Hodge-period and curve-boundary arguments with finite exact monomial support",
            "Lean formalizes finite monomial and FilteredSPC algebra, not geometric Hodge or analytic completion",
            "integral Smith result is only a displayed rank-two Gram block",
            "ETP route sharing is retrieval/prefix structure, not a certified additive filtered compressor",
            "trajectory policy is evaluated without learned update or authority",
            "fresh skeptical subagent stopped at usage limit; main-integrator review is explicit, not independent-agent review",
        ],
        "recurrent_lanes": {
            "blind_four_client_halo": "ran-and-committed-before-conditioned-work",
            "conditioned_four_client_halo": "ran-Hodge-scoped-three-no-change",
            "read_only_corpus": "ran-three-mirrored-primary-sources-and-pinned-manuscript",
            "orthogonal_surprise": "ran-finite-poset-HPL-and-integral-Gram-lead",
            "skeptical_review": "main-integrator-ran-fresh-agent-failed-shared-usage-limit",
            "trajectory_policy": "evaluated-no-learned-update",
            "selective_Lean": "both-modules-built",
            "historical_replays": "zero-no-changed-dependency-except-required-parent-receipt",
        },
        "successor_frontier": [
            "Find a new flat nonsplit octic Hodge class that survives an exact period test, construct its native cycle and normalized same-family filtered comparison",
            "Resolve the actual t=plus-or-minus-2 fourfold total space and calculate componentwise exceptional Chow and weight-filtered periods",
            "Assemble integral 127-line and nonline-curve inclusion matrix against a separately certified full Hodge lattice",
            "Construct a full relative DB mixed chain transfer with all Hochschild lengths, Tate signs and integral hostile",
            "Seek an effective additive filtration on one proof fibre or retain the bounded no-FilteredSPC certificate while mechanizing a quotient-effective client",
        ],
        "document_hashes": [{"path": path, "sha256": file_digest(path)} for path in DOCUMENTS],
        "evidence_hashes": [{"path": path, "sha256": file_digest(path)} for path in EVIDENCE],
        "lean_hashes": [{"path": path, "sha256": file_digest(path)} for path in LEAN],
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()),
        "failures": 0, "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory249-synthesis.json", result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    row = build(args.write)
    print({"checks": row["check_count"], "passed": row["passed"],
           "digest": row["digest"]})
