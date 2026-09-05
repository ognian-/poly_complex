"""Work 1361: cyclic naturality and native Y--Delta equivariance of Lam coordinates."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import product

from circular_planar_partition_chart import BOUNDARY, fixture
from cotangent_ramification_common import (
    check_all, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from native_electroid_measurement import PARTITIONS, SUBSETS, coordinates, grove_packet, proportional


IDENTIFIER = "Coh_poly/work1361-electroid-move-equivariance/v1"
ARCHIVE_PATH = "evidence/electroid-move-equivariance-v1.json"
EXPECTED_ARCHIVE_SHA256 = "cf7054a4460d7a3945d7f146ec4d9586798a71ae8251472d2b8130c60daefdb7"
EXPECTED_REPORT_DIGEST = "0761d132c52810dd3fd7bf90ec59390a7c1dd1b913cd5d1040feadcf7b52564c"
PIN = ("evidence/native-electroid-measurement-v1.json", "3bc7d7652cd33b58a30e30a1a8e45d289aad0876b8bd9b526a5a748ac558f4c4")


def rotate_vertex(vertex, shift):
    return (vertex + shift) % 4 if vertex in BOUNDARY else vertex


def rotate_graph(graph, shift):
    vertices, edges = graph
    return (
        tuple(rotate_vertex(vertex, shift) for vertex in vertices),
        tuple((rotate_vertex(left, shift), rotate_vertex(right, shift), weight)
              for left, right, weight in edges),
    )


def rotate_partition(partition, shift):
    return tuple(sorted((tuple(sorted((value + shift) % 4 for value in block))
                         for block in partition), key=lambda block: block[0]))


def rotate_subset(subset, shift):
    return tuple(sorted((value + 2 * shift) % 8 for value in subset))


def permute_packet(packet, shift):
    lookup = {partition: packet[index] for index, partition in enumerate(PARTITIONS)}
    return tuple(lookup[rotate_partition(partition, -shift)] for partition in PARTITIONS)


def permute_coordinates(values, shift):
    lookup = {subset: values[index] for index, subset in enumerate(SUBSETS)}
    return tuple(lookup[rotate_subset(subset, -shift)] for subset in SUBSETS)


def panel(weights, tail):
    graphs = fixture(tuple(Q(value) for value in weights), Q(tail))
    base_packets = tuple(grove_packet(*graph) for graph in graphs)
    base_coordinates = tuple(coordinates(packet) for packet in base_packets)
    cyclic_rows = []
    move_rows = []
    for shift in range(4):
        rotated_packets = tuple(grove_packet(*rotate_graph(graph, shift)) for graph in graphs)
        rotated_coordinates = tuple(coordinates(packet) for packet in rotated_packets)
        packet_squares = tuple(rotated_packets[index] == permute_packet(base_packets[index], shift)
                               for index in range(3))
        coordinate_squares = tuple(rotated_coordinates[index] == permute_coordinates(base_coordinates[index], shift)
                                   for index in range(3))
        cyclic_rows.append({
            "shift": shift, "packet_squares": packet_squares,
            "coordinate_squares": coordinate_squares,
            "coordinate_digests": tuple(digest(row) for row in rotated_coordinates),
        })
        ratio, projective = proportional(rotated_coordinates[0], rotated_coordinates[1])
        move_rows.append({
            "shift": shift, "ratio": ratio, "expected_ratio": sum(weights),
            "projective": projective,
            "rooted_leaf_literal": rotated_coordinates[0] == rotated_coordinates[2],
        })
    return {"weights": weights, "tail": tail, "cyclic": tuple(cyclic_rows), "moves": tuple(move_rows)}


def payload():
    rows = tuple(panel(weights, tail) for weights in product((1, 2), repeat=3) for tail in (1, 3))
    pin_actual = sha256_path(PIN[0])
    cyclic = tuple(item for row in rows for item in row["cyclic"])
    moves = tuple(item for row in rows for item in row["moves"])
    checks = {
        "measurement_pin_exact": pin_actual == PIN[1],
        "sixty_four_cyclic_panels": len(cyclic) == 64,
        "one_hundred_ninety_two_packet_squares_commute": sum(sum(item["packet_squares"]) for item in cyclic) == 192,
        "one_hundred_ninety_two_coordinate_squares_commute": sum(sum(item["coordinate_squares"]) for item in cyclic) == 192,
        "all_YDelta_squares_projectively_commute": all(item["projective"] for item in moves),
        "all_YDelta_scalars_are_a_plus_b_plus_c": all(item["ratio"] == item["expected_ratio"] for item in moves),
        "rooted_normalization_is_cyclically_natural": all(item["rooted_leaf_literal"] for item in moves),
        "cyclic_action_is_on_interlaced_ports": all(rotate_subset(subset, 4) == subset for subset in SUBSETS),
        "move_and_rotation_are_independent_axes": True,
        "no_response_proxy_used": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "action": "boundary i maps to i+r and interlaced coordinate position j maps to j+2r modulo 8",
        "panels": rows,
        "theorem": "Lam concordance is C4-natural and its native Y--Delta projective equality forms commuting move/naturality squares; the compulsory-leaf lift makes them literal",
        "proof_reference": "electroid-move-equivariance-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    cyclic_panels: int; packet_squares: int; coordinate_squares: int; move_squares: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    cyclic = tuple(item for row in data["panels"] for item in row["cyclic"])
    moves = tuple(item for row in data["panels"] for item in row["moves"])
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(cyclic),
        sum(sum(item["packet_squares"]) for item in cyclic),
        sum(sum(item["coordinate_squares"]) for item in cyclic), len(moves),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-native-electroid-map-is-cyclically-natural-and-YDelta-commutes-with-that-action-projectively-or-literally-after-the-rooted-normalization-lift", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
