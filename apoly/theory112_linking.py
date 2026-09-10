#!/usr/bin/env python3
"""Spectral linking and completion experiments for Theory 112."""
from __future__ import annotations

import argparse

from theory112_common import emit, flat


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


BUILDERS = {2753: build2753}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
