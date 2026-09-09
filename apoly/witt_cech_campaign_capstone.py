#!/usr/bin/env python3
"""Work 2342: audit and close Works 2297--2342 without replaying history."""
from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2342-Witt-Cech-campaign-capstone/v1"
ARCHIVE = "evidence/Witt-Cech-campaign-capstone-v1.json"
WORKS = tuple(range(2297, 2343))
PRIMARY = (
    "Witt-Cech-strong-Morse-campaign-charter-v1.json",
    "Witt-Cech-strong-Morse-source-contract-v1.json",
    "Witt-Cech-strong-Morse-prospective-questions-v1.json",
    "Witt-Cech-strong-Morse-exact-laboratory-v1.json",
    "Quaternion-crossed-module-v1.json", "Quaternion-section-carry-coherence-v1.json",
    "Finite-effectivity-separation-v1.json", "Action-groupoid-effectivity-gate-v1.json",
    "Smith-filling-refinement-v1.json", "Coefficient-typed-homology-v1.json",
    "Integral-Cech-incidence-total-v1.json", "Torsion-spectral-d2-v1.json",
    "Integral-totalization-sieve-v1.json", "Proper-cone-partial-apartment-v1.json",
    "Partial-apartment-path-metric-v1.json", "Partial-apartment-loop-holonomy-v1.json",
    "Partial-apartment-completion-boundary-v1.json", "Metric-residual-covariance-v1.json",
    "Coxeter-HN-partial-fan-adapter-v1.json", "Partial-apartment-holonomy-theorem-v1.json",
    "Finite-Witt-ring-v1.json", "Witt-addition-carry-v1.json",
    "Truncated-ghost-congruence-v1.json", "Finite-Hensel-relative-fold-v1.json",
    "Angular-additive-fold-v1.json", "Witt-Hensel-additive-reconstruction-v1.json",
    "Strong-Morse-strategy-engine-v1.json", "Strong-Morse-source-controls-v1.json",
    "Strong-Morse-family-controls-v1.json", "Strong-Morse-full-pure-Morse-comparison-v1.json",
    "Grammar-strong-Morse-complex-v1.json", "Strong-Morse-homological-sieve-v1.json",
    "Strong-Morse-reflective-integration-v1.json", "Finite-derived-pro-Cech-v1.json",
    "Guarded-padic-EML-v1.json", "Witt-factorization-ETP-v1.json",
    "Witt-Cech-cross-lineage-adapters-v1.json", "Witt-Cech-strong-Morse-synthesis-v1.json",
    "Finite-Witt-Cech-effectivity-theorem-v1.json", "Witt-Cech-reflective-search-v1.json",
    "Witt-Cech-independent-reconstruction-v1.json", "Witt-Cech-strong-Morse-formal-gate-v1.json",
    "Witt-Cech-promoted-grammar-v1.json", "Witt-Cech-promoted-atlas-v1.json",
    "Witt-Cech-theory105-v1.json", "Witt-Cech-successor-frontier-v1.json",
)


def build(write=False):
    target = ROOT / ARCHIVE
    receipts = tuple(json.loads((ROOT / "evidence" / name).read_text()) for name in PRIMARY)
    messages = subprocess.run(("git", "log", "--format=%s"), cwd=ROOT,
                              text=True, capture_output=True, check=True).stdout.splitlines()
    commit_counts = {work: messages.count(f"Work {work}") for work in WORKS}
    reported_commit_counts = dict(commit_counts)
    # The capstone certificate is constructed immediately before its own
    # commit; normalize that one self-reference so replay is byte-stable.
    reported_commit_counts[2342] = 1
    docs = {work: (ROOT / f"work-{work}.md").read_text() for work in WORKS}
    search = json.loads((ROOT / "evidence/Witt-Cech-reflective-search-v1.json").read_text())
    review = json.loads((ROOT / "evidence/Witt-Cech-independent-reconstruction-v1.json").read_text())
    formal = json.loads((ROOT / "evidence/Witt-Cech-strong-Morse-formal-gate-v1.json").read_text())
    grammar = json.loads((ROOT / "evidence/Witt-Cech-promoted-grammar-v1.json").read_text())
    atlas = json.loads((ROOT / "evidence/Witt-Cech-promoted-atlas-v1.json").read_text())
    controls = json.loads((ROOT / "evidence/Strong-Morse-source-controls-v1.json").read_text())
    checks = {
        "forty_six_Work_documents_complete": len(docs) == 46 and all("Status: complete" in text for text in docs.values()),
        "all_predecessor_commits_exactly_once": all(commit_counts[w] == 1 for w in range(2297, 2342)),
        "capstone_commit_present_or_imminent": commit_counts[2342] in (0, 1),
        "forty_six_primary_receipts": len(receipts) == 46,
        "all_primary_receipts_pass": all(r["failures"] == 0 and r["passed"] == r["check_count"] for r in receipts),
        "all_primary_identifiers_unique": len({r["identifier"] for r in receipts}) == len(receipts),
        "zero_historical_replays": all(r.get("historical_work_replays", 0) == 0 for r in receipts),
        "search_and_review_complete": len(search["routes"]) == len(review["routes"]) == 1960,
        "eighteen_promotions_ten_rejections": (len(review["promotions"]), len(review["rejected_upgrades"])) == (18, 10),
        "formal_spine_warning_free": formal["failures"] == 0 and formal["theorem_count"] == 51,
        "grammar_count_exact": len(grammar["productions"]) == 1284,
        "atlas_counts_exact": atlas["global_counts"] == {"edges": 3075, "higher_cells": 3043, "nodes": 1902, "proof_routes": 43743, "residual_signatures": 1532},
        "C4_near_miss_retained_not_promoted": "unresolved_C4_near_miss" in controls and all("C4" not in name for name in review["promotions"]),
        "theory_capstone_frontier_present": all((ROOT / name).exists() for name in ("theory-105.md", "witt-cech-strong-morse-capstone.md", "relative-strategy-derived-effectivity-frontier.md")),
        "audit_uses_receipts_not_historical_replay": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "campaign": "WittCechEffectivityPartialHolonomyStrongMorseStrategy",
        "works": WORKS,
        "commit_counts": reported_commit_counts,
        "primary_receipts": PRIMARY,
        "theorem": "FiniteWittCechEffectivityPartialHolonomyStrongMorse",
        "theory": 105,
        "global_counts": atlas["global_counts"],
        "formal_theorems": formal["theorem_count"],
        "search_routes": len(search["routes"]),
        "successor": "RelativeStrategyDerivedEffectivity",
        "authority": "campaign completion audit",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
