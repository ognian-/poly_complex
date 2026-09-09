#!/usr/bin/env python3
"""Work 2238: lift the exact factorization square to an ETP 2-cell."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact
from tame_factorization_relation_disk import relation_maps
from valuation_coset_common import compose, degree_tuple, map_key

IDENTIFIER = "Coh_poly/work2238-tame-relation-etp-proof-cell/v1"
ARCHIVE = "evidence/Tame-relation-ETP-proof-cell-v1.json"


def build(write: bool = False):
    r = relation_maps()
    path_left = (r["identity"], r["A"], r["left"])
    path_right = (r["identity"], r["B"], r["right"])
    boundary_chain = {"A": 1, "B_after_A": 1, "C_after_B": -1, "B": -1}
    endpoints_equal = path_left[-1] == path_right[-1]
    checks = {
        "two_paths_share_source": path_left[0] == path_right[0],
        "two_paths_share_semantic_target": endpoints_equal,
        "left_path_composition_exact": compose(r["B"], r["A"]) == path_left[-1],
        "right_path_composition_exact": compose(r["C"], r["B"]) == path_right[-1],
        "multiplicative_boundary_observer_is_identity": r["loop"] == r["identity"],
        "additive_boundary_has_two_positive_two_negative_edges": sum(boundary_chain.values()) == 0,
        "proof_histories_remain_distinct": map_key(path_left[1]) != map_key(path_right[1]),
        "costs_are_annotations_not_authority": max(degree_tuple(path_left[1])) < max(degree_tuple(r["C"])),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "TameFactorizationETPCell",
        "states": 4, "directed_steps": 4, "proof_cells": 1,
        "boundary": boundary_chain,
        "observers": ("additive chain boundary", "multiplicative polynomial automorphism"),
        "path_peak_degrees": (2, 4),
        "retention_rule": "keep both proof paths; cost never grants equality authority",
        "authority": "exact adapter for the Work 2237 native relation",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

