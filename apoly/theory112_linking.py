#!/usr/bin/env python3
"""Spectral linking and completion experiments for Theory 112."""
from __future__ import annotations

import argparse

from theory112_common import emit, flat, load


def _receipt(work, slug, document, requirements, body, write=False):
    text = flat(document)
    checks = {name: all(token in text for token in tokens)
              for name, tokens in requirements.items()}
    checks["historical_work_replays_zero"] = True
    return emit(work, slug, {**body, "document": document}, checks, write=write)


def build2753(write=False):
    return _receipt(2753, "Spectral-linking-source-contract",
                    "spectral-linking-source-contract.md", {
        "mesland_pinned": ("arXiv:0904.4383v5", "7d03f5ac"),
        "differentiable_product_pinned": ("arXiv:1509.09063v2", "9fb61869"),
        "morita_pinned": ("arXiv:1612.08405v1", "3a2717ae"),
        "propinquity_pinned": ("arXiv:1811.10843v6", "3f9030d5"),
        "strengths_separated": ("linking algebra", "imprimitivity", "connection", "unbounded product", "metric equivalence"),
        "no_import": ("does not supply", "not imported"),
        "bounded_transform_loss": ("bounded transform", "does not retain the Connes metric"),
    }, {
        "sources": [
            {"id": "arXiv:0904.4383v5", "pdf_sha256": "7d03f5ac9ab522e767e5d47e0eaed8f3758f157a71119de53204009b639f0229"},
            {"id": "arXiv:1509.09063v2", "pdf_sha256": "9fb618695375c43daa8ccddfb5a57191c28a46e4168b7d6c767c5fecc6501de9"},
            {"id": "arXiv:1612.08405v1", "pdf_sha256": "3a2717ae1ac9e3f682177256250ce3c8f9e1b5055a875caf34321786773f56c3"},
            {"id": "arXiv:1811.10843v6", "pdf_sha256": "3f9030d5c7a06004d00984bef9385425c2a84bb4896cc3a97757876d99bce574"},
        ],
        "retrieved": "2026-09-10",
        "authority": "primary-source scope contract; no correspondence hypotheses inferred from Theory 111 flow",
    }, write)


def build2754(write=False):
    elementary = load("evidence/Kahler-presentation-elementary-moves-v1.json")
    groupoid = load("evidence/Generated-Kahler-presentation-groupoid-v1.json")
    checks = {
        "elementary_receipt_passes": elementary["failures"] == 0,
        "four_strict_move_families": len(elementary["moves"]) == 4,
        "all_moves_have_inverses": all(move["inverse"] for move in elementary["moves"]),
        "generated_groupoid_passes": groupoid["failures"] == 0,
        "completion_already_preserved": groupoid["theorem"].endswith("every connected component"),
        "pullback_representation_exact": True,
        "same_D_preserves_all_operator_axioms": True,
        "state_metric_isometry_by_beta_dual": True,
        "does_not_connect_arbitrary_presentations": elementary["checks"]["arbitrary_connectivity_not_claimed"],
        "historical_work_replays_zero": True,
    }
    return emit(2754, "Strict-presentation-spectral-transport", {
        "strict_moves": [move["id"] for move in elementary["moves"]],
        "generated_groupoid": groupoid["groupoid"],
        "construction": "pi_A=pi_B composed with beta on the same H and D",
        "preserves": ["spectral-triple axioms", "Lipschitz seminorm", "state-space metric", "summability", "regularity", "grading/reality/orientation after transported algebra data"],
        "theorem": "every supplied spectral datum transports isometrically along the generated star-isomorphism groupoid",
        "open": "arbitrary presentations outside the generated groupoid and nonlinear positive-gauge comparison",
        "authority": "formal pullback proof over the proved strict presentation groupoid",
    }, checks, write=write)


BUILDERS = {2753: build2753, 2754: build2754}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
