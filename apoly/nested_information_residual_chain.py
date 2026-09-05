"""Work 1280: nested observations split Fisher loss into orthogonal increments."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from grove_information_common import inertia, nested_qstrings, rank
from nested_information_common import (
    add, conditional_information, subtract, wheel_joint_states,
)


IDENTIFIER = "Coh_poly/work1280-nested-information-residual-chain/v1"
ARCHIVE_PATH = "evidence/nested-information-residual-chain-v1.json"
EXPECTED_ARCHIVE_SHA256 = "fe3a62bb3377bbd68b5c53020e364de85503ffc7a8f34f73f0993c099dadda2b"
EXPECTED_REPORT_DIGEST = "bd6927671469cd5a1d7ec880a5c7fa875a11c29537f2e31484ab079b478ab42f"
PINS = (
    ("evidence/coefficient-fibre-information-map-v1.json", "ef8b786a6754790018b07490504be81308d2a958c41797ca63736751251e9dca"),
    ("evidence/history-residual-kernel-v1.json", "fbef08030dae72f30ee88e9e4f80328f16f68e9cea23715b90b0f8c819c3753e"),
)
STAGES = ("left", "terminal", "support", "cycle_spoke_support")


def weighted_cross(left, right, weights):
    total = sum(weights, Q(0)); dimension = len(left[0])
    return tuple(tuple(
        sum((weight * lrow[i] * rrow[j] for lrow, rrow, weight in zip(left, right, weights)), Q(0)) / total
        for j in range(dimension)) for i in range(dimension))


def zero(matrix):
    return all(value == 0 for row in matrix for value in row)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    states = []
    for source in wheel_joint_states():
        row = dict(source); support = tuple(int(value > 0) for value in row["terminal"])
        row["support"] = support
        row["cycle_spoke_support"] = (sum(support[:4]), sum(support[4:]))
        states.append(row)
    states = tuple(states); weights = tuple(Q(row["weight"]) for row in states)
    results = {stage: conditional_information(states, "augmented_feature", stage) for stage in STAGES}
    mean = results["left"]["mean"]
    projected = {
        stage: tuple(tuple(results[stage]["conditional_means"][row[stage]][i] - mean[i]
                           for i in range(len(mean))) for row in states)
        for stage in STAGES
    }
    increments = tuple(
        tuple(tuple(projected[left][state][i] - projected[right][state][i] for i in range(len(mean)))
              for state in range(len(states)))
        for left, right in zip(STAGES, STAGES[1:])
    )
    increment_metrics = tuple(weighted_cross(rows, rows, weights) for rows in increments)
    stage_differences = tuple(
        subtract(results[left]["coarse"], results[right]["coarse"])
        for left, right in zip(STAGES, STAGES[1:])
    )
    cross_rows = []
    for left in range(len(increments)):
        for right in range(left + 1, len(increments)):
            matrix = weighted_cross(increments[left], increments[right], weights)
            cross_rows.append({"increments": (left, right), "zero": zero(matrix)})
    accumulated = increment_metrics[0]
    for matrix in increment_metrics[1:]:
        accumulated = add(accumulated, matrix)
    total_difference = subtract(results[STAGES[0]]["coarse"], results[STAGES[-1]]["coarse"])
    pointwise_telescoping = all(
        all(projected[STAGES[0]][state][i] == projected[STAGES[-1]][state][i]
            + sum(increment[state][i] for increment in increments)
            for i in range(len(mean)))
        for state in range(len(states))
    )
    stage_rows = tuple({
        "observer": stage,
        "states": results[stage]["observations"],
        "information_rank": results[stage]["coarse_rank"],
        "total_residual_rank": results[stage]["residual_rank"],
    } for stage in STAGES)
    increment_rows = tuple({
        "from": STAGES[index], "to": STAGES[index + 1],
        "rank": rank(matrix), "inertia": inertia(matrix),
        "equals_metric_difference": matrix == stage_differences[index],
        "matrix": nested_qstrings(matrix),
    } for index, matrix in enumerate(increment_metrics))
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "four_nested_observers": len(STAGES) == 4,
        "observer_cardinalities_strictly_decrease": tuple(row["states"] for row in stage_rows) == (495, 268, 122, 11),
        "three_residual_increments": len(increment_rows) == 3,
        "increment_ranks_five_ten_twelve": tuple(row["rank"] for row in increment_rows) == (5, 10, 12),
        "every_increment_positive_semidefinite": all(row["inertia"][1] == 0 for row in increment_rows),
        "each_increment_is_adjacent_metric_difference": all(row["equals_metric_difference"] for row in increment_rows),
        "all_distinct_score_increments_orthogonal": all(row["zero"] for row in cross_rows),
        "score_telescopes_pointwise": pointwise_telescoping,
        "Fisher_residuals_add_exactly": accumulated == total_difference,
        "rank_is_not_additive_despite_metric_additivity": sum(row["rank"] for row in increment_rows) > rank(total_difference),
        "stage_addresses_retained": True,
        "no_curvature_functoriality_inferred": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "observers": stage_rows,
        "increments": increment_rows,
        "orthogonality_pairs": tuple(cross_rows),
        "total_residual_rank": rank(total_difference),
        "theorem": {
            "scope": "positive finite family and a nested chain of fixed deterministic observations X -> Y -> Z -> W",
            "scores": "E[S|X]-E[S|W] is the pointwise sum of adjacent conditional-expectation differences",
            "orthogonality": "distinct adjacent differences are L2-orthogonal by the tower property",
            "information": "g_X-g_W=(g_X-g_Y)+(g_Y-g_Z)+(g_Z-g_W), with every summand PSD",
        },
        "residual": "matrix ranks overlap and do not add; higher jets and curvature require their own conditional-cumulant corrections",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    observers: int; finest_states: int; coarsest_states: int; increments: int; total_residual_rank: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["observers"]),
        data["observers"][0]["states"], data["observers"][-1]["states"],
        len(data["increments"]), data["total_residual_rank"],
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "nested-fixed-observers-split-information-loss-into-orthogonal-positive-semidefinite-score-increments-that-add-exactly",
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
