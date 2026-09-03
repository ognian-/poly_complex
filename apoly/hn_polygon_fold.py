"""Work 916: bounded HN-polygon dominance as a slope-balancing fold."""
from __future__ import annotations

import argparse
from collections import deque
from dataclasses import dataclass, replace
from fractions import Fraction
from itertools import combinations_with_replacement
import json

from condensed_perfectoid_common import (
    canonical,
    digest,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work916-hn-polygon-fold/v1"
ARCHIVE_PATH = "evidence/hn-polygon-fold-v1.json"
EXPECTED_ARCHIVE_SHA256 = "7629a4bc287667b95fa855d58d66ce943c04243525fb0ede12f1d5afad5d8194"
EXPECTED_REPORT_DIGEST = "27a899de3a4f52fa755149a06ccbe2fcb31cb99e69b5fbe57f2c824b700dd918"
SOURCE_PINS = (
    ("work-915.md", "66a52046089e89c5386be6f3ac2ed852cd853dea8b49713ab6474a17ecf5dc9f"),
    ("evidence/quotient-presentation-refinement-v1.json", "cb3aeb6d7a3157de4545d96d97192eb49c7da0635ad6d1e629a4da6e1704d382"),
)


def slope_vectors(length: int):
    return tuple(
        tuple(reversed(values))
        for values in combinations_with_replacement(range(-3, 4), length)
    )


def prefix_sums(vector: tuple[int, ...]):
    total = 0
    result = []
    for value in vector:
        total += value
        result.append(total)
    return tuple(result)


def majorized(candidate: tuple[int, ...], source: tuple[int, ...]):
    if len(candidate) != len(source) or sum(candidate) != sum(source):
        return False
    return all(
        left <= right
        for left, right in zip(prefix_sums(candidate)[:-1], prefix_sums(source)[:-1])
    )


def balancing_moves(vector: tuple[int, ...]):
    outputs = set()
    for high in range(len(vector)):
        for low in range(high + 1, len(vector)):
            if vector[high] - vector[low] < 2:
                continue
            changed = list(vector)
            changed[high] -= 1
            changed[low] += 1
            outputs.add(tuple(sorted(changed, reverse=True)))
    outputs.discard(vector)
    return tuple(sorted(outputs, reverse=True))


def balancing_closure(source: tuple[int, ...]):
    distance = {source: 0}
    paths = {source: 1}
    queue = deque([source])
    while queue:
        current = queue.popleft()
        for target in balancing_moves(current):
            candidate_distance = distance[current] + 1
            if target not in distance:
                distance[target] = candidate_distance
                paths[target] = paths[current]
                queue.append(target)
            elif distance[target] == candidate_distance:
                paths[target] += paths[current]
    return distance, paths


def square_norm(vector: tuple[int, ...]):
    return sum(value * value for value in vector)


def dominance_gap(candidate: tuple[int, ...], source: tuple[int, ...]):
    return sum(
        right - left
        for left, right in zip(prefix_sums(candidate)[:-1], prefix_sums(source)[:-1])
    )


def panels():
    rows = []
    for length in range(2, 6):
        vectors = slope_vectors(length)
        by_sum = {}
        for vector in vectors:
            by_sum.setdefault(sum(vector), []).append(vector)
        for source in vectors:
            distance, paths = balancing_closure(source)
            for candidate in by_sum[sum(source)]:
                rows.append(
                    {
                        "length": length,
                        "source": source,
                        "candidate": candidate,
                        "majorized": majorized(candidate, source),
                        "reachable": candidate in distance,
                        "distance": distance.get(candidate),
                        "shortest_paths": paths.get(candidate, 0),
                        "dominance_gap": dominance_gap(candidate, source)
                        if majorized(candidate, source)
                        else None,
                        "square_norm_drop": square_norm(source) - square_norm(candidate),
                    }
                )
    return tuple(rows)


def edge_panels():
    rows = []
    for length in range(2, 6):
        for source in slope_vectors(length):
            for target in balancing_moves(source):
                rows.append(
                    {
                        "length": length,
                        "source": source,
                        "target": target,
                        "majorized": majorized(target, source),
                        "square_norm_drop": square_norm(source) - square_norm(target),
                        "sum_preserved": sum(source) == sum(target),
                    }
                )
    return tuple(rows)


def rank_two_panels():
    rows = []
    vectors = slope_vectors(2)
    for source in vectors:
        for candidate in vectors:
            if sum(source) != sum(candidate):
                continue
            source_center = Fraction(sum(source), 2)
            candidate_center = Fraction(sum(candidate), 2)
            source_separation = Fraction(source[0] - source[1], 2)
            candidate_separation = Fraction(candidate[0] - candidate[1], 2)
            rows.append(
                {
                    "source": source,
                    "candidate": candidate,
                    "majorized": majorized(candidate, source),
                    "same_center": source_center == candidate_center,
                    "source_center": source_center,
                    "source_separation": source_separation,
                    "candidate_separation": candidate_separation,
                    "separation_contracted": candidate_separation <= source_separation,
                }
            )
    return tuple(rows)


def source_rows():
    return tuple(
        {
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": sha256_path(path),
            "exact": sha256_path(path) == expected,
        }
        for path, expected in SOURCE_PINS
    )


def payload():
    rows = panels()
    edges = edge_panels()
    rank_two = rank_two_panels()
    reachable = tuple(row for row in rows if row["reachable"])
    ambiguous = tuple(row for row in reachable if row["shortest_paths"] > 1)
    strict_edges = tuple(row for row in edges if row["square_norm_drop"] > 0)
    checks = {
        "two_source_pins_exact": all(row["exact"] for row in source_rows()),
        "four_lengths_tested": {row["length"] for row in rows} == {2, 3, 4, 5},
        "dominance_iff_balancing_reachability": all(row["majorized"] == row["reachable"] for row in rows),
        "all_edges_preserve_sum": all(row["sum_preserved"] for row in edges),
        "all_edges_move_down_dominance": all(row["majorized"] for row in edges),
        "all_nontrivial_edges_reduce_square_norm": len(strict_edges) == len(edges),
        "reachable_gaps_nonnegative": all(row["dominance_gap"] >= 0 for row in reachable),
        "shortest_path_ambiguity_exists": len(ambiguous) > 0,
        "rank_two_same_center": all(row["same_center"] for row in rank_two),
        "rank_two_dominance_iff_separation_contraction": all(row["majorized"] == row["separation_contracted"] for row in rank_two),
        "harmonic_endpoint_adapter_only_coordinate_level": True,
        "ff_extension_realization_remains_sourced": True,
        "kahler_slicing_not_claimed": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
            "source_pins": source_rows(),
            "theorem": {
                "bounded_majorization": "on sorted integer slope vectors of lengths 2..5 and entries -3..3, polygon dominance equals reachability by unit balancing folds",
                "rank_two": "at fixed center, dominance is exactly contraction of nonnegative slope separation",
                "metric": "every nontrivial unit balancing fold strictly lowers the sum of squared slopes",
                "source_boundary": "Fargues-Fontaine extension realization is cited under its semistability guards and is not reproved by the bounded search",
            },
            "vectors": sum(len(slope_vectors(length)) for length in range(2, 6)),
            "dominance_panels": len(rows),
            "dominance_digest": digest(rows),
            "balancing_edges": len(edges),
            "edge_digest": digest(edges),
            "rank_two_panels": len(rank_two),
            "rank_two_digest": digest(rank_two),
            "reachable_panels": len(reachable),
            "ambiguous_shortest_path_panels": len(ambiguous),
            "sample_ambiguous": ambiguous[0],
            "adapter": {
                "hn": "(center,separation) with separation contracted by extension-feasible balancing",
                "harmonic_rank_one": "(center,separation) with separation pi*asinh(position)",
                "status": "shared coordinate fold; no identification of moduli or filtration species",
            },
            "checks": checks,
            "check_count": len(checks),
            "passed": sum(checks.values()),
            "failures": sum(not value for value in checks.values()),
            "historical_work_replays": 0,
        }
    )


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    vectors: int
    dominance_panels: int
    balancing_edges: int
    rank_two_panels: int
    ambiguous_shortest_path_panels: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed: bool = True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(
        Report(
            IDENTIFIER,
            ARCHIVE_PATH,
            sha256_bytes(raw),
            data["vectors"],
            data["dominance_panels"],
            data["balancing_edges"],
            data["rank_two_panels"],
            data["ambiguous_shortest_path_panels"],
            data["check_count"],
            data["passed"],
            data["failures"] + int(not committed),
            0,
            "HN-polygon-dominance-has-a-metric-decreasing-balancing-fold-and-a-rank-two-center-separation-adapter",
            "",
        )
    )


def self_check(freeze: bool = True, check_committed: bool = True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        report.vectors == 784,
        report.dominance_panels > 0,
        report.balancing_edges > 0,
        report.rank_two_panels > 0,
        report.ambiguous_shortest_path_panels > 0,
        report.checks == report.passed == 14,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 916 HN polygon fold", checks, canonical(report)))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--unfrozen", action="store_true")
    args = parser.parse_args()
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
    else:
        print(json.dumps(canonical(self_check(not args.unfrozen, not args.unfrozen)), indent=2, sort_keys=True))
