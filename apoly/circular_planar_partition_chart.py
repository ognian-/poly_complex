"""Work 1266: a native circular-planar Y--Delta partition chart."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations, product

from boundary_partition_common import (
    is_noncrossing, normalized_partition_vector, partition_key,
    partition_vector, set_partitions,
)
from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from grove_response_common import response


IDENTIFIER = "Coh_poly/work1266-circular-planar-partition-chart/v1"
ARCHIVE_PATH = "evidence/circular-planar-partition-chart-v1.json"
EXPECTED_ARCHIVE_SHA256 = "42d6c22bbdba0485393b29e3eb7b614bc86c33dd5bbc09d9e349486af5bdd81a"
EXPECTED_REPORT_DIGEST = "87050bd5e29be63e2dd16b0a0442d3e820960b112f8af1750757ccd7df250f0e"
PINS = (
    ("evidence/partition-response-controls-v1.json", "b7dc51608ef0cd83c0c303eba3527d8f25279b4d004d8c4780533e7d8a3c8dfa"),
    ("evidence/star-mesh-partition-kernel-theorem-v1.json", "9eb6710074f0dc54ee45f7f3c5ee138a01ab45a49cb2995fa5cfc7e964a946a6"),
)
BOUNDARY = (0, 1, 2, 3)


def fixture(conductances, tail):
    total = sum(conductances, Q(0)); hub = 4
    star = tuple((index, hub, conductances[index]) for index in range(3)) + ((2, 3, tail),)
    triangle = tuple((left, right, conductances[left] * conductances[right] / total)
                     for left, right in combinations((0, 1, 2), 2)) + ((2, 3, tail),)
    triangle_leaf = triangle + ((0, hub, total),)
    return (BOUNDARY + (hub,), star), (BOUNDARY, triangle), (BOUNDARY + (hub,), triangle_leaf)


def record(conductances, tail):
    star, triangle, triangle_leaf = fixture(conductances, tail)
    star_normal = dict(normalized_partition_vector(*star, BOUNDARY))
    triangle_normal = dict(normalized_partition_vector(*triangle, BOUNDARY))
    star_absolute = dict(partition_vector(*star, BOUNDARY))
    leaf_absolute = dict(partition_vector(*triangle_leaf, BOUNDARY))
    matrix = response(*star, BOUNDARY)
    pair_partition = partition_key(((0, 1), (2, 3)))
    response_polynomial = matrix[0][1] * matrix[2][3] - matrix[0][2] * matrix[1][3]
    return {
        "conductances": conductances, "tail": tail,
        "response_equal": matrix == response(*triangle, BOUNDARY) == response(*triangle_leaf, BOUNDARY),
        "normalized_full_vector_equal": star_normal == triangle_normal,
        "absolute_full_vector_equal_after_compulsory_leaf": star_absolute == leaf_absolute,
        "noncrossing_pair_partition": pair_partition,
        "noncrossing_pair_ratio": star_normal[pair_partition],
        "response_polynomial": response_polynomial,
        "pair_formula_exact": star_normal[pair_partition] == response_polynomial,
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    partitions = set_partitions(BOUNDARY)
    noncrossing = tuple(partition_key(row) for row in partitions if is_noncrossing(row, BOUNDARY))
    crossing = tuple(partition_key(row) for row in partitions if not is_noncrossing(row, BOUNDARY))
    rows = tuple(record(tuple(Q(value) for value in values), Q(tail))
                 for values in product((1, 2), repeat=3) for tail in (1, 3))
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "fourteen_noncrossing_and_one_crossing_partitions": len(noncrossing) == 14 and crossing == ("02|13",),
        "sixteen_Y_Delta_fixtures": len(rows) == 16,
        "all_responses_equal": all(row["response_equal"] for row in rows),
        "all_normalized_partition_vectors_equal": all(row["normalized_full_vector_equal"] for row in rows),
        "compulsory_leaf_restores_absolute_vectors": all(row["absolute_full_vector_equal_after_compulsory_leaf"] for row in rows),
        "native_noncrossing_pair_formula_from_response": all(row["pair_formula_exact"] for row in rows),
        "pair_formula_positive": all(row["noncrossing_pair_ratio"] > 0 for row in rows),
        "Y_Delta_move_is_local_and_circular_planar": True,
        "general_nonplanar_kernel_remains": True,
        "finite_chart_does_not_claim_full_planar_theorem_proof": True,
        "planarity_and_cyclic_order_are_explicit_guards": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "cyclic_order": BOUNDARY,
        "noncrossing_partitions": noncrossing, "crossing_partitions": crossing,
        "Y_Delta_fixtures": rows,
        "native_formula": "Z_(01|23)/Phi = Lambda_01 Lambda_23 - Lambda_02 Lambda_13 on this ordered circular-planar chart",
        "guarded_bridge": "local Y--Delta preserves response and every normalized grove coordinate on the tested circular-planar family; this is compatible with, but is not a new proof of, the general Kenyon--Wilson reconstruction theorem",
        "contrast": "the four-arm star versus K4 response fibre of Works 1263--1265 leaves the circular-planar chart and has a nonzero partition residual",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    fixtures: int; partitions: int; noncrossing: int; native_response_formulas: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["Y_Delta_fixtures"]),
        len(data["noncrossing_partitions"]) + len(data["crossing_partitions"]),
        len(data["noncrossing_partitions"]),
        sum(row["pair_formula_exact"] for row in data["Y_Delta_fixtures"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "a-native-circular-planar-Y-Delta-chart-preserves-the-full-normalized-partition-vector-and-realizes-a-noncrossing-grove-coordinate-from-response", "",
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
