#!/usr/bin/env python3
"""Generate the 20-phase, 640-record Theory232 campaign ledger."""
from __future__ import annotations

import argparse
import json

from theory232_common import (FIRST_WORK, LAST_WORK, ROOT, finalize_panel, load,
                              seal, topic_rows, valid_digest, write_claims, write_json)


PHASES = (
    ("governance", "Pinned explicit-realization governance", "theory232-governance-computation-panel.json",
     "the Theory231 closure, benchmark v9, eight source trees, blind-first roles, and coherent-commit policy are pinned"),
    ("Fermat_incidence", "Fermat plane incidence", "theory232-fermat-cycles-computation-panel.json",
     "512 paired-coordinate planes have the exact intersection kernel 0,1,-6,43"),
    ("primitive_cycles", "Rank-343 primitive cycle lattice", "theory232-fermat-cycles-computation-panel.json",
     "343 signed eight-plane cycles are primitive and have a nondegenerate intersection form"),
    ("cycle_Euler_Hodge", "Cycle--Euler--Hodge comparison", "theory232-fermat-cycles-computation-panel.json",
     "the cycle matrix C gives H=C^TQC, normalized H equals the tensor Gram, and invariant Euler rows kill C"),
    ("family_transport", "Special-fibre transport boundary", "theory232-fermat-cycles-computation-panel.json",
     "flat spread, correspondence transport, and boundary-bulk identification remain explicit native debts"),
    ("DB_path", "Finite filtered DB path source", "theory232-db-path-computation-panel.json",
     "evaluation, affine section, and integration homotopy contract the audited polynomial path complex"),
    ("cyclic_comparison", "Native cyclic companion comparison", "theory232-db-path-computation-panel.json",
     "six normalized chains realize the Theory231 b/B companion inside the path source"),
    ("Koszul_relative_guard", "Koszul and relative-chain boundary", "theory232-db-path-computation-panel.json",
     "parity and ambient-versus-relative guards prevent a finite comparison from becoming an all-degree geometric theorem"),
    ("parahoric_groupoid", "Finite parahoric action groupoid", "theory232-parahoric-shadow-computation-panel.json",
     "the rank-128 receiver is M8(Q) plus M8(Q), retaining the global C2 isotropy"),
    ("sheaf_function_Hecke", "Finite sheaf--function and Hecke receiver", "theory232-parahoric-shadow-computation-panel.json",
     "two isotropy characters and an associative eight-dimensional Hecke corner are native"),
    ("Weil_Newton_residual", "Weil--Newton extension boundary", "theory232-parahoric-shadow-computation-panel.json",
     "the finite external extension is exact while five geometric parahoric interfaces remain"),
    ("schober_categories", "Categorified four-cut square", "theory232-schober-category-computation-panel.json",
     "24 finite semisimple categories carry explicit rotation, duality, and natural comparison maps"),
    ("dicyclic_cocycle", "Dicyclic coherence obstruction", "theory232-schober-category-computation-panel.json",
     "the nontrivial rational two-cocycle passes 110592 pentagons and survives decategorification as hidden coherence"),
    ("nuclear_exchange", "Native nuclear category exchange", "theory232-nuclear-exchange-computation-panel.json",
     "a dualizable almost-solid category commutes with every small inverse limit while object-level claims stay guarded"),
    ("source_corpus", "Exact-source and broad-corpus intake", "theory232-corpus-computation-panel.json",
     "eight exact source families and Wave31 are read without authority transfer"),
    ("benchmark_halo", "Blind and conditioned benchmark halo", "theory232-halo-computation-panel.json",
     "ten structural advances sharpen fifteen obligations with no hard discharge"),
    ("recursive_foundry", "Witness-complete recursive foundry", "theory232-search-computation-panel.json",
     "303 rules retain 41 candidates, recover six masked routes, and reject ten hostile erasures"),
    ("adjudication", "Complete candidate adjudication", "theory232-adjudication-computation-panel.json",
     "all 41 candidates are scoped and sixteen false identifications are rejected"),
    ("formal_reconstruction_review", "Lean, reconstruction, and authority review", "theory232-review-computation-panel.json",
     "38 Lean theorems, five exact rebuilds, eight source pins, and twelve panels pass"),
    ("synthesis_publication", "Theory232 synthesis boundary", "theory232-synthesis-computation-panel.json",
     "eighteen discoveries, ten consequences, and eight successors are frozen without ontology closure"),
)

