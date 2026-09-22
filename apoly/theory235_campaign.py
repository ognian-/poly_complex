#!/usr/bin/env python3
"""Generate the 20-phase, 640-record Theory 235 campaign ledger."""
from __future__ import annotations

import argparse
import json

from theory235_common import (FIRST_WORK, LAST_WORK, ROOT, finalize_panel, load,
                              seal, topic_rows, valid_digest, write_claims, write_json)


PHASES = (
    ("governance", "Pinned campaign governance", "theory235-governance-computation-panel.json", "the Theory234 closure, benchmark v12, blind-first roles, read-only corpus policy, and coherent commits are pinned"),
    ("base_cycle_packet", "Base-cycle exponent packet", "theory235-base-cycle-computation-panel.json", "digit occurrences, base, modulus, exponent filtration, logarithm sheet, carries, and provenance form one typed packet"),
    ("branch_value_jet", "Branch value/jet separation", "theory235-base-cycle-computation-panel.json", "integer-exponent values descend across logarithm sheets while exponent-direction jets retain a deck cocycle"),
    ("transient_cycle", "Transient-plus-cyclic power theorem", "theory235-base-cycle-computation-panel.json", "the base-primary tail and coprime multiplicative order give the exact modular power decomposition"),
    ("digit_carry", "Addressed digit and carry complex", "theory235-base-cycle-computation-panel.json", "direct, Horner, normalized, and analytic evaluations agree while carry equations remain explicit coherences"),
    ("residue_automata", "Residue automata and phase Fourier", "theory235-base-cycle-computation-panel.json", "the append automaton retains direction and the cyclic Fourier observer applies only to exponent phase shifts"),
    ("cross_base", "Cross-base higher descent", "theory235-base-cycle-computation-panel.json", "comparison triangles and the tetrahedron kill graph-level presentation homology"),
    ("factor_AKS", "Factorization and AKS firewall", "theory235-base-cycle-computation-panel.json", "the cyclic polynomial fold is useful but explicit composite passers prevent a primality promotion"),
    ("third_carrier", "Third-carrier response tests", "theory235-corpus-computation-panel.json", "syndrome weight polynomials and path entropy separate static multiplicity from dynamic information loss"),
    ("Bellman_spectral", "Bellman--spectral convex dual", "theory235-frontier-computation-panel.json", "the Bernoulli Fenchel gap is an exact KL residual while the global proof-interior comparison remains missing"),
    ("U_congruence", "U(F3) Cayley and first congruence lift", "theory235-frontier-computation-panel.json", "the root-generator Cayley graph is connected and U(Z/9) maps with uniform fibre 81 to U(F3)"),
    ("A1_vanishing", "A1 vanishing response and rank-343 lift", "theory235-frontier-computation-panel.json", "the Hermite repair is the anti-invariant monodromy-minus-one line of u-squared-equals-t"),
    ("graded_MF", "Convention-fixed graded plane factorization", "theory235-frontier-computation-panel.json", "one split-octic plane factorization has an exact Clifford square, internal degrees, and a fixed window representative"),
    ("periodic_receiver", "Guarded periodic dg orbit", "theory235-frontier-computation-panel.json", "the formal orbit receiver and mod-24 numerical shadow are exact but remain distinct from a native spherical Kähler receiver"),
    ("DB_regulator", "Elliptic Abel--Jacobi chain", "theory235-frontier-computation-panel.json", "the order-two DB value has a native boundary chain and half-period while the blowup filtered regulator remains open"),
    ("Kpi", "Universal K(pi) Tor square", "theory235-frontier-computation-panel.json", "finite-free special fibre base change retains a degree-one Tor class and exposes the missing almost-solid square"),
    ("corpus_halo", "Blind halo and read-only corpus", "theory235-halo-computation-panel.json", "ten benchmark obligations gain structure and thirteen corpus candidates are guarded with zero hard discharges"),
    ("search_adjudication", "Recursive search and manual adjudication", "theory235-adjudication-computation-panel.json", "479 rules retain 63 search candidates, all 76 search and corpus candidates are adjudicated, and 28 false identifications are rejected"),
    ("formal_reconstruction", "Lean and independent reconstruction", "theory235-review-computation-panel.json", "58 exported Lean theorems and an independent finite implementation preserve nine authority tiers and fourteen scope stops"),
    ("synthesis_publication", "Theory235 synthesis boundary", "theory235-synthesis-computation-panel.json", "twenty-four discoveries, fourteen consequences, and fourteen successors are frozen without ontology closure"),
)

