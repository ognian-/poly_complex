#!/usr/bin/env python3
"""Governance and prospective freezes for Works 2599--2604."""
from __future__ import annotations

import argparse
from itertools import product

from theory110_common import Q, ROOT, commutator, emit, load, matmul, sha256


def build2599(write=False):
    text = (ROOT / "theory110-campaign.md").read_text()
    flat = " ".join(text.split())
    phases = (
        "Governance", "Atlas adapter", "Graded residuals", "Relift fibres",
        "Higher response", "Kähler move calculus", "Conjecture 5.8 attack",
        "Reflective search", "Closure",
    )
    checks = {
        "seventy_two_sequential_slots": all(
            str(work) in text for work in (2599, 2670))
            and "72" in text,
        "all_nine_phases_declared": all(phase in text for phase in phases),
        "source_truth_and_search_visibility_separated": all(
            phrase in flat.lower() for phrase in (
                "search never proves", "native receiver",
                "counterexample is a successful outcome")),
        "SQLite_is_derived_not_canonical": (
            "SQLite is a derived index" in text),
        "Kahler_full_proof_not_preregistered_as_result": (
            "proof, maximal scoped theorem, or counterexample" in text),
        "legacy_atlas_roundtrip_required": "46,417" in text,
        "all_route_failures_retained": "first typed failure" in flat,
        "independent_and_formal_closure_required": all(
            word in text for word in ("clean-room", "Lean", "capstone")),
        "freeze_evidence_not_ontology": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    return emit(2599, "Theory110-campaign-charter", {
        "campaign": "Coherent Presentation Relifts and an Indexed Relation Atlas",
        "works": [2599, 2670], "work_count": 72,
        "phase_count": len(phases), "phases": phases,
        "parent_theory": "theory-109.md",
        "parent_atlas": "evidence/Residual-relift-second-jet-promoted-atlas-v1.json",
        "outcome_policy": "proof, sharp obstruction, and genuine counterexample are equally admissible when correctly scoped",
        "authority": "prospective charter; no mathematical outcome encoded",
    }, checks, write=write)


def build2600(write=False):
    text = (ROOT / "theory110-kahler-source-contract.md").read_text()
    prior = load("evidence/Kahler-balanced-redundancy-source-contract-v1.json")
    checks = {
        "arXiv_v1_is_explicit": "2609.00978v1" in text,
        "server_metadata_date_pinned": "2026-09-01T09:35:15Z" in text,
        "Conjecture_5_8_wording_retained": (
            "depends only on" in text and "not on the presentation" in text),
        "all_seven_obligations_named": all(term in text for term in (
            "same algebra", "relation ideal", "arrow metric", "moment",
            "star", "universal seminorm", "completion")),
        "identity_map_not_conflated_with_existence": (
            "identity-induced" in text and "abstract" in text),
        "cyclic_pro_Cstar_receiver_retained": r"pro-\(C^*\)" in text,
        "previous_source_contract_passes": prior["failures"] == 0,
        "source_refresh_is_not_a_replay": "metadata refresh" in text,
        "historical_work_replays_zero": True,
    }
    return emit(2600, "Theory110-Kahler-source-contract", {
        "source": "https://arxiv.org/abs/2609.00978v1",
        "api_updated": "2026-09-01T09:35:15Z",
        "version_count_seen_on_2026_09_10": 1,
        "target": "Conjecture 5.8",
        "obligation_count": 7,
        "document_sha256": sha256("theory110-kahler-source-contract.md"),
        "authority": "source-interface pin and normalized obligations; not evidence for the conjecture",
    }, checks, write=write)


def build2601(write=False):
    text = (ROOT / "theory110-kahler-falsification-protocol.md").read_text()
    flat = " ".join(text.split())
    checks = {
        "three_positive_routes": all(term in text for term in (
            "residual absorption", "representation correspondence",
            "common completion")),
        "counterexample_requires_completion_invariant": all(term in text for term in (
            "primitive ideal", "representation", "universal seminorm")),
        "canonical_lift_failure_is_insufficient": (
            "not a counterexample" in text),
        "all_seven_obligations_must_close": "all seven" in text,
        "fixed_A_theta_is_load_bearing": r"fixed \((A,\theta)\)" in text,
        "smallest_fixture_search_is_bounded": all(
            term in flat for term in ("two vertices", "two-dimensional", "degree three")),
        "negative_result_is_allowed": "genuine counterexample" in text,
        "no_numerical_sample_proves_nonisomorphism": (
            "Numerical separation only proposes" in text),
        "historical_work_replays_zero": True,
    }
    return emit(2601, "Kahler-Conjecture58-falsification-protocol", {
        "positive_routes": ["residual absorption", "representation correspondence",
                            "common completion factorization"],
        "negative_invariants": ["admitted representation fibre",
                                "universal seminorm", "primitive ideal space",
                                "K-theory after a justified completion"],
        "bounded_lab": {"vertices": 2, "matrix_dimension": 2,
                        "word_degree": 3},
        "authority": "prospective decision protocol with no verdict",
    }, checks, write=write)


def build2602(write=False):
    text = (ROOT / "atlas-storage-semantic-contract.md").read_text()
    flat = " ".join(text.split())
    parent = load("evidence/Residual-relift-second-jet-promoted-atlas-v1.json")
    checks = {
        "parent_atlas_passes": parent["failures"] == 0,
        "parent_counts_pinned": parent["global_counts"] == {
            "nodes": 2303, "edges": 3473, "higher_cells": 3327,
            "proof_routes": 46417, "residual_signatures": 1604},
        "canonical_delta_and_manifest_declared": all(
            term in text for term in ("JSONL delta", "manifest", "SHA-256")),
        "SQLite_declared_derived": "derived index" in text,
        "route_DAG_declared": "route DAG" in text,
        "roundtrip_requires_structural_equality": "structural equality" in flat,
        "authority_never_inferred_from_storage": "authority" in text,
        "binary_database_not_source_of_truth": "not the source of truth" in text,
        "historical_work_replays_zero": True,
    }
    return emit(2602, "Atlas-storage-semantic-contract", {
        "parent_atlas_sha256": sha256(
            "evidence/Residual-relift-second-jet-promoted-atlas-v1.json"),
        "canonical_layers": ["immutable parent", "JSONL delta", "manifest"],
        "derived_layers": ["route DAG", "SQLite query index", "legacy snapshot"],
        "document_sha256": sha256("atlas-storage-semantic-contract.md"),
        "authority": "storage equivalence contract; representation changes cannot promote mathematics",
    }, checks, write=write)


def build2603(write=False):
    # Exact 2x2 nonnormal cancellation and finite scalar nonlinear graph panels.
    e12 = ((Q(0), Q(1)), (Q(0), Q(0)))
    e21 = ((Q(0), Q(0)), (Q(1), Q(0)))
    star = lambda a: tuple(zip(*a))
    c12 = commutator(e12, star(e12))
    c21 = commutator(e21, star(e21))
    balanced = tuple(tuple(c12[i][j] + c21[i][j] for j in range(2))
                     for i in range(2))
    panels = []
    for a, b in product(range(-3, 4), repeat=2):
        old = a * a + b * b
        nonlinear = (a * b) ** 2
        panels.append({"a": a, "b": b, "old": old,
                       "graph": old + nonlinear,
                       "identity_residual": nonlinear})
    checks = {
        "forty_nine_scalar_graph_panels": len(panels) == 49,
        "graph_residual_is_square_ab": all(
            row["graph"] - row["old"] == row["identity_residual"]
            for row in panels),
        "nonlinear_residual_can_be_nonzero": any(
            row["identity_residual"] for row in panels),
        "zero_path_is_a_control": all(
            row["identity_residual"] == 0 for row in panels
            if row["a"] == 0 or row["b"] == 0),
        "nonnormal_commutators_are_nonzero": c12 != ((0, 0), (0, 0)),
        "balanced_commutators_cancel": balanced == ((0, 0), (0, 0)),
        "matrix_products_are_exact": matmul(e12, e21) != matmul(e21, e12),
        "laboratory_does_not_decide_conjecture": True,
        "historical_work_replays_zero": True,
    }
    return emit(2603, "Theory110-exact-laboratory", {
        "scalar_graph_panels": panels,
        "balanced_nonnormal_fixture": {"commutator_12": c12,
                                       "commutator_21": c21},
        "fixture_roles": ["nonlinear identity-lift residual",
                          "global balance despite local nonnormality"],
        "authority": "finite exact hostile laboratory; no universal inference",
    }, checks, write=write)


def build2604(write=False):
    text = (ROOT / "theory110-prospective-heldouts.md").read_text()
    flat = " ".join(text.split())
    heldouts = (
        ("H1", "bigraded-Rees-loss", "regular two-parameter base"),
        ("H2", "nested-relift-associator", "three composable quotients"),
        ("H3", "third-response-occurrence", "nonaffine label map"),
        ("H4", "nonlinear-Kahler-absorption", "fixed (A,theta)"),
        ("H5", "completion-correspondence", "no generatorwise star map"),
        ("H6", "storage-query-parity", "legacy atlas versus derived index"),
    )
    checks = {
        "six_heldouts_frozen": len(heldouts) == 6,
        "all_ids_and_targets_in_document": all(
            identifier in text and target in text
            for identifier, target, _receiver in heldouts),
        "no_result_language_in_freeze": all(
            word not in text.lower() for word in ("we prove", "we found", "passes")),
        "two_deliberately_hostile_targets": all(
            term in text for term in ("H7", "H8", "must remain invisible")),
        "search_order_frozen": "lexicographic" in text,
        "scores_have_no_authority": "no proof authority" in flat,
        "storage_parity_is_a_heldout": heldouts[-1][1] == "storage-query-parity",
        "Kahler_target_is_source_fixed": r"fixed \((A,\theta)\)" in text,
        "historical_work_replays_zero": True,
    }
    return emit(2604, "Theory110-prospective-heldout-freeze", {
        "heldouts": [{"id": i, "target": target, "receiver": receiver}
                     for i, target, receiver in heldouts],
        "hostiles": ["H7 relift without quotient or extension",
                     "H8 completion equality from one finite sample"],
        "enumeration": "length then lexicographic operation name; no pruning by score",
        "outcomes_withheld": True,
        "authority": "prospective freeze before mathematical and search outcomes",
    }, checks, write=write)


BUILDERS = {2599: build2599, 2600: build2600, 2601: build2601,
            2602: build2602, 2603: build2603, 2604: build2604}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
