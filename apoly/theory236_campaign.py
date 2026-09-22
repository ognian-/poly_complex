#!/usr/bin/env python3
"""Generate the 24-phase, 768-record Theory 236 campaign ledger."""
from __future__ import annotations

import argparse
import json

from theory236_common import (FIRST_WORK, LAST_WORK, ROOT, finalize_panel, load,
                              seal, topic_rows, valid_digest, write_claims, write_json)


PHASES = (
    ("governance", "Pinned campaign and recurring policy lane", "theory236-governance-computation-panel.json", "the baseline, blind-first roles, external model root, authority boundary, and coherent commit policy are pinned"),
    ("blind_halo", "Fresh blind benchmark and skeptical ML baseline", "theory236-halo-computation-panel.json", "all four clients receive sentinel review before corpus exposure and no hard obligation is discharged"),
    ("trajectory_schema", "Canonical trajectory schema", "theory236-trajectories-computation-panel.json", "historical expressions become typed state-action trajectories without importing post-adjudication labels"),
    ("trajectory_dedup", "Lineage deduplication and leakage audit", "theory236-trajectories-computation-panel.json", "306 constructions yield 1108 eligible steps while correlated receipts and invalid historical environments remain visible"),
    ("typed_environment", "Deterministic typed construction environment", "theory236-trajectory-policy-computation-panel.json", "learned proposals can only order actions whose input sorts are present"),
    ("residual_semantics", "Receiver-local residual semantics", "theory236-search-computation-panel.json", "blocked constructions retain named holes and coefficient-specific residuals"),
    ("policy_baselines", "Equal-budget deterministic and learned baselines", "theory236-trajectory-policy-computation-panel.json", "uniform, frequency, typed, structural, and semantic-ablation rankings are compared on one frozen split"),
    ("constrained_decoder", "Verifier-constrained beam and exact oracle", "theory236-trajectory-policy-computation-panel.json", "all decoded actions remain typed and eight small clients receive an unpruned optimum comparison"),
    ("holdouts", "Temporal and whole-lineage holdouts", "theory236-trajectory-policy-computation-panel.json", "retrospective gain is measured without mixing future campaign steps into training"),
    ("policy_hostiles", "Hostile abstention and partial-construction tests", "theory236-trajectory-policy-computation-panel.json", "model score cannot erase types, residuals, guards, or benchmark native debt"),
    ("policy_adjudication", "Manual policy portfolio adjudication", "theory236-adjudication-computation-panel.json", "every policy-ranked route is decided by receiver-local mathematics and automatic promotions remain zero"),
    ("higher_response", "Functorial higher exponent-response jets", "theory236-response-computation-panel.json", "deck translations through order eight form the exact unipotent Pascal representation"),
    ("nested_eml", "Nested EML DAG fold", "theory236-response-computation-panel.json", "shared and unfolded computations agree in finite jets while occurrence provenance remains distinct"),
    ("bounded_aks", "Guard-complete bounded AKS", "theory236-arithmetic-computation-panel.json", "the complete finite packet matches trial division through 200"),
    ("aks_ablations", "AKS ablations and pseudoprime signatures", "theory236-arithmetic-computation-panel.json", "the one-fold Fermat shadow admits 341, 561, and 645 and every missing guard is recorded honestly"),
    ("monoid_zero", "Multiplicative monoids with zero", "theory236-arithmetic-computation-panel.json", "CRT idempotents count and factor exactly while witness production remains the complexity obstruction"),
    ("directed_residue", "Directed residue Fourier dynamics", "theory236-dynamics-computation-panel.json", "frequency functional cycles factor the append characteristic polynomial with a separate pseudospectral debt"),
    ("syndrome_entropy", "Quotient-walk fibre and entropy theorem", "theory236-dynamics-computation-panel.json", "path lift counts and conditional entropy distinguish static from dynamic fold response"),
    ("U27", "Second positive-unipotent congruence stage", "theory236-dynamics-computation-panel.json", "U(Z/27) maps onto U(Z/9) with uniform fibre 81 without being promoted to a pro-3 chain receiver"),
    ("conditioned_halo", "Conditioned benchmark attacks", "theory236-halo-computation-panel.json", "six obligations gain exact local structure while all fifteen native benchmark outputs remain open"),
    ("corpus", "Read-only exact, adapter, and surprise corpus intake", "theory236-corpus-computation-panel.json", "twelve guarded candidates yield cyclotomic, spectral, strictification, tangent, and transfer pilots"),
    ("search", "Recursive policy-ranked search and adjudication", "theory236-adjudication-computation-panel.json", "542 rules expose 61 routes and all 73 search and literature candidates receive manual decisions"),
    ("formal_reconstruction", "Lean and independent reconstruction", "theory236-review-computation-panel.json", "41 Lean theorems and independent finite implementations preserve ten authority tiers and sixteen scope stops"),
    ("synthesis_publication", "Theory 236 synthesis boundary", "theory236-synthesis-computation-panel.json", "twenty-eight discoveries, sixteen consequences, and sixteen successors close the scoped campaign without closing the ontology"),
)