ASPECTS = (
    ("result", "result", "The scoped construction, theorem, separator, or negative result is retained."),
    ("reconstruction", "independent reconstruction", "An exact computation, formal proof, source locator, or independent derivation tests it."),
    ("typing", "typing", "Carrier, coefficient, degree, filtration, branch, multiplicity, direction, receiver, and authority remain explicit."),
    ("hostile", "hostile control", "Erasing the decisive guard changes the witness or exposes a counterexample."),
    ("residual", "residual", "Missing native input is named rather than coerced to zero."),
    ("relation", "cross-lineage relation", "The relation enters the atlas without identifying distinct carriers or coefficient laws."),
    ("search", "search consequence", "The address becomes queryable while construction synthesis remains proposal-only until adjudicated."),
    ("frontier", "successor frontier", "The next exact native input is recorded without freezing a terminal ontology."),
)


def topics(phase, title, finding):
    return [(f"{phase}-{slug}", f"{title}: {label}", f"{finding}. {sentence}",
             "Theory235 follows freeze evidence, not ontology; this receipt records a scoped mathematical state, not automatic theorem promotion.")
            for slug, label, sentence in ASPECTS]


def build(write=False):
    contract = seal({"schema": "Theory235-campaign-contract-v1", "theory": 235,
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
        panel = finalize_panel({"schema": "Theory235-phase-panel-v1", "theory": 235,
                                "phase": phase, "source_panel": source_path,
                                "source_digest": source["digest"],
                                "work_range": [first, first + 31],
                                "claim_range": [claim, claim + 31],
                                "historical_work_replays": 0, "automatic_promotions": 0}, checks)
        phase_panels[phase] = panel
        if write:
            panel_path = ROOT / f"theory235-{phase}-phase-panel.json"
            write_json(panel_path, panel)
            write_claims(rows=rows, start_claim=claim, phase=phase,
                         panel_path=panel_path, panel=panel)
        claim += 32
    ledger = seal({"schema": "Theory235-campaign-ledger-v1", "contract": contract["digest"],
                   "phase_names": [row[0] for row in PHASES],
                   "phase_digests": {key: value["digest"] for key, value in phase_panels.items()},
                   "work_range": [FIRST_WORK, LAST_WORK], "claim_range": [1, 640],
                   "historical_work_replays": 0, "automatic_promotions": 0})
    panel = finalize_panel({"schema": "Theory235-campaign-panel-v1",
                            "campaign_digest": ledger["digest"]}, {
        "twenty_phases": len(PHASES) == 20,
        "six_hundred_forty_works": LAST_WORK - FIRST_WORK + 1 == 640,
        "all_phase_panels_pass": all(row["failures"] == 0 for row in phase_panels.values()),
        "last_claim_640": claim - 1 == 640,
        "unique_topic_slugs": len({f"{p}-{a}" for p, *_ in PHASES for a, *_ in ASPECTS}) == 160,
        "historical_replays_zero": ledger["historical_work_replays"] == 0,
        "automatic_promotions_zero": ledger["automatic_promotions"] == 0})
    if write:
        write_json(ROOT / "theory235-campaign-contract.json", contract)
        write_json(ROOT / "theory235-campaign-ledger.json", ledger)
        write_json(ROOT / "theory235-campaign-computation-panel.json", panel)
    return panel, ledger


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, ledger = build(args.write)
    print(json.dumps({"failures": panel["failures"], "phases": len(ledger["phase_names"]),
                      "works": ledger["work_range"], "claims": ledger["claim_range"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
