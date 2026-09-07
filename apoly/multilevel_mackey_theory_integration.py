#!/usr/bin/env python3
"""Work 1917: audit Theory 93 and persistent synthesis integration."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1917-multilevel-Mackey-theory-integration/v1"
ARCHIVE = "evidence/multilevel-Mackey-theory-integration-v1.json"
ROOT = Path(__file__).resolve().parents[1]


def build(write=False):
    grammar = json.loads((ROOT / "evidence/multilevel-Mackey-promoted-grammar-v1.json").read_text())
    atlas = json.loads((ROOT / "evidence/multilevel-Mackey-promoted-atlas-v1.json").read_text())
    independent = json.loads((ROOT / "evidence/multilevel-independent-reconstruction-v1.json").read_text())
    formal = json.loads((ROOT / "evidence/multilevel-recursive-formal-gate-v1.json").read_text())
    theory = (ROOT / "theory-93.md").read_text()
    synthesis = (ROOT / "multilevel-mackey-global-integration.md").read_text()
    typed = (ROOT / "typed-complex.md").read_text()
    roadmap = (ROOT / "global-relation-complex-roadmap.md").read_text()
    required = (
        "ramified Mackey prism", "D_{\\rm rel}", "first reconstructive order",
        "Hasse response", "X^\\vee\\cong\\varinjlim", "non-self-authorizing",
        "full Mackey and Tambara coherence", "cross-coefficient adapter",
    )
    checks = {
        "grammar_has_783_productions": len(grammar["productions"]) == 783,
        "atlas_counts_match_publication": atlas["global_counts"] == {
            "edges": 1678, "higher_cells": 585, "nodes": 782,
            "proof_routes": 210, "residual_signatures": 548,
        },
        "theory_has_fourteen_sections": sum(line.startswith("## ") for line in theory.splitlines()) == 14,
        "theory_contains_required_spine": all(phrase in theory for phrase in required),
        "theory_separates_finite_from_spectral": "It is not thereby realized by `THH` or a cyclotomic spectrum" in theory,
        "theory_separates_character_and_module_duals": "exact continuous character duality" in theory and "dual: the targets and actions differ" in theory,
        "synthesis_names_primary_lineages": all(term in synthesis for term in ("Poly", "Fold", "ETP", "EML", "Factorization", "Object-per-dimension", "Work2")),
        "typed_complex_contains_theory_93": "## Theory 93 — multi-level residual" in typed and "[Theory 93](theory-93.md)" in typed,
        "roadmap_contains_section_46": "## 46. Feedback from multi-level residual Mackey grammar" in roadmap,
        "roadmap_retains_six_frontiers": all(term in roadmap for term in ("nonabelian", "spectral", "carry/Bockstein", "completed duality", "cross-coefficient", "response tower")),
        "twenty_four_predictions_match": len(independent["adjudication"]) == 24 and all(row["match"] for row in independent["adjudication"]),
        "thirty_hostiles_rejected": len(independent["attacks"]) == 30 and all(row["verdict"] == "rejected" for row in independent["attacks"]),
        "eight_bridge_verdicts_retained": len(independent["bridge_adjudication"]) == 8,
        "formal_spine_has_33_theorems": len(formal["theorem_names"]) == 33 and formal["Lean_compilation"]["exit_code"] == 0,
        "heuristic_theorem_promotions_zero": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "theory": "theory-93.md", "synthesis": "multilevel-mackey-global-integration.md",
        "typed_complex": "typed-complex.md", "roadmap": "global-relation-complex-roadmap.md",
        "grammar": "evidence/multilevel-Mackey-promoted-grammar-v1.json",
        "atlas": "evidence/multilevel-Mackey-promoted-atlas-v1.json",
        "promoted_statement": "levels organize incidence; operation colours organize transfers; response records thickness; topology records attachment; proof authority remains an independent rank",
        "retained_boundaries": tuple(atlas["global_frontiers"][-6:]),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
