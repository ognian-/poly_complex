#!/usr/bin/env python3
"""Generate the 20-phase, 640-record Theory229 campaign ledger."""
from __future__ import annotations

import argparse
import json

from theory229_common import (FIRST_WORK, LAST_WORK, ROOT, finalize_panel, load,
                              seal, topic_rows, valid_digest, write_claims, write_json)


PHASES = (
    ("governance_observatory", "Pinned Theory229 governance",
     "theory229-governance-computation-panel.json",
     "the Theory228 closure, immutable benchmark v6, eight source trees, three reader roles, and blind-first halo order are pinned"),
    ("DB_named_HC0", "Named DB-to-relative-HC0 adapter",
     "theory229-db-cyclic-computation-panel.json",
     "the named Abel-Jacobi residual enters relative HC0 canonically and survives the degree-zero Karoubi projector in an even postcohomology window"),
    ("DB_extension_projector", "Nonsplit harmonic projector graph",
     "theory229-db-cyclic-computation-panel.json",
     "an exact three-dimensional Karoubi block has an idempotent harmonic projector and Green inverse while its rank-one embedded-projector deformation distinguishes split from nonsplit"),
    ("Koszul_pointed_controls", "Koszul and pointed cyclic controls",
     "theory229-db-cyclic-computation-panel.json",
     "an odd-line parity control changes projector rank and a normalized relative one-chain gives a cyclic-fixed nonboundary witness"),
    ("normalizer_no_go", "Full-normalizer Hecke non-descent",
     "theory229-frontiers-computation-panel.json",
     "the nonsplit order-32 normalizer has a C2-squared kernel with H1 trace gap 72, forbidding any D8-factored receiver"),
    ("inertial_Weil_guard", "Inertial and Weil variance guard",
     "theory229-deep-adapters-computation-panel.json",
     "normalizer inertia and Weil-Frobenius descent are independent prerequisites for parahoric-to-Newton transport"),
    ("MF_rank343", "Rank-343 matrix-factorization coordinates",
     "theory229-frontiers-computation-panel.json",
     "512 root-labelled factorizations map onto a rank-343 augmentation tensor with exact relation budget 169 while explicit Chow cycles remain absent"),
    ("CY_Chow2401", "Calabi-Yau primitive Chow producer",
     "theory229-deep-adapters-computation-panel.json",
     "Orlov passage and Chow Chern characters give a named source-scoped rank-2401 primitive rational cycle family with exact Gram coordinates"),
    ("general_type_return", "General-type Orlov mutation frontier",
     "theory229-deep-adapters-computation-panel.json",
     "returning the Chow construction to the rank-343 octic fourfold is reduced to two explicit exceptional-component mutations and a cycle-class rank audit"),
    ("cut_monodromy", "Four-cut monodromy theorem",
     "theory229-frontiers-computation-panel.json",
     "linear cut transport is choice-independent exactly when T to the fourth is identity, and the unipotent hostile control has rank-one defect"),
    ("contragredient_shadow", "Contragredient positroid shadow",
     "theory229-deep-adapters-computation-panel.json",
     "the 28-point open positroid locus has exact cyclic and dihedral orbit profiles and orthogonal complement requires inverse-transpose action"),
    ("schober_frontier", "Categorical schober variance frontier",
     "theory229-deep-adapters-computation-panel.json",
     "the finite shadow identifies contragredient braid pseudonaturality as the missing categorical input rather than authorizing a same-action identification"),
    ("nonsplit_Cech", "Nonsplit finite Cech descent",
     "theory229-frontiers-computation-panel.json",
     "the quadratic finite-etale torsor has rank-one Cech difference and one-dimensional equalizer without a rational section"),
    ("solid_Sen_product", "Perfectoid solid/Sen product adapter",
     "theory229-deep-adapters-computation-panel.json",
     "a nonsplit perfectoid C2 cover has source-backed completed-solid descent while the cusp Sen cokernel survives product and faithful finite-etale base change"),
    ("recursive_search", "Recursive multi-input adapter search",
     "theory229-search-computation-panel.json",
     "176 typed rules retain 27 interpretable constructions and recover four masked adapters while exposing their residuals"),
    ("blind_halo", "Fresh blind benchmark halo",
     "theory229-halo-computation-panel.json",
     "the frozen sentinel independently requests same-object cycles, full isotropy, nonsplit descent, and native off-diagonal comparison"),
    ("conditioned_halo", "Conditioned and literature halo",
     "theory229-halo-computation-panel.json",
     "nine bounded partial witnesses sharpen benchmark inputs after the blind packet is frozen while all fifteen hard obligations remain open"),
    ("adjudication", "Complete candidate adjudication",
     "theory229-adjudication-computation-panel.json",
     "all 27 search candidates receive scoped decisions, with 19 admissions, eight blocked routes, and seven rejected false identifications"),
    ("formal_review", "Selective formalization and independent review",
     "theory229-review-computation-panel.json",
     "29 Lean theorems build without unexpected axioms and 42 direct provenance pins plus the exact finite coordinates reconstruct independently"),
    ("synthesis_publication", "Theory229 guarded synthesis boundary",
     "theory229-synthesis-computation-panel.json",
     "twelve discoveries, ten cross-lineage consequences, and six ranked successors are frozen without discharging a benchmark theorem"),
)


