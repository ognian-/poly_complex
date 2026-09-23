#!/usr/bin/env python3
"""Seal the Theory247 mathematical synthesis after exact local checks."""
from __future__ import annotations

import argparse

from theory241_common import ROOT, file_digest, load, seal, valid_digest, write_json


DOCUMENTS = [
    "theory247.md", "theory247-plan.md", "theory247-blind-halo.md",
    "theory247-wave33-adjudication.md", "theory247-corpus.md",
    "theory247-explicit-correspondence.md", "theory247-orthogonal.md",
    "theory247-residual-response.md", "theory247-higher-chow-and-loci.md",
    "theory247-db-formality.md", "theory247-local-spectrum.md",
    "theory247-semistable-coordinate.md", "theory247-independent-review.md",
    "theory247-search.md", "theory247-policy.md",
    "theory247-conditioned-halo.md", "theory247-formal.md",
]
EVIDENCE = [
    "theory247-wave33-inventory.json", "theory247-explicit-residual.json",
    "theory247-hodge-response.json", "theory247-local-spectrum.json",
    "theory247-search.json", "theory247-policy.json",
    "theory247-policy-trajectories.json",
    "theory247-policy-action-registry.json",
]


def build(write=False):
    parent = load("theory246-synthesis.json")
    inventory = load("theory247-wave33-inventory.json")
    explicit = load("theory247-explicit-residual.json")
    response = load("theory247-hodge-response.json")
    spectrum = load("theory247-local-spectrum.json")
    search = load("theory247-search.json")
    policy = load("theory247-policy.json")
    checks = {
        "parent_valid": valid_digest(parent),
        "inventory_valid_532_12": valid_digest(inventory) and inventory["failures"] == 0 and
                                  inventory["mined_opportunity_count"] == 532 and
                                  inventory["deep_packet_count"] == 12,
        "explicit_45_orbits": valid_digest(explicit) and explicit["failures"] == 0 and
                              explicit["rational_orbit_count"] == 45,
        "residual_tangent_1251": valid_digest(response) and response["failures"] == 0 and
                                 response["degree8_Jacobian_monomial_count"] == 1251 and
                                 response["annihilator_profiles"]["residual_curve_join"]["uncovered"] == 0,
        "spectrum_49_231_301": valid_digest(spectrum) and spectrum["failures"] == 0 and
                                spectrum["selected_packet_rank"] == 49 and
                                spectrum["minus_one_band_dimensions"]["12"] == 231 and
                                spectrum["minus_one_total_rank"] == 301,
        "search_guarded": valid_digest(search) and search["failures"] == 0 and
                          search["automatic_promotions"] == 0,
        "policy_guarded": valid_digest(policy) and policy["failures"] == 0 and
                          policy["automatic_promotions"] == 0,
        "all_document_hashes": all(file_digest(path) for path in DOCUMENTS),
        "all_evidence_hashes": all(file_digest(path) for path in EVIDENCE),
    }
    if not all(checks.values()):
        raise AssertionError([key for key, value in checks.items() if not value])
    result = seal({
        "schema": "Theory247-Wave33-Hodge-hybrid-synthesis-v1",
        "parent_digest": parent["digest"],
        "baseline_commit": "839b274c119c2d335946982b7ae54ee26ab72b5e",
        "wave33_aggregate_sha256": "e88851e400d890c6823c1f138b272da16809ab78c2f75e3c1fb295ff5ff92b9d",
        "headline_discoveries": [
            "Explicit genus-three quotient graph, rational projector and Ran join realize all 45 residual Fermat-octic rational divisor orbits on one fixed fibre",
            "Residual 180-character algebraic subspace independently detects all 1251 fixed-Fermat first-order tangent monomials; nine orbits suffice as a greedy certificate",
            "A fixed-Fermat decomposable CH3(X,1) cycle has a nonzero Deligne regulator; it does not provide a collision or nonsplit cycle",
            "Ordinary codimension-two Abel-Jacobi on smooth octic fourfolds is zero and cannot detect primitive H4, sharpening the semistable coordinate hole",
        ],
        "literature_intake": {"mined_rows_indexed": 532, "deep_packets_adjudicated": 12,
                              "opportunity_clusters": 15, "historical_asks": 22,
                              "source_promotions": 0,
                              "source_scope_corrections": [
                                  "Azouri has no BM Thom-Sebastiani section",
                                  "Fermat may be excluded from variational dense open",
                                  "line-lattice saturation cannot create 48 nonline dimensions",
                                  "Pridham rational target does not detect 2-primary AJ",
                              ]},
        "exact_results": {"explicit_orbits": 45, "residual_character_lines": 180,
                          "tangent_monomials_detected": 1251, "greedy_orbits": 9,
                          "weighted_spectral_bands": [35, 231, 35]},
        "benchmark_results": {"hard_open": 15, "hard_discharges": 0,
                              "scoped_completed_instances": 1,
                              "unchanged_clients": ["categorical-kahler", "discrete-lie", "condensed-perfectoid"]},
        "recurrent_lanes": {"fresh_blind_halo": "ran-before-wave-exposure",
                            "conditioned_four_client_halo": "ran",
                            "read_only_corpus_roles": "ran",
                            "orthogonal_surprise": "ran-and-produced-explicit-correspondence",
                            "skeptical_review": "ran-and-corrected-integral-sign-claim",
                            "driven_multiscale_search": "ran-four-visibility-arms",
                            "trajectory_policy": "evaluated-no-learned-update",
                            "selective_Lean": "evaluated-deferred-no-formal-shadow"},
        "authority_boundary": [
            "receiver-local fixed-fibre algebraic construction and exact character checks",
            "source-scoped period, regulator and formality contacts",
            "candidate-only 532 search rows and guarded V3 plans",
            "native relative Chow/period, integral ray map and general Hodge remain open",
        ],
        "successor_frontier": [
            "CompatibleHodgeLocus for one explicit quotient-graph residual orbit under controlled deformation",
            "RelativeGraphFamily retaining quotient automorphism and rational orbit projector",
            "NativeRelativeJoin with same-family filtered period and higher-Chow regulator comparison",
            "Orientation-fixed deck-equivariant ray-to-exceptional-Chow cospan with integral 2-primary control",
            "Degree-one DB source companion and Connes-compatible torsion-sensitive mixed-complex comparison",
            "Explicit nonline Fermat-surface divisors followed by integral Smith saturation, not line-only rank repair",
        ],
        "document_hashes": [{"path": path, "sha256": file_digest(path)} for path in DOCUMENTS],
        "evidence_hashes": [{"path": path, "sha256": file_digest(path)} for path in EVIDENCE],
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()),
        "failures": 0, "historical_work_replays": 0, "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory247-synthesis.json", result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    row = build(args.write)
    print({"checks": row["check_count"], "passed": row["passed"],
           "explicit_orbits": row["exact_results"]["explicit_orbits"]})
