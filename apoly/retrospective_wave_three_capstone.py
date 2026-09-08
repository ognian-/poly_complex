#!/usr/bin/env python3
"""Work 2092: audit and seal Retrospective Reopening Wave III."""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2092-retrospective-wave-three-capstone/v1"
ARCHIVE = "evidence/Retrospective-wave-three-capstone-v1.json"
THEORY = "theory-98.md"
THEORY_SHA = "034c452c2cf0cc77ff36e8bb4c227bc14bdd8520279649c87e900f019b8a2696"
PINS = {
    "evidence/Retrospective-reopening-wave-three-charter-v1.json": "8cf180f8ba4324a6b5aae1d10df165b5947d404b8db4a166f7b2e0164c376f58",
    "evidence/Residual-tower-laboratories-v1.json": "34be287b2260c4b53a58b3a2cd5e0bd3b01803f1326f0bd2e5c41234362961b3",
    "evidence/Residual-tower-composition-v1.json": "5c52eec8762777b945f29f3336b825ab94a053ec4c235d8ce00aae75af3050b8",
    "evidence/Residual-tower-coherence-v1.json": "966747ddc35e2b442010b0c56b9dc27795bd31e455defd917fba35a9ad1424e0",
    "evidence/Work2-unit-exchange-generator-census-v1.json": "9ad30863d9aa36a4810975334e50b6eb23a6a208d221fce54b0f85be89bb5898",
    "evidence/Work2-unit-exchange-free-completion-v1.json": "72b939906bc5421576cc1c40c06ed1f4971deece134994c5db43abe9b1193d49",
    "evidence/Work2-unit-exchange-context-tower-v1.json": "a0f9b23025a79453cbdc69a6d3e477e4a0ff58fb21f8f86c18970b75d2dce52a",
    "evidence/Pipe-multicluster-transition-atlas-v1.json": "9de7682646cb202f09d62b69a9c36af82756e8f70dd796476b6b4595b7c267ef",
    "evidence/Pipe-multicluster-metric-groupoid-v1.json": "df13d92fc7d4240e4cc348fc562676fa20e2f3223aa3398720d83a4ae7b7302d",
    "evidence/Pipe-multicluster-incidence-geometry-v1.json": "6ff5d875c59230a169238428500a8a18471cafa87e333616818056235e92a39e",
    "evidence/Stanley-three-block-shuffle-associator-v1.json": "e7297e3f760fcd99368fea89c3d1bc8bae684ed17e205f0a50f9628d723c6572",
    "evidence/SR-ETP-fourth-coherence-v1.json": "bedad0fb5d116895f0a98ca18bfceff044c0df2848630ef19f7942a9c7315bd5",
    "evidence/Direct-sum-subword-link-v1.json": "32645d3d9a61ce2599a3bb918dfcf87b5f934e1b892e53b43849857a30b2f0ae",
    "evidence/nonlinear-EML-higher-jet-tower-v1.json": "a1aa9b34c73bc32d8f38d24b72cdfb101f23ca9a5283afc70bb2dcfdd3f110f5",
    "evidence/nonlinear-EML-nested-branch-tower-v1.json": "fc383b50ed5ca91524279b3c517d6c405239f7fade1cf9dbee4543a7d3ad76d0",
    "evidence/BGP-rank-stratified-braid-boundary-v1.json": "8ea34d91ba98bad70fb58d2b9818bd623fae70a9463dd9dda1b8982cd1edebea",
    "evidence/EML-BGP-tangent-complex-bridge-v1.json": "fb1bbe037dfbfee507c3d5e3e793e893db25d8949260d8b6e8d4ac6c4bb9e1be",
    "evidence/HDAG-composed-witness-nerve-v1.json": "f3173e8e7b33329bd1644722be3fc727608caae1920f5543a3d26708d2189c85",
    "evidence/SH003-filtered-trajectory-same-carrier-v1.json": "4b324ba6a51d3bd2c3b5f3118ccdec0fe38912e84a52f13efdc141cb38247edc",
    "evidence/SH004-SH005-formal-completion-same-carrier-v1.json": "88dbdac9adf8c36cae328a86d70e6735ba3644e85fe5fd9b8343bd4b6aebf9a0",
    "evidence/SH036-SH046-SH047-same-carrier-v1.json": "1a164d3350e2b55f27ccf49895ec956d66c3972d060f00c2e9e1a001a049e6d1",
    "evidence/wave-three-blind-full-rerank-v1.json": "003c2d03e6763939823206bbd491f3d867b8a887b4de2eabc512d6e0f431ecf2",
    "evidence/wave-three-independent-reconstruction-v1.json": "4e7bf95754790c8bc1fcb8c7b97d5e980b8a6d0fbfcf156b3506c1221a6557f8",
    "evidence/Retrospective-wave-three-formal-gate-v1.json": "37ad861554ddaffcde3ef825b3fd0374db19d3e7127d8a16b116120a6f3ea4dc",
    "evidence/Retrospective-wave-three-promoted-grammar-v1.json": "a9a6af1948c6e2f836c38627e13d1737b1b4df330e57bcc75a178e45505cd51c",
    "evidence/Retrospective-wave-three-promoted-atlas-v1.json": "02b554d4242dfcadc45bcc84f8efc008776fb80e87cab1c9c58e3ecce646e169",
}


