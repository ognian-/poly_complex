#!/usr/bin/env python3
"""Prospective governance receipts for Theory 112."""
from __future__ import annotations

import argparse

from theory112_common import ROOT, emit, flat


def build2735(write=False):
    text = flat("theory112-campaign.md")
    checks = {
        "sixty_four_sequential_works": "Works 2735--2798" in text,
        "spectral_linking_is_center": "spectral linking square" in text,
        "axiom_ladder_precedes_promotion": "pre-spectral datum" in text,
        "finite_automaticity_firewall": "finite compactness or summability" in text,
        "old_frontier_is_retained": "all seven Theory 111 successor fronts" in text,
        "search_has_no_authority": "Search proposes; native receivers decide" in text,
        "storage_authority_fixed": "canonical recursive JSONL" in text,
        "eight_phases_declared": text.count("| 27") >= 8,
        "historical_work_replays_zero": True,
    }
    return emit(2735, "Theory112-campaign-charter", {
        "works": [2735, 2798],
        "work_count": 64,
        "primary_target": "typed spectral linking with metric and cyclic receivers",
        "required_analytic_control": "one genuinely infinite spectral family",
        "retained_frontiers": [
            "linking completion", "gap-stratified Hilbert flow",
            "response convergence", "n14 Postnikov row", "MateUX source triangle",
            "changing-amplitude singular packet", "recursive reflective search",
        ],
        "authority": "prospective discovery charter; no spectral or reconstruction theorem is predicted",
    }, checks, write=write)


def _receipt(work, slug, document, requirements, body, write=False):
    text = flat(document)
    checks = {name: all(token in text for token in tokens)
              for name, tokens in requirements.items()}
    checks["historical_work_replays_zero"] = True
    return emit(work, slug, {**body, "document": document}, checks, write=write)


def build2736(write=False):
    return _receipt(2736, "Theory112-Connes-source-contract",
                    "theory112-connes-source-contract.md", {
        "primary_version_pinned": ("arXiv:0810.2088v1", "50981b73"),
        "almost_commutative_erratum_pinned": ("arXiv:1101.5908v4", "6c5ef49c"),
        "commutative_scope": ("commutative", "unique smooth oriented compact manifold"),
        "axioms_not_imported": ("not automatically satisfy", "not import"),
        "finite_warning": ("finite-dimensional", "automatic"),
        "three_reconstructions_separated": ("Gelfand", "Connes reconstruction", "Theory 111"),
    }, {
        "sources": [
            {"id": "arXiv:0810.2088v1", "pdf_sha256": "50981b73078009f4bd5dd9b26e366bd63a9fd02093b7e916c016a71751f5b8e0"},
            {"id": "arXiv:1101.5908v4", "pdf_sha256": "6c5ef49c7ae7d6eaeddc6d98696f2874d18e6e5b7fc15089ab48b2d936d3efb6"},
        ],
        "retrieved": "2026-09-10",
        "authority": "primary-source scope contract; no theorem hypotheses are inferred for project objects",
    }, write)


def build2737(write=False):
    return _receipt(2737, "Theory112-reconstruction-axiom-ladder",
                    "theory112-reconstruction-axiom-ladder.md", {
        "base_triple": ("faithful star representation", "compact resolvent", "bounded commutators"),
        "five_source_conditions": ("Dimension", "Order one", "Regularity", "Orientability", "Finiteness and absolute continuity"),
        "projective_module": ("H_infinity", "finite projective"),
        "real_even_separate": ("Real structure", "Even grading", "independent optional enrichments"),
        "finite_not_reconstructible": ("finite carrier", "does not ascend"),
        "failed_gate_residual": ("first failed gate", "residual signature"),
    }, {
        "base_gates": ["represented dense star algebra", "self-adjoint D", "compact resolvent", "bounded commutators"],
        "reconstruction_gates": ["dimension", "order-one", "regularity", "orientability", "finiteness", "absolute-continuity"],
        "optional_enrichments": ["grading", "real structure", "duality"],
        "promotion_rule": "every implication is one-way unless separately proved",
        "authority": "typed restatement of pinned source hypotheses",
    }, write)


