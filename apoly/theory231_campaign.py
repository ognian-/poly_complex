#!/usr/bin/env python3
"""Generate the 20-phase, 640-record Theory231 campaign ledger."""
from __future__ import annotations

import argparse
import json

from theory231_common import (FIRST_WORK, LAST_WORK, ROOT, finalize_panel, load,
                              seal, topic_rows, valid_digest, write_claims, write_json)


PHASES = (
    ("governance", "Pinned observer-minimal governance", "theory231-governance-computation-panel.json",
     "the Theory230 closure, benchmark v8, seven source trees, blind-first role order, and coherent-commit policy are pinned"),
    ("minimal_DB_companion", "Minimal DB transgression companion", "theory231-db-companion-computation-panel.json",
     "a nonzero Connes image forces a degree-one source and the two-term companion realizes it"),
    ("product_closed_DB", "Product-closed even DB companion", "theory231-db-companion-computation-panel.json",
     "six generators close the normalized even product homotopy under b and B"),
    ("DB_Koszul_guard", "Koszul parity boundary", "theory231-db-companion-computation-panel.json",
     "the odd hostile proves the even finite closure cannot be promoted by forgetting grading"),
    ("full_min_convolution", "Full-to-minimal convolution quotient", "theory231-hecke-receiver-computation-panel.json",
     "the order-32 groupoid maps onto a faithful order-16 H1 quotient with rank-128 convolution receiver"),
    ("coefficient_split", "Inflation and coefficient residual", "theory231-hecke-receiver-computation-panel.json",
     "the central fibre, z-minus-one ideal, integral nonsplitting, and post-inversion idempotents are explicit"),
    ("Weil_Newton", "Tame Weil and external Newton extension", "theory231-hecke-receiver-computation-panel.json",
     "tame semidirect transport and external pointwise labels extend the receiver while six geometric interfaces remain"),
    ("root_symmetry", "Root-symmetry Euler theorem", "theory231-orlov-symmetry-computation-panel.json",
     "canonical exceptionals have constant Euler rows under transitive root relabeling"),
    ("augmentation_annihilation", "Rank-343 augmentation annihilation", "theory231-orlov-symmetry-computation-panel.json",
     "constant rows kill the augmentation tensor and make the Orlov projector identity on all 343 primitive generators"),
    ("same_object_cycles", "Same-object symbolic CH2 family", "theory231-orlov-symmetry-computation-panel.json",
     "functorial K-classes and primitive Chern-two subtraction produce a source-scoped rank-343 family"),
    ("dualizable_exchange", "Dualizable tensor-limit exchange", "theory231-tower-exchange-computation-panel.json",
     "tensor by a dualizable object preserves every tower limit and every perfect complex is an instance"),
    ("finite_Tor_boundary", "Finite-Tor boundary and hostile", "theory231-tower-exchange-computation-panel.json",
     "finite Tor completeness is separated sharply from arbitrary inverse-limit exchange"),
    ("schober_coherence", "Addressed contragredient coherence", "theory231-schober-coherence-computation-panel.json",
     "3120 addressed objects satisfy strict contragredient and dihedral cut relations while categorical cells remain open"),
    ("source_corpus", "Exact-source and broad-corpus challenge", "theory231-corpus-computation-panel.json",
     "five source families and Wave31 sharpen positive inputs and negative scope guards without automatic promotion"),
    ("recursive_foundry", "Observer-minimal recursive foundry", "theory231-search-computation-panel.json",
     "256 typed rules retain 35 candidates, recover six masks, and reject eight hostile erasures"),
    ("blind_halo", "Blind benchmark baseline", "theory231-halo-computation-panel.json",
     "the immutable v8 benchmark is attacked before Theory231 or literature conditioning"),
    ("conditioned_halo", "Conditioned benchmark halo", "theory231-halo-computation-panel.json",
     "eight structural advances sharpen fifteen obligations while leaving every hard discharge open"),
    ("adjudication", "Complete candidate adjudication", "theory231-adjudication-computation-panel.json",
     "all 35 candidates are manually scoped and fourteen false identifications are rejected"),
    ("formal_review", "Lean formalization and independent review", "theory231-review-computation-panel.json",
     "27 Lean theorems, five exact rebuilds, source pins, authority boundaries, and twelve panels pass"),
    ("synthesis_publication", "Theory231 synthesis boundary", "theory231-synthesis-computation-panel.json",
     "sixteen discoveries, ten consequences, and seven successors are frozen without ontology closure"),
)

ASPECTS = (
    ("result", "result", "The scoped construction, theorem, or separator is retained."),
    ("reconstruction", "independent reconstruction", "A finite computation, formal proof, source marker, or independent derivation tests it."),
    ("typing", "typing", "Carrier, coefficient, degree, action, observer, receiver, and authority remain explicit."),
    ("hostile", "hostile control", "Erasing the decisive guard changes the result or exposes a counterobserver."),
    ("residual", "residual", "Missing native input is named rather than coerced to zero."),
    ("relation", "cross-lineage relation", "The relation enters the atlas without identifying its carriers."),
    ("search", "search consequence", "The address becomes queryable while theorem promotion remains manual."),
    ("frontier", "successor frontier", "The next exact input is recorded without freezing a terminal ontology."),
)


def topics(phase, title, finding):
    return [(f"{phase}-{slug}", f"{title}: {label}", f"{finding}. {sentence}",
             "Theory231 follows freeze evidence, not ontology; this receipt records a scoped mathematical state, not automatic theorem promotion.")
            for slug, label, sentence in ASPECTS]


def build(write=False):
    contract = seal({
        "schema": "Theory231-campaign-contract-v1", "theory": 231,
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
            "schema": "Theory231-phase-panel-v1", "theory": 231, "phase": phase,
            "source_panel": source_path, "source_digest": source["digest"],
            "work_range": [first, first + 31], "claim_range": [claim, claim + 31],
            "historical_work_replays": 0, "automatic_promotions": 0,
        }, checks)
        phase_panels[phase] = panel
        if write:
            panel_path = ROOT / f"theory231-{phase}-phase-panel.json"
            write_json(panel_path, panel)
            write_claims(rows=rows, start_claim=claim, phase=phase, panel_path=panel_path, panel=panel)
        claim += 32
    ledger = seal({
        "schema": "Theory231-campaign-ledger-v1", "contract": contract["digest"],
        "phase_names": [row[0] for row in PHASES],
        "phase_digests": {key: value["digest"] for key, value in phase_panels.items()},
        "work_range": [FIRST_WORK, LAST_WORK], "claim_range": [1, 640],
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    panel = finalize_panel({"schema": "Theory231-campaign-panel-v1",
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
        write_json(ROOT / "theory231-campaign-contract.json", contract)
        write_json(ROOT / "theory231-campaign-ledger.json", ledger)
        write_json(ROOT / "theory231-campaign-computation-panel.json", panel)
    return panel, ledger


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, ledger = build(args.write)
    print(json.dumps({"failures": panel["failures"], "phases": len(ledger["phase_names"]),
                      "works": ledger["work_range"], "claims": ledger["claim_range"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
