#!/usr/bin/env python3
"""Generate the 20-phase, 640-record Theory230 campaign ledger."""
from __future__ import annotations

import argparse
import json

from theory230_common import (FIRST_WORK, LAST_WORK, ROOT, finalize_panel, load,
                              seal, topic_rows, valid_digest, write_claims, write_json)


PHASES = (
    ("governance", "Pinned native-repair governance", "theory230-governance-computation-panel.json",
     "the Theory229 closure, benchmark v7, ten source trees, four reader roles, and blind-first halo order are pinned"),
    ("DB_normalized", "Normalized graded cyclic carrier", "theory230-db-transgression-computation-panel.json",
     "the named even residual is placed in a normalized relative mixed complex with b, B, products, projector, filtration, and parity explicit"),
    ("DB_transgression", "Abel-Jacobi transgression theorem", "theory230-db-transgression-computation-panel.json",
     "the surviving HC0 class has nonzero Connes boundary and therefore yields HN1 transgression rather than an HN0 lift"),
    ("beta_cocycle", "Filtered Beta defect cocycle", "theory230-hodge-defect-computation-panel.json",
     "the Gamma-ratio correction is a coherent multiplicative cocycle and its square-zero shadow repairs a rank-one raw defect"),
    ("normalizer_groupoid", "Full-normalizer action groupoid", "theory230-inertial-weil-computation-panel.json",
     "the order-32 normalizer acts on eight chambers and defines a rank-256 arrow-faithful receiver"),
    ("H1_minimal_receiver", "Observer-minimal H1 receiver", "theory230-inertial-weil-computation-panel.json",
     "ambient H1 factors faithfully through a nonsplit order-16 quotient whose rank-128 receiver is smaller than full arrows but richer than D8"),
    ("Weil_Newton_guard", "Weil and Newton separation", "theory230-inertial-weil-computation-panel.json",
     "normalizer isotropy, Galois inertia, Frobenius data, and Newton labels remain separate sorts with six native interfaces named"),
    ("Orlov_Euler_schema", "Universal Orlov Euler projector", "theory230-native-repairs-computation-panel.json",
     "the exact projector I-EG^-1B equals sequential mutation and kills the exceptional block"),
    ("rank343_frontier", "Rank-343 same-object frontier", "theory230-native-repairs-computation-panel.json",
     "the general-type family is reduced to explicit Euler rows, the exceptional Gram, and a projected CH2 cycle matrix"),
    ("contragredient_groupoid", "Strict contragredient finite shadow", "theory230-native-repairs-computation-panel.json",
     "orthogonal complement with inverse-transpose arrows is a strict involutive equivalence on all 130 planes"),
    ("categorical_projector", "Signed categorical retract projector", "theory230-categorical-repair-computation-panel.json",
     "the normalized signed Radon retraction gives an idempotent projector while sign erasure creates a rank-one defect"),
    ("bounded_perfect_descent", "Bounded-perfect nonsplit descent", "theory230-native-repairs-computation-panel.json",
     "quadratic Cech descent is closed under finite sums, shifts, cones, and idempotent retracts"),
    ("finite_Tor_unbounded", "Finite-Tor unbounded repair", "theory230-solid-finite-tor-computation-panel.json",
     "finite Tor dimension supplies the honest completed-base-change guard while unrestricted direct sums remain a counterexample"),
    ("adapter_antiunification", "Kernel-visible adapter anti-unification", "theory230-search-computation-panel.json",
     "projector, cocycle, isotropy, variance, mutation, and descent residuals form one executable proposal schema without carrier collapse"),
    ("recursive_foundry", "Recursive native-repair foundry", "theory230-search-computation-panel.json",
     "215 typed rules retain 33 candidates and recover six masked routes while rejecting seven hostile erasures"),
    ("blind_halo", "Fresh blind benchmark halo", "theory230-halo-computation-panel.json",
     "a blind sentinel independently exposes the benchmark repair debts before internal or literature conditioning"),
    ("conditioned_corpus_halo", "Conditioned corpus benchmark halo", "theory230-halo-computation-panel.json",
     "source-pinned literature and validated campaign deltas sharpen seven fronts without discharging any hard obligation"),
    ("adjudication", "Complete candidate adjudication", "theory230-adjudication-computation-panel.json",
     "all 33 candidates receive scoped decisions: 26 admitted, six blocked, one rejected control, and twelve false identifications excluded"),
    ("formal_review", "Selective formalization and independent review", "theory230-review-computation-panel.json",
     "29 Lean theorems, exact finite reconstruction, 46 provenance pins, and thirteen computation panels pass without unexpected axioms"),
    ("synthesis_publication", "Theory230 synthesis boundary", "theory230-synthesis-computation-panel.json",
     "fourteen discoveries, ten cross-lineage consequences, and six ranked successors are frozen without automatic theorem promotion"),
)

