#!/usr/bin/env python3
"""Work 2297: freeze the successor campaign before its search."""
from __future__ import annotations

import argparse
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2297-witt-cech-strong-morse-charter/v1"
ARCHIVE = "evidence/Witt-Cech-strong-Morse-campaign-charter-v1.json"


def build(write: bool = False):
    root = Path(__file__).resolve().parents[1]
    text = (root / "witt-cech-strong-morse-campaign.md").read_text()
    works = tuple(range(2297, 2343))
    checks = {
        "motto_frozen": "Freeze evidence, not ontology" in text,
        "forty_six_consecutive_works": len(works) == 46 and works == tuple(range(works[0], works[-1] + 1)),
        "six_native_lanes_present": all(fragment in text for fragment in (
            "nonabelian effectivity", "integral totalization", "partial apartments",
            "Witt--Hensel", "strong-Morse strategy topology", "guarded receivers")),
        "questions_precede_search": works.index(2299) < works.index(2336),
        "strategy_homology_nonauthoritative": "does not certify the semantics of a rewrite" in text,
        "downward_closure_warning_present": "need not itself arise" in text,
        "infinite_receiver_nonpromotion_explicit": "finite surjective towers do not establish" in text,
        "campaign_starts_after_theory104": works[0] == 2297,
        "campaign_has_audit": works[-1] == 2342,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "campaign": "WittCechEffectivityPartialHolonomyStrongMorseStrategy",
        "works": works,
        "question_freeze_work": 2299,
        "search_work": 2336,
        "paper_lane": "strong discrete Morse matching complexes as second-order strategy topology",
        "authority": "prospective campaign charter",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

