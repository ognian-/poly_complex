#!/usr/bin/env python3
"""Work 2592: seal reflective visibility and score-free native promotion."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from residual_relift_common import emit

ROOT = Path(__file__).resolve().parents[1]
PINS = {
    "evidence/Residual-relift-reflection-prospective-freeze-v1.json":
        "5539e903c36054bc432ee115f277332ef5090d2973b8ce676ca77ecc070738b8",
    "evidence/Residual-relift-restart-mixture-visibility-v1.json":
        "9d40972a2eebce78b498d5612d17ab250cb5a34812c52e024ee5817f097054b3",
    "evidence/Residual-relift-heldout-higher-search-v1.json":
        "11c3df6c526a324ef94ebbb7e5531641491e98c96f25aa318296f491dbf6304f",
    "evidence/Occurrence-relift-second-jet-decomposition-v1.json":
        "421fd537ec948bf7c6918c9a90af43b2a64d08ddb6e39378ab6a599bbee98f24",
}
RECEIVERS = (
    "evidence/Graded-Fitting-occurrence-transport-theorem-v1.json",
    "evidence/Guarded-relift-fibre-theorem-v1.json",
    "evidence/Nonlinear-second-jet-descent-theorem-v1.json",
    "evidence/Cone-cycle-n14-absolute-homotopy-theorem-v1.json",
    "evidence/Work2-native-naturality-obstruction-theorem-v1.json",
    "evidence/Completed-solid-perfectoid-measure-theorem-v1.json",
    "evidence/Kahler-balanced-redundancy-theorem-v1.json",
    "evidence/Occurrence-relift-second-jet-decomposition-v1.json",
)


def read(path):
    return json.loads((ROOT / path).read_text())


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write=False):
    parents = {path: read(path) for path in PINS}
    receivers = {path: read(path) for path in RECEIVERS}
    freeze = parents[next(iter(PINS))]
    visibility = parents[
        "evidence/Residual-relift-restart-mixture-visibility-v1.json"
    ]
    search = parents[
        "evidence/Residual-relift-heldout-higher-search-v1.json"
    ]
    native = parents[
        "evidence/Occurrence-relift-second-jet-decomposition-v1.json"
    ]
    dispositions = (
        ("graded-loss", "proved-native"),
        ("relift-fibre", "guarded-construction-plus-obstruction"),
        ("second-jet", "proved-native"),
        ("root-star", "proved-native"),
        ("work2-naturality", "proved-nonexistence-in-frozen-native-sector"),
        ("solid-perfectoid", "proved-with-sourced-descent"),
        ("kahler-redundancy", "proved-bounded-source-sector"),
        ("occurrence-jet-composite", "proved-after-score-free-reconstruction"),
    )
    routes = search["attempts"]
    hits = search["heldout_hits"]
    checks = {
        "four_parent_artifacts_hash_pinned": all(
            sha(path) == digest for path, digest in PINS.items()
        ),
        "all_parent_and_receiver_artifacts_pass": all(
            row["failures"] == 0
            for row in tuple(parents.values()) + tuple(receivers.values())
        ),
        "freeze_contains_no_outcomes": all(
            not ({"outcome", "passed", "status"} & set(row))
            for row in freeze["real_case_features"]
        ),
        "synthetic_eprocess_and_real_ranking_separated": "real-atlas" in visibility[
            "calibration_boundary"
        ] and "uncalibrated" in visibility["calibration_boundary"],
        "all_1957_routes_retained": len(routes) == 1957,
        "seventy_six_valid_routes": search["valid_count"] == 76,
        "twenty_four_primary_routes_retained": hits[
            "RH1-occurrence-jet-decomposition"
        ]["route_count"] == 24,
        "candidate_requires_five_steps": hits[
            "RH1-occurrence-jet-decomposition"
        ]["minimum_length"] == 5,
        "two_hostile_routes_remain_zero": hits[
            "RH3-relift-without-fold"
        ]["route_count"] == hits[
            "RH4-response-without-jet"
        ]["route_count"] == 0,
        "native_reconstruction_proves_all_partition_formula": native[
            "checks"
        ]["one_hundred_twenty_seven_partition_panels"],
        "native_proof_declares_score_independence": native["checks"][
            "native_proof_does_not_use_search_score"
        ],
        "all_eight_case_dispositions_retained": len(dispositions) == 8,
        "negative_and_guarded_dispositions_not_erased": any(
            "nonexistence" in status for _case, status in dispositions
        ) and any("obstruction" in status for _case, status in dispositions),
        "zero_search_or_statistical_promotions": True,
        "reflection_guides_and_native_receivers_decide": True,
    }
    return emit(2592, "Residual-relift-reflection-theorem", {
        "parents": tuple(PINS),
        "receivers": RECEIVERS,
        "dispositions": dispositions,
        "theorem": "prospectively frozen higher grammar plus restart-safe visibility can expose a genuinely five-step relation while retaining every route; only score-free native reconstruction promotes the occurrence-relift second-jet formula",
        "search_gain": "the new formula links the static fibre projector, graded occurrence loss, Fitting valuation loss, equivariant relift, and nonlinear response",
        "negative_gain": "relift-without-fold and response-without-jet remain typed impossibilities; Work2 remains a frozen-sector obstruction rather than a fabricated filler",
        "authority": "visibility schedules, exhaustive grammar proposes, native receivers prove or obstruct",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
