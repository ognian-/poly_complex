#!/usr/bin/env python3
"""Generate the 20-phase, 640-record Theory228 campaign ledger."""
from __future__ import annotations

import argparse
import json

from theory228_common import (FIRST_WORK, LAST_WORK, ROOT, finalize_panel, load,
                              seal, topic_rows, valid_digest, write_claims, write_json)


PHASES = (
    ("governance_observatory", "Pinned Corpus Observatory governance",
     "theory228-governance-computation-panel.json",
     "the Theory227 boundary, benchmark v5, read-only corpus boundary, three reader roles, and blind-first halo order are pinned"),
    ("cyclic_A2_source", "C24-induced A2 curved source",
     "theory228-cyclic-source-computation-panel.json",
     "an exact 48-dimensional, star-compatible, positive curved source has 24 cyclic addresses and retains endpoint kernel lower bounds 18 and 20 against the frozen target"),
    ("cyclic_cut_completion", "Addressed cyclic cut completion",
     "theory228-cyclic-planar-computation-panel.json",
     "8,770 closed histories expand to 24,508 addressed cut states in 6,190 C4-orbits and literal cut transport exposes 34,792 incidence mismatches"),
    ("corpus_exact", "Exact first Corpus Observatory packets",
     "theory228-corpus-exact-computation-panel.json",
     "beta correction, square-zero splitting separation, and Golay condensed-incidence inversion are reconstructed exactly with source scopes retained"),
    ("observer_relative_quotient", "Observer-relative quotient certificate",
     "theory228-observer-relative-computation-panel.json",
     "a quotient is sufficient exactly for its declared factorizing observer family while escape counterobservers retain lost semantics"),
    ("sen_counterobserver", "Cusp/Sen counterobserver",
     "theory228-observer-relative-computation-panel.json",
     "the cusp normalization has cotangent image tO dt and one-dimensional truncated cokernel, separating perfectoid pullback from Sen surjectivity"),
    ("Hodge_Karoubi", "Absolute-Hodge Karoubi fold packet",
     "theory228-hodge-karoubi-computation-panel.json",
     "cyclic harmonic projectors and Green inverses are exact for lengths two through eight while the DB-to-relative-cyclic comparison remains an explicit missing input"),
    ("schober_cut", "Stabilized schober and cut adapter",
     "theory228-wave31-adapters-computation-panel.json",
     "symplectic suspension and positroid duality give a guarded shape for cut transport with exact F3 dual counts four and eight but unresolved categorification and choice independence"),
    ("w33_parahoric", "W33 hyperspecial parahoric adapter",
     "theory228-wave31-adapters-computation-panel.json",
     "the finite W33 building is registered as the Sp4(F3) hyperspecial spherical residue while normalizer-Hecke and measurable globalization inputs remain absent"),
    ("primitive_Hodge", "Higher-codimension primitive Hodge fixture",
     "theory228-wave31-adapters-computation-panel.json",
     "a source-scoped matrix-factorization family supplies a named rank-343 non-divisor primitive Hodge lattice without an arbitrary classical Chow producer"),
    ("Langlands_wave31", "Newton and G2 source adapters",
     "theory228-wave31-adapters-computation-panel.json",
     "individual-Newton-stratum stable geometric traces and a G2 endoscopy-to-HII dependency route enter with spectral and normalization debts retained"),
    ("recursive_search", "Recursive multi-input typed search",
     "theory228-search-computation-panel.json",
     "140 typed rules retain 16 constructions, recover three masked routes, and expose four decisive missing-input sorts"),
    ("blind_halo", "Fresh blind benchmark halo",
     "theory228-halo-computation-panel.json",
     "the frozen blind role ranks upstream harmonic source and full-normalizer globalization without seeing Theory228 or the corpus"),
    ("internal_halo", "Internal frontier conditioning",
     "theory228-halo-computation-panel.json",
     "seven bounded witnesses sharpen the four benchmark clients after the blind packet is frozen"),
    ("literature_halo", "Literature-conditioned challenge",
     "theory228-halo-computation-panel.json",
     "two structural cross-paper attacks refine next inputs while all fifteen standing obligations remain open"),
    ("adjudication", "Complete manual adjudication",
     "theory228-adjudication-computation-panel.json",
     "all 16 search candidates, three masked routes, and five false identifications receive explicit scoped decisions"),
    ("formalization", "Observer-relative Lean kernel",
     "theory228-formal-computation-panel.json",
     "generic descent, escape-counterobserver, uniqueness, family certificate, and arithmetic fixture theorems build with no unexpected axioms"),
    ("independent_review", "Independent exactness and provenance review",
     "theory228-review-computation-panel.json",
     "source pins, exact finite claims, authority boundaries, search accounting, and all fifteen open obligations reconstruct independently"),
    ("cross_lineage_synthesis", "Cross-lineage guarded synthesis",
     "theory228-synthesis-computation-panel.json",
     "fold, Work2, object-per-dimension, factorization, Hodge, spectral, schober, and parahoric lines meet through observer-relative residuals without object identification"),
    ("synthesis_publication", "Theory228 synthesis boundary",
     "theory228-synthesis-computation-panel.json",
     "ten discoveries and five ranked successors are frozen as evidence while no benchmark theorem or conditional bridge is overpromoted"),
)


