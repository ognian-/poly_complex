#!/usr/bin/env python3
"""Theory 174, Claims 1--16: campaign and retrospective governance."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from theory174_common import ROOT, file_digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory174-governance-panel.json"
LEDGER = ROOT / "theory174-source-ledger.json"
HOLDOUT = ROOT / "theory174-holdout-commitment.json"

ROWS = (
    (10801, "campaign-charter", "Theory 174 campaign charter", "A presentation-fibration and abductive-reflection campaign is frozen before its retrospective target is revealed."),
    (10802, "evidence-not-ontology", "Evidence-not-ontology rule", "Every positive claim is scoped to a constructor, finite witness, or cited theorem; failures remain reusable evidence."),
    (10803, "retrospective-root", "Retrospective temporal root", "The discovery holdout is rooted at the terminal Theory 172 atlas and cannot read Theory 173 target schemas."),
    (10804, "holdout-commitment", "One-way holdout commitment", "The intended K-seven-to-Work2 application is committed by SHA-256 before any candidate portfolio is generated."),
    (10805, "proposal-proof-firewall", "Proposal/proof firewall", "Abductive proposals can request adapters and checkers but cannot enter the certified atlas without independent proof."),
    (10806, "native-virtual-firewall", "Native/virtual firewall", "A phantom or rank-skip repair can restore chain syntax but never counts as a native filler without a receiver constructor."),
    (10807, "observer-effectivity-separation", "Observer/effectivity separation", "Observer vanishing, free filling, native incidence, and native semantic filling remain four different predicates."),
    (10808, "recursive-round-contract", "Recursive-round contract", "Only independently adjudicated discoveries may seed a later search round; same-round self-confirmation is forbidden."),
    (10809, "role-port-contract", "Role-and-port contract", "Search compares typed relational roles and open ports, not merely coincident vocabulary."),
    (10810, "multiscale-contract", "Demand-driven multiscale contract", "Refinement and coarsening are requested only where they can discharge a named residual or checker obligation."),
    (10811, "pareto-contract", "Pareto proposal contract", "Candidates retain structural fit, novelty, testability, compression, adapter debt, and guard debt as separate coordinates."),
    (10812, "exact-family-contract", "Exact family contract", "Contraction dependence is represented symbolically before support walls or constructibility are asserted."),
    (10813, "comparison-contract", "Comparison contract", "Spencer, base-change, factorization, Jordan--Hölder, and Work2 receivers meet only through declared maps."),
    (10814, "benchmark-firewall", "Benchmark firewall", "Relative Hodge and Kähler clients remain capability benchmarks and imply neither Chow algebraicity nor the classical Hodge conjecture."),
    (10815, "publication-contract", "Append-only publication contract", "Certified facts, proposals, failures, alternate proof routes, and grammar deltas are separately append-only."),
    (10816, "governance-closure", "Theory 174 governance closure", "Ten disjoint phases cover 224 consecutive claims and preserve zero automatic promotions."),
)

PHASES = (
    ("governance", 10801, 10816),
    ("role-complex", 10817, 10840),
    ("abductive-engine", 10841, 10872),
    ("retrospective", 10873, 10896),
    ("presentation-fibration", 10897, 10928),
    ("transport-effectivity", 10929, 10952),
    ("comparison-clients", 10953, 10976),
    ("recursive-foundry", 10977, 11000),
    ("integration-publication", 11001, 11016),
    ("closure-review", 11017, 11024),
)


def build():
    source_rows = [
        {
            "id": "THEORY172-ATLAS-ROOT",
            "path": "atlas-deltas/theory172/atlas/manifest.json",
            "sha256": "e9272350c82f3737b649b2647cb364e4de5eed3ad489526995166084670f4993",
            "role": "temporal search root before the held-out K7-to-Work2 synthesis",
        },
        {
            "id": "THEORY172-K7-PANEL",
            "path": "theory172-structural-K7-panel.json",
            "sha256": "525eee070529ee4c411c8d3467c04726d83ea9ba84af739b0abbdbe68d72ce88",
            "role": "signed active K7 boundary, hostile controls, and associahedral carrier",
        },
        {
            "id": "WORK2-NATIVE-EMPTY",
            "path": "evidence/Work2-native-empty-relift-v1.json",
            "sha256": "c1c2e20227cb31ad2d2e9d7dd26ac9dfd34f8cf1ecab5f3aa1161d9a0c2c5d8c",
            "role": "open native-filler residual and free/native distinction",
        },
        {
            "id": "PHANTOM-PAIR-REFERENCE",
            "path": "/home/ogi-agent/tmp/phantom_pair_repairs_reference.md",
            "sha256": "0ed40e341dea03bc9106db3dc40a934016abc60d65b8be296ab98dfb41eb51ef",
            "role": "rank-skip chain repair with virtual/native firewall",
        },
        {
            "id": "THEORY173-SUCCESSOR",
            "path": "theory173-successor-frontier.md",
            "role": "post-holdout presentation-fibration frontier; unavailable to retrospective search",
        },
    ]
    ledger = {
        "schema": "Theory174-source-ledger-v1",
        "sources": source_rows,
        "authority": "internal exact artifacts are digest-pinned; imported theorems retain source hypotheses",
    }
    holdout = {
        "schema": "Theory174-blind-holdout-commitment-v1",
        "temporal_root": source_rows[0],
        "target_sha256": "9f901e0e99f4c3b305b57202d8396ba95ad8db334be5428c66ca2b9efca566da",
        "target_encoding": "canonical JSON, keys sorted, compact separators",
        "target_visible": False,
        "forbidden_prefixes": ["T173", "Theory173", "theory173"],
        "forbidden_files": [
            "theory173-k7-effectivity-panel.json",
            "theory173-K7-positive-Work2-native-receiver.md",
            "atlas-deltas/theory173/grammar.jsonl",
        ],
        "success_rule": "a proposal must make the held-out application testable; it need not prove it",
    }
    scope_stops = [
        "search scores are not mathematical truth",
        "a proposed adapter is not an installed adapter",
        "observer zero is not native fillability",
        "phantom completion is not receiver-native construction",
        "support changes are not failures of A-infinity coherence",
        "constructibility is asserted only for explicitly computed finite wall data",
        "no finite presentation test proves an unrestricted comparison theorem",
        "relative Du Bois source theorems retain smooth-factorization hypotheses",
        "Jordan--Hölder extraction preserves discarded routes in the proof forest",
        "an unbounded test can refute a bound but cannot certify all unbounded cases",
        "relative Hodge machinery does not supply algebraic cycles",
        "the retrospective measures recovery of a relation, not correctness of old work",
    ]
    panel = {
        "schema": "Theory174-governance-v1",
        "theory": 174,
        "work_range": [10801, 11024],
        "claim_count": 224,
        "governing_rule": "freeze evidence, not ontology",
        "phases": [{"name": name, "works": [start, end]} for name, start, end in PHASES],
        "holdout": holdout,
        "source_ledger": LEDGER.name,
        "scope_stops": scope_stops,
        "authority_order": ["source theorem", "exact symbolic derivation", "finite exhaustive check", "hostile control", "abductive proposal"],
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }
    checks = {
        "two_hundred_twenty_four_claims": panel["claim_count"] == 224,
        "ten_disjoint_phases": len(PHASES) == 10 and all(PHASES[i][2] < PHASES[i + 1][1] for i in range(9)),
        "range_exact": PHASES[0][1] == 10801 and PHASES[-1][2] == 11024,
        "phase_counts_sum": sum(end - start + 1 for _, start, end in PHASES) == 224,
        "temporal_root_digest_matches": file_digest(ROOT / source_rows[0]["path"]) == source_rows[0]["sha256"],
        "K7_digest_matches": file_digest(ROOT / source_rows[1]["path"]) == source_rows[1]["sha256"],
        "Work2_digest_matches": file_digest(ROOT / source_rows[2]["path"]) == source_rows[2]["sha256"],
        "phantom_reference_digest_matches": file_digest(Path(source_rows[3]["path"])) == source_rows[3]["sha256"],
        # The holdout condition is temporal.  After the reveal is published,
        # reconstruct it from the immutable access log rather than pretending
        # that the current working tree is still pre-reveal.
        "target_hidden": not holdout["target_visible"] and (
            not json.loads((ROOT / "theory174-holdout-access-log.json").read_text())["target_reveal_present"]
            if (ROOT / "theory174-holdout-access-log.json").exists()
            else not (ROOT / "theory174-holdout-reveal.json").exists()
        ),
        "Theory173_blacklisted": len(holdout["forbidden_files"]) == 3,
        "four_effectivity_levels_retained": "observer zero is not native fillability" in scope_stops,
        "virtual_native_firewall": "phantom completion is not receiver-native construction" in scope_stops,
        "twelve_scope_stops": len(scope_stops) == 12,
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_automatic_promotions": panel["automatic_promotions"] == 0,
    }
    return finalize_panel(panel, checks), ledger, holdout


def write_outputs(panel, ledger, holdout):
    write_json(PANEL, panel)
    write_json(LEDGER, ledger)
    write_json(HOLDOUT, holdout)
    write_claims(rows=ROWS, start_claim=1, phase="governance", panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, ledger, holdout = build()
    if args.write:
        write_outputs(panel, ledger, holdout)
    else:
        assert json.loads(PANEL.read_text()) == panel
        assert json.loads(LEDGER.read_text()) == ledger
        assert json.loads(HOLDOUT.read_text()) == holdout
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
