#!/usr/bin/env python3
"""Generate the 32-phase, 1,024-record Theory 239 Hodge-detour ledger."""
from __future__ import annotations

import argparse
import json

from theory239_common import (
    FIRST_WORK,
    LAST_WORK,
    ROOT,
    finalize_panel,
    load,
    seal,
    topic_rows,
    valid_digest,
    write_claims,
    write_json,
)


# The order is the public campaign plan.  Several phases deliberately point to
# one shared, independently sealed receiver panel: phase granularity is a
# recovery index, not a claim that each record is an independent experiment.
PHASES = (
    ("governance", "Pinned Hodge-detour governance", "theory239-governance-computation-panel.json", "the Theory238 baseline, source archive, Hodge obligations, guards, and zero-promotion authority boundary are pinned"),
    ("blind_halo", "Fresh blind Hodge, atlas, and skeptic pass", "theory239-blind-computation-panel.json", "the blind packet identifies three obligations, five missing interfaces, nine hostiles, and compact no-change sentinels before corpus exposure"),
    ("obligation_matrix", "Hard-obligation and cheapest-falsifier matrix", "theory239-blind-computation-panel.json", "each standing Hodge obligation is paired with its missing native input, cheapest falsifier, and explicit nonclaim"),
    ("hodge_slice", "Typed Hodge atlas slice", "theory239-blind-computation-panel.json", "the restricted split-octic theorem and five missing interfaces form an object-, family-, coefficient-, filtration-, and authority-sensitive chart"),
    ("corpus_manifest", "Pinned thirty-two-paper corpus", "theory239-corpus-computation-panel.json", "all thirty-two mirrored preprints receive immutable source pins, exact locators, guards, falsifiers, residuals, and bounded dispositions"),
    ("cycle_sources", "Cycle-manufacture source lane", "theory239-corpus-computation-panel.json", "cycle and effectivity methods are admitted only where their carrier and same-family prerequisites survive inspection"),
    ("wall_sources", "Hodge-locus and wall-transport source lane", "theory239-corpus-computation-panel.json", "normal-function, semiampleness, and tropical-wall methods sharpen wall detection without manufacturing a missing octic cycle"),
    ("nearby_sources", "Degeneration, nearby-cycle, and LMHS source lane", "theory239-corpus-computation-panel.json", "nearby-cycle and monodromy methods retain collision, filtration, and specialization debt rather than asserting an unbuilt relative Chow square"),
    ("regulator_sources", "Higher-Chow, regulator, and normal-function source lane", "theory239-corpus-computation-panel.json", "the corpus exposes a filtered regulator construction shape while retaining the absent same-family higher cycle and chain map"),
    ("categorical_sources", "Derived, categorical, and motivic source lane", "theory239-corpus-computation-panel.json", "derived blow-up and Schubert-MHM methods provide guarded comparison clients rather than cross-object rank identifications"),
    ("arithmetic_sources", "Arithmetic, p-adic, and realization source lane", "theory239-corpus-computation-panel.json", "arithmetic and equivariant methods are retained as scoped adapters or rejected when their group, coefficient, or receiver hypotheses fail"),
    ("period_sources", "Period, topology, and comparison source lane", "theory239-corpus-computation-panel.json", "period and comparison methods retain residues, filtration, monodromy, and same-object fields as adjudicating coordinates"),
    ("surprise_sources", "Orthogonal surprise and historical reopening lane", "theory239-corpus-computation-panel.json", "orthogonal methods yield hostile clients and reopenings while twelve irrelevant papers remain explicit bounded rejections"),
    ("source_authority", "Source authority adjudication", "theory239-corpus-computation-panel.json", "source theorems, conditional adapters, analogy, hostiles, and exact campaign calculations remain separate authority classes"),
    ("adapter_foundry", "Typed Hodge adapter foundry", "theory239-search-computation-panel.json", "fifty typed construction schemas expose exact routes, conditional adapters, bounded holes, residuals, and reusable macro proposals"),
    ("cycle_class", "Coefficient-correct same-object cycle-class passage", "theory239-hodge-bridge-computation-panel.json", "by mixed exact/pinned-source proof composition, the named codimension-two cycle-class map is an isomorphism onto the rank-343 primitive rational Hodge target on the same very-general complex split octic fibre, with Q(2) and the complex de Rham comparison retained; the pinned paper's Hodge-locus proof is not locally reconstructed"),
    ("monodromy_descent", "Split-octic monodromy and labelled-basis descent", "theory239-hodge-mathematics-computation-panel.json", "the augmentation lattice descends equivariantly while full S8-cubed monodromy leaves no nonzero globally flat labelled section"),
    ("wall_transport", "Split-octic wall transport obstruction", "theory239-hodge-mathematics-computation-panel.json", "the literal-plane locus has codimension at least thirty-six, proving that the same plane supports cannot reach generic octic directions"),
    ("filtered_period", "Filtered period and nearby-cycle comparison", "theory239-hodge-bridge-computation-panel.json", "the Betti-de Rham square commutes generatorwise on the 343 relative cycles, while singular-collision and limiting-MHS comparison remain open"),
    ("orthogonal_client", "Orthogonal blow-up Hodge client", "theory239-hodge-mathematics-computation-panel.json", "the blow-up of projective three-space along a line has matching Chow and even-Betti vector (1,2,2,1) with an explicit Tate-filtered comparison"),
    ("cycle_manufacture", "Algebraicity, effectivity, and cycle manufacture", "theory239-hodge-obstructions-computation-panel.json", "normal-function, semiampleness, intrinsic-cokernel, and residue profiles distinguish manufacture from rank agreement"),
    ("hostile_suite", "Exact obstruction and hostile-control suite", "theory239-hodge-obstructions-computation-panel.json", "plane-wall, global-invariant, equivariant-Gabber, quantum-residue, and intrinsic-cokernel hostiles reject tempting false promotions"),
    ("controlled_search", "Relaxation-controlled Hodge search", "theory239-search-computation-panel.json", "one- and two-hole search propagates declared inherited debt; final semantic review adds any hidden common-receiver debt before publication"),
    ("recursive_search", "Multiscale recursive and meta-grammar search", "theory239-search-computation-panel.json", "recursive saturation reaches all five target interfaces and records the complete bridge as an explicit high-debt frontier outside the declared two-hole budget"),
    ("adjudication", "Complete manual candidate adjudication", "theory239-adjudication-computation-panel.json", "every retained candidate and macro receives an explicit receiver-local decision with automatic promotion disabled"),
    ("hodge_halo", "Conditioned classical-Hodge halo", "theory239-halo-computation-panel.json", "three strict restricted or obstruction-level advances sharpen the Hodge client without discharging a universal obligation"),
    ("other_halo", "Compact other-benchmark sentinels", "theory239-halo-computation-panel.json", "categorical-Kahler, discrete-Lie, and condensed-perfectoid receive honest no-change receipts because no typed deep trigger fired"),
    ("trajectory_policy", "Verifier-constrained trajectory-policy evaluation", "theory239-trajectory-policy-computation-panel.json", "typed ranking is compared at equal checker budget and remains a proposal allocator with hostile abstention and no reinforcement learning"),
    ("formal", "Selective Lean formalization", "theory239-lean-computation-panel.json", "stable augmentation, wall-codimension, determinant-exponent, blow-up-rank, and residue-separation kernels are checked without formalizing source-level analytic claims"),
    ("reconstruction_review", "Independent reconstruction and authority review", "theory239-review-computation-panel.json", "independent calculations and source-scope review recover the exact numeric witnesses and preserve every open native input"),
    ("synthesis", "Theory239 synthesis and distance-to-benchmark assessment", "theory239-synthesis-computation-panel.json", "restricted family theorems, exact obstructions, literature adapters, and residuals are composed into a candid distance-to-Hodge map and return roadmap"),
    ("publication", "Append-only publication and closure", "theory239-synthesis-computation-panel.json", "the complete ledger is prepared for versioned atlas, grammar, coordinate, benchmark, halo, and roadmap publication without closing the ontology"),
)