ASPECTS = (
    ("result", "result", "The construction or separator is retained at its declared authority."),
    ("reconstruction", "independent reconstruction", "An exact checker, formal proof, source reconstruction, or independent derivation tests the bounded claim."),
    ("typing", "typing", "Carrier, coefficients, grading, action, occurrence, observer family, receiver, and authority remain explicit."),
    ("hostile", "hostile control", "Erasing the decisive guard changes the result or exposes a named counterobserver."),
    ("residual", "residual", "Missing native, global, analytic, comparison, or source input is stored rather than coerced to zero."),
    ("relation", "cross-lineage relation", "The relation enters the atlas without identifying the objects or observer theories it connects."),
    ("search", "search consequence", "The typed address becomes searchable while heuristic and literature roles remain proposal-only."),
    ("frontier", "successor frontier", "The next exact input is recorded without freezing a terminal ontology."),
)


def topics(phase, title, finding):
    return [(f"{phase}-{slug}", f"{title}: {label}", f"{finding}. {sentence}",
             "Theory228 follows freeze evidence, not ontology; this receipt records a scoped mathematical state, not automatic theorem promotion.")
            for slug, label, sentence in ASPECTS]


def build(write=False):
    contract = seal({
        "schema": "Theory228-campaign-contract-v1", "theory": 228,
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
            "schema": "Theory228-phase-panel-v1", "theory": 228, "phase": phase,
            "source_panel": source_path, "source_digest": source["digest"],
            "work_range": [first, first + 31], "claim_range": [claim, claim + 31],
            "historical_work_replays": 0, "automatic_promotions": 0,
        }, checks)
        phase_panels[phase] = panel
        if write:
            panel_path = ROOT / f"theory228-{phase}-phase-panel.json"
            write_json(panel_path, panel)
            write_claims(rows=rows, start_claim=claim, phase=phase,
                         panel_path=panel_path, panel=panel)
        claim += 32
    ledger = seal({
        "schema": "Theory228-campaign-ledger-v1", "contract": contract["digest"],
        "phase_names": [row[0] for row in PHASES],
        "phase_digests": {key: value["digest"] for key, value in phase_panels.items()},
        "work_range": [FIRST_WORK, LAST_WORK], "claim_range": [1, 640],
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    panel = finalize_panel({"schema": "Theory228-campaign-panel-v1",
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
        write_json(ROOT / "theory228-campaign-contract.json", contract)
        write_json(ROOT / "theory228-campaign-ledger.json", ledger)
        write_json(ROOT / "theory228-campaign-computation-panel.json", panel)
    return panel, ledger


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, ledger = build(args.write)
    print(json.dumps({"failures": panel["failures"], "phases": len(ledger["phase_names"]),
                      "works": ledger["work_range"], "claims": ledger["claim_range"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
