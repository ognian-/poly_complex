#!/usr/bin/env python3
"""Seal the bounded Theory248 mathematical synthesis and evidence hashes."""
from __future__ import annotations

import argparse

from theory241_common import ROOT, file_digest, load, seal, valid_digest, write_json


DOCUMENTS = [
    "theory248.md", "theory248-plan.md", "theory248-blind-halo.md",
    "theory248-relative.md", "theory248-relative-family-agent.md",
    "theory248-nonline.md", "theory248-orthogonal-agent.md",
    "theory248-semistable.md", "theory248-corpus-semistable-agent.md",
    "theory248-db-companion.md", "theory248-independent-review.md",
    "theory248-conditioned-halo.md", "theory248-search.md",
    "theory248-policy.md", "theory248-formal.md",
]
EVIDENCE = [
    "theory248-relative.json", "theory248-nonline.json",
    "theory248-search.json", "theory248-policy.json",
    "theory248-policy-trajectories.json",
    "theory248-policy-action-registry.json",
]


def build(write=False):
    parent = load("theory247-synthesis.json")
    relative = load("theory248-relative.json")
    nonline = load("theory248-nonline.json")
    search = load("theory248-search.json")
    policy = load("theory248-policy.json")
    checks = {
        "parent_valid": valid_digest(parent),
        "relative_exact": valid_digest(relative) and relative["failures"] == 0
                          and relative["single_orbit_common_annihilator_monomials"] == 671
                          and relative["relative_tangent"]["rank_on_orbit_complex_span"] == 2,
        "nonline_exact": valid_digest(nonline) and nonline["failures"] == 0
                         and nonline["missing_nonline_characters"] == 48
                         and nonline["rational_orbit_count"] == 12,
        "search_guarded": valid_digest(search) and search["failures"] == 0
                          and search["check_count"] == 19
                          and search["automatic_promotions"] == 0,
        "policy_guarded": valid_digest(policy) and policy["failures"] == 0
                          and policy["check_count"] == 12
                          and policy["automatic_promotions"] == 0,
        "all_document_hashes": all(file_digest(path) for path in DOCUMENTS),
        "all_evidence_hashes": all(file_digest(path) for path in EVIDENCE),
    }
    if not all(checks.values()):
        raise AssertionError([name for name, passed in checks.items() if not passed])
    result = seal({
        "schema": "Theory248-relative-nonline-Hodge-synthesis-v1",
        "parent_digest": parent["digest"],
        "baseline_commit": "12fbde9c2298d8b31d03dc9b580a12475364ad7c",
        "headline_discoveries": [
            "One selected residual Fermat class has a native relative CH2 cycle on a smooth non-Fermat 3+3 split-sum octic pencil after a finite etale cover",
            "A relative decomposable CH3(Xt,1) regulator is nonzero on that family but has zero collision boundary",
            "Explicit nonline degree-eight Fermat-surface curves and graph transfer rationally span all 48 directions missing from line classes",
            "The DB/Connes two-cell is choice-dependent; semistable ray-to-exceptional Chow and full mixed comparison remain open",
        ],
        "exact_results": {
            "single_orbit_common_annihilator_monomials": 671,
            "selected_family_tangent_rank": 2,
            "selected_family_tangent_kernel": 2,
            "nonline_surface_missing_characters": 48,
            "nonline_surface_rational_orbits": 12,
            "search_checks": 19, "policy_checks": 12,
        },
        "benchmark_results": {
            "hard_open": 15, "hard_discharges": 0,
            "scoped_completed_instances": 2,
            "unchanged_clients": ["categorical-kahler", "discrete-lie", "condensed-perfectoid"],
        },
        "recurrent_lanes": {
            "fresh_blind_halo": "ran-and-committed-before-conditioned-work",
            "conditioned_four_client_halo": "ran-scoped-Hodge-advance-other-three-no-change",
            "read_only_corpus_roles": "ran-primary-source-guard-audit",
            "orthogonal_surprise": "ran-and-produced-explicit-nonline-curve",
            "skeptical_review": "ran-and-qualified-DB-choice-dependence",
            "driven_multiscale_search": "ran-blind-and-conditioned-v3-with-relaxation",
            "trajectory_policy": "evaluated-no-learned-update",
            "selective_Lean": "evaluated-deferred-no-toolchain-no-formal-shadow",
        },
        "authority_boundary": [
            "receiver-local restricted relative Chow construction and independent geometric review",
            "receiver-local fixed-surface nonline divisor construction and exact character census",
            "source-scoped join and regulator contacts, chosen DB two-cell",
            "search and policy candidate receipts are not proofs",
            "all unrestricted classical Hodge and 14 other hard benchmark obligations remain open",
        ],
        "successor_frontier": [
            "Native nonsplit relative Chow cycle from the selected Fermat orbit, with a same-family filtered-period comparison",
            "Regular model for the distinct t=plus-or-minus-2 split-pencil degeneration and its own exceptional Chow specialization",
            "Deck-equivariant oriented ray-to-exceptional-Chow cospan for the selected collision with integral 2-primary control",
            "Integral Smith matrix from explicit nonline curves plus the 127-line packet against a separately certified lattice",
            "Full relative DB mixed-complex chain model extending the chosen degree-one two-cell",
            "Retain bounded blind/conditioned abductive routes and seek an exact adapter without promoting source proximity",
        ],
        "document_hashes": [{"path": path, "sha256": file_digest(path)} for path in DOCUMENTS],
        "evidence_hashes": [{"path": path, "sha256": file_digest(path)} for path in EVIDENCE],
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()),
        "failures": 0, "historical_work_replays": 0, "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory248-synthesis.json", result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    row = build(args.write)
    print({"checks": row["check_count"], "passed": row["passed"],
           "nonline_missing": row["exact_results"]["nonline_surface_missing_characters"]})
