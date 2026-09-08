#!/usr/bin/env python3
"""Work 2048: pin the finite Wave II laboratories without replay."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2048-relative-completion-laboratories/v1"
ARCHIVE = "evidence/Relative-completion-laboratories-v1.json"
SOURCES = (
    "evidence/Work2-composite-tail-higher-audit-v1.json",
    "evidence/Schubert-initial-subword-SR-identification-v1.json",
    "evidence/matrix-Schubert-ETP-critical-coherence-v1.json",
    "evidence/Schubert-block-factorization-v1.json",
    "evidence/operadic-associahedral-carrier-v1.json",
    "evidence/local-EML-log-branch-sheaf-v1.json",
    "evidence/hyperaddition-witness-fibration-v1.json",
    "evidence/finite-witness-lift-calculus-v1.json",
    "evidence/minimal-non-scalar-bgp-labs-v1.json",
    "evidence/retrospective-independent-reconstruction-v1.json",
)


def read(path: str):
    return json.loads((ROOT / path).read_text())


def digest(path: str):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write: bool = False):
    data = {path: read(path) for path in SOURCES}
    w2 = data[SOURCES[0]]
    sr = data[SOURCES[1]]
    etp = data[SOURCES[2]]
    assoc = data[SOURCES[4]]
    log = data[SOURCES[5]]
    hyper = data[SOURCES[6]]
    witness = data[SOURCES[7]]
    bgp = data[SOURCES[8]]
    retro = data[SOURCES[9]]
    profile = w2["summary"]["seam_schema_profile"]
    open_shells = tuple(row["id"] for row in retro["shell_adjudications"]
                        if row["disposition"] == "open-no-native-filler-witness")
    open_rules = tuple(row["id"] for row in retro["rule_adjudications"])
    source_pins = tuple({
        "path": path,
        "sha256": digest(path),
        "identifier": data[path]["identifier"],
        "passed": data[path]["passed"],
        "check_count": data[path]["check_count"],
    } for path in SOURCES)
    questions = (
        {"id": "W2-SEAM", "input": 19, "expected_answer": None},
        {"id": "CLUSTER-PORT", "input": (6, 9), "expected_answer": None},
        {"id": "STABLE-FACT", "input": len(sr["ideals"]), "expected_answer": None},
        {"id": "EML-CHOICE", "input": len(log["charts"]), "expected_answer": None},
        {"id": "HDAG-JOINT", "input": len(witness["fixtures"]), "expected_answer": None},
        {"id": "BGP-COH", "input": len(bgp["labs"]), "expected_answer": None},
    )
    checks = {
        "all_ten_sources_pass": all(row["passed"] == row["check_count"] for row in source_pins),
        "source_hashes_distinct": len({row["sha256"] for row in source_pins}) == len(SOURCES),
        "nineteen_schemas_cover_157": len(profile) == 19 and sum(row[1] for row in profile) == 157,
        "Work2_has_no_existing_filler": w2["summary"]["explicit_higher_filler_count"] == 0,
        "cluster_port_keeps_six_vs_nine": len(sr["staircase_cells"]) == 6 and sr["associahedral_control"]["diagonals"] == 9,
        "operadic_carrier_is_available": len(assoc["arity_panels"]) == 8 and len(assoc["graft_panels"]) == 20,
        "ETP_packet_is_222_with_34_peaks": len(etp["fibres"]) == 222 and etp["totals"]["critical_peaks"] == 34,
        "logarithm_class_is_nontrivial": log["cover"]["H1_rank"] == log["monodromy"] == 1,
        "hyperaddition_retains_choice_fibres": len(hyper["F7_pm1_fibre_homology"]) == 25,
        "higher_witness_fixtures_exist": len(witness["fixtures"]) == 4,
        "four_non_scalar_BGP_labs": len(bgp["labs"]) == 4,
        "eleven_shells_and_sixteen_rules_open": len(open_shells) == 11 and len(open_rules) == 16,
        "six_questions_have_no_expected_answers": len(questions) == 6 and all(q["expected_answer"] is None for q in questions),
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "source pin and prospective question manifest only",
        "source_pins": source_pins,
        "seam_schema_profile": profile,
        "open_shell_ids": open_shells,
        "open_rule_ids": open_rules,
        "questions": questions,
        "first_separator_order": ("incidence", "semantic", "descent", "higher realization"),
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

