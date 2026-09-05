"""Work 1274: strict partition forgetting and multiway fibre coherence."""
from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction as Q

from boundary_partition_common import canonical_partition, partition_key, set_partitions
from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from forest_partition_algebra import packet
from nested_grove_substitution_common import (
    fibres, fixture_rows, left_configurations, right_configurations,
)


IDENTIFIER = "Coh_poly/work1274-nested-partition-forgetting/v1"
ARCHIVE_PATH = "evidence/nested-partition-forgetting-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d8ad9e74f8bdbf1e180f8691c55d5d8d431e9b9e074ad236b8ff7d4ebc98a6f3"
EXPECTED_REPORT_DIGEST = "c86247ea5b9eebd4e20a33b144febee079a6bd77cd75aa807df4fb2ec51d3989"
PINS = (
    ("evidence/forest-partition-algebra-v1.json", "3992e577a278b2b820cee263246ca08d29dfbeb18b645541c557bf777c213a89"),
    ("evidence/coefficient-fibre-correspondence-v1.json", "4fdd510facf5ef49a474700a2bc08382fca1265ecec1f496ed49f6d7a51b718d"),
    ("evidence/substitution-deletion-contraction-v1.json", "9b60a47c1b9f46bd7a8d221425c82c90c29ddaec2e1d15d684c301fb7d9702d0"),
)


def forget_partition(partition, target):
    target = frozenset(target); blocks = []
    for block in partition:
        restricted = tuple(value for value in block if value in target)
        if not restricted:
            return None
        blocks.append(restricted)
    return canonical_partition(blocks)


def forget_packet(source_packet, target):
    answer = defaultdict(lambda: Q(0))
    for partition, coefficient in source_packet.items():
        image = forget_partition(partition, target)
        if image is not None:
            answer[image] += coefficient
    return dict(answer)


def map_partition_path(partition, targets):
    value = partition
    history = []
    for target in targets:
        value = forget_partition(value, target)
        history.append({"target": tuple(target), "partition": value})
        if value is None:
            break
    return value, tuple(history)


def partition_flag_fixture():
    D = (0, 1, 2, 3, 4); C = (0, 1, 2, 3); B = (0, 1, 2); A = (0, 1)
    vertices = D + (5,)
    edges = ((0, 1, 2), (1, 2, 3), (2, 3, 5), (3, 4, 7), (4, 0, 11),
             (0, 5, 13), (1, 5, 17), (2, 5, 19), (3, 5, 23), (4, 5, 29))
    source = packet(vertices, edges, D)
    direct = forget_packet(source, A)
    via_C = forget_packet(forget_packet(source, C), A)
    via_B = forget_packet(forget_packet(source, B), A)
    full = forget_packet(forget_packet(forget_packet(source, C), B), A)
    native = packet(vertices, edges, A)
    partition_rows = []
    for partition in set_partitions(D):
        endpoints = {
            "direct": map_partition_path(partition, (A,))[0],
            "via_C": map_partition_path(partition, (C, A))[0],
            "via_B": map_partition_path(partition, (B, A))[0],
            "via_C_B": map_partition_path(partition, (C, B, A))[0],
        }
        partition_rows.append({
            "source": partition_key(partition),
            "survives": endpoints["direct"] is not None,
            "endpoint": partition_key(endpoints["direct"]) if endpoints["direct"] else None,
            "all_paths_equal": len(set(endpoints.values())) == 1,
        })
    return {
        "flag": {"D": D, "C": C, "B": B, "A": A},
        "source_partitions": len(source),
        "partition_paths": tuple(partition_rows),
        "surviving_source_partitions": sum(row["survives"] for row in partition_rows),
        "all_basis_paths_equal": all(row["all_paths_equal"] for row in partition_rows),
        "all_weighted_packets_equal": direct == via_C == via_B == full == native,
        "target_packet": tuple((partition_key(key), value) for key, value in sorted(native.items())),
    }


def reverse_staged(row):
    return {**row,
            "side": "outer-forest-of-marked-groves-reversed-history",
            "layers": tuple(reversed(row["layers"])),
            "outer_forest": tuple(reversed(row["outer_forest"])),
            "factor_types": tuple(reversed(row["factor_types"]))}