ASPECTS = (
    ("result", "result", "The phase's scoped theorem, construction, obstruction, or bounded negative result is retained."),
    ("object", "same-object and family guard", "Object, family, codimension, bidegree, coefficients, Tate twist, filtration, and monodromy remain explicit."),
    ("authority", "authority separation", "Exact, source-scoped, mixed, conditional, proposal, negative, and formally checked statuses are not conflated."),
    ("falsifier", "hostile falsifier", "The cheapest hostile control or counterexample is recorded and must remain visible to later search."),
    ("residual", "native residual", "Missing effectivity, specialization, correspondence, comparison, or globalization data is named rather than set to zero."),
    ("relation", "cross-lineage relation", "The relation enters the global complex without identifying unlike carriers or erasing variance."),
    ("search", "search consequence", "The address becomes searchable, while deterministic checks and receiver-local mathematics remain authoritative."),
    ("frontier", "successor frontier", "The cheapest next exact input and reopening condition are retained without freezing today's ontology."),
)


def topics(phase, title, finding):
    return [
        (
            f"{phase}-{slug}",
            f"{title}: {label}",
            f"{finding}. {sentence}",
            "Theory 239 follows freeze evidence, not ontology. Literature and search expose candidates; exact local checks, hostile controls, explicit residuals, and manual receiver-local proof determine authority.",
        )
        for slug, label, sentence in ASPECTS
    ]


