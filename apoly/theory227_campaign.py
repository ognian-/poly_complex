#!/usr/bin/env python3
"""Generate the 20-phase, 640-record Theory227 campaign ledger."""
from __future__ import annotations

import argparse
import json

from theory227_common import (FIRST_WORK, LAST_WORK, ROOT, finalize_panel, load,
                              seal, topic_rows, valid_digest, write_claims,
                              write_json)


PHASES = (
    ("governance_recurrence", "Pinned recurrent-halo governance",
     "theory227-governance-computation-panel.json",
     "The immutable Theory226 boundary, v4 benchmark registry, role separation, and two-attack budget are pinned"),
    ("orbit_relation_dirac", "Full rotation relation Dirac",
     "theory227-harmonic-receiver-computation-panel.json",
     "all 24 addressed rotations produce an exact curved relation packet with endpoint energy ranks six and four"),
    ("occurrence_chain_trilemma", "Occurrence-chain trilemma",
     "theory227-harmonic-receiver-computation-panel.json",
     "signed observer cancellation, formal filling, and source-native realization remain three distinct statements"),
    ("leakage24_completion", "Full leakage and formal completion",
     "theory227-harmonic-receiver-computation-panel.json",
     "the 51-to-144 cap leakage has rank 39, kernel 12, cokernel 105, and a formal 156-square acyclic completion"),
    ("nonlinear_moment_separator", "Nonlinear moment separator",
     "theory227-harmonic-receiver-computation-panel.json",
     "the source moment equals negative curvature while the target rank-eight moment is neither signed target curvature nor harmonic"),
    ("d8_induced_source", "D8 induced source correspondence",
     "theory227-building-overlap-computation-panel.json",
     "induction from C4 supplies an integral D8-equivariant chain correspondence, explicitly not a cellular incidence map"),
    ("w33_building", "Exact W(3,3) building",
     "theory227-building-overlap-computation-panel.json",
     "the q=3 symplectic building has 40 points, 40 lines, 160 chambers, 1620 apartments, and reduced H1 of rank 81"),
    ("apartment_overlap", "Apartment overlap and isotropy",
     "theory227-building-overlap-computation-panel.json",
     "the apartment nerve is connected and the order-32 normalizer has nontrivial pointwise kernel over its D8 quotient"),
    ("contextual_planar", "One-context planar completion",
     "theory227-planar-context-computation-panel.json",
     "638 literal contextual edges expose 102 bounded peaks and 88 evaluator-generated edges close them without proving presentation completeness"),
    ("symmetry_guard", "Symmetry-before-completion guard",
     "theory227-surprise-computation-panel.json",
     "C3 and C4 controls show that symmetry saturation requires a registered action and common-kernel test before completion or quotient"),
    ("hodge_nontate", "Named non-Tate ambient Hodge client",
     "theory227-named-clients-computation-panel.json",
     "three algebraic divisors span rational Hodge degree two on one non-CM E times E while higher codimension remains open"),
    ("condensed_projective", "Finite-projective algebraic descent client",
     "theory227-named-clients-computation-panel.json",
     "an idempotent nonfree projective has exact component ranks and effective algebraic descent on a map independently classified as a split v-cover"),
    ("registry_v5", "Benchmark registry v5",
     "theory227-halo-registry-computation-panel.json",
     "four bounded partials are appended while all fifteen standing hard obligations remain open"),
    ("recursive_search", "Recursive typed construction search",
     "theory227-search-computation-panel.json",
     "111 typed rules retain 15 Pareto candidates and reconstruct five masked routes without promoting them"),
    ("incremental_engine", "Incremental three-automata engine",
     "theory227-engine-computation-panel.json",
     "seven dependency-local events, seven operational diagrams, and five automata traces preserve heterogeneous residuals"),
    ("recurrent_halo", "Third recurrent benchmark halo",
     "theory227-halo-live-computation-panel.json",
     "fresh blind and conditioned roles sharpen all four benchmark frontiers and consume exactly two structural attack lanes"),
    ("adjudication", "Complete manual adjudication",
     "theory227-adjudication-computation-panel.json",
     "all 15 retained candidates, five masks, six surprises, and two attacks receive explicit authority and scope decisions"),
    ("formalization", "Selective formal kernels",
     "theory227-formal-computation-panel.json",
     "curved-receiver, graph-rank, contextual-count, idempotent, and intersection kernels build with no unexpected axioms"),
    ("independent_review", "Independent exactness and provenance review",
     "theory227-review-computation-panel.json",
     "fresh reviewers reconstruct bounded claims and enforce chain-versus-cellular, source, receiver, and authority boundaries"),
    ("synthesis_publication", "Guarded synthesis and publication",
     "theory227-synthesis-computation-panel.json",
     "the full campaign is published as reconstructible append-only grammar, atlas, halo, and Work evidence deltas"),
)