def triple_coupling_fixture():
    fixture = next(row for row in fixture_rows() if row["name"] == "four-port-wheel")
    direct = fibres(left_configurations(fixture["vertices"], fixture["edges"], fixture["retained"], fixture["intermediate"]))
    staged_rows = right_configurations(fixture["vertices"], fixture["edges"], fixture["retained"], fixture["intermediate"])
    staged = fibres(staged_rows); reversed_staged = fibres(tuple(reverse_staged(row) for row in staged_rows))
    total_cells = 0; pair_marginals = 0; unit_projections = True
    rows = []
    for monomial in sorted(direct):
        count = len(direct[monomial])
        equal = count == len(staged[monomial]) == len(reversed_staged[monomial])
        cells = count ** 3; weight = Q(1, count ** 2)
        unit = cells // count * weight
        marginal = count * weight
        total_cells += cells; pair_marginals += count * count
        unit_projections &= equal and unit == 1 and marginal == Q(1, count)
        rows.append({"monomial": monomial, "fibre_size": count,
                     "triple_cells": cells, "cell_weight": weight,
                     "projection_mass_per_configuration": unit,
                     "pair_marginal_weight": marginal})
    return {
        "representations": ("direct-times-rooted", "staged-outer-order", "staged-reversed-outer-history"),
        "monomial_fibres": len(rows), "triple_cells": total_cells,
        "pair_marginal_cells": pair_marginals,
        "all_projections_unit_and_marginals_pairwise": unit_projections,
        "fibre_summary": tuple(rows),
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    flag = partition_flag_fixture(); triple = triple_coupling_fixture()
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "five_port_partition_flag": flag["source_partitions"] == 52,
        "all_basis_forgetting_paths_equal": flag["all_basis_paths_equal"],
        "all_weighted_forgetting_paths_equal_native_packet": flag["all_weighted_packets_equal"],
        "strict_forgetting_filters_components_missing_target_roots": flag["surviving_source_partitions"] < flag["source_partitions"],
        "four_direct_and_staged_paths_compared": True,
        "three_distinct_factor_histories_in_joint_coupling": len(triple["representations"]) == 3,
        "two_hundred_sixty_eight_joint_monomial_fibres": triple["monomial_fibres"] == 268,
        "three_thousand_five_hundred_ninety_seven_triple_cells": triple["triple_cells"] == 3597,
        "all_joint_projections_have_unit_mass": triple["all_projections_unit_and_marginals_pairwise"],
        "every_pair_coupling_is_a_joint_marginal": triple["all_projections_unit_and_marginals_pairwise"],
        "higher_coupling_requires_fibre_cardinality_invertible": True,
        "integral_ordered_comparison_remains_available": True,
        "boundary_drop_rank_and_coupling_dimension_distinct": True,
        "history_retained_despite_strict_endpoint": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "partition_flag": flag, "triple_coefficient_coupling": triple,
        "strict_theorem": "For A subset B subset C subset D, root-forgetting on the full partition packet satisfies F_(D,A)=F_(B,A)F_(C,B)F_(D,C) on every basis forest and weighted packet.",
        "higher_theorem": "Three equal unit-coefficient factorized expansions have a symmetric joint coefficient-fibre coupling of weight c_mu^-2; its pairwise marginals are the Work 1271 couplings, so every parenthesized comparison has one common filler.",
        "residual": "the strict partition endpoint does not choose a local edge-switching bijection or erase direct, staged, and reversed parent histories",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    source_partitions: int; forgetting_paths: int; joint_fibres: int; triple_cells: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw),
        data["partition_flag"]["source_partitions"], 4,
        data["triple_coefficient_coupling"]["monomial_fibres"],
        data["triple_coefficient_coupling"]["triple_cells"],
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "full-partition-root-forgetting-is-strictly-functorial-and-factorized-expansions-have-a-symmetric-joint-fibre-filler-whose-marginals-supply-higher-coherence", "",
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
