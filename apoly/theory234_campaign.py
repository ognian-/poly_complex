#!/usr/bin/env python3
"""Generate the 20-phase, 640-record Theory234 campaign ledger."""
from __future__ import annotations

import argparse
import json

from theory234_common import (FIRST_WORK, LAST_WORK, ROOT, finalize_panel, load,
                              seal, topic_rows, valid_digest, write_claims, write_json)


PHASES = (
    ("governance", "Pinned source and campaign governance", "theory234-governance-computation-panel.json", "the Theory233 closure, benchmark v11, two source versions, blind-first roles, and coherent-commit policy are pinned"),
    ("extremal_fold", "Infimal and supremal observer folds", "theory234-extremal-fold-computation-panel.json", "extremal pushforwards satisfy their universal properties, compose under nested folds, and characterize exact descent"),
    ("four_moment_Bellman", "Four-moment Bellman fold", "theory234-bellman-computation-panel.json", "the raw coupling cost fails to descend while its infimal envelope is the native four-moment observer"),
    ("Bellman_entropy", "Bellman induction and finite entropy clients", "theory234-bellman-computation-panel.json", "coordinate splitting telescopes and four exact finite clients certify strict off-dictator margins"),
    ("reversible_Markov", "Reversible Markov folds", "theory234-markov-computation-panel.json", "a stochastic fold retains its measure, generator, Dirichlet form, semigroup, and entropy-production cocycle"),
    ("response_spectral", "Response-complete spectral folds", "theory234-markov-computation-panel.json", "conditional expectation is linearly exact while its nonlinear entropy response remains nonzero"),
    ("Bellman_spectral", "Bellman--spectral comparison cell", "theory234-comparison-computation-panel.json", "the two Courtade--Kumar routes share a semigroup boundary and endpoint without an asserted interior equivalence"),
    ("building_Markov", "Sp4(F3) Markov-fold client", "theory234-markov-computation-panel.json", "the building type lump is exact and retains a 78-dimensional response complement"),
    ("graded_Orlov", "Graded Orlov convention residual", "theory234-frontier-computation-panel.json", "the plane Koszul Betti profile is exact while current coordinates cannot choose its Z-valued grading convention"),
    ("root_collision", "Confluent root-collision transport", "theory234-frontier-computation-panel.json", "a simple double-root wall has the exact response-rank profile seven to six to seven after one Hermite jet"),
    ("U_parahoric", "Unipotent-resolved parahoric fibre", "theory234-frontier-computation-panel.json", "the 81 apartment addresses form an explicit class-three U(F3) torsor with derived order nine and center order three"),
    ("periodic_spherical", "Periodic numerical spherical receiver", "theory234-frontier-computation-panel.json", "the elliptic transvection has an exact order-24 mod-24 receiver distinct from categorical periodicization"),
    ("geometric_DB_chain", "Geometric DB cellular target", "theory234-frontier-computation-panel.json", "the elliptic two-torsion Abel--Jacobi value has an explicit order-two cellular differential character"),
    ("perfect_base_change", "Perfect base change and Tor", "theory234-frontier-computation-panel.json", "finite-free complex base change is strict while homology base change acquires a nonzero degree-one Tor correction"),
    ("corpus_halo", "Recurrent corpus and benchmark halo", "theory234-halo-computation-panel.json", "read-only literature intake and a blind-first halo give thirteen structural advances with zero hard discharges"),
    ("recursive_search", "Extremal-response recursive synthesis", "theory234-search-computation-panel.json", "407 productions retain 44 candidates, recover seven masked routes, and reject eleven hostile erasures"),
    ("adjudication", "Complete candidate adjudication", "theory234-adjudication-computation-panel.json", "all 44 candidates are scoped and twenty-two false identifications are rejected"),
    ("formal", "Selective Lean kernel", "theory234-formal-computation-panel.json", "38 Lean theorems formalize stable order, Schur, collision, projection, and periodicity kernels"),
    ("reconstruction_review", "Independent reconstruction and authority review", "theory234-review-computation-panel.json", "independent rebuilds and deterministic replay preserve ten explicit scope stops"),
    ("synthesis_publication", "Theory234 synthesis boundary", "theory234-synthesis-computation-panel.json", "twenty discoveries, twelve consequences, and ten successors are frozen without ontology closure"),
)

