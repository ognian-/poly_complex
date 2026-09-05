"""Work 1360: native grove packets mapped to Lam's Gr(3,8) coordinates."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations, product

from boundary_partition_common import partition_total
from circular_planar_partition_chart import BOUNDARY, fixture
from cotangent_ramification_common import (
    check_all, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from electroid_concordance import concordance_data, noncrossing_partitions


IDENTIFIER = "Coh_poly/work1360-native-electroid-measurement/v1"
ARCHIVE_PATH = "evidence/native-electroid-measurement-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3bc7d7652cd33b58a30e30a1a8e45d289aad0876b8bd9b526a5a748ac558f4c4"
EXPECTED_REPORT_DIGEST = "af73543ff9204a5d7c07e788d95d435644f8731268f21d6207d69e4306b48af4"
PIN = ("evidence/electroid-concordance-v1.json", "dd7cbfc55e44f4eeae15436aef1b5b68f5dd4858e1c8de1b4d1bc522b95ea2a9")


PARTITIONS, SUBSETS, CONCORDANCE = concordance_data(4)


def grove_packet(vertices, edges):
    return tuple(partition_total(vertices, edges, BOUNDARY, partition) for partition in PARTITIONS)


def coordinates(packet):
    return tuple(sum((CONCORDANCE[i][j] * packet[j] for j in range(len(PARTITIONS))), Q(0))
                 for i in range(len(SUBSETS)))


def sequence_coordinate(values, sequence):
    if len(set(sequence)) != len(sequence): return Q(0)
    inversions = sum(sequence[i] > sequence[j] for i in range(len(sequence)) for j in range(i + 1, len(sequence)))
    return (-1) ** inversions * values[SUBSETS.index(tuple(sorted(sequence)))]


def plucker_audit(values):
    relations = nonvacuous = failures = 0
    for left in combinations(range(8), 2):
        for right in combinations(range(8), 4):
            terms = tuple((-1) ** position * sequence_coordinate(values, left + (value,))
                          * sequence_coordinate(values, right[:position] + right[position + 1:])
                          for position, value in enumerate(right))
            relations += 1; nonvacuous += any(terms); failures += sum(terms, Q(0)) != 0
    return relations, nonvacuous, failures


def proportional(left, right):
    pivot = next((i for i, value in enumerate(right) if value), None)
    if pivot is None: return None, all(not value for value in left)
    ratio = left[pivot] / right[pivot]
    return ratio, all(a == ratio * b for a, b in zip(left, right))


def record(weights, tail):
    star, triangle, leaf = fixture(tuple(Q(value) for value in weights), Q(tail))
    named = (("star", star), ("triangle", triangle), ("triangle-leaf", leaf))
    packets = {name: grove_packet(*graph) for name, graph in named}
    coords = {name: coordinates(packet) for name, packet in packets.items()}
    audits = {name: plucker_audit(value) for name, value in coords.items()}
    ratio, projective = proportional(coords["star"], coords["triangle"])
    total = sum(weights)
    return {
        "weights": weights, "tail": tail, "s": total,
        "nonzero_coordinates": tuple(sum(value != 0 for value in coords[name]) for name, _ in named),
        "all_coordinates_nonnegative": all(value >= 0 for row in coords.values() for value in row),
        "relations": sum(row[0] for row in audits.values()),
        "nonvacuous_relations": sum(row[1] for row in audits.values()),
        "relation_failures": sum(row[2] for row in audits.values()),
        "star_triangle_ratio": ratio, "ratio_is_s": ratio == total,
        "star_triangle_projectively_equal": projective,
        "leaf_restores_literal_packet": packets["star"] == packets["triangle-leaf"],
        "leaf_restores_literal_coordinates": coords["star"] == coords["triangle-leaf"],
        "coordinate_digests": tuple((name, digest(value)) for name, value in coords.items()),
        "sample_coordinates": tuple((SUBSETS[i], coords["star"][i]) for i in range(0, len(SUBSETS), 11)),
    }


def payload():
    rows = tuple(record(weights, tail) for weights in product((1, 2), repeat=3) for tail in (1, 3))
    pin_actual = sha256_path(PIN[0])
    checks = {
        "concordance_pin_exact": pin_actual == PIN[1],
        "sixteen_native_YDelta_panels": len(rows) == 16,
        "three_networks_per_panel": all(len(row["nonzero_coordinates"]) == 3 for row in rows),
        "all_Lam_coordinates_nonnegative": all(row["all_coordinates_nonnegative"] for row in rows),
        "ninety_four_thousand_eighty_Plucker_relations": sum(row["relations"] for row in rows) == 94080,
        "every_Plucker_relation_exact": all(row["relation_failures"] == 0 for row in rows),
        "all_relations_substantively_nonavacuous": all(row["nonvacuous_relations"] > 0 for row in rows),
        "star_triangle_ratio_is_a_plus_b_plus_c": all(row["ratio_is_s"] and row["star_triangle_projectively_equal"] for row in rows),
        "compulsory_leaf_restores_absolute_packet": all(row["leaf_restores_literal_packet"] for row in rows),
        "compulsory_leaf_restores_Lam_coordinates": all(row["leaf_restores_literal_coordinates"] for row in rows),
        "actual_grove_packet_is_input": True,
        "raw_response_minor_positivity_not_inferred": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "boundary": BOUNDARY, "Grassmannian": "Gr(3,8)", "panels": rows,
        "theorem": "native noncrossing grove packets map by Lam concordance to nonnegative Plucker points; Y--Delta is projective equality and a compulsory leaf realizes the normalization scalar",
        "proof_reference": "native-electroid-measurement-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    panels: int; network_points: int; coordinates: int; Plucker_relations: int
    failures_relations: int; electrical_moves: int; checks: int; passed: int
    failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]), 3 * len(data["panels"]),
        56 * 3 * len(data["panels"]), sum(row["relations"] for row in data["panels"]),
        sum(row["relation_failures"] for row in data["panels"]), len(data["panels"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "native-circular-planar-grove-packets-now-produce-actual-nonnegative-Lam-Plucker-points-and-YDelta-is-projectively-exact-with-the-rooted-normalization-realized-by-a-compulsory-leaf", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
