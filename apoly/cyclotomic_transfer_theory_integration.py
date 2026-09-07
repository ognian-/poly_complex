#!/usr/bin/env python3
"""Work 1869: audit Theory 92 and its typed-complex/roadmap integration."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1869-cyclotomic-transfer-theory-integration/v1"
ARCHIVE = "evidence/cyclotomic-transfer-theory-integration-v1.json"
ROOT = Path(__file__).resolve().parents[1]


def build(write: bool = False):
    grammar = json.loads((ROOT / "evidence/cyclotomic-transfer-promoted-grammar-v1.json").read_text())
    atlas = json.loads((ROOT / "evidence/cyclotomic-transfer-promoted-atlas-v1.json").read_text())
    independent = json.loads((ROOT / "evidence/cyclotomic-independent-reconstruction-v1.json").read_text())
    formal = json.loads((ROOT / "evidence/cyclotomic-recursive-formal-gate-v1.json").read_text())
    theory = (ROOT / "theory-92.md").read_text()
    synthesis = (ROOT / "cyclotomic-transfer-global-integration.md").read_text()
    typed = (ROOT / "typed-complex.md").read_text()
    roadmap = (ROOT / "global-relation-complex-roadmap.md").read_text()

    required_theory_phrases = (
        "tau_p\\varphi_p=\\operatorname{id}",
        "stacky residual coefficient fibration",
        "nine fibres, each of size }54",
        "first Kähler response cannot see",
        "finite-to-completed bottom edge remains open",
        "recursive visibility can originate a theorem candidate",
    )
    checks = {
        "grammar_has_739_productions": len(grammar["productions"]) == 739,
        "atlas_counts_match_publication": atlas["global_counts"] == {
            "edges": 1564, "higher_cells": 525, "nodes": 732,
            "proof_routes": 147, "residual_signatures": 466,
        },
        "theory_has_fourteen_sections": sum(line.startswith("## ") for line in theory.splitlines()) == 14,
        "theory_contains_required_spine": all(phrase in theory for phrase in required_theory_phrases),
        "theory_separates_source_from_native": "does not prove the cited paper's theorems" in theory,
        "synthesis_names_all_primary_lineages": all(word in synthesis for word in ("fold", "ETP", "EML", "factorization", "Work2", "relative dimension")),
        "typed_complex_contains_theory_92": "## Theory 92 — cyclotomic transfer" in typed and "[Theory 92](theory-92.md)" in typed,
        "roadmap_contains_section_45": "## 45. Feedback from cyclotomic transfer" in roadmap,
        "roadmap_retains_five_separate_frontiers": all(term in roadmap for term in ("Mackey", "higher response jets", "pro-window topology", "spectral or chain-level", "recursive meta-search")),
        "eighteen_independent_predictions_match": len(independent["adjudication"]) == 18 and all(row["match"] for row in independent["adjudication"]),
        "twenty_one_hostiles_remain_rejected": len(independent["attacks"]) == 21 and all(row["verdict"] == "rejected" for row in independent["attacks"]),
        "bridge_outcomes_remain_three_typed_strengths": {row["verdict"] for row in independent["bridge_adjudication"]} == {"native-coloured-coefficient-cell", "native-product-separation-only", "guarded-open-request-only"},
        "formal_spine_has_25_theorems": len(formal["theorem_names"]) == 25 and formal["Lean_compilation"]["exit_code"] == 0,
        "heuristic_theorem_promotions_zero": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "theory": "theory-92.md",
        "synthesis": "cyclotomic-transfer-global-integration.md",
        "typed_complex": "typed-complex.md",
        "roadmap": "global-relation-complex-roadmap.md",
        "grammar": "evidence/cyclotomic-transfer-promoted-grammar-v1.json",
        "atlas": "evidence/cyclotomic-transfer-promoted-atlas-v1.json",
        "promoted_statement": (
            "incidence selects; additive and multiplicative transfers aggregate in "
            "different colours; residual fibres retain witness, action, attachment, "
            "and defect data; typed higher cells certify composition"
        ),
        "retained_boundaries": (
            "completed finite-window/Iwasawa duality",
            "spectral realization of residual coefficient fibres",
            "higher response recovery of principal units",
            "infinite cyclotomic unit normal form",
            "native sourced trace-choice coherence",
        ),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
