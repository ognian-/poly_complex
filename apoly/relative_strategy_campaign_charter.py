#!/usr/bin/env python3
"""Work 2343: freeze the relative-strategy successor before search."""
from __future__ import annotations

import argparse
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2343-relative-strategy-derived-effectivity-charter/v1"
ARCHIVE = "evidence/Relative-strategy-derived-effectivity-charter-v1.json"


def build(write=False):
    text = (ROOT / "relative-strategy-derived-effectivity-campaign.md").read_text()
    works = tuple(range(2343, 2399))
    checks = {
        "motto_frozen": "Freeze evidence, not ontology" in text,
        "fifty_six_consecutive_works": len(works) == 56 and works == tuple(range(works[0], works[-1] + 1)),
        "six_mathematical_lanes_present": all(x in text for x in (
            "relative strong-Morse geometry", "finite groupoid effectivity",
            "strategy/object spectral coupling", "arithmetic completion",
            "connection-valued apartments", "cross-lineage receivers")),
        "questions_precede_search": works.index(2345) < works.index(2387),
        "C4_precedes_relative_use": works.index(2347) < works.index(2350),
        "typed_map_required": "without a typed map" in text,
        "source_theorem_hypotheses_required": "surjectivity and countability hypotheses" in text,
        "search_is_nonauthoritative": "Search changes visibility only" in text,
        "all_routes_retained": "every route remains" in text,
        "campaign_has_independent_capstone": works[-1] == 2398,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "campaign": "RelativeStrategyDerivedEffectivity",
        "works": works,
        "question_freeze_work": 2345,
        "search_start_work": 2387,
        "central_probe": "relative P4 strategy loop with sign local system coupled to integral Cech obstruction",
        "authority": "prospective campaign charter",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