def sha(path: str) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write: bool = False):
    receipts = {path: json.loads((ROOT / path).read_text()) for path in PINS}
    grammar = receipts["evidence/Retrospective-wave-three-promoted-grammar-v1.json"]
    atlas = receipts["evidence/Retrospective-wave-three-promoted-atlas-v1.json"]
    review = receipts["evidence/wave-three-independent-reconstruction-v1.json"]
    formal = receipts["evidence/Retrospective-wave-three-formal-gate-v1.json"]
    residual = receipts["evidence/Residual-tower-composition-v1.json"]
    coherence = receipts["evidence/Residual-tower-coherence-v1.json"]
    work2 = receipts["evidence/Work2-unit-exchange-generator-census-v1.json"]
    metric = receipts["evidence/Pipe-multicluster-incidence-geometry-v1.json"]
    link = receipts["evidence/Direct-sum-subword-link-v1.json"]
    nested = receipts["evidence/nonlinear-EML-nested-branch-tower-v1.json"]
    bgp = receipts["evidence/BGP-rank-stratified-braid-boundary-v1.json"]
    hdag = receipts["evidence/HDAG-composed-witness-nerve-v1.json"]
    theory = (ROOT / THEORY).read_text()
    work_documents = tuple(ROOT / f"work-{work}.md" for work in range(2069, 2093))
    subjects = subprocess.run(
        ("git", "log", "--format=%s"), cwd=ROOT, text=True, capture_output=True, check=True
    ).stdout.splitlines()
    commit_counts = {work: subjects.count(f"Work {work}") for work in range(2069, 2092)}
    checks = {
        "twenty_six_inputs_pinned": len(PINS) == 26 and all(
            receipts[path]["archive_digest"] == digest and receipts[path]["failures"] == 0
            for path, digest in PINS.items()
        ),
        "theory_98_digest_exact": sha(THEORY) == THEORY_SHA,
        "all_twenty_four_work_documents_complete": len(work_documents) == 24 and all(path.exists() and "Status: complete" in path.read_text() for path in work_documents),
        "prepublication_works_have_distinct_commits": all(count == 1 for count in commit_counts.values()),
        "residual_tower_composition_is_general_and_audited": residual["checks"]["all_antecedents_satisfy_conclusion"] and residual["checks"]["example_tower_is_conservative"] and residual["failures"] == 0,
        "naturality_and_coherence_obstructions_retained": coherence["checks"]["free_C2_residual_is_not_natural_to_trivial_target"] and coherence["checks"]["triangle_defect_is_nonzero"],
        "fourteen_Work2_fillers_remain_source_absent": work2["checks"]["fourteen_unique_prism_boundaries"] and work2["checks"]["no_prism_digest_in_existing_higher_sources"],
        "metric_exact_case_and_residual_separated": metric["checks"]["all_centered_Gram_matrices_equal"] and metric["checks"]["all_position_weighted_lengths_distort"],
        "subword_comparison_is_link_not_global_equality": link["checks"]["thirteen_thousand_four_hundred_forty_link_comparisons"] and link["checks"]["fifty_six_links_are_proper"] and link["checks"]["eight_identity_second_factor_stars_are_full"],
        "nested_EML_codiagonal_obstructed": nested["checks"]["codiagonal_fold_kernel_acts_nontrivially_in_every_layer"] and nested["checks"]["Z2_action_cocycle_closes_through_order_four"],
        "BGP_heart_braid_boundary_retained": bgp["checks"]["no_adjacent_braid_pair_has_one_common_sink_source_chart"],
        "HDAG_bare_boolean_composition_rejected": hdag["checks"]["boolean_early_forgetting_false_positives_on_every_missing_tree"],
        "eleven_guarded_shells_no_global_parent": review["outcome"]["guarded_shell_cells"] == 11 and review["outcome"]["global_parent_promotions"] == 0,
        "eight_guarded_rule_instances_eight_open": review["outcome"]["strengthened_rule_instances"] + review["outcome"]["new_guarded_rule_instances"] == 8 and review["outcome"]["open_rule_near_misses"] == 8,
        "fifteen_formal_theorems_warning_free": len(formal["theorem_names"]) == 15 and formal["Lean_compilation"]["exit_code"] == 0 and formal["Lean_compilation"]["stdout"] == formal["Lean_compilation"]["stderr"] == "",
        "grammar_count_961": len(grammar["productions"]) == 961,
        "atlas_counts_exact": atlas["global_counts"] == {"nodes": 1008, "edges": 2102, "higher_cells": 2319, "residual_signatures": 1262, "proof_routes": 21719},
        "all_18759_new_routes_retained": atlas["promotion_counts"]["new_proof_routes"] == 18759,
        "search_remains_nonauthoritative": receipts["evidence/wave-three-blind-full-rerank-v1.json"]["promotion_power"] == "none",
        "theory_states_scope_and_boundary": all(token in theory for token in ("compositional theorem", "addressed-incidence principle", "Exact boundary and next frontier", "Freeze evidence, not ontology")),
        "campaign_document_closed": "Status: complete at Work 2092" in (ROOT / "retrospective-reopening-wave-three.md").read_text(),
        "historical_work_replays_zero": all(receipt.get("historical_work_replays") == 0 for receipt in receipts.values()),
    }
    body = {
        "authority": "audited campaign capstone; theorem, construction, obstruction, guarded incidence, and search authority remain distinct",
        "works": (2069, 2092),
        "work_count": 24,
        "theory": THEORY,
        "source_pins": tuple({"path": path, "archive_digest": receipts[path]["archive_digest"]} for path in PINS),
        "commit_audit": commit_counts,
        "outcome": {
            "general_theorem": "jointly conservative residual completions compose",
            "independent_obstructions": ("residual naturality", "triangle coherence"),
            "guarded_shell_cells": 11,
            "guarded_rule_instances": 8,
            "open_rule_near_misses": 8,
            "global_parent_promotions": 0,
            "formal_theorems": 15,
            "grammar_productions": 961,
            "global_counts": atlas["global_counts"],
        },
        "discovery": "endpoint-parallel derivations refine into equality, comparison, sibling-observer incidence, nested dependency, and obstruction cell types",
        "completion_boundary": tuple(atlas["global_frontiers"][-8:]),
        "next_frontier": "construct trace/base-change, derived change-of-heart braid, and natural residual-coherence carriers before the next answer-blind grammar pass",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