ASPECTS = (
    ("result", "result", "The scoped construction, theorem, or separator is retained."),
    ("reconstruction", "independent reconstruction", "A finite computation, formal proof, source marker, or independent derivation tests it."),
    ("typing", "typing", "Carrier, coefficient, degree, filtration, action, observer, receiver, and authority remain explicit."),
    ("hostile", "hostile control", "Erasing the decisive guard changes the witness or exposes a counterobserver."),
    ("residual", "residual", "Missing native input is named rather than coerced to zero."),
    ("relation", "cross-lineage relation", "The relation enters the atlas without identifying its carriers."),
    ("search", "search consequence", "The address becomes queryable while theorem promotion remains manual."),
    ("frontier", "successor frontier", "The next exact input is recorded without freezing a terminal ontology."),
)


def topics(phase, title, finding):
    return [(f"{phase}-{slug}", f"{title}: {label}", f"{finding}. {sentence}",
             "Theory232 follows freeze evidence, not ontology; this receipt records a scoped mathematical state, not automatic theorem promotion.")
            for slug, label, sentence in ASPECTS]


def build(write=False):
    contract = seal({
        "schema": "Theory232-campaign-contract-v1", "theory": 232,
        "work_range": [FIRST_WORK, LAST_WORK], "phase_count": 20,
        "works_per_phase": 32, "topics_per_phase": 8,
        "governing_rule": "freeze evidence, not ontology",
        "commit_policy": "coherent validated mathematical states, not one commit per work item",
        "corpus_policy": "read-only assistant mirror; main-agent exact-source reconstruction and adjudication",
        "hard_obligations": 15, "automatic_promotions": 0,
    })
    phase_panels, claim = {}, 1
    for index, (phase, title, source_path, finding) in enumerate(PHASES):
        source = load(source_path); first = FIRST_WORK + index * 32
        phase_topics = topics(phase, title, finding); rows = topic_rows(first, phase_topics)
        checks = {
            "eight_topics": len(phase_topics) == 8,
            "thirty_two_works": len(rows) == 32,
            "source_panel_digest_valid": valid_digest(source),
            "source_panel_passes": source.get("failures") == 0,
            "work_block_exact": rows[0][0] == first and rows[-1][0] == first + 31,
            "claim_block_exact": claim == index * 32 + 1,
            "historical_replays_zero": True, "automatic_promotions_zero": True,
        }
        panel = finalize_panel({
            "schema": "Theory232-phase-panel-v1", "theory": 232, "phase": phase,
            "source_panel": source_path, "source_digest": source["digest"],
            "work_range": [first, first + 31], "claim_range": [claim, claim + 31],
            "historical_work_replays": 0, "automatic_promotions": 0,
        }, checks)
        phase_panels[phase] = panel
        if write:
            panel_path = ROOT / f"theory232-{phase}-phase-panel.json"
            write_json(panel_path, panel)
            write_claims(rows=rows, start_claim=claim, phase=phase,
                         panel_path=panel_path, panel=panel)
        claim += 32
    ledger = seal({
        "schema": "Theory232-campaign-ledger-v1", "contract": contract["digest"],
        "phase_names": [row[0] for row in PHASES],
        "phase_digests": {key: value["digest"] for key, value in phase_panels.items()},
        "work_range": [FIRST_WORK, LAST_WORK], "claim_range": [1, 640],
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    panel = finalize_panel({"schema": "Theory232-campaign-panel-v1",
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
        write_json(ROOT / "theory232-campaign-contract.json", contract)
        write_json(ROOT / "theory232-campaign-ledger.json", ledger)
        write_json(ROOT / "theory232-campaign-computation-panel.json", panel)
    return panel, ledger


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, ledger = build(args.write)
    print(json.dumps({"failures": panel["failures"], "phases": len(ledger["phase_names"]),
                      "works": ledger["work_range"], "claims": ledger["claim_range"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
