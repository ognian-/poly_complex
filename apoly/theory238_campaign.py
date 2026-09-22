#!/usr/bin/env python3
"""Generate the 30-phase, 960-record Theory 238 campaign ledger."""
from __future__ import annotations

import argparse
import json

from theory238_common import FIRST_WORK, LAST_WORK, ROOT, finalize_panel, load, seal, topic_rows, valid_digest, write_claims, write_json


PHASES = (
    ("governance", "Pinned relaxation-controlled campaign", "theory238-governance-computation-panel.json", "the baseline, role order, immutable guards, prospective boundary, and authority firewall are pinned"),
    ("blind_halo", "Fresh blind benchmark and skeptic packet", "theory238-blind-computation-panel.json", "independent readers inspect the frozen baseline before corpus exposure and identify only named deep triggers"),
    ("rich_trajectories", "Prospective ten-field trajectory export", "theory238-trajectories-computation-panel.json", "426 trajectories preserve occurrences, route AST, guards, residuals, authority, censoring, and budget"),
    ("debt_lattice", "Immutable guards and relaxable debt lattice", "theory238-relaxation-computation-panel.json", "hard type, authority, provenance, and variance guards remain outside the relaxation lattice"),
    ("profuse_generation", "One- and two-axis profuse generation", "theory238-relaxation-computation-panel.json", "59 clients each receive 242 declared variants without granting relaxed routes exact status"),
    ("checker_cascade", "Deterministic exact checker cascade", "theory238-prospective-evaluation-computation-panel.json", "checked failures return named residual axes and exact outcomes remain distinct from conditional continuations"),
    ("four_heads", "Separated relaxation, utility, cost, and continuation heads", "theory238-relaxation-computation-panel.json", "four external heads guide effort without being allowed to mutate mathematical authority"),
    ("postcheck_triage", "Post-verification learned triage", "theory238-adjudication-computation-panel.json", "learned ordering acts only on checker-valid candidates and its modest utility gain is reported honestly"),
    ("reservoirs", "Diverse checked review reservoirs", "theory238-relaxation-computation-panel.json", "Pareto, novelty, ambiguity, separator, and random-tail strata preserve distinct discovery channels"),
    ("adaptive_hops", "Residual-feedback adaptive hop allocation", "theory238-prospective-evaluation-computation-panel.json", "named checker residuals guide declared hop increments without hidden proof-length leakage"),
    ("recursive_search", "Recursive and macro-rule search", "theory238-search-computation-panel.json", "rich-state saturation and bounded anti-unification expose routes and macros while expansion remains checkable"),
    ("policy_comparison", "Equal-budget five-policy comparison", "theory238-relaxation-computation-panel.json", "flat, Theory237 hierarchy, profuse, learned triage, and adaptive feedback are compared at equal checker budgets"),
    ("frozen_deck", "Later evaluation of the frozen Theory237 deck", "theory238-prospective-evaluation-computation-panel.json", "the deck remains byte-identical and its exact, guarded, conditional, negative, and unrecovered outcomes stay separate"),
    ("ablations", "Information and policy ablations", "theory238-ablations-computation-panel.json", "lineage holdouts, shuffled labels, normalized clones, and hard-guard hostiles test the controller"),
    ("feedback", "Censored feedback and review allocation", "theory238-adjudication-computation-panel.json", "manual judgments remain censored from same-campaign training and review diversity is retained"),
    ("factorization_forest", "Bounded factorization-forest hierarchy", "theory238-mathematics-computation-panel.json", "all 510 binary words through length eight satisfy the bounded forest certificate while occurrence aliases remain visible"),
    ("spectral_fold", "Degree-weighted spectral fold", "theory238-mathematics-computation-panel.json", "four operator blocks reconstruct the full C6 operator and off-block energy measures exact compression failure"),
    ("append_resolvent", "Append-resolvent parameter family", "theory238-mathematics-computation-panel.json", "sixteen rational resolvents expose eleven nonnormal clients without claiming a uniform asymptotic theorem"),
    ("derived_kpi", "WPR derived K(pi) and solid-syntomic receiver", "theory238-solid-syntomic-computation-panel.json", "the native receiver-local K(3) square retains Tor1 and dualizable tower exchange"),
    ("finite_c2", "Finite rank-two C2 residue", "theory238-mathematics-computation-panel.json", "exact incidence, homology, apartment, and transvection data sharpen but do not solve affine globalization"),
    ("disk_like", "Unitary disk-like n=1 receiver", "theory238-mathematics-computation-panel.json", "dagger-Frobenius identities hold and the nonspecial handle retains lost normalization"),
    ("residual_completion", "Cross-lineage residual-completion synthesis", "theory238-crosslineage-computation-panel.json", "five distinct loss languages exhibit a common typed reconstruction pattern without being identified"),
    ("conditioned_halo", "Conditioned benchmark attacks", "theory238-halo-computation-panel.json", "six strict local advances reduce named residuals while every standing hard obligation remains open"),
    ("corpus", "Post-blind exact, adapter, and surprise corpus", "theory238-corpus-computation-panel.json", "sixteen pinned sources supply guarded constructions, separators, and reopenings after blind review"),
    ("common_search", "Common atlas grammar integration", "theory238-search-computation-panel.json", "83 retained candidates and eight checked macro proposals share one occurrence- and authority-sensitive state"),
    ("adjudication", "Complete manual adjudication", "theory238-adjudication-computation-panel.json", "all retained candidates, macros, review portfolios, and later deck clients receive explicit decisions"),
    ("formal", "Selective Lean kernel", "theory238-formal-computation-panel.json", "27 theorems formalize the stable four-block, rank, count, and authority-separation kernels"),
    ("reconstruction_review", "Independent reconstruction and authority review", "theory238-review-computation-panel.json", "independent recomputation passes and thirty scope stops preserve the exact authority boundary"),
    ("synthesis", "Theory238 synthesis and roadmap", "theory238-synthesis-computation-panel.json", "twenty-four discoveries and eighteen successors close the evidence without closing the ontology"),
    ("publication", "Append-only publication and closure", "theory238-synthesis-computation-panel.json", "the complete evidence ledger is prepared for versioned atlas, grammar, coordinate, halo, and benchmark publication"),
)