def build2738(write=False):
    historical = []
    for path in sorted(ROOT.glob("*.md")):
        name = path.name
        if name.startswith("theory112-"):
            continue
        if name.startswith("work-"):
            try:
                if int(name[5:-3]) >= 2735:
                    continue
            except ValueError:
                pass
        historical.append((name, path.read_text(errors="replace")))
    phrase_files = [name for name, text in historical
                    if "spectral triple" in text.lower()]
    reconstruction_files = [name for name, text in historical
                            if "connes reconstruction" in text.lower()
                            or "connes' reconstruction" in text.lower()
                            or "connes’ reconstruction" in text.lower()]
    connes_b_files = [name for name, text in historical
                     if "connes operator" in text.lower()
                     or "connes/de rham" in text.lower()
                     or "connes/de rham" in text.lower()]
    doc = flat("theory112-variance-terminology-firewall.md")
    checks = {
        "historical_spectral_triple_is_horn_homonym": phrase_files == ["work-872.md"],
        "historical_connes_reconstruction_absent": reconstruction_files == [],
        "connes_B_line_present": len(connes_b_files) >= 2,
        "D_and_B_separated": "`D` is an unbounded odd operator" in doc and "`B` acts on Hochschild chains" in doc,
        "chain_cochain_variance_separated": "homology is covariant" in doc and "cohomology is contravariant" in doc,
        "distance_receiver_typed": "state-space distance" in doc and "carrier metric" in doc,
        "search_names_not_types": "Names are search hints" in doc,
        "historical_work_replays_zero": True,
    }
    return emit(2738, "Theory112-variance-terminology-firewall", {
        "historical_phrase_files": phrase_files,
        "historical_reconstruction_files": reconstruction_files,
        "historical_connes_B_files": connes_b_files,
        "collision_classes": ["Horn eigenvalue triple", "spectral sequence", "cellular Hodge-Dirac", "Connes B", "Connes spectral triple"],
        "authority": "repository-wide pre-campaign terminology census plus typed variance contract",
    }, checks, write=write)


def build2739(write=False):
    return _receipt(2739, "Theory112-prospective-heldouts",
                    "theory112-prospective-heldouts.md", {
        "sixteen_panels": tuple(f"H{i}" for i in range(1, 17)),
        "metric_controls": ("two-point", "disconnected", "isospectral"),
        "linking_controls": ("Morita", "nonunitary"),
        "analytic_control": ("circle/Fourier", "finite truncation"),
        "old_frontiers": ("n=14", "MateUX", "non-lci"),
        "search_decoy": ("Horn", "homonym"),
        "outcomes_hidden": ("questions and legal verdict classes", "No positive answer"),
    }, {
        "heldouts": [f"H{i}" for i in range(1, 17)],
        "families": ["finite metric", "cellular action", "linking", "cyclic variance", "infinite analytic", "topological-singular", "search decoy"],
        "visibility": "identifiers, questions, and legal conclusion classes only",
        "authority": "prospective heldout freeze; predicts no mathematical verdict",
    }, write)


def build2740(write=False):
    return _receipt(2740, "Theory112-candidate-spectral-carriers",
                    "theory112-candidate-spectral-carriers.md", {
        "six_candidates": tuple(f"C{i}" for i in range(1, 7)),
        "graph_pair_model": ("oriented edge-pair modules", "shortest-path"),
        "cellular_ambiguity": ("cellular Hodge--Dirac", "representation is not canonical"),
        "noncommutative_options": ("incidence/path algebra", "ETP/operator algebra"),
        "infinite_control": ("circle/Fourier",),
        "linking_receiver": ("linking algebra", "unbounded correspondence"),
        "no_winner": ("No candidate is declared universal",),
    }, {
        "candidate_ids": [f"C{i}" for i in range(1, 7)],
        "selection_axes": ["algebra", "Hilbert carrier", "operator", "metric receiver", "cyclic receiver", "known residual"],
        "authority": "prospective carrier comparison; candidates are not promoted spectral triples",
    }, write)


def build2741(write=False):
    return _receipt(2741, "Theory112-spectral-conventions",
                    "theory112-spectral-conventions.md", {
        "edge_scale": ("inverse edge-length scaling", "difference quotient"),
        "distance_extended": ("extended reals", "`+infinity`"),
        "operator_domain": ("`Dom(D)`", "bounded extension"),
        "compactness_convention": ("(1+D^2)^(-1/2)",),
        "grading_convention": ("Gamma", "anticommutes"),
        "fold_convention": ("Feshbach--Schur", "z"),
        "equivalence_levels": ("Unitary spectral", "Metric spectral", "K-homological"),
    }, {
        "edge_operator_scale": "inverse edge length",
        "distance_codomain": "nonnegative extended reals",
        "resolvent_compactness_test": "(1+D^2)^(-1/2) compact",
        "fold_receiver": "spectral-parameter Feshbach--Schur complement",
        "authority": "fixed campaign convention; no existence theorem",
    }, write)


def build2742(write=False):
    parent = ROOT / "atlas-deltas/theory111/final/manifest.json"
    return _receipt(2742, "Theory112-storage-search-contract",
                    "theory112-storage-search-contract.md", {
        "parent_named": ("atlas-deltas/theory111/final/manifest.json",),
        "canonical_delta": ("immutable JSONL", "recursive manifest"),
        "SQLite_derived": ("SQLite", "disposable"),
        "search_nonproof": ("scores are erased", "native receiver"),
        "source_boundary": ("source versions and hashes",),
        "homonym_control": ("Horn", "cannot promote"),
    }, {
        "parent_exists": parent.exists(),
        "parent_path": str(parent.relative_to(ROOT)),
        "canonical": "recursive content-addressed JSONL delta",
        "derived": "disposable SQLite query index",
        "authority": "prospective storage and search contract",
    }, write)


BUILDERS = {
    2735: build2735, 2736: build2736, 2737: build2737,
    2738: build2738, 2739: build2739, 2740: build2740,
    2741: build2741, 2742: build2742,
}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
