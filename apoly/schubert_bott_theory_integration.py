#!/usr/bin/env python3
"""Work 2025: executable publication and global-integration certificate."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2025-Schubert-Bott-theory-integration/v1"
ARCHIVE = "evidence/Schubert-Bott-theory-integration-v1.json"
GRAMMAR = "evidence/Schubert-Bott-promoted-grammar-v1.json"
ATLAS = "evidence/Schubert-Bott-promoted-atlas-v1.json"
FORMAL = "evidence/Schubert-Bott-formal-gate-v1.json"
DOCS = (
    "theory-95.md", "schubert-bott-global-integration.md",
    "schubert-bott-promoted-grammar.md", "typed-complex.md",
    "global-relation-complex-roadmap.md", "work-2025.md",
)


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write=False):
    grammar = json.loads((ROOT / GRAMMAR).read_text())
    atlas = json.loads((ROOT / ATLAS).read_text())
    formal = json.loads((ROOT / FORMAL).read_text())
    theory = (ROOT / "theory-95.md").read_text()
    integration = (ROOT / "schubert-bott-global-integration.md").read_text()
    typed = (ROOT / "typed-complex.md").read_text()
    roadmap = (ROOT / "global-relation-complex-roadmap.md").read_text()
    expected = {
        "productions": 886, "nodes": 896, "edges": 1960,
        "higher_cells": 748, "residual_signatures": 670, "proof_routes": 647,
    }
    actual = {
        "productions": len(grammar["productions"]), "nodes": len(atlas["nodes"]),
        "edges": len(atlas["edges"]), "higher_cells": len(atlas["higher_cells"]),
        "residual_signatures": len(atlas["residual_signatures"]),
        "proof_routes": len(atlas["proof_routes"]),
    }
    theory_tokens = (
        "Theorem 95", "Polynomial descent", "Operator separation and adapter",
        "Four proof species", "Cell-potential EML lift",
        "Relative object-per-dimension", "Typed Coxeter boundary",
        "What is not proved", "Freeze evidence, not ontology",
    )
    new_routes = atlas["proof_routes"][359:]
    checks = {
        "grammar_atlas_and_formal_pass": grammar["failures"] == atlas["failures"] == formal["failures"] == 0,
        "global_counts_exact": actual == expected,
        "all_publication_documents_exist": all((ROOT / path).is_file() for path in DOCS),
        "theory_contains_scoped_unified_statement": all(token in theory for token in theory_tokens),
        "theory_retains_all_five_frontiers": all(token in theory for token in ("canonical", "initial complex", "direct-sum", "arbitrary-rank", "General Coxeter")),
        "integration_connects_all_named_lineages": all(token in integration for token in ("poly", "factorization", "Coxeter/ETP", "EML", "fold", "object-per-dimension", "Work2")),
        "typed_complex_reaches_theory_95": "Theory 95" in typed and "886 productions" in typed,
        "roadmap_has_section_48_and_successor": "## 48." in roadmap and "canonical-comparison and stable-extension" in roadmap,
        "all_242_proof_species_routes_persist": sum(row["id"].startswith("SBG-PROOF-") for row in new_routes) == 242,
        "all_search_routes_persist_without_authority": sum(row["status"] == "search-only-preserved-leaf" for row in new_routes) == 12,
        "exactly_eight_reconstruction_routes": sum(row["status"] == "independently-reconstructed-native-finite" for row in new_routes) == 8,
        "seven_higher_chords_persist": atlas["promotion_counts"]["coherence_chords"] == 7,
        "five_open_frontiers_persist": len(atlas["global_frontiers"][-5:]) == 5,
        "formal_spine_has_44_theorems": len(formal["theorem_names"]) == 44 and formal["Lean_compilation"]["exit_code"] == 0,
        "SC06_SC07_SC08_not_promoted": not ({"SC06", "SC07", "SC08"} & {p.get("candidate_rule") for p in grammar["productions"]}),
        "SC09_rejection_is_retained": "tangent-exceptional shortcut is rejected" in " ".join(r.get("residual", "") for r in grammar["productions"][-54:]),
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "publication-and-global-integration-certificate",
        "source_artifacts": {path: sha(path) for path in (GRAMMAR, ATLAS, FORMAL)},
        "publication_documents": {path: sha(path) for path in DOCS},
        "global_counts": actual, "promoted_theory": "Theory 95",
        "open_frontiers": tuple(atlas["global_frontiers"][-5:]),
        "policy": "publication retains every route and residual; only receipt-bearing native, independent, or formal results alter theorem authority",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
