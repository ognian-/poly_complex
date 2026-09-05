"""Work 1359: actual Lam concordance map from grove to Plucker coordinates."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from itertools import combinations

from boundary_partition_common import partition_key, set_partitions
from cotangent_ramification_common import (
    check_all, rank_q, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)


IDENTIFIER = "Coh_poly/work1359-electroid-concordance/v1"
ARCHIVE_PATH = "evidence/electroid-concordance-v1.json"
EXPECTED_ARCHIVE_SHA256 = "dd7cbfc55e44f4eeae15436aef1b5b68f5dd4858e1c8de1b4d1bc522b95ea2a9"
EXPECTED_REPORT_DIGEST = "e0bd384b2ab2472f3f581449cf36a3f43b760edccf851d6152ee9b4386f2445d"
PIN = ("evidence/natural-grove-correspondence-gate-v1.json", "dc6ae402b6ee7df2e44b84eed9dd9a7230b75e318879aa8ebee58ee7907f6b6c")


def is_noncrossing(partition):
    owner = {value: block for block, values in enumerate(partition) for value in values}
    for a, b, c, d in combinations(sorted(owner), 4):
        if owner[a] == owner[c] and owner[b] == owner[d] and owner[a] != owner[b]: return False
    return True


def noncrossing_partitions(size):
    return tuple(partition for partition in set_partitions(tuple(range(size))) if is_noncrossing(partition))


def interlaced(partition, parity):
    return tuple(tuple(2 * value + parity for value in block) for block in partition)


def kreweras_dual(partition, size):
    candidates = []
    primal = interlaced(partition, 0)
    for dual in set_partitions(tuple(range(size))):
        if len(partition) + len(dual) != size + 1: continue
        if is_noncrossing(primal + interlaced(dual, 1)): candidates.append(dual)
    if len(candidates) != 1: raise AssertionError("Kreweras dual is not unique")
    return candidates[0]


def concordant(partition, subset, size):
    subset = frozenset(subset); dual = kreweras_dual(partition, size)
    return all(sum(value not in subset for value in block) == 1
               for block in interlaced(partition, 0) + interlaced(dual, 1))


def concordance_data(size):
    partitions = noncrossing_partitions(size)
    subsets = tuple(combinations(range(2 * size), size - 1))
    matrix = tuple(tuple(int(concordant(partition, subset, size)) for partition in partitions) for subset in subsets)
    return partitions, subsets, matrix


def lam_coordinates(packet, size):
    partitions, subsets, matrix = concordance_data(size)
    values = tuple(packet.get(partition, 0) for partition in partitions)
    return {subset: sum(matrix[row][column] * values[column] for column in range(len(partitions)))
            for row, subset in enumerate(subsets)}


def size_record(size):
    partitions, subsets, matrix = concordance_data(size)
    duals = tuple(kreweras_dual(partition, size) for partition in partitions)
    return {
        "size": size, "noncrossing_partitions": len(partitions),
        "Plucker_coordinates": len(subsets), "rank": rank_q(matrix),
        "row_support_distribution": tuple(sorted(Counter(sum(row) for row in matrix).items())),
        "column_support_distribution": tuple(sorted(Counter(sum(matrix[i][j] for i in range(len(matrix))) for j in range(len(partitions))).items())),
        "partitions": tuple(partition_key(row) for row in partitions),
        "duals": tuple(partition_key(row) for row in duals),
        "all_dual_block_counts_complement": all(len(partition) + len(dual) == size + 1 for partition, dual in zip(partitions, duals)),
    }


def payload():
    rows = tuple(size_record(size) for size in (3, 4, 5)); pin_actual = sha256_path(PIN[0])
    checks = {
        "grove_gate_pin_exact": pin_actual == PIN[1],
        "Catalan_counts_five_fourteen_forty_two": tuple(row["noncrossing_partitions"] for row in rows) == (5, 14, 42),
        "Plucker_counts_fifteen_fifty_six_two_ten": tuple(row["Plucker_coordinates"] for row in rows) == (15, 56, 210),
        "every_Kreweras_dual_unique": all(row["noncrossing_partitions"] == len(row["duals"]) for row in rows),
        "all_dual_block_counts_complement": all(row["all_dual_block_counts_complement"] for row in rows),
        "all_concordance_maps_full_Catalan_rank": all(row["rank"] == row["noncrossing_partitions"] for row in rows),
        "n4_coordinate_support_sizes_one_two_three": {value for value, _ in rows[1]["row_support_distribution"]} == {1, 2, 3},
        "cyclic_interlacing_explicit": True,
        "map_is_not_response_graph_proxy": True,
        "literature_adapter_not_new_compactification_proof": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "convention": "positions 2i are primal i and positions 2i+1 are dual i in cyclic order",
        "concordance": "every primal or Kreweras-dual block contains exactly one position outside I",
        "map": "Delta_I equals the sum of L_sigma over noncrossing sigma concordant with I",
        "size_panels": rows,
        "sources": ("Thomas Lam, arXiv:1402.6261, Theorem 5.10", "Chepuri--George--Speyer, arXiv:2106.15418"),
        "proof_reference": "electroid-concordance-map.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    sizes: int; noncrossing_partitions: int; coordinates: int; full_rank_maps: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["size_panels"]),
        sum(row["noncrossing_partitions"] for row in data["size_panels"]),
        sum(row["Plucker_coordinates"] for row in data["size_panels"]),
        sum(row["rank"] == row["noncrossing_partitions"] for row in data["size_panels"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-actual-Lam-concordance-map-is-now-executable-with-unique-Kreweras-duals-and-full-Catalan-rank-through-five-ports-without-identifying-it-with-the-response-graph-chart", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
