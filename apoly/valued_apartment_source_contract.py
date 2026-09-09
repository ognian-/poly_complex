#!/usr/bin/env python3
"""Work 2260: freeze source authority and nonpromotion boundaries."""
from __future__ import annotations

import argparse
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2260-valued-apartment-source-contract/v1"
ARCHIVE = "evidence/Valued-apartment-source-contract-v1.json"
DOCUMENT = "valued-apartment-source-contract.md"

SOURCES = (
    ("valuation-coset", "https://arxiv.org/abs/2609.05655v1", "dimension-field-group guarded"),
    ("perfectoid-tilting", "https://arxiv.org/abs/1111.4914", "perfectoid bases required"),
    ("condensed-foundations", "https://arxiv.org/abs/2605.03658", "profinite sheaf semantics required"),
    ("solid-v-descent", "https://arxiv.org/abs/2403.01951", "completed solid coefficients required"),
    ("diamonds", "https://arxiv.org/abs/1709.07343", "small-v-stack guards required"),
)


def build(write: bool = False):
    root = Path(__file__).resolve().parents[1]
    text = (root / DOCUMENT).read_text()
    checks = {
        "five_primary_sources_typed": len(SOURCES) == 5,
        "all_sources_are_direct": all(url.startswith("https://arxiv.org/abs/") for _, url, _ in SOURCES),
        "all_sources_guarded": all("required" in guard or "guarded" in guard for _, _, guard in SOURCES),
        "finite_DVR_not_completion": "is not `Z_2`" in text,
        "ramification_union_not_perfectoid": "not a complete perfectoid field" in text,
        "finite_Cech_not_v_descent": "not completed-solid v-hyperdescent" in text,
        "tilt_nonadditivity_retained": "does\nnot preserve addition" in text,
        "derived_layer_separated": "Project-derived layer" in text,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "sources": tuple({"id": i, "url": u, "guard": g} for i, u, g in SOURCES),
        "authority_classes": ("source theorem", "exact finite derived", "comparison port", "open receiver"),
        "historical_work_replays": 0,
        "authority": "source and nonpromotion contract",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

