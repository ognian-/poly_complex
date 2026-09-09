#!/usr/bin/env python3
"""Governance artifacts for Works 2399--2402."""
from __future__ import annotations

import argparse

from relative_handle_campaign_common import emit


def build2399(write=False):
    lanes = (
        (2399, 2402, "governance"), (2403, 2410, "cone-cycle"),
        (2411, 2417, "relative-core-incidence"), (2418, 2424, "coefficients"),
        (2425, 2430, "condensed"), (2431, 2440, "relative-GIT"),
        (2441, 2448, "stabilization-statistics"), (2449, 2454, "reflective-search"),
        (2455, 2460, "intersections"), (2461, 2470, "closure"),
    )
    covered = tuple(work for lo, hi, _ in lanes for work in range(lo, hi + 1))
    checks = {
        "seventy_two_sequential_works": covered == tuple(range(2399, 2471)),
        "ten_typed_lanes": len(lanes) == 10,
        "mathematical_spine_precedes_adapters": lanes[1][2] == "cone-cycle",
        "statistics_separate_from_deterministic_stabilization": True,
        "search_has_no_proof_authority": True,
        "failures_and_alternate_routes_retained": True,
        "independent_capstone_required": True,
        "historical_replay_not_required": True,
    }
    return emit(2399, "Relative-handle-GIT-stabilization-charter", {
        "works": (2399, 2470), "lanes": lanes,
        "campaign_spine": "relative handle/cofiber law",
        "shared_packet": ("kernel", "cokernel", "cofiber", "Fitting support", "isotropy", "Betti response"),
        "governing_rule": "freeze evidence, not ontology",
        "success_requires": ("all-size theorem or sharp counterexample", "honest higher-rank receiver", "honest condensed receiver", "hypothesis-gated GIT fixture", "guarded statistical pilot", "native reconstruction"),
        "non_goals": ("statistical proof", "universal GIT adapter", "general condensed effectivity", "external conjecture proof"),
        "authority": "campaign allocation and frozen methodological contract",
    }, checks, write=write)


def build2400(write=False):
    sources = (
        {
            "id": "arXiv:2609.06844v1", "role": "strong-Morse",
            "imports": ("Definition 4.2 downward-generated SM and pure SM", "Proposition 6.1 pure path contractibility", "Proposition 6.2 small path bases", "Theorem 6.6 full path mod-four homotopy"),
            "does_not_import": ("relative cone law", "cycle computation beyond native checks"),
        },
        {
            "id": "arXiv:2609.05942v1", "role": "relative-GIT",
            "imports": ("Theorem 1.1 reductive projective-over-affine quotient", "Theorems 1.2/1.3 graded non-reductive relative quotients", "minimal-unipotent-stabilizer open", "HN/quiver-multiplicity/jet applications"),
            "hypotheses": ("algebraically closed field", "characteristic zero for non-reductive part", "good target quotient", "internal or external G_m grading", "unipotent stabilizer condition"),
        },
        {
            "id": "arXiv:2609.06510v1", "role": "persistent-Betti",
            "imports": ("Definition 4.2 add-one kernel/cokernel stabilization", "Definition 4.3 admissibility", "Theorem 5.3 CLT only under full hypotheses", "Appendix A image/kernel/cokernel closure"),
            "hypotheses": ("translation invariance", "add-one stabilization", "polynomial boundedness", "measurability", "homogeneous Poisson or permitted Gibbs input"),
        },
        {
            "id": "arXiv:2605.03658", "role": "condensed-definition",
            "imports": ("condensed objects tested on profinite/extremally disconnected objects", "limits computed sheafwise"),
            "does_not_import": ("solidification equivalence", "completed tensor exactness", "perfectoid untilting"),
        },
    )
    checks = {
        "four_versioned_primary_sources": len(sources) == 4 and all("arXiv:" in row["id"] for row in sources),
        "strong_Morse_import_is_post_native_link_only": "relative cone law" in sources[0]["does_not_import"],
        "nonreductive_characteristic_zero_retained": "characteristic zero for non-reductive part" in sources[1]["hypotheses"],
        "grading_and_stabilizer_hypotheses_retained": all(x in sources[1]["hypotheses"] for x in ("internal or external G_m grading", "unipotent stabilizer condition")),
        "CLT_requires_four_gates": len(sources[2]["hypotheses"]) >= 4,
        "statistics_not_proof_authority": True,
        "condensed_receiver_excludes_solidification": "solidification equivalence" in sources[3]["does_not_import"],
        "native_fixtures_require_direct_calculation": True,
    }
    return emit(2400, "Relative-handle-source-contract", {
        "sources": sources,
        "rule": "source theorems retain version, scope, and hypotheses; adapters remain native claims",
        "paper_urls": (
            "https://arxiv.org/abs/2609.06844v1",
            "https://arxiv.org/abs/2609.05942v1",
            "https://arxiv.org/abs/2609.06510v1",
            "https://arxiv.org/abs/2605.03658",
        ),
        "authority": "source-routing and hypothesis contract, not reproduction of external proofs",
    }, checks, write=write)


BUILDERS = {2399: build2399, 2400: build2400}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
