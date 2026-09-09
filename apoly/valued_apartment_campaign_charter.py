#!/usr/bin/env python3
"""Work 2259: freeze the valued-apartment successor campaign."""
from __future__ import annotations

import argparse
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2259-valued-apartment-campaign-charter/v1"
ARCHIVE = "evidence/Valued-apartment-campaign-charter-v1.json"
DOCUMENT = "valued-apartment-relative-fibre-campaign.md"


def build(write: bool = False):
    root = Path(__file__).resolve().parents[1]
    text = (root / DOCUMENT).read_text()
    works = tuple(range(2259, 2297))
    checks = {
        "motto_frozen": "Freeze evidence, not ontology" in text,
        "thirty_eight_works_scoped": len(works) == 38,
        "four_mathematical_lanes_present": all(word in text for word in
            ("apartment descent", "metric groupoid", "relative curvature", "valued coefficients")),
        "perfectoid_nonpromotion_explicit": "is not called perfectoid or condensed" in text,
        "search_has_no_theorem_authority": "Search scores grant\nvisibility only" in text,
        "integral_hostile_control_required": all(fragment in text for fragment in
            ("rational", "does not decide integral fillability")),
        "campaign_starts_after_2258": works[0] == 2259,
        "campaign_has_capstone": works[-1] == 2296,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "campaign": "ValuedApartmentCocycleRelativeFibre",
        "works": works,
        "lanes": ("triple-apartment descent", "groupoid metric gluing",
                  "relative relation-disk curvature", "nontrivially valued coefficients",
                  "perfectoid-condensed comparison ports", "reflective closure"),
        "historical_work_replays": 0,
        "authority": "prospective campaign charter",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
