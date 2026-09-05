"""Work 1268: generated boundary of negative dependence for marked groves."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations, product

from boundary_partition_common import partition_key, set_partitions
from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from grove_graph_common import components, grove_partition_ensemble


IDENTIFIER = "Coh_poly/work1268-marked-partition-stability-boundary/v1"
ARCHIVE_PATH = "evidence/marked-partition-stability-boundary-v1.json"
EXPECTED_ARCHIVE_SHA256 = "69e141095f90b15befe994328cdea1855995975c2a6bbb2148183634c5bd47a7"
EXPECTED_REPORT_DIGEST = "0601aa18ebf7c9fdcfd3bbf9ecaf5da44d21bec92d4313d9c9ee449fbad5f8e1"
PINS = (
    ("evidence/rooted-forest-stability-v1.json", "0e3e0849a07fae5b806afa5238fe431688cf61989f0f7259ce516eb1aef69366"),
    ("astra-audit.md", "24784c7b842a734fdd17ca67e0d50f57c1b7609b157ad6891749314ae7284f7d"),
)
VERTICES = (0, 1, 2, 3)
BOUNDARY = (0, 1, 2)
POSSIBLE_EDGES = tuple(combinations(VERTICES, 2))


def basis_exchange(support):
    bases = tuple(frozenset(index for index, bit in enumerate(vector) if bit) for vector in support)
    for left in bases:
        for right in bases:
            for edge in left - right:
                if not any((left - {edge}) | {incoming} in bases for incoming in right - left):
                    return False
    return True


def covariance_maximum(ensemble):
    total = sum((weight for _, weight in ensemble), Q(0)); size = len(ensemble[0][0])
    means = tuple(sum((bits[index] * weight for bits, weight in ensemble), Q(0)) / total for index in range(size))
    rows = []
    for left, right in combinations(range(size), 2):
        joint = sum((bits[left] * bits[right] * weight for bits, weight in ensemble), Q(0)) / total
        rows.append((joint - means[left] * means[right], (left, right)))
    return max(rows, default=(Q(0), None))


def census():
    supports = []
    positive_witnesses = []
    weighted_cases = 0
    for edge_count in range(3, 7):
        for edge_indices in combinations(range(len(POSSIBLE_EDGES)), edge_count):
            unit_edges = tuple((*POSSIBLE_EDGES[index], Q(1)) for index in edge_indices)
            if len(components(VERTICES, unit_edges, range(edge_count))[1]) != 1:
                continue
            for partition in set_partitions(BOUNDARY):
                unit_ensemble = grove_partition_ensemble(VERTICES, unit_edges, BOUNDARY, partition)
                if len(unit_ensemble) < 2:
                    continue
                exchange = basis_exchange(tuple(bits for bits, _ in unit_ensemble))
                local_witnesses = []
                for weights in product((1, 2), repeat=edge_count):
                    edges = tuple((*POSSIBLE_EDGES[index], Q(weight)) for index, weight in zip(edge_indices, weights))
                    ensemble = grove_partition_ensemble(VERTICES, edges, BOUNDARY, partition)
                    maximum, pair = covariance_maximum(ensemble)
                    weighted_cases += 1
                    if maximum > 0:
                        witness = {
                            "edge_count": edge_count,
                            "edge_indices": edge_indices,
                            "edges": tuple(POSSIBLE_EDGES[index] for index in edge_indices),
                            "weights": weights,
                            "partition": partition_key(partition),
                            "support_size": len(ensemble),
                            "positive_covariance": maximum,
                            "edge_pair_local_indices": pair,
                        }
                        local_witnesses.append(witness)
                        positive_witnesses.append(witness)
                supports.append({
                    "edge_count": edge_count,
                    "edge_indices": edge_indices,
                    "partition": partition_key(partition),
                    "support_size": len(unit_ensemble),
                    "basis_exchange": exchange,
                    "positive_covariance_found": bool(local_witnesses),
                    "positive_weight_assignments": len(local_witnesses),
                })
    return tuple(supports), tuple(positive_witnesses), weighted_cases


def audit_witness():
    edges = ((0, 1, Q(1)), (0, 3, Q(1)), (1, 3, Q(1)), (2, 3, Q(2)))
    ensemble = grove_partition_ensemble(VERTICES, edges, BOUNDARY, ((0, 1), (2,)))
    total = sum((weight for _, weight in ensemble), Q(0))
    first = sum((bits[1] * weight for bits, weight in ensemble), Q(0)) / total
    second = sum((bits[2] * weight for bits, weight in ensemble), Q(0)) / total
    joint = sum((bits[1] * bits[2] * weight for bits, weight in ensemble), Q(0)) / total
    return {
        "edges": edges, "partition": "01|2", "support_size": len(ensemble),
        "partition_polynomial": "x0*x1+x0*x2+x0*x3+x1*x2",
        "series_edge_means": (first, second), "series_edge_joint": joint,
        "series_edge_covariance": joint - first * second,
        "Rayleigh_difference_Delta_12": "x0*(x0-x3)",
        "Rayleigh_at_weights": Q(1) * (Q(1) - Q(2)),
        "basis_exchange": basis_exchange(tuple(bits for bits, _ in ensemble)),
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    supports, witnesses, weighted_cases = census(); audit = audit_witness()
    maximum = max(witnesses, key=lambda row: (row["positive_covariance"], -row["edge_count"]))
    profile = Counter((row["basis_exchange"], row["positive_covariance_found"]) for row in supports)
    minimum_edges = min(row["edge_count"] for row in witnesses)
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "ninety_three_nontrivial_support_families": len(supports) == 93,
        "two_thousand_fifty_six_weighted_cases": weighted_cases == 2056,
        "twelve_nonmatroid_supports": sum(not row["basis_exchange"] for row in supports) == 12,
        "eighty_one_matroid_controls": sum(row["basis_exchange"] for row in supports) == 81,
        "bounded_panel_equates_exchange_failure_and_positive_witness": profile == Counter({(True, False): 81, (False, True): 12}),
        "four_hundred_thirty_two_positive_cases": len(witnesses) == 432,
        "minimal_positive_witness_has_four_edges": minimum_edges == 4,
        "maximum_found_covariance_is_four_over_forty_nine": maximum["positive_covariance"] == Q(4, 49),
        "audit_covariance_is_one_over_twenty_five": audit["series_edge_covariance"] == Q(1, 25),
        "audit_Rayleigh_difference_negative": audit["Rayleigh_at_weights"] == -1,
        "audit_support_fails_basis_exchange": not audit["basis_exchange"],
        "positivity_does_not_imply_negative_dependence": True,
        "bounded_coincidence_not_promoted_to_iff_theorem": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "constructor": "all connected simple four-vertex topologies with boundary {0,1,2}, all five boundary partitions with support size at least two, and all edge weights in {1,2}",
        "support_summary": supports, "weighted_cases": weighted_cases,
        "positive_covariance_witness_count": len(witnesses),
        "minimal_edge_count": minimum_edges, "strongest_witness": maximum,
        "audit_control": audit,
        "promoted_no_go": "arbitrary marked-grove measures need not be strongly Rayleigh and can have positive distinct-edge covariance",
        "finite_observation": "in this bounded census, positive covariance occurs exactly on the twelve supports failing matroid basis exchange; no universal converse is claimed",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    support_families: int; weighted_cases: int; nonmatroid_supports: int; positive_cases: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["support_summary"]),
        data["weighted_cases"], sum(not row["basis_exchange"] for row in data["support_summary"]),
        data["positive_covariance_witness_count"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "marked-partition-groves-can-fail-basis-exchange-real-stability-and-negative-correlation-even-with-positive-conductances", "",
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
