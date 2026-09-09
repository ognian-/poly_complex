#!/usr/bin/env python3
"""Work 2215: publish Theory 102 from the adjudicated campaign spine."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2215-nonlinear-coefficiented-descent-theory102/v1"
ARCHIVE = "evidence/Nonlinear-coefficiented-descent-theory102-v1.json"
THEORY = "theory-102.md"
THEORY_SHA = "9eaf3e673651c7bb197cc350ed8865cf3e614975afed7dbef83fcb77aae8c519"
SUCCESSOR = "nonabelian-residual-composition-native-coherence-frontier.md"
SUCCESSOR_SHA = "10115a7598ea9498d4271b8315edcac6ae8ab2ce3a9130fda908714ac0c9a660"
PINS = {
    "evidence/Nonlinear-coefficiented-descent-synthesis-v1.json":
        "2efee9fe6842befe96e8734345b27054a736ade514dc114d304393d4d001da4d",
    "evidence/Finite-nonlinear-coefficiented-descent-theorem-v1.json":
        "3a21573fab9236552ff8084f1b1c338220dbf00cc969b6e6c4530843f1565f24",
    "evidence/Nonlinear-coefficiented-descent-independent-reconstruction-v1.json":
        "f4a285064266050f3addb9636ae585eff149b93e8f46412406b5db7994e19322",
    "evidence/Nonlinear-coefficiented-descent-formal-gate-v1.json":
        "84ffcf97eb4edcd4a8ae7ef5ee8d4692fcb051e52eead8de0addf28bee9da9d9",
    "evidence/Nonlinear-coefficiented-descent-promoted-grammar-v1.json":
        "ba7c623893626f7e6dfb5a0fcb7d37767bd478e59dc8f2f53071615ba28cd1c4",
    "evidence/Nonlinear-coefficiented-descent-promoted-atlas-v1.json":
        "c849b093b430e0a539e8a228ab71ca5ae72a66b0ccfd53f96b9d178af74200e1",
}
PROMOTIONS = (
    "GaugeMaurerCartanOrbitStratification",
    "Work2QuadraticResolutionFiltration",
    "BGPArtinComponentRigidity",
    "RootQuotientTangentAdapter",
    "MultiplicativeProofDifferenceCocycle",
    "DerivedExceptionalRootTensor",
    "RectangularRootFittingCoincidence",
    "EMLBranchGaugeClassification",
    "BranchJetStokesTransgression",
    "MultiplicativeDerivedFubini",
    "ResidualAnnihilatorFoldSchema",
)


def sha(path: str) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write: bool = False):
    receipts = {path: json.loads((ROOT / path).read_text()) for path in PINS}
    synthesis = receipts["evidence/Nonlinear-coefficiented-descent-synthesis-v1.json"]
    theorem = receipts["evidence/Finite-nonlinear-coefficiented-descent-theorem-v1.json"]
    review = receipts["evidence/Nonlinear-coefficiented-descent-independent-reconstruction-v1.json"]
    formal = receipts["evidence/Nonlinear-coefficiented-descent-formal-gate-v1.json"]
    grammar = receipts["evidence/Nonlinear-coefficiented-descent-promoted-grammar-v1.json"]
    atlas = receipts["evidence/Nonlinear-coefficiented-descent-promoted-atlas-v1.json"]
    theory_text = (ROOT / THEORY).read_text()
    successor_text = (ROOT / SUCCESSOR).read_text()
    checks = {
        "six_authoritative_inputs_content_pinned_and_passing": all(
            sha(path) == digest and receipts[path]["failures"] == 0
            for path, digest in PINS.items()
        ),
        "theory_102_digest_exact": sha(THEORY) == THEORY_SHA,
        "successor_frontier_digest_exact": sha(SUCCESSOR) == SUCCESSOR_SHA,
        "finite_theorem_is_source_clause":
            theorem["theorem"] == "FiniteNonlinearCoefficientedDescent"
            and theorem["checks"]["seven_scoped_clauses"],
        "nonlinear_obstruction_counts_exact":
            synthesis["checks"]["tangent_25_integrable_9"],
        "multiplicative_contraction_distinction_retained":
            synthesis["checks"]["two_contractions_same_m2"]
            and synthesis["checks"]["two_contractions_different_corrections"],
        "all_eleven_score_free_promotions_published":
            tuple(review["promotions"]) == PROMOTIONS
            and all(token in theory_text for token in (
                "Gauge--Maurer--Cartan orbit stratification",
                "Work2 quadratic-resolution filtration",
                "BGP Artin-component rigidity",
                "Root/quotient tangent adapter",
                "Multiplicative proof-difference cocycle",
                "Derived exceptional--root tensor",
                "Rectangular/root Fitting coincidence",
                "EML branch-gauge classification",
                "Branch--jet--Stokes transgression",
                "Multiplicative derived Fubini",
                "Residual-annihilator fold schema",
            )),
        "thirty_four_formal_theorems_published_at_exact_strength":
            len(formal["theorem_names"]) == 34
            and formal["checks"]["Lean_compiles_warning_free"]
            and formal["checks"]["no_sorry_admit_or_axiom"],
        "grammar_1122_and_append_only":
            len(grammar["productions"]) == 1122
            and grammar["checks"]["parent_1080_retained"]
            and grammar["checks"]["eleven_score_free_promotions"],
        "atlas_counts_published_exactly": atlas["global_counts"] == {
            "edges": 2812,
            "higher_cells": 2777,
            "nodes": 1636,
            "proof_routes": 33598,
            "residual_signatures": 1489,
        },
        "all_search_and_alternate_paths_retained":
            atlas["checks"]["all_6330_search_routes_retained"]
            and atlas["checks"]["all_alternate_memory_retained"]
            and atlas["checks"]["all_dispositions_promotions_formal_routes"],
        "ordered_packet_and_receiver_relative_fold_explicit": all(
            token in theory_text for token in (
                "component, coefficient, gauge, tangent",
                "Residual-annihilator folds",
                "observer invariant under its",
                "typed exact interfaces",
            )
        ),
        "all_primary_lineages_receive_consequences": all(
            f"**{name}.**" in theory_text for name in (
                "Poly complex", "Fold", "ETP", "EML", "Factorization",
                "Object-per-dimension", "Work2", "BGP/Coxeter",
                "Toric and stacky geometry", "Reflection",
            )
        ),
        "exact_boundary_and_no_universal_ontology_claim": all(
            token in theory_text for token in (
                "Exact boundary",
                "universal nonlinear residual-composition law",
                "all-lineage same-carrier theorem",
                "freeze evidence, not ontology",
            )
        ),
        "successor_targets_composition_not_score": all(
            token in successor_text for token in (
                "Nonabelian Residual Composition",
                "Proof-cocycle depth",
                "Work2 native quadratic incidence",
                "Component-changing BGP spans",
                "Nested analytic--derived folds",
                "Root--Fitting specialization square",
                "Reflective adjudication",
            )
        ),
        "historical_work_replays_zero": all(
            receipt.get("historical_work_replays") == 0
            for receipt in receipts.values()
        ),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": (
            "published Theory 102: a finite receiver-relative nonlinear "
            "coefficiented-descent theorem, eleven score-free bridges, exact "
            "nonclaims, and a discovery-driven successor frontier"
        ),
        "theory": THEORY,
        "theory_sha256": THEORY_SHA,
        "works_synthesized": (2183, 2214),
        "source_pins": tuple({
            "path": path,
            "sha256": digest,
            "archive_digest": receipts[path]["archive_digest"],
        } for path, digest in PINS.items()),
        "main_theorem": "FiniteNonlinearCoefficientedDescent",
        "ordered_packet": (
            "component", "coefficient-diagram", "gauge", "tangent",
            "higher-obstruction", "multiplication-homotopy", "Tor",
            "branch", "period",
        ),
        "promoted_bridges": PROMOTIONS,
        "formal_theorem_count": len(formal["theorem_names"]),
        "grammar_production_count": len(grammar["productions"]),
        "global_counts": atlas["global_counts"],
        "successor": {
            "name": "Nonabelian Residual Composition and Native Coherence Frontier",
            "document": SUCCESSOR,
            "governing_rule": "freeze evidence, not ontology",
        },
        "publication_boundary": (
            "finite displayed laboratories and guarded adapters only; no "
            "universal nonlinear residual law or all-lineage object identity"
        ),
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