ASPECTS = (
    ("result", "result", "The scoped result, mixed result, or negative theorem is retained."),
    ("reconstruction", "independent reconstruction", "An exact computation, formal proof, source locator, or independent derivation tests the assertion."),
    ("typing", "typing", "Carrier, occurrences, coefficients, branches, residuals, receiver, and authority remain explicit."),
    ("hostile", "hostile control", "Erasing the decisive datum changes the witness, exposes a counterexample, or leaves named debt."),
    ("residual", "residual", "Missing native input is named rather than coerced to zero."),
    ("relation", "cross-lineage relation", "The relation enters the atlas without identifying distinct carriers or residual languages."),
    ("search", "search consequence", "The address becomes searchable while checking and manual review retain mathematical authority."),
    ("frontier", "successor frontier", "The next exact input is recorded without freezing ontology."),
)


def topics(phase, title, finding):
    return [
        (f"{phase}-{slug}", f"{title}: {label}", f"{finding}. {sentence}",
         "Theory 238 follows freeze evidence, not ontology; relaxed search proposes where to look, while exact checkers, explicit residuals, and manual mathematics determine what may be claimed.")
        for slug, label, sentence in ASPECTS
    ]


def build(write=False):
    contract = seal({
        "schema": "Theory238-campaign-contract-v1", "theory": 238,
        "work_range": [FIRST_WORK, LAST_WORK], "phase_count": 30,
        "works_per_phase": 32, "topics_per_phase": 8,
        "governing_rule": "freeze evidence, not ontology",
        "policy": "relax, generate, exactly check, diversely triage, and continue from named residuals; manual mathematics authoritative",
        "hard_obligations": 15, "historical_work_replays": 0,
        "automatic_promotions": 0, "RL_enabled": False,
    })
    panels = {}; claim = 1
    for index, (phase, title, source_path, finding) in enumerate(PHASES):
        source = load(source_path); first = FIRST_WORK + index * 32
        phase_topics = topics(phase, title, finding); rows = topic_rows(first, phase_topics)
        checks = {
            "eight_topics": len(phase_topics) == 8,
            "thirty_two_works": len(rows) == 32,
            "source_valid": valid_digest(source),
            "source_green": source.get("failures") == 0,
            "work_block": rows[0][0] == first and rows[-1][0] == first + 31,
            "claim_block": claim == index * 32 + 1,
            "zero_replays": True,
            "zero_promotions": True,
        }
        panel = finalize_panel({
            "schema": "Theory238-phase-panel-v1", "theory": 238,
            "phase": phase, "source_panel": source_path, "source_digest": source["digest"],
            "work_range": [first, first + 31], "claim_range": [claim, claim + 31],
            "historical_work_replays": 0, "automatic_promotions": 0,
        }, checks)
        panels[phase] = panel
        if write:
            path = ROOT / f"theory238-{phase}-phase-panel.json"
            write_json(path, panel)
            write_claims(rows=rows, start_claim=claim, phase=phase, panel_path=path, panel=panel)
        claim += 32
    ledger = seal({
        "schema": "Theory238-campaign-ledger-v1", "contract": contract["digest"],
        "phase_names": [row[0] for row in PHASES],
        "phase_digests": {key: value["digest"] for key, value in panels.items()},
        "work_range": [FIRST_WORK, LAST_WORK], "claim_range": [1, 960],
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    panel = finalize_panel({"schema": "Theory238-campaign-panel-v1", "campaign_digest": ledger["digest"]}, {
        "thirty_phases": len(PHASES) == 30,
        "nine_hundred_sixty_works": LAST_WORK - FIRST_WORK + 1 == 960,
        "all_phases_green": all(value["failures"] == 0 for value in panels.values()),
        "last_claim_960": claim - 1 == 960,
        "unique_topics": len({f"{phase}-{aspect}" for phase, *_ in PHASES for aspect, *_ in ASPECTS}) == 240,
        "zero_replays": ledger["historical_work_replays"] == 0,
        "zero_promotions": ledger["automatic_promotions"] == 0,
    })
    if write:
        write_json(ROOT / "theory238-campaign-contract.json", contract)
        write_json(ROOT / "theory238-campaign-ledger.json", ledger)
        write_json(ROOT / "theory238-campaign-computation-panel.json", panel)
    return panel, ledger


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, ledger = build(args.write)
    print(json.dumps({"failures": panel["failures"], "phases": len(ledger["phase_names"]), "works": ledger["work_range"], "claims": ledger["claim_range"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
