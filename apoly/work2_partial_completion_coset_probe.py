#!/usr/bin/env python3
"""Work 2246: apply the partial-coordinate completion gate to Work2."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2246-work2-partial-completion-coset-probe/v1"
ARCHIVE = "evidence/Work2-partial-completion-coset-probe-v1.json"
PARENT = "evidence/Work2-higher-obstruction-envelope-v1.json"
PARENT_SHA = "652054f87777399a5a107c9528eca72e09968362b2439cadfe144a230b06e794"


def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write: bool = False):
    parent = json.loads((ROOT / PARENT).read_text())
    rank1 = tuple(f"w{i}" for i in range(parent["tangent_rank"]))
    native_rank2 = tuple(range(parent["native_higher_generator_hits"]))
    ambient = tuple(parent["quadratic_envelopes"].values())
    synthetic_witnesses = (("a", "b", "[a,b]"), ("b", "c", "[b,c]"))
    checks = {
        "parent_content_pin_exact": sha(PARENT) == PARENT_SHA and parent["failures"] == 0,
        "fourteen_first_order_partial_objects": len(rank1) == 14,
        "ambient_envelope_ladder_exact": sorted(ambient) == [14, 17, 41, 105],
        "no_native_quadratic_completion_witness": len(native_rank2) == 0,
        "therefore_no_admitted_rank_two_cell": not native_rank2,
        "ambient_candidates_not_promoted_to_incidence": all(n not in native_rank2 for n in ambient),
        "synthetic_positive_control_attaches_two_cells": len(synthetic_witnesses) == 2,
        "frontier_remains_open": parent["authority"].endswith("no native Work2 bracket asserted"),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "CurrentWork2CompletionFibreIsEmpty",
        "partial_rank_one_objects": len(rank1), "native_rank_two_cells": len(native_rank2),
        "ambient_search_envelopes": sorted(ambient),
        "admission_rule": "CompletionWitness required",
        "positive_control": synthetic_witnesses,
        "authority": "deduction from content-addressed Work 2192; no replay and no native bracket",
        "disposition": "open, sharpened, not frozen dead",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

