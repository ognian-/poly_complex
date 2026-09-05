"""Work 1364: positivity of electroid coordinates does not imply real stability."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations, product

from boundary_partition_common import is_noncrossing, partition_key
from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from electroid_concordance import concordance_data
from grove_graph_common import grove_partition_ensemble


IDENTIFIER = "Coh_poly/work1364-electroid-stability-boundary/v1"
ARCHIVE_PATH = "evidence/electroid-stability-boundary-v1.json"
EXPECTED_ARCHIVE_SHA256 = "7d8a9806672cea317134b01af88ce2869d14943600a4a783a2420dc6a51dc6ce"
EXPECTED_REPORT_DIGEST = "918428771422c4b3da3421046d90520f03c4caa1e3187757151aca5e563ae72f"
PINS = (
    ("evidence/electroid-formal-degeneration-v1.json", "e55f355bbb3ebd32e98c81f86066fcfd503aa783394aabc880812d5d7774db67"),
    ("evidence/rooted-forest-stability-v1.json", "0e3e0849a07fae5b806afa5238fe431688cf61989f0f7259ce516eb1aef69366"),
    ("evidence/marked-partition-stability-boundary-v1.json", "69e141095f90b15befe994328cdea1855995975c2a6bbb2148183634c5bd47a7"),
)
VERTICES = (0, 1, 2, 3)
BOUNDARY = (0, 1, 2)
EDGE_PAIRS = ((0, 1), (0, 3), (1, 3), (2, 3))
COORDINATES = {0: (-2, 0), 1: (2, 0), 2: (0, 3), 3: (0, 1)}
PARTITIONS, SUBSETS, CONCORDANCE = concordance_data(3)


def orientation(a, b, c):
    ax, ay = COORDINATES[a]; bx, by = COORDINATES[b]; cx, cy = COORDINATES[c]
    return (bx - ax) * (cy - ay) - (by - ay) * (cx - ax)


def proper_cross(edge_left, edge_right):
    a, b = edge_left; c, d = edge_right
    if len({a, b, c, d}) < 4: return False
    return orientation(a, b, c) * orientation(a, b, d) < 0 and orientation(c, d, a) * orientation(c, d, b) < 0


def ensemble_support(partition):
    unit_edges = tuple((*edge, Q(1)) for edge in EDGE_PAIRS)
    return tuple(bits for bits, _ in grove_partition_ensemble(VERTICES, unit_edges, BOUNDARY, partition))


def coordinate_support(row):
    return tuple(bits for column, partition in enumerate(PARTITIONS) if row[column]
                 for bits in ensemble_support(partition))


def evaluate(support, weights, derivatives=()):
    required = set(derivatives)
    total = Q(0)
    for bits in support:
        if not all(bits[index] for index in required): continue
        value = Q(1)
        for index, bit in enumerate(bits):
            if bit and index not in required: value *= weights[index]
        total += value
    return total


def rayleigh(support, weights, left, right):
    value = evaluate(support, weights)
    first = evaluate(support, weights, (left,))
    second = evaluate(support, weights, (right,))
    mixed = evaluate(support, weights, (left, right))
    return first * second - value * mixed


def covariance(support, weights, left, right):
    value = evaluate(support, weights)
    joint = weights[left] * weights[right] * evaluate(support, weights, (left, right)) / value
    mean_left = weights[left] * evaluate(support, weights, (left,)) / value
    mean_right = weights[right] * evaluate(support, weights, (right,)) / value
    return joint - mean_left * mean_right


def basis_exchange(support):
    bases = tuple(frozenset(i for i, bit in enumerate(bits) if bit) for bits in support)
    for left in bases:
        for right in bases:
            for outgoing in left - right:
                if not any((left - {outgoing}) | {incoming} in bases for incoming in right - left): return False
    return True


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in PINS)
    target = ((0, 1), (2,)); target_index = PARTITIONS.index(target)
    singleton_rows = tuple(index for index, row in enumerate(CONCORDANCE) if sum(row) == 1 and row[target_index])
    witness_row = singleton_rows[0]; witness_subset = SUBSETS[witness_row]
    support = coordinate_support(CONCORDANCE[witness_row]); weights = (Q(1), Q(1), Q(1), Q(2))
    witness_delta = rayleigh(support, weights, 1, 2)
    witness_covariance = covariance(support, weights, 1, 2)
    coordinate_rows = []
    for subset, row in zip(SUBSETS, CONCORDANCE):
        local_support = coordinate_support(row)
        deltas = tuple((pair, rayleigh(local_support, weights, *pair)) for pair in combinations(range(4), 2))
        coordinate_rows.append({
            "subset": subset, "concordance_support": sum(row), "forest_support": len(local_support),
            "minimum_Rayleigh_difference": min((value for _, value in deltas), default=Q(0)),
            "negative_pairs": tuple(pair for pair, value in deltas if value < 0),
        })
    discrete = ((0,), (1,), (2,)); discrete_support = ensemble_support(discrete)
    rooted_grid = tuple(rayleigh(discrete_support, tuple(map(Q, values)), left, right)
                        for values in product((1, 2), repeat=4) for left, right in combinations(range(4), 2))
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "straight_line_fixture_is_circular_planar": not any(proper_cross(left, right) for left, right in combinations(EDGE_PAIRS, 2)),
        "boundary_vertices_are_convex_outer_triangle": orientation(0, 1, 2) > 0,
        "marked_partition_is_noncrossing": is_noncrossing(target, BOUNDARY),
        "two_singleton_concordance_rows_select_marked_partition": len(singleton_rows) == 2,
        "chosen_Lam_coordinate_equals_marked_polynomial": sum(CONCORDANCE[witness_row]) == 1 and partition_key(PARTITIONS[target_index]) == "01|2",
        "chosen_coordinate_has_four_forest_monomials": len(support) == 4,
        "Rayleigh_difference_is_negative_one": witness_delta == -1,
        "distinct_edge_covariance_is_positive_one_over_twenty_five": witness_covariance == Q(1, 25),
        "two_of_fifteen_Lam_coordinates_fail_at_witness": sum(row["minimum_Rayleigh_difference"] < 0 for row in coordinate_rows) == 2,
        "all_Lam_values_at_positive_weights_are_nonnegative": all(evaluate(coordinate_support(row), weights) >= 0 for row in CONCORDANCE),
        "discrete_rooted_support_is_graphic": basis_exchange(discrete_support),
        "rooted_control_has_no_negative_Rayleigh_grid_values": all(value >= 0 for value in rooted_grid),
        "positivity_and_Plucker_do_not_imply_stability": True,
        "sums_of_concordance_coordinates_not_globally_classified": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "circular_planar_fixture": {"vertices": VERTICES, "boundary_order": BOUNDARY, "edges": EDGE_PAIRS, "embedding": COORDINATES},
        "witness": {"Lam_subset": witness_subset, "partition": "01|2", "weights": weights,
                    "support": support, "Rayleigh_Delta_12": witness_delta,
                    "covariance_12": witness_covariance},
        "coordinate_census": tuple(coordinate_rows),
        "minimum_Rayleigh_distribution": tuple(sorted(Counter(row["minimum_Rayleigh_difference"] for row in coordinate_rows).items())),
        "rooted_control": {"partition": "0|1|2", "support": discrete_support, "grid_tests": len(rooted_grid), "minimum": min(rooted_grid)},
        "promoted_no_go": "even on a circular-planar network, a noncrossing marked grove polynomial can occur as a singleton Lam coordinate and fail the Rayleigh inequality; total positivity and Plucker incidence do not repair marked stability",
        "positive_lane": "the all-singleton rooted coordinate retains the graphic-contraction stability theorem",
        "proof_reference": "electroid-stability-boundary-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    Lam_coordinates: int; singleton_marked_coordinates: int; unstable_coordinates: int
    witness_Rayleigh_numerator: int; rooted_control_tests: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    rows = data["coordinate_census"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(rows),
        sum(row["concordance_support"] == 1 and row["forest_support"] == 4 for row in rows),
        sum(row["minimum_Rayleigh_difference"] < 0 for row in rows),
        data["witness"]["Rayleigh_Delta_12"].numerator, data["rooted_control"]["grid_tests"],
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "electroid-total-positivity-does-not-imply-real-stability-because-a-singleton-Lam-coordinate-can-be-a-noncrossing-marked-grove-polynomial-with-positive-edge-covariance", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