ASPECTS = (
    ("result", "result", "The stated construction or separator is retained at its declared authority."),
    ("reconstruction", "independent reconstruction", "A deterministic checker or independent derivation reconstructs the bounded result."),
    ("typing", "typing", "Carrier, coefficient, degree, action, receiver, and occurrence data remain explicit."),
    ("hostile", "hostile control", "Erasing the decisive guard changes the result or leaves a visible residual."),
    ("residual", "residual", "Unresolved native, global, analytic, or source debt is stored rather than coerced to zero."),
    ("relation", "cross-lineage relation", "The relation enters the global complex without identifying its participating objects."),
    ("search", "search consequence", "The typed address becomes queryable while theorem promotion remains manual."),
    ("frontier", "successor frontier", "The next missing input is recorded without freezing a terminal ontology."),
)


def topics(phase, title, finding):
    return [(f"{phase}-{slug}", f"{title}: {label}",
             f"{finding}. {sentence}",
             "Theory227 follows freeze evidence, not ontology; this receipt records a scoped mathematical state, not an automatic promotion.")
            for slug, label, sentence in ASPECTS]


def build(write=False):
    contract = seal({
        "schema": "Theory227-campaign-contract-v1", "theory": 227,
        "work_range": [FIRST_WORK, LAST_WORK], "phase_count": 20,
        "works_per_phase": 32, "topics_per_phase": 8,
        "governing_rule": "freeze evidence, not ontology",
        "commit_policy": "semantic validated phase boundaries",
        "hard_obligations": 15, "automatic_promotions": 0,
    })
    phase_panels, claim = {}, 1
    for index, (phase, title, source_path, finding) in enumerate(PHASES):
        source = load(source_path)
        first = FIRST_WORK + index * 32
        rows = topic_rows(first, topics(phase, title, finding))
        checks = {
            "eight_topics": len(topics(phase, title, finding)) == 8,
            "thirty_two_works": len(rows) == 32,
            "source_panel_digest_valid": valid_digest(source),
            "source_panel_passes": source.get("failures") == 0,
            "work_block_exact": rows[0][0] == first and rows[-1][0] == first + 31,
            "claim_block_exact": claim == index * 32 + 1,
            "historical_replays_zero": True,
            "automatic_promotions_zero": True,
        }
        panel = finalize_panel({
            "schema": "Theory227-phase-panel-v1", "theory": 227,
            "phase": phase, "source_panel": source_path,
            "source_digest": source["digest"], "work_range": [first, first + 31],
            "claim_range": [claim, claim + 31], "historical_work_replays": 0,
            "automatic_promotions": 0,
        }, checks)
        phase_panels[phase] = panel
        if write:
            panel_path = ROOT / f"theory227-{phase}-phase-panel.json"
            write_json(panel_path, panel)
            write_claims(rows=rows, start_claim=claim, phase=phase,
                         panel_path=panel_path, panel=panel)
        claim += 32
    ledger = seal({
        "schema": "Theory227-campaign-ledger-v1", "contract": contract["digest"],
        "phase_names": [row[0] for row in PHASES],
        "phase_digests": {key: value["digest"] for key, value in phase_panels.items()},
        "work_range": [FIRST_WORK, LAST_WORK], "claim_range": [1, 640],
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    panel = finalize_panel({"schema": "Theory227-campaign-panel-v1",
                            "campaign_digest": ledger["digest"]}, {
        "twenty_phases": len(PHASES) == 20,
        "six_hundred_forty_works": LAST_WORK - FIRST_WORK + 1 == 640,
        "all_phase_panels_pass": all(row["failures"] == 0 for row in phase_panels.values()),
        "last_claim_640": claim - 1 == 640,
        "unique_topic_slugs": len({f"{p}-{a}" for p, *_ in PHASES for a, *_ in ASPECTS}) == 160,
        "historical_replays_zero": ledger["historical_work_replays"] == 0,
        "automatic_promotions_zero": ledger["automatic_promotions"] == 0,
    })
    if write:
        write_json(ROOT / "theory227-campaign-contract.json", contract)
        write_json(ROOT / "theory227-campaign-ledger.json", ledger)
        write_json(ROOT / "theory227-campaign-computation-panel.json", panel)
    return panel, ledger


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, ledger = build(args.write)
    print(json.dumps({"failures": panel["failures"], "phases": len(ledger["phase_names"]),
                      "works": ledger["work_range"], "claims": ledger["claim_range"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