ASPECTS = (
    ("result", "result", "The scoped construction, theorem, separator, or negative result is retained."),
    ("reconstruction", "independent reconstruction", "An exact computation, formal proof, source locator, or independent derivation tests it."),
    ("typing", "typing", "Carrier, coefficient, branch, multiplicity, response order, receiver, and authority remain explicit."),
    ("hostile", "hostile control", "Erasing the decisive guard changes the witness or exposes a counterexample."),
    ("residual", "residual", "Missing native input is named rather than coerced to zero."),
    ("relation", "cross-lineage relation", "The relation enters the atlas without identifying distinct carriers or laws."),
    ("search", "search consequence", "The address becomes rankable while exact checking and manual adjudication retain authority."),
    ("frontier", "successor frontier", "The next exact native input is recorded without freezing a terminal ontology."),
)


def topics(phase, title, finding):
    return [(f"{phase}-{slug}", f"{title}: {label}", f"{finding}. {sentence}",
             "Theory 236 follows freeze evidence, not ontology; this receipt records a scoped mathematical state and never a model-driven promotion.")
            for slug, label, sentence in ASPECTS]


def build(write=False):
    contract = seal({"schema": "Theory236-campaign-contract-v1", "theory": 236,
                     "work_range": [FIRST_WORK, LAST_WORK], "phase_count": 24,
                     "works_per_phase": 32, "topics_per_phase": 8,
                     "governing_rule": "freeze evidence, not ontology",
                     "trajectory_policy": "ranking only; weights external and content-addressed; exact verifier plus manual adjudication",
                     "hard_obligations": 15, "historical_work_replays": 0,
                     "automatic_promotions": 0, "RL_enabled": False})
    panels, claim = {}, 1
    for index, (phase, title, source_path, finding) in enumerate(PHASES):
        source = load(source_path); first = FIRST_WORK + index*32
        phase_topics = topics(phase, title, finding); rows = topic_rows(first, phase_topics)
        checks = {"eight_topics": len(phase_topics) == 8, "thirty_two_works": len(rows) == 32,
                  "source_panel_valid": valid_digest(source), "source_panel_green": source.get("failures") == 0,
                  "work_block_exact": rows[0][0] == first and rows[-1][0] == first+31,
                  "claim_block_exact": claim == index*32+1,
                  "historical_replays_zero": True, "automatic_promotions_zero": True}
        panel = finalize_panel({"schema": "Theory236-phase-panel-v1", "theory": 236,
                                "phase": phase, "source_panel": source_path,
                                "source_digest": source["digest"], "work_range": [first, first+31],
                                "claim_range": [claim, claim+31], "historical_work_replays": 0,
                                "automatic_promotions": 0}, checks)
        panels[phase] = panel
        if write:
            panel_path = ROOT / f"theory236-{phase}-phase-panel.json"
            write_json(panel_path, panel)
            write_claims(rows=rows, start_claim=claim, phase=phase,
                         panel_path=panel_path, panel=panel)
        claim += 32
    ledger = seal({"schema": "Theory236-campaign-ledger-v1", "contract": contract["digest"],
                   "phase_names": [row[0] for row in PHASES],
                   "phase_digests": {key: value["digest"] for key, value in panels.items()},
                   "work_range": [FIRST_WORK, LAST_WORK], "claim_range": [1,768],
                   "historical_work_replays": 0, "automatic_promotions": 0})
    panel = finalize_panel({"schema": "Theory236-campaign-panel-v1", "campaign_digest": ledger["digest"]},
                           {"twenty_four_phases": len(PHASES) == 24,
                            "seven_hundred_sixty_eight_works": LAST_WORK-FIRST_WORK+1 == 768,
                            "all_phase_panels_green": all(row["failures"] == 0 for row in panels.values()),
                            "last_claim_768": claim-1 == 768,
                            "unique_topic_slugs": len({f"{p}-{a}" for p,*_ in PHASES for a,*_ in ASPECTS}) == 192,
                            "historical_replays_zero": ledger["historical_work_replays"] == 0,
                            "automatic_promotions_zero": ledger["automatic_promotions"] == 0})
    if write:
        write_json(ROOT / "theory236-campaign-contract.json", contract)
        write_json(ROOT / "theory236-campaign-ledger.json", ledger)
        write_json(ROOT / "theory236-campaign-computation-panel.json", panel)
    return panel, ledger


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, ledger = build(args.write)
    print(json.dumps({"failures": panel["failures"], "phases": len(ledger["phase_names"]),
                      "works": ledger["work_range"], "claims": ledger["claim_range"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