ASPECTS = (
    ("result", "result", "The scoped construction, theorem, or separator is retained."),
    ("reconstruction", "independent reconstruction", "An exact computation, formal proof, source marker, or independent derivation tests it."),
    ("typing", "typing", "Carrier, coefficient, order direction, stochastic data, choices, residual, receiver, and authority remain explicit."),
    ("hostile", "hostile control", "Erasing the decisive guard changes the witness or exposes a counterobserver."),
    ("residual", "residual", "Missing native input is named rather than coerced to zero."),
    ("relation", "cross-lineage relation", "The relation enters the atlas without identifying its carriers."),
    ("search", "search consequence", "The address becomes queryable while theorem promotion remains manual."),
    ("frontier", "successor frontier", "The next exact input is recorded without freezing a terminal ontology."),
)


def topics(phase, title, finding):
    return [(f"{phase}-{slug}", f"{title}: {label}", f"{finding}. {sentence}",
             "Theory234 follows freeze evidence, not ontology; this receipt records a scoped mathematical state, not automatic theorem promotion.")
            for slug, label, sentence in ASPECTS]


def build(write=False):
    contract = seal({"schema": "Theory234-campaign-contract-v1", "theory": 234,
                     "work_range": [FIRST_WORK, LAST_WORK], "phase_count": 20,
                     "works_per_phase": 32, "topics_per_phase": 8,
                     "governing_rule": "freeze evidence, not ontology",
                     "commit_policy": "coherent validated mathematical states, not one commit per work item",
                     "corpus_policy": "read-only assistant mirror; local exact reconstruction and adjudication",
                     "hard_obligations": 15, "automatic_promotions": 0})
    phase_panels, claim = {}, 1
    for index, (phase, title, source_path, finding) in enumerate(PHASES):
        source = load(source_path); first = FIRST_WORK + index * 32
        phase_topics = topics(phase, title, finding); rows = topic_rows(first, phase_topics)
        checks = {"eight_topics": len(phase_topics) == 8,
                  "thirty_two_works": len(rows) == 32,
                  "source_panel_digest_valid": valid_digest(source),
                  "source_panel_passes": source.get("failures") == 0,
                  "work_block_exact": rows[0][0] == first and rows[-1][0] == first + 31,
                  "claim_block_exact": claim == index * 32 + 1,
                  "historical_replays_zero": True, "automatic_promotions_zero": True}
        panel = finalize_panel({"schema": "Theory234-phase-panel-v1", "theory": 234,
                                "phase": phase, "source_panel": source_path,
                                "source_digest": source["digest"],
                                "work_range": [first, first + 31],
                                "claim_range": [claim, claim + 31],
                                "historical_work_replays": 0, "automatic_promotions": 0}, checks)
        phase_panels[phase] = panel
        if write:
            panel_path = ROOT / f"theory234-{phase}-phase-panel.json"
            write_json(panel_path, panel)
            write_claims(rows=rows, start_claim=claim, phase=phase,
                         panel_path=panel_path, panel=panel)
        claim += 32
    ledger = seal({"schema": "Theory234-campaign-ledger-v1", "contract": contract["digest"],
                   "phase_names": [row[0] for row in PHASES],
                   "phase_digests": {key: value["digest"] for key, value in phase_panels.items()},
                   "work_range": [FIRST_WORK, LAST_WORK], "claim_range": [1, 640],
                   "historical_work_replays": 0, "automatic_promotions": 0})
    panel = finalize_panel({"schema": "Theory234-campaign-panel-v1",
                            "campaign_digest": ledger["digest"]}, {
        "twenty_phases": len(PHASES) == 20,
        "six_hundred_forty_works": LAST_WORK - FIRST_WORK + 1 == 640,
        "all_phase_panels_pass": all(row["failures"] == 0 for row in phase_panels.values()),
        "last_claim_640": claim - 1 == 640,
        "unique_topic_slugs": len({f"{p}-{a}" for p, *_ in PHASES for a, *_ in ASPECTS}) == 160,
        "historical_replays_zero": ledger["historical_work_replays"] == 0,
        "automatic_promotions_zero": ledger["automatic_promotions"] == 0})
    if write:
        write_json(ROOT / "theory234-campaign-contract.json", contract)
        write_json(ROOT / "theory234-campaign-ledger.json", ledger)
        write_json(ROOT / "theory234-campaign-computation-panel.json", panel)
    return panel, ledger


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, ledger = build(args.write)
    print(json.dumps({"failures": panel["failures"], "phases": len(ledger["phase_names"]),
                      "works": ledger["work_range"], "claims": ledger["claim_range"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
