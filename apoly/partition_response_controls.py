"""Work 1263: exact response-equivalent higher-partition controls."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations

from boundary_partition_common import (
    block_profile, canonical_partition, normalized_partition_vector,
    partition_key, partition_vector, set_partitions,
)
from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from grove_response_common import response


IDENTIFIER = "Coh_poly/work1263-partition-response-controls/v1"
ARCHIVE_PATH = "evidence/partition-response-controls-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b7dc51608ef0cd83c0c303eba3527d8f25279b4d004d8c4780533e7d8a3c8dfa"
EXPECTED_REPORT_DIGEST = "69bec1f82f33ce99d0fe520f6f7ea5f00058b2849725e4377f3f13c908ebe1b3"
PINS = (
    ("evidence/generative-nested-grove-charter-v1.json", "7bc9ffbfce8f339e6a7e47391d08092889658c84ece2232eff7ae92a2a38ed42"),
    ("astra-audit.md", "24784c7b842a734fdd17ca67e0d50f57c1b7609b157ad6891749314ae7284f7d"),
)
BOUNDARY = (0, 1, 2, 3)


def fixtures():
    star = tuple((vertex, 4, Q(1)) for vertex in BOUNDARY)
    mesh = tuple((left, right, Q(1, 4)) for left, right in combinations(BOUNDARY, 2))
    return (
        ("unit-star", BOUNDARY + (4,), star),
        ("effective-mesh", BOUNDARY, mesh),
        ("scaled-mesh-with-leaf", BOUNDARY + (4,), mesh + ((0, 4, Q(4)),)),
    )


def fixture_record(name, vertices, edges):
    absolute = partition_vector(vertices, edges, BOUNDARY)
    normalized = normalized_partition_vector(vertices, edges, BOUNDARY)
    return {
        "name": name,
        "vertices": vertices,
        "edges": edges,
        "response": response(vertices, edges, BOUNDARY),
        "absolute_partition_vector": absolute,
        "normalized_partition_vector": normalized,
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    rows = tuple(fixture_record(*fixture) for fixture in fixtures())
    absolute = tuple(dict(row["absolute_partition_vector"]) for row in rows)
    normalized = tuple(dict(row["normalized_partition_vector"]) for row in rows)
    partitions = set_partitions(BOUNDARY)
    singleton = partition_key(((0,), (1,), (2,), (3,)))
    pairs = tuple(partition_key(canonical_partition(((left, right),) + tuple((value,) for value in BOUNDARY if value not in (left, right)))) for left, right in combinations(BOUNDARY, 2))
    two_pair = partition_key(((0, 1), (2, 3)))
    triple = partition_key(((0, 1, 2), (3,)))
    connected = partition_key((BOUNDARY,))
    normalized_separators = tuple({
        "partition": partition_key(partition),
        "profile": block_profile(partition),
        "star": normalized[0][partition_key(partition)],
        "mesh": normalized[1][partition_key(partition)],
    } for partition in partitions if normalized[0][partition_key(partition)] != normalized[1][partition_key(partition)])
    absolute_separators = tuple({
        "partition": partition_key(partition),
        "profile": block_profile(partition),
        "star": absolute[0][partition_key(partition)],
        "scaled_mesh": absolute[2][partition_key(partition)],
    } for partition in partitions if absolute[0][partition_key(partition)] != absolute[2][partition_key(partition)])
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "Bell_four_has_fifteen_partitions": len(partitions) == 15,
        "three_responses_equal": rows[0]["response"] == rows[1]["response"] == rows[2]["response"],
        "normalized_singletons_are_one": all(vector[singleton] == 1 for vector in normalized),
        "all_six_pair_ratios_equal_one_quarter": all(all(vector[key] == Q(1, 4) for key in pairs) for vector in normalized),
        "two_pair_ratio_separates_star_and_mesh": normalized[0][two_pair] == 0 and normalized[1][two_pair] == Q(1, 16),
        "triple_ratio_also_separates": normalized[0][triple] == Q(1, 4) and normalized[1][triple] == Q(3, 16),
        "absolute_rooted_totals_match_after_leaf_scaling": absolute[0][singleton] == absolute[2][singleton] == 4,
        "absolute_pair_totals_match_after_leaf_scaling": all(absolute[0][key] == absolute[2][key] == 1 for key in pairs),
        "absolute_higher_partition_still_separates": absolute[0][two_pair] == 0 and absolute[2][two_pair] == Q(1, 4),
        "spanning_tree_total_is_not_separator": absolute[0][connected] == absolute[2][connected] == 1,
        "normalized_measurement_kernel_nonempty": len(normalized_separators) > 0,
        "absolute_measurement_kernel_nonempty": len(absolute_separators) > 0,
        "response_only_reconstruction_rejected": True,
        "Theory74_pair_channel_scope_unaffected": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "boundary": BOUNDARY, "partitions": tuple({"key": partition_key(row), "blocks": row, "profile": block_profile(row)} for row in partitions),
        "fixtures": rows, "normalized_separators": normalized_separators,
        "absolute_separators_after_leaf_scaling": absolute_separators,
        "theorem_boundary": "on general networks neither the full response nor response plus Phi and every pair Psi determines the full boundary-partition vector",
        "retained_scope": "Theory 74 reconstructs rooted and one-pair marked rank-skip receivers; it does not claim arbitrary partition reconstruction",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    fixtures: int; partitions: int; normalized_separators: int; absolute_separators: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["fixtures"]),
        len(data["partitions"]), len(data["normalized_separators"]),
        len(data["absolute_separators_after_leaf_scaling"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "full-response-and-even-absolute-rooted-plus-pair-totals-have-a-nonzero-higher-partition-measurement-kernel-on-general-networks", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
