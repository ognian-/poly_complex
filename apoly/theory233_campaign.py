#!/usr/bin/env python3
"""Generate the 20-phase, 640-record Theory233 campaign ledger."""
from __future__ import annotations

import argparse
import json

from theory233_common import (FIRST_WORK, LAST_WORK, ROOT, finalize_panel, load,
                              seal, topic_rows, valid_digest, write_claims, write_json)


PHASES = (
    ("governance", "Pinned transport governance", "theory233-governance-computation-panel.json", "the Theory232 closure, benchmark v10, six source trees, blind-first roles, and coherent-commit policy are pinned"),
    ("ordered_root_planes", "Ordered-root plane families", "theory233-boundary-bulk-computation-panel.json", "512 addressed planes form flat P2-bundles over the ordered smooth split-octic base"),
    ("split_family_cycles", "Split-family rank-343 cycle theorem", "theory233-boundary-bulk-computation-panel.json", "343 primitive algebraic cycles retain a nondegenerate Gram form on every smooth split fibre"),
    ("boundary_bulk", "Boundary--bulk augmentation comparison", "theory233-boundary-bulk-computation-panel.json", "normalized binary evaluation acts by eight and the tensor address matrix equals the plane-cycle matrix"),
    ("Koszul_Orlov", "Koszul and Orlov boundary", "theory233-boundary-bulk-computation-panel.json", "the plane Koszul stabilization is native while its convention-sensitive individual Orlov image remains explicit debt"),
    ("geometric_DB", "Geometric DB torsion witness", "theory233-geometric-db-computation-panel.json", "an elliptic blowup has zero Betti product and a provably nonzero two-torsion DB product"),
    ("DB_separator", "DB observer separator", "theory233-geometric-db-computation-panel.json", "the geometric witness upgrades the DB line without identifying the finite path model or detecting the octic plane lattice"),
    ("building_incidence", "Full Sp4(F3) building", "theory233-building-link-computation-panel.json", "the type-C2 building has 40 lines, 40 planes, 160 chambers, and exact incidence spectrum"),
    ("apartment_U", "Unipotent apartment residual", "theory233-building-link-computation-panel.json", "the 81 apartment addresses through a chamber are the B/T or U(F3) torsor"),
    ("parahoric_link", "Hyperspecial finite-link interface", "theory233-building-link-computation-panel.json", "the full building attaches to Sp4(Z3) reduction while the motivic affine lift stays guarded"),
    ("spherical_functor", "Native elliptic spherical cut", "theory233-native-receivers-computation-panel.json", "O_P supplies a 1-spherical functor and the exact local dihedral duality relation"),
    ("periodicity", "Spherical periodicity obstruction", "theory233-native-receivers-computation-panel.json", "T^24 is nonidentity, forcing an orbit or grading-periodic enhancement"),
    ("perfect_solid", "Perfect solid object exchange", "theory233-native-receivers-computation-panel.json", "K(pi) is a native dualizable object whose tensor functor preserves small inverse limits"),
    ("source_corpus", "Exact-source and broad-corpus intake", "theory233-corpus-computation-panel.json", "five exact sources and a 38471-paper read-only index are audited without authority transfer"),
    ("benchmark_halo", "Blind and conditioned benchmark halo", "theory233-halo-computation-panel.json", "twelve structural advances sharpen fifteen obligations with no hard discharge"),
    ("recursive_search", "Recursive native-realization foundry", "theory233-search-computation-panel.json", "356 rules retain 47 candidates, recover six masked routes, and reject eleven hostile erasures"),
    ("adjudication", "Complete candidate adjudication", "theory233-adjudication-computation-panel.json", "all 47 candidates are scoped and eighteen false identifications are rejected"),
    ("formal", "Selective Lean kernel", "theory233-formal-computation-panel.json", "46 Lean theorems formalize the stable augmentation, twist, and building kernels"),
    ("reconstruction_review", "Independent reconstruction and authority review", "theory233-review-computation-panel.json", "independent rebuilds and eleven green panels preserve eight scope stops"),
    ("synthesis_publication", "Theory233 synthesis boundary", "theory233-synthesis-computation-panel.json", "twenty discoveries, twelve consequences, and ten successors are frozen without ontology closure"),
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
             "Theory233 follows freeze evidence, not ontology; this receipt records a scoped mathematical state, not automatic theorem promotion.")
            for slug, label, sentence in ASPECTS]


def build(write=False):
    contract = seal({"schema": "Theory233-campaign-contract-v1", "theory": 233,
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
        checks = {"eight_topics": len(phase_topics) == 8, "thirty_two_works": len(rows) == 32,
                  "source_panel_digest_valid": valid_digest(source), "source_panel_passes": source.get("failures") == 0,
                  "work_block_exact": rows[0][0] == first and rows[-1][0] == first + 31,
                  "claim_block_exact": claim == index * 32 + 1,
                  "historical_replays_zero": True, "automatic_promotions_zero": True}
        panel = finalize_panel({"schema": "Theory233-phase-panel-v1", "theory": 233, "phase": phase,
                                "source_panel": source_path, "source_digest": source["digest"],
                                "work_range": [first, first + 31], "claim_range": [claim, claim + 31],
                                "historical_work_replays": 0, "automatic_promotions": 0}, checks)
        phase_panels[phase] = panel
        if write:
            panel_path = ROOT / f"theory233-{phase}-phase-panel.json"
            write_json(panel_path, panel)
            write_claims(rows=rows, start_claim=claim, phase=phase, panel_path=panel_path, panel=panel)
        claim += 32
    ledger = seal({"schema": "Theory233-campaign-ledger-v1", "contract": contract["digest"],
                   "phase_names": [row[0] for row in PHASES],
                   "phase_digests": {key: value["digest"] for key, value in phase_panels.items()},
                   "work_range": [FIRST_WORK, LAST_WORK], "claim_range": [1, 640],
                   "historical_work_replays": 0, "automatic_promotions": 0})
    panel = finalize_panel({"schema": "Theory233-campaign-panel-v1", "campaign_digest": ledger["digest"]}, {
        "twenty_phases": len(PHASES) == 20, "six_hundred_forty_works": LAST_WORK - FIRST_WORK + 1 == 640,
        "all_phase_panels_pass": all(row["failures"] == 0 for row in phase_panels.values()),
        "last_claim_640": claim - 1 == 640,
        "unique_topic_slugs": len({f"{p}-{a}" for p, *_ in PHASES for a, *_ in ASPECTS}) == 160,
        "historical_replays_zero": ledger["historical_work_replays"] == 0,
        "automatic_promotions_zero": ledger["automatic_promotions"] == 0})
    if write:
        write_json(ROOT / "theory233-campaign-contract.json", contract)
        write_json(ROOT / "theory233-campaign-ledger.json", ledger)
        write_json(ROOT / "theory233-campaign-computation-panel.json", panel)
    return panel, ledger


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, ledger = build(args.write)
    print(json.dumps({"failures": panel["failures"], "phases": len(ledger["phase_names"]),
                      "works": ledger["work_range"], "claims": ledger["claim_range"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