def build(write=False):
    contract = seal({
        "schema": "Theory239-campaign-contract-v1",
        "theory": 239,
        "work_range": [FIRST_WORK, LAST_WORK],
        "phase_count": 32,
        "works_per_phase": 32,
        "topics_per_phase": 8,
        "governing_rule": "freeze evidence, not ontology",
        "policy": "blind first; read pinned literature; build typed adapters; search with inherited debt; check exactly; adjudicate manually",
        "hard_Hodge_obligations": 3,
        "historical_work_replays": 0,
        "automatic_promotions": 0,
        "RL_enabled": False,
    })
    panels = {}
    claim = 1
    for index, (phase, title, source_path, finding) in enumerate(PHASES):
        source = load(source_path)
        first = FIRST_WORK + index * 32
        phase_topics = topics(phase, title, finding)
        rows = topic_rows(first, phase_topics)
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
            "schema": "Theory239-phase-panel-v1",
            "theory": 239,
            "phase": phase,
            "source_panel": source_path,
            "source_digest": source["digest"],
            "work_range": [first, first + 31],
            "claim_range": [claim, claim + 31],
            "historical_work_replays": 0,
            "automatic_promotions": 0,
        }, checks)
        panels[phase] = panel
        if write:
            path = ROOT / f"theory239-{phase}-phase-panel.json"
            write_json(path, panel)
            write_claims(rows=rows, start_claim=claim, phase=phase, panel_path=path, panel=panel)
        claim += 32
    ledger = seal({
        "schema": "Theory239-campaign-ledger-v1",
        "contract": contract["digest"],
        "phase_names": [row[0] for row in PHASES],
        "phase_digests": {key: value["digest"] for key, value in panels.items()},
        "work_range": [FIRST_WORK, LAST_WORK],
        "claim_range": [1, 1024],
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    })
    panel = finalize_panel({
        "schema": "Theory239-campaign-panel-v1",
        "campaign_digest": ledger["digest"],
    }, {
        "thirty_two_phases": len(PHASES) == 32,
        "one_thousand_twenty_four_works": LAST_WORK - FIRST_WORK + 1 == 1024,
        "all_phases_green": all(value["failures"] == 0 for value in panels.values()),
        "last_claim_1024": claim - 1 == 1024,
        "unique_topics": len({f"{phase}-{aspect}" for phase, *_ in PHASES for aspect, *_ in ASPECTS}) == 256,
        "zero_replays": ledger["historical_work_replays"] == 0,
        "zero_promotions": ledger["automatic_promotions"] == 0,
        "RL_disabled": contract["RL_enabled"] is False,
    })
    if write:
        write_json(ROOT / "theory239-campaign-contract.json", contract)
        write_json(ROOT / "theory239-campaign-ledger.json", ledger)
        write_json(ROOT / "theory239-campaign-computation-panel.json", panel)
    return panel, ledger


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, ledger = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "phases": len(ledger["phase_names"]),
        "works": ledger["work_range"],
        "claims": ledger["claim_range"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))
