#!/usr/bin/env python3
"""Work 2070: pin Wave III source laboratories without replay."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2070-residual-tower-laboratories/v1"
ARCHIVE = "evidence/Residual-tower-laboratories-v1.json"
SOURCES = (
    "evidence/cross-lineage-relative-completion-v1.json",
    "evidence/Work2-relative-unit-prism-boundaries-v1.json",
    "evidence/Pipe-multicluster-isometric-completion-v1.json",
    "evidence/Stanley-direct-sum-proof-fibration-v1.json",
    "evidence/SR-ETP-external-product-v1.json",
    "evidence/nonlinear-EML-response-descent-v1.json",
    "evidence/BGP-addressed-double-reflection-v1.json",
    "evidence/HDAG-higher-arity-joint-nerve-v1.json",
    "evidence/retrospective-independent-reconstruction-v1.json",
    "evidence/Retrospective-wave-two-promoted-atlas-v1.json",
)


def load(path: str):
    return json.loads((ROOT / path).read_text())


def sha(path: str) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write: bool = False):
    data = {path: load(path) for path in SOURCES}
    completion = data[SOURCES[0]]
    work2 = data[SOURCES[1]]
    multi = data[SOURCES[2]]
    stanley = data[SOURCES[3]]
    etp = data[SOURCES[4]]
    eml = data[SOURCES[5]]
    bgp = data[SOURCES[6]]
    hdag = data[SOURCES[7]]
    retro = data[SOURCES[8]]
    atlas = data[SOURCES[9]]
    pins = tuple({
        "path": path,
        "sha256": sha(path),
        "identifier": data[path]["identifier"],
        "passed": data[path]["passed"],
        "check_count": data[path]["check_count"],
    } for path in SOURCES)
    open_shells = tuple(row["id"] for row in retro["shell_adjudications"]
                        if row["disposition"] == "open-no-native-filler-witness")
    open_rules = tuple(row["id"] for row in retro["rule_adjudications"])
    questions = (
        {"id": "TOWER-COMPOSE", "expected_answer": None},
        {"id": "WORK2-UNIT-EXCHANGE-3", "input": len(work2["derived_parent_faces"]), "expected_answer": None},
        {"id": "MULTICLUSTER-TRANSITION", "input": len(multi["classes"]), "expected_answer": None},
        {"id": "STABLE-THREE-BLOCK", "input": len(stanley["finite_packet"]), "expected_answer": None},
        {"id": "EML-BGP-TANGENT", "input": (eml["panels"]["count"], len(bgp["rows"])), "expected_answer": None},
        {"id": "HDAG-COMPOSED-WITNESS", "input": len(hdag["panels"]), "expected_answer": None},
        {"id": "RETROSPECTIVE-FULL", "input": (len(open_shells), len(open_rules)), "expected_answer": None},
    )
    checks = {
        "all_ten_sources_pass": all(row["passed"] == row["check_count"] for row in pins),
        "source_hashes_are_distinct": len({row["sha256"] for row in pins}) == len(pins),
        "completion_has_nine_typed_cases": len(completion["rows"]) == 9,
        "fourteen_Work2_boundaries_have_no_3_filler": (
            len(work2["derived_parent_faces"]) == 14
            and all(not row["explicit_three_filler"] for row in work2["derived_parent_faces"])
        ),
        "thirty_multicluster_classes_and_28_metric_pairs": (
            len(multi["classes"]) == 30 and len(multi["metric_pair_tests"]) == 28
        ),
        "stable_packet_retains_18_ordinary_failures": (
            len(stanley["finite_packet"]) == 28 and stanley["ordinary_counterexamples"] == 18
        ),
        "ETP_pair_and_triple_cells_pinned": etp["totals"] == {
            "mixed_ETP_cells": 256, "mixed_degree_three_cells": 544,
        },
        "nonlinear_monodromy_is_nonzero": (
            eml["fundamental_cycle"]["total_sheet"] == 1
            and eml["fundamental_cycle"]["mass_residual"] != 0
        ),
        "BGP_has_heart_and_derived_strata": (
            {row["double_reflection_heart_isomorphism"] for row in bgp["rows"]}
            == {True, False}
        ),
        "HDAG_has_filled_and_unfilled_panels": (
            {row["filled"] for row in hdag["panels"]} == {True, False}
        ),
        "eleven_shells_and_sixteen_parent_schemas": (
            len(open_shells) == 11 and len(open_rules) == 16
        ),
        "atlas_retains_at_least_seven_Wave_II_frontiers": (
            len(atlas["global_frontiers"]) >= 7
        ),
        "seven_questions_have_no_expected_answer": (
            len(questions) == 7 and all(row["expected_answer"] is None for row in questions)
        ),
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "source pin and prospective question manifest only",
        "source_pins": pins,
        "questions": questions,
        "open_shell_ids": open_shells,
        "open_rule_ids": open_rules,
        "first_separator_order": (
            "carrier", "incidence", "semantic", "descent", "realization", "coherence",
        ),
        "replay_policy": "read final receipts; execute no historical experiment",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
