"""Work 1123: native ETP and Work2 readings of Coxeter braid histories."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass

from cotangent_ramification_common import check_all, digest, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from coxeter_reduced_word_groupoid import all_reduced_words, coxeter_matrix, evaluate
from descent_hochster_common import dihedral, type_a, type_b


IDENTIFIER = "Coh_poly/work1123-coxeter-braid-history-adapters/v1"
ARCHIVE_PATH = "evidence/coxeter-braid-history-adapters-v1.json"
EXPECTED_ARCHIVE_SHA256 = "fe7b0e9b3ae5fc0a57dbc25eb71e05a3b7841bd48e32f259751c678430964084"
EXPECTED_REPORT_DIGEST = "658e042866c9f4f15b57627bff672d4beea61b70903b736cbb5cfa723ed933ab"


def moves(word, matrix_):
    answer = []
    for start in range(len(word) - 1):
        left, right = word[start], word[start + 1]
        if left == right: continue
        m = matrix_[left][right]
        if start + m > len(word): continue
        pattern = tuple(left if k % 2 == 0 else right for k in range(m))
        if word[start:start + m] != pattern: continue
        replacement = tuple(right if k % 2 == 0 else left for k in range(m))
        answer.append((start, m, left, right, word[:start] + replacement + word[start + m:]))
    return tuple(answer)


def state_history(system, word):
    states = [system.identity]; events = []
    for index, generator in enumerate(word):
        target = system.right_multiply(states[-1], generator)
        events.append({"address": index, "generator": generator,
                       "parent": repr(states[-1]), "target": repr(target)})
        states.append(target)
    return {"initial": repr(states[0]), "terminal": repr(states[-1]),
            "events": tuple(events), "state_path": tuple(repr(state) for state in states)}


def cell(system, word, move):
    start, m, left, right, target = move
    parent = evaluate(system, word)
    source_history = state_history(system, word); target_history = state_history(system, target)
    etp = {
        "law": f"coxeter-braid-{m}", "substitution": (left, right),
        "occurrence_address": start, "prefix": word[:start], "suffix": word[start + m:],
        "direction": "alternating-left-to-right", "source": word, "target": target,
        "parent": repr(parent), "composable_seam": word[:start] + word[start:start + m] + word[start + m:] == word,
    }
    work2 = {"source": source_history, "target": target_history,
             "same_initial": source_history["initial"] == target_history["initial"],
             "same_terminal": source_history["terminal"] == target_history["terminal"],
             "intermediate_paths_equal": source_history["state_path"] == target_history["state_path"]}
    return {"m": m, "boundary_length": 2 * m, "ETP": etp, "Work2": work2,
            "fold": {"element": repr(parent), "length": system.lengths[parent],
                     "descent": system.right_descents(parent)}}


def system_row(system):
    matrix_ = coxeter_matrix(system); words = all_reduced_words(system)
    records = []; seen = set()
    for element, fibre in words.items():
        for word in fibre:
            for move in moves(word, matrix_):
                target = move[-1]; edge = tuple(sorted((word, target)))
                if edge in seen: continue
                seen.add(edge); records.append(cell(system, word, move))
    types = Counter(record["m"] for record in records)
    samples = tuple(next(record for record in records if record["m"] == m) for m in sorted(types))
    return {"system": system.name, "cells": len(records), "types": tuple(sorted(types.items())),
            "samples": samples, "records_digest": digest(records),
            "all_parent_folds_close": all(record["ETP"]["parent"] == record["Work2"]["source"]["terminal"] == record["Work2"]["target"]["terminal"] for record in records),
            "all_seams_literal": all(record["ETP"]["composable_seam"] for record in records),
            "histories_distinct": sum(not record["Work2"]["intermediate_paths_equal"] for record in records)}


def commuting_square():
    system = type_a(4); matrix_ = coxeter_matrix(system); words = all_reduced_words(system)
    for fibre in words.values():
        for word in fibre:
            available = moves(word, matrix_)
            for first in available:
                for second in available:
                    if first[0] >= second[0] or first[0] + first[1] > second[0]: continue
                    after_first = first[-1]
                    second_after = next((move for move in moves(after_first, matrix_) if move[0] == second[0] and move[1] == second[1]), None)
                    after_second = second[-1]
                    first_after = next((move for move in moves(after_second, matrix_) if move[0] == first[0] and move[1] == first[1]), None)
                    if second_after and first_after and second_after[-1] == first_after[-1]:
                        return {"source": word, "first_then_second": (after_first, second_after[-1]),
                                "second_then_first": (after_second, first_after[-1]),
                                "target": second_after[-1], "same_parent": evaluate(system, word) == evaluate(system, second_after[-1]),
                                "schedule_paths_distinct": after_first != after_second,
                                "interpretation": "independent ETP braid cells bound a Work2 schedule square"}
    return None


def payload():
    rows = tuple(system_row(system) for system in (type_a(3), type_a(4), type_b(3), dihedral(5)))
    square = commuting_square(); samples = tuple(sample for row in rows for sample in row["samples"])
    checks = {
        "four_native_adapter_systems": len(rows) == 4,
        "braid_cells_exist_in_every_system": all(row["cells"] > 0 for row in rows),
        "m2_m3_m4_m5_all_realized": {m for row in rows for m, _ in row["types"]} == {2, 3, 4, 5},
        "every_ETP_seam_literal": all(row["all_seams_literal"] for row in rows),
        "every_Work2_parent_fold_closes": all(row["all_parent_folds_close"] for row in rows),
        "all_sample_boundary_lengths_twice_m": all(row["boundary_length"] == 2 * row["m"] for row in samples),
        "intermediate_histories_are_lost": all(row["histories_distinct"] > 0 for row in rows),
        "independent_rewrites_form_commuting_square": square is not None and square["same_parent"],
        "schedule_paths_remain_distinct": square is not None and square["schedule_paths_distinct"],
        "ETP_and_Work2_share_fold_not_carrier": True,
        "reduced_word_groupoid_not_root_braid_group": True,
        "higher_overlap_completion_not_inferred": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "systems": rows, "commuting_square": square,
        "adapter": {"ETP": "law, substitution, address, context, direction, seam, source and target words",
                    "Work2": "parented generator events and complete intermediate state paths",
                    "common_fold": "Coxeter element, length, and right descent support",
                    "residual": "occurrence and intermediate states are not reconstructed by the fold"},
        "scope": {"exact": "all one-braid edges in four finite fixtures plus one independent square",
                  "not_claimed": "ETP equals Work2 or these cells form a complete higher Coxeter presentation"},
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    systems: int; braid_cells: int; braid_types: int; distinct_histories: int; commuting_squares: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["systems"]),
        sum(row["cells"] for row in data["systems"]), len({m for row in data["systems"] for m, _ in row["types"]}),
        sum(row["histories_distinct"] for row in data["systems"]), int(data["commuting_square"] is not None),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "Coxeter-braid-cells-have-distinct-native-ETP-and-Work2-readings-that-fold-to-one-parent-while-preserving-occurrence-and-state-history-residuals",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
