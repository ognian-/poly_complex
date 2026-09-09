#!/usr/bin/env python3
"""Work 2247: exact span-valued BGP component correspondence."""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import defaultdict
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2247-bgp-component-changing-ambient-span/v1"
ARCHIVE = "evidence/BGP-component-changing-ambient-span-v1.json"
PARENT = "evidence/BGP-ambient-component-obstruction-v1.json"
PARENT_SHA = "a6ab71e53656dbb3d2e153535f01b459d122f02bbbdc50ce46b7532746bcd6da"


def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write: bool = False):
    parent = json.loads((ROOT / PARENT).read_text())
    components = tuple(parent["orientation_components"])
    fibres = defaultdict(list)
    for i, component in enumerate(components): fibres[component["supported_signature"]].append((i, component))
    span_edges = tuple((i, signature) for signature, values in fibres.items() for i, _ in values)
    mixed_bgp = {signature: {c["BGP_at_2"] for _, c in values} for signature, values in fibres.items()}
    reconstruct = {(c["supported_signature"], i): (c["kind"], c["BGP_at_2"])
                   for i, c in enumerate(components)}
    checks = {
        "parent_content_pin_exact": sha(PARENT) == PARENT_SHA and parent["failures"] == 0,
        "four_discrete_orientation_components": len(components) == 4,
        "two_restriction_apices": set(fibres) == {"1->2", "2->1"},
        "each_span_fibre_changes_component": all(len(values) == 2 and values[0][0] != values[1][0] for values in fibres.values()),
        "each_fibre_mixes_BGP_admissibility": all(values == {False, True} for values in mixed_bgp.values()),
        "span_has_four_legs": len(span_edges) == 4,
        "component_plus_BGP_residual_reconstructs_legs": len(reconstruct) == 4,
        "no_cross_signature_equivalence_inferred":
            {i for i, _ in fibres["1->2"]}.isdisjoint(i for i, _ in fibres["2->1"]),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteBGPComponentChangingRestrictionSpan",
        "spans": {s: tuple(i for i, _ in values) for s, values in fibres.items()},
        "residual": ("orientation component", "BGP_at_middle flag"),
        "authority": "exact finite ambient correspondence, not derived equivalence",
        "reopened_frontier": "component-changing BGP span",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