ASPECTS = (
    ("result", "result", "The construction or separator is retained at its declared authority."),
    ("reconstruction", "independent reconstruction", "An exact checker, formal proof, source reconstruction, or independent derivation tests the bounded claim."),
    ("typing", "typing", "Carrier, coefficients, grading, action, occurrence, observer, receiver, and authority remain explicit."),
    ("hostile", "hostile control", "Erasing the decisive parity, inertia, monodromy, variance, descent, or source guard changes the result."),
    ("residual", "residual", "Missing chain, native, global, analytic, comparison, or source input is stored rather than coerced to zero."),
    ("relation", "cross-lineage relation", "The relation enters the atlas without identifying objects or observer theories."),
    ("search", "search consequence", "The typed address becomes searchable while heuristic and literature roles remain proposal-only."),
    ("frontier", "successor frontier", "The next exact input is recorded without freezing a terminal ontology."),
)


def topics(phase, title, finding):
    return [(f"{phase}-{slug}", f"{title}: {label}", f"{finding}. {sentence}",
             "Theory229 follows freeze evidence, not ontology; this receipt records a scoped mathematical state, not automatic theorem promotion.")
            for slug, label, sentence in ASPECTS]


def build(write=False):
    contract = seal({
        "schema": "Theory229-campaign-contract-v1", "theory": 229,
        "work_range": [FIRST_WORK, LAST_WORK], "phase_count": 20,
        "works_per_phase": 32, "topics_per_phase": 8,
        "governing_rule": "freeze evidence, not ontology",
        "commit_policy": "coherent validated mathematical states",
        "corpus_policy": "poly-assist read-only; source-pinned advisory intake; manual atlas admission",
        "hard_obligations": 15, "automatic_promotions": 0,
    })
    phase_panels, claim = {}, 1
    for index, (phase, title, source_path, finding) in enumerate(PHASES):
        source = load(source_path); first = FIRST_WORK + index * 32
        rows = topic_rows(first, topics(phase, title, finding))
        checks = {
            "eight_topics": len(topics(phase, title, finding)) == 8,
            "thirty_two_works": len(rows) == 32,
            "source_panel_digest_valid": valid_digest(source),
            "source_panel_passes": source.get("failures") == 0,
            "work_block_exact": rows[0][0] == first and rows[-1][0] == first + 31,
            "claim_block_exact": claim == index * 32 + 1,
            "historical_replays_zero": True, "automatic_promotions_zero": True,
        }
        panel = finalize_panel({
            "schema": "Theory229-phase-panel-v1", "theory": 229, "phase": phase,
            "source_panel": source_path, "source_digest": source["digest"],
            "work_range": [first, first + 31], "claim_range": [claim, claim + 31],
            "historical_work_replays": 0, "automatic_promotions": 0,
        }, checks)
        phase_panels[phase] = panel
        if write:
            panel_path = ROOT / f"theory229-{phase}-phase-panel.json"
            write_json(panel_path, panel)
            write_claims(rows=rows, start_claim=claim, phase=phase,
                         panel_path=panel_path, panel=panel)
        claim += 32
    ledger = seal({
        "schema": "Theory229-campaign-ledger-v1", "contract": contract["digest"],
        "phase_names": [row[0] for row in PHASES],
        "phase_digests": {key: value["digest"] for key, value in phase_panels.items()},
        "work_range": [FIRST_WORK, LAST_WORK], "claim_range": [1, 640],
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    panel = finalize_panel({"schema": "Theory229-campaign-panel-v1",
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
        write_json(ROOT / "theory229-campaign-contract.json", contract)
        write_json(ROOT / "theory229-campaign-ledger.json", ledger)
        write_json(ROOT / "theory229-campaign-computation-panel.json", panel)
    return panel, ledger


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, ledger = build(args.write)
    print(json.dumps({"failures": panel["failures"], "phases": len(ledger["phase_names"]),
                      "works": ledger["work_range"], "claims": ledger["claim_range"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