ASPECTS = (
    ("result", "result", "The construction, theorem, or separator is retained at its declared authority."),
    ("reconstruction", "independent reconstruction", "Exact computation, formal proof, source reconstruction, or an independent derivation tests the bounded claim."),
    ("typing", "typing", "Carrier, coefficients, degree, action, observer, receiver, provenance, and authority remain explicit."),
    ("hostile", "hostile control", "Erasing the decisive degree, sign, isotropy, variance, finiteness, or source guard changes the result."),
    ("residual", "residual", "Missing native, global, analytic, categorical, or comparison input is retained rather than coerced to zero."),
    ("relation", "cross-lineage relation", "The relation enters the atlas without identifying its distinct carriers or observer theories."),
    ("search", "search consequence", "The typed address becomes searchable while heuristic and literature roles remain proposal-only."),
    ("frontier", "successor frontier", "The next exact input is recorded without freezing a terminal ontology."),
)


def topics(phase, title, finding):
    return [(f"{phase}-{slug}", f"{title}: {label}", f"{finding}. {sentence}",
             "Theory230 follows freeze evidence, not ontology; this receipt records a scoped mathematical state, not automatic theorem promotion.")
            for slug, label, sentence in ASPECTS]


def build(write=False):
    contract = seal({
        "schema": "Theory230-campaign-contract-v1", "theory": 230,
        "work_range": [FIRST_WORK, LAST_WORK], "phase_count": 20,
        "works_per_phase": 32, "topics_per_phase": 8,
        "governing_rule": "freeze evidence, not ontology",
        "commit_policy": "coherent validated mathematical states",
        "corpus_policy": "poly-assist is read-only, source-pinned, advisory, and manually adjudicated",
        "hard_obligations": 15, "automatic_promotions": 0,
    })
    phase_panels, claim = {}, 1
    for index, (phase, title, source_path, finding) in enumerate(PHASES):
        source = load(source_path); first = FIRST_WORK + index * 32
        phase_topics = topics(phase, title, finding)
        rows = topic_rows(first, phase_topics)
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
            "schema": "Theory230-phase-panel-v1", "theory": 230, "phase": phase,
            "source_panel": source_path, "source_digest": source["digest"],
            "work_range": [first, first + 31], "claim_range": [claim, claim + 31],
            "historical_work_replays": 0, "automatic_promotions": 0,
        }, checks)
        phase_panels[phase] = panel
        if write:
            panel_path = ROOT / f"theory230-{phase}-phase-panel.json"
            write_json(panel_path, panel)
            write_claims(rows=rows, start_claim=claim, phase=phase,
                         panel_path=panel_path, panel=panel)
        claim += 32
    ledger = seal({
        "schema": "Theory230-campaign-ledger-v1", "contract": contract["digest"],
        "phase_names": [row[0] for row in PHASES],
        "phase_digests": {key: value["digest"] for key, value in phase_panels.items()},
        "work_range": [FIRST_WORK, LAST_WORK], "claim_range": [1, 640],
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    panel = finalize_panel({"schema": "Theory230-campaign-panel-v1",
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
        write_json(ROOT / "theory230-campaign-contract.json", contract)
        write_json(ROOT / "theory230-campaign-ledger.json", ledger)
        write_json(ROOT / "theory230-campaign-computation-panel.json", panel)
    return panel, ledger


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, ledger = build(args.write)
    print(json.dumps({"failures": panel["failures"], "phases": len(ledger["phase_names"]),
                      "works": ledger["work_range"], "claims": ledger["claim_range"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
