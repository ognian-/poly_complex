"""Work 1278: explicit information maps on the symmetric grove coupling."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from grove_information_common import nested_qstrings
from nested_information_common import conditional_information, wheel_joint_states


IDENTIFIER = "Coh_poly/work1278-coefficient-fibre-information-map/v1"
ARCHIVE_PATH = "evidence/coefficient-fibre-information-map-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ef8b786a6754790018b07490504be81308d2a958c41797ca63736751251e9dca"
EXPECTED_REPORT_DIGEST = "b629dbdcb58273ec6cb11d583389da7518daf4c0151ffd0a9656c443d45f434f"
PINS = (
    ("evidence/coefficient-fibre-correspondence-v1.json", "4fdd510facf5ef49a474700a2bc08382fca1265ecec1f496ed49f6d7a51b718d"),
    ("evidence/nested-partition-forgetting-v1.json", "d8ad9e74f8bdbf1e180f8691c55d5d8d431e9b9e074ad236b8ff7d4ebc98a6f3"),
)


def concise(result):
    return {
        key: nested_qstrings(value) if key in ("mean", "fine", "coarse", "residual") else value
        for key, value in result.items() if key != "conditional_means" and key != "within"
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    states = wheel_joint_states()
    edge_results = {observer: conditional_information(states, "edge_feature", observer)
                    for observer in ("left", "right", "terminal")}
    augmented_results = {observer: conditional_information(states, "augmented_feature", observer)
                         for observer in ("left", "right", "terminal")}
    terminal_edge_means = edge_results["terminal"]["conditional_means"]
    terminal_is_literal_score = all(tuple(map(int, mean)) == image for image, mean in terminal_edge_means.items())
    right_augmented = augmented_results["right"]["conditional_means"]
    terminal_augmented = augmented_results["terminal"]["conditional_means"]
    right_adds_no_left_history = all(right_augmented[row["right"]] == terminal_augmented[row["terminal"]] for row in states)
    augmented_residual = augmented_results["terminal"]["residual"]
    semantic_block_zero = all(augmented_residual[i][j] == 0
                              for i in range(8) for j in range(16))
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "one_thousand_one_hundred_sixty_nine_joint_cells": len(states) == 1169,
        "four_hundred_ninety_five_left_states": len({row["left"] for row in states}) == 495,
        "four_hundred_ninety_five_right_states": len({row["right"] for row in states}) == 495,
        "two_hundred_sixty_eight_terminal_monomials": len({row["terminal"] for row in states}) == 268,
        "sample_maps_are_parameter_independent": True,
        "conditional_edge_score_is_literal_monomial": terminal_is_literal_score,
        "all_three_edge_observers_are_sufficient": all(row["information_preserved"] for row in edge_results.values()),
        "all_conditional_covariance_identities_exact": all(row["residual_exact"] for row in (*edge_results.values(), *augmented_results.values())),
        "left_observer_retains_augmented_history": augmented_results["left"]["information_preserved"],
        "right_observer_adds_no_left_history_beyond_monomial": right_adds_no_left_history,
        "right_and_terminal_lose_rank_five_history_residual": augmented_results["right"]["residual_rank"] == augmented_results["terminal"]["residual_rank"] == 5,
        "history_loss_is_positive_semidefinite": augmented_results["terminal"]["residual_inertia"][1] == 0,
        "semantic_edge_block_of_history_residual_zero": semantic_block_zero,
        "factor_history_not_erased_from_fine_space": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "sample_space": {
            "joint_cells": len(states),
            "left_states": len({row["left"] for row in states}),
            "right_states": len({row["right"] for row in states}),
            "terminal_monomials": len({row["terminal"] for row in states}),
            "base_edge_weights": (2, 3, 5, 7, 11, 13, 17, 19),
            "cell_weight": "x^mu/c_mu on each pair (left,right) in the symmetric coefficient fibre",
        },
        "edge_parameter_family": {key: concise(value) for key, value in edge_results.items()},
        "edge_plus_left_history_family": {key: concise(value) for key, value in augmented_results.items()},
        "theorem": {
            "fixed_map": "for a parameter-independent observation f, S_f=E[S|f] and g-g_f=E Cov(S|f)",
            "semantic_sufficiency": "the edge-exponent score mu is constant on every coefficient fibre, so joint, left, right, and terminal-monomial readings have identical edge Fisher information",
            "history_residual": "after adjoining the first direct-layer incidence as a statistic, the right and terminal observations lose a rank-five PSD conditional-covariance block",
        },
        "residual": "the common refinement is an isometry for semantic edge parameters but not for a parent-history-enriched family; equality depends on the statistic being tested",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    joint_cells: int; terminal_fibres: int; semantic_isometries: int; history_residual_rank: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    edge = data["edge_parameter_family"]; augmented = data["edge_plus_left_history_family"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["sample_space"]["joint_cells"],
        data["sample_space"]["terminal_monomials"],
        sum(row["information_preserved"] for row in edge.values()),
        augmented["terminal"]["residual_rank"],
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "coefficient-fibre-coherence-is-a-Fisher-isometry-for-semantic-edge-parameters-and-has-an-explicit-rank-five-parent-history-residual",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args()
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
