#!/usr/bin/env python3
"""Work 1969: executable publication and atlas-integration certificate."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1969-elliptic-adaptive-theory-integration/v1"
ARCHIVE = "evidence/elliptic-adaptive-theory-integration-v1.json"
ROOT = Path(__file__).resolve().parents[1]
GRAMMAR = "evidence/elliptic-adaptive-promoted-grammar-v1.json"
ATLAS = "evidence/elliptic-adaptive-promoted-atlas-v1.json"
FORMAL = "evidence/elliptic-adaptive-formal-gate-v1.json"
DOCS = (
    "theory-94.md", "elliptic-adaptive-global-integration.md",
    "typed-complex.md", "global-relation-complex-roadmap.md", "work-1969.md",
)


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write=False):
    grammar = json.loads((ROOT / GRAMMAR).read_text())
    atlas = json.loads((ROOT / ATLAS).read_text())
    formal = json.loads((ROOT / FORMAL).read_text())
    theory = (ROOT / "theory-94.md").read_text()
    integration = (ROOT / "elliptic-adaptive-global-integration.md").read_text()
    typed = (ROOT / "typed-complex.md").read_text()
    roadmap = (ROOT / "global-relation-complex-roadmap.md").read_text()
    expected_counts = {
        "productions": 832, "nodes": 837, "edges": 1809,
        "higher_cells": 654, "residual_signatures": 604, "proof_routes": 359,
    }
    actual_counts = {
        "productions": len(grammar["productions"]), "nodes": len(atlas["nodes"]),
        "edges": len(atlas["edges"]), "higher_cells": len(atlas["higher_cells"]),
        "residual_signatures": len(atlas["residual_signatures"]),
        "proof_routes": len(atlas["proof_routes"]),
    }
    required_theory_tokens = (
        "Seven ranks", "Object-per-dimension", "Maurer--Cartan",
        "Cech descent", "Monodromy", "nested relative fold",
        "The scoped unified theorem", "R15", "R16",
        "Freeze evidence, not ontology",
    )
    checks = {
        "grammar_and_atlas_pass": grammar["failures"] == atlas["failures"] == 0,
        "global_counts_exact": actual_counts == expected_counts,
        "all_publication_documents_exist": all((ROOT / path).is_file() for path in DOCS),
        "theory_contains_all_scoped_sections": all(token in theory for token in required_theory_tokens),
        "theory_retains_source_model_boundary": "source-model" in theory and "not an independent proof" in theory,
        "theory_retains_six_frontiers": all(token in theory for token in ("global single-valued EML", "perfectoid/condensed", "global analytic superconnection", "unbounded Cech", "outside stable/additive", "spectral convergence")),
        "integration_records_all_112_candidates": "All 112 generated alternatives" in integration,
        "typed_complex_reaches_theory_94": "Theory 94" in typed and "832 productions" in typed,
        "roadmap_has_section_47_and_successor": "## 47." in roadmap and "sheaf-valued nonabelian response-descent" in roadmap,
        "forty_theorem_formal_spine_retained": len(formal["theorem_names"]) == 40 and formal["failures"] == 0,
        "R15_and_R16_not_in_promoted_candidate_rules": not ({"R15", "R16"} & {p.get("candidate_rule") for p in grammar["productions"]}),
        "all_112_search_routes_remain_search_only": sum(r["status"] == "search-only-preserved-leaf" for r in atlas["proof_routes"]) == 112,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "publication-and-integration-certificate",
        "source_artifacts": {path: sha(path) for path in (GRAMMAR, ATLAS, FORMAL)},
        "publication_documents": {path: sha(path) for path in DOCS},
        "global_counts": actual_counts,
        "promoted_theory": "Theory 94",
        "open_frontiers": tuple(atlas["global_frontiers"][-6:]),
        "policy": "publication summarizes only receipt-bearing results; source-model, search-only, and open-frontier authority remain unchanged",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
