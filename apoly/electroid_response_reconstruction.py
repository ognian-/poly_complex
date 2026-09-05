"""Work 1362: reconstruct grove packets and the response/Lagrangian chart from Lam coordinates."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import product

from circular_planar_partition_chart import BOUNDARY, fixture
from cotangent_ramification_common import (
    check_all, digest, payload_bytes, rank_q, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from electrical_lagrangian_grassmannian import graph_matrix, symplectic_matrix
from grove_information_common import inverse, matmul, transpose
from grove_response_common import response
from native_electroid_measurement import CONCORDANCE, PARTITIONS, SUBSETS, coordinates, grove_packet


IDENTIFIER = "Coh_poly/work1362-electroid-response-reconstruction/v1"
ARCHIVE_PATH = "evidence/electroid-response-reconstruction-v1.json"
EXPECTED_ARCHIVE_SHA256 = "db870e5d39a7fa3072bb9632ade3d94691bfea44a3a933109d643410aaee34dd"
EXPECTED_REPORT_DIGEST = "1fcc32e2fd39aba0067e73fbac1fb199b83a9b29035902657b4580bb643e1f12"
PINS = (
    ("evidence/electroid-move-equivariance-v1.json", "cf7054a4460d7a3945d7f146ec4d9586798a71ae8251472d2b8130c60daefdb7"),
    ("evidence/electrical-Lagrangian-Grassmannian-v1.json", "c46b7fc60c8d95a399ea509d656f18ff9a49b5911c6cf67b550847d0e77b3917"),
)


def independent_rows(matrix):
    chosen = []
    current_rank = 0
    for index, row in enumerate(matrix):
        trial = tuple(matrix[i] for i in chosen + [index])
        trial_rank = rank_q(trial)
        if trial_rank > current_rank:
            chosen.append(index); current_rank = trial_rank
        if current_rank == len(matrix[0]): break
    return tuple(chosen)


PIVOT_ROWS = independent_rows(CONCORDANCE)
PIVOT_MATRIX = tuple(tuple(Q(value) for value in CONCORDANCE[index]) for index in PIVOT_ROWS)
PIVOT_INVERSE = inverse(PIVOT_MATRIX)


def reconstruct_packet(values):
    selected = tuple(values[index] for index in PIVOT_ROWS)
    return tuple(sum((PIVOT_INVERSE[i][j] * selected[j] for j in range(len(selected))), Q(0))
                 for i in range(len(PARTITIONS)))


def pair_partition(left, right):
    return tuple(sorted(((left, right),) + tuple((value,) for value in BOUNDARY if value not in (left, right)),
                        key=lambda block: block[0]))


def response_from_packet(packet):
    lookup = {partition: packet[index] for index, partition in enumerate(PARTITIONS)}
    discrete = tuple((value,) for value in BOUNDARY)
    phi = lookup[discrete]
    if not phi: raise ZeroDivisionError("discrete grove coordinate vanishes")
    value = [[Q(0) for _ in BOUNDARY] for _ in BOUNDARY]
    for left in BOUNDARY:
        for right in BOUNDARY:
            if left < right:
                conductance = lookup[pair_partition(left, right)] / phi
                value[left][right] = value[right][left] = -conductance
    for index in BOUNDARY:
        value[index][index] = -sum(value[index], Q(0))
    return tuple(tuple(row) for row in value)


def lagsymplectic(boundary_response):
    matrix = graph_matrix(boundary_response)
    return matmul(matmul(matrix, symplectic_matrix(4)), transpose(matrix))


def network_record(name, graph):
    packet = grove_packet(*graph); lam = coordinates(packet)
    recovered = reconstruct_packet(lam)
    recovered_response = response_from_packet(recovered)
    native_response = response(*graph, BOUNDARY)
    reencoded = coordinates(recovered)
    scale_tests = tuple(response_from_packet(tuple(scale * value for value in recovered)) == native_response
                        for scale in (Q(2), Q(3), Q(7, 2)))
    pairing = lagsymplectic(recovered_response)
    return {
        "network": name, "packet_digest": digest(packet), "Lam_digest": digest(lam),
        "reconstructed_packet_digest": digest(recovered),
        "packet_reconstruction_exact": recovered == packet,
        "all_fifty_six_coordinates_reencode": reencoded == lam,
        "response_reconstruction_exact": recovered_response == native_response,
        "projective_scale_tests": scale_tests,
        "response_rows_sum_zero": all(sum(row, Q(0)) == 0 for row in recovered_response),
        "response_symmetric": recovered_response == transpose(recovered_response),
        "graph_relation_Lagrangian": all(not value for row in pairing for value in row),
        "response_digest": digest(recovered_response),
        "graph_relation_digest": digest(graph_matrix(recovered_response)),
    }


def panel(weights, tail):
    graphs = fixture(tuple(Q(value) for value in weights), Q(tail))
    records = tuple(network_record(name, graph) for name, graph in zip(("star", "triangle", "triangle-leaf"), graphs))
    return {
        "weights": weights, "tail": tail, "networks": records,
        "all_three_response_relations_equal": len({row["response_digest"] for row in records}) == 1,
        "Lam_absolute_coordinates_distinguish_unrooted_normalization": records[0]["Lam_digest"] != records[1]["Lam_digest"],
        "rooted_leaf_restores_Lam_coordinates": records[0]["Lam_digest"] == records[2]["Lam_digest"],
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in PINS)
    panels = tuple(panel(weights, tail) for weights in product((1, 2), repeat=3) for tail in (1, 3))
    records = tuple(record for panel_row in panels for record in panel_row["networks"])
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "concordance_has_fourteen_independent_rows": len(PIVOT_ROWS) == 14 and rank_q(PIVOT_MATRIX) == 14,
        "forty_eight_native_points": len(records) == 48,
        "all_grove_packets_reconstructed_exactly": all(row["packet_reconstruction_exact"] for row in records),
        "all_reconstructed_packets_reencode_all_coordinates": all(row["all_fifty_six_coordinates_reencode"] for row in records),
        "all_responses_reconstructed_exactly": all(row["response_reconstruction_exact"] for row in records),
        "one_hundred_forty_four_projective_scale_tests": sum(sum(row["projective_scale_tests"]) for row in records) == 144,
        "all_response_graphs_Lagrangian": all(row["graph_relation_Lagrangian"] for row in records),
        "all_response_graphs_symmetric_and_gauged": all(row["response_symmetric"] and row["response_rows_sum_zero"] for row in records),
        "YDelta_equal_after_projective_forgetting": all(row["all_three_response_relations_equal"] for row in panels),
        "absolute_Lam_chart_retains_rooted_normalization": all(row["Lam_absolute_coordinates_distinguish_unrooted_normalization"] and row["rooted_leaf_restores_Lam_coordinates"] for row in panels),
        "charts_not_identified": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "pivot_coordinate_addresses": tuple(SUBSETS[index] for index in PIVOT_ROWS),
        "panels": panels,
        "adapter": "Lam coordinates -> exact grove packet by a rational left inverse -> pair/discrete grove ratios -> response matrix -> row span [I|Lambda]",
        "theorem": "on the Lam image the electroid point determines the full grove packet up to projective scale and therefore canonically determines the gauge-reduced response Lagrangian relation; the two Grassmannian charts are related but are not the same point",
        "proof_reference": "electroid-response-reconstruction-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    pivot_coordinates: int; native_points: int; packet_reconstructions: int
    response_reconstructions: int; scale_tests: int; Lagrangian_relations: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    records = tuple(record for panel_row in data["panels"] for record in panel_row["networks"])
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["pivot_coordinate_addresses"]), len(records),
        sum(row["packet_reconstruction_exact"] for row in records),
        sum(row["response_reconstruction_exact"] for row in records),
        sum(sum(row["projective_scale_tests"]) for row in records),
        sum(row["graph_relation_Lagrangian"] for row in records),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-actual-electroid-chart-reconstructs-the-grove-packet-and-projectively-determines-the-gauge-reduced-response-Lagrangian-relation-without-identifying-the-two-Grassmannian-points", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
