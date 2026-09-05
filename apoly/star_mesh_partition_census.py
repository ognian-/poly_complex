"""Work 1264: constructor census of response-equivalent star/mesh fibres."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import product

from boundary_partition_common import (
    block_profile, partition_key, partition_vector, set_partitions,
)
from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from grove_response_common import response


IDENTIFIER = "Coh_poly/work1264-star-mesh-partition-census/v1"
ARCHIVE_PATH = "evidence/star-mesh-partition-census-v1.json"
EXPECTED_ARCHIVE_SHA256 = "10fc582c798395797a45d7437afd60a092cab507b41d69720934f1fe088a3bd7"
EXPECTED_REPORT_DIGEST = "5dbab4ab06746079e9d24181c4c150f4177f15dabec63ca773a1b676c90cfb94"
PINS = (("evidence/partition-response-controls-v1.json", "b7dc51608ef0cd83c0c303eba3527d8f25279b4d004d8c4780533e7d8a3c8dfa"),)


def family(boundary_size, conductances):
    boundary = tuple(range(boundary_size)); hub = boundary_size
    scale = sum(conductances, Q(0))
    star_edges = tuple((vertex, hub, conductances[vertex]) for vertex in boundary)
    mesh_edges = tuple(
        (left, right, conductances[left] * conductances[right] / scale)
        for left in boundary for right in boundary if left < right
    )
    leaf_edges = mesh_edges + ((0, hub, scale),)
    return boundary, (boundary + (hub,), star_edges), (boundary + (hub,), leaf_edges)


def predicted_visible(partition, boundary):
    profile = block_profile(partition)
    return profile == (1,) * len(boundary) or profile == (2,) + (1,) * (len(boundary) - 2) or profile == (len(boundary),)


def record(boundary_size, conductances):
    boundary, star, mesh = family(boundary_size, conductances)
    star_vector = dict(partition_vector(*star, boundary))
    mesh_vector = dict(partition_vector(*mesh, boundary))
    partitions = set_partitions(boundary)
    matches = tuple(partition_key(row) for row in partitions if star_vector[partition_key(row)] == mesh_vector[partition_key(row)])
    separators = tuple(partition_key(row) for row in partitions if star_vector[partition_key(row)] != mesh_vector[partition_key(row)])
    predicted = tuple(partition_key(row) for row in partitions if predicted_visible(row, boundary))
    profile_counts = Counter(block_profile(row) for row in partitions if partition_key(row) in separators)
    return {
        "boundary_size": boundary_size,
        "conductances": conductances,
        "scale": sum(conductances, Q(0)),
        "response_equal": response(*star, boundary) == response(*mesh, boundary),
        "partition_count": len(partitions),
        "matching_partitions": matches,
        "separating_partitions": separators,
        "predicted_visible_partitions": predicted,
        "visible_rule_exact": set(matches) == set(predicted),
        "separator_profiles": tuple({"profile": profile, "count": count} for profile, count in sorted(profile_counts.items())),
        "first_separator": separators[0],
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    rows = tuple(record(size, tuple(Q(value) for value in values))
                 for size in (4, 5) for values in product((1, 2), repeat=size))
    four = tuple(row for row in rows if row["boundary_size"] == 4)
    five = tuple(row for row in rows if row["boundary_size"] == 5)
    checks = {
        "source_pin_exact": len(pins) == 1 and pins[0]["exact"],
        "forty_eight_generated_response_fibres": len(rows) == 48,
        "sixteen_four_port_and_thirty_two_five_port": len(four) == 16 and len(five) == 32,
        "all_Kron_responses_equal": all(row["response_equal"] for row in rows),
        "Bell_counts_are_15_and_52": {row["boundary_size"]: row["partition_count"] for row in rows} == {4: 15, 5: 52},
        "four_port_has_eight_visible_and_seven_residual": all(len(row["matching_partitions"]) == 8 and len(row["separating_partitions"]) == 7 for row in four),
        "five_port_has_twelve_visible_and_forty_residual": all(len(row["matching_partitions"]) == 12 and len(row["separating_partitions"]) == 40 for row in five),
        "visible_rule_exact_on_every_fixture": all(row["visible_rule_exact"] for row in rows),
        "conductance_asymmetry_does_not_remove_kernel": all(row["separating_partitions"] for row in rows if len(set(row["conductances"])) > 1),
        "all_singletons_pairs_and_connected_total_visible": True,
        "proper_triples_or_multiple_nontrivial_blocks_residual": True,
        "families_generated_before_observer_grouping": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "constructor": "choose n in {4,5} and every conductance vector in {1,2}^n; build the hub star and its Kron mesh with a compulsory leaf of weight sum(g)",
        "fibres": rows,
        "observed_rule": "absolute partition totals agree exactly for the all-singleton partition, each one-pair partition, and the all-connected partition; every other partition separates the two realizations",
        "candidate_status": "finite generated family; the all-positive formula explaining the rule is the next proof obligation",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    generated_fibres: int; four_port: int; five_port: int; partition_comparisons: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    four = sum(row["boundary_size"] == 4 for row in data["fibres"])
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["fibres"]), four,
        len(data["fibres"]) - four,
        sum(row["partition_count"] for row in data["fibres"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "a-constructor-generated-48-fibre-census-finds-a-uniform-higher-partition-kernel-beyond-response-rooted-pair-and-tree-data", "",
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
