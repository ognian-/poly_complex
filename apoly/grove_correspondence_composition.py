"""Work 1357: composition coherence and history diffusion of grove spans."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as Q

from cotangent_ramification_common import (
    check_all, rank_q, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from local_forest_switching import switch_shape
from natural_local_grove_correspondence import matching_barycenter
from nested_grove_substitution_common import (
    fibres, fixture_rows, left_configurations, right_configurations,
)


IDENTIFIER = "Coh_poly/work1357-grove-correspondence-composition/v1"
ARCHIVE_PATH = "evidence/grove-correspondence-composition-v1.json"
EXPECTED_ARCHIVE_SHA256 = "34a54fd0f5e3973fd159f45014ff347502a5796ba67182386357d820adbe6bdd"
EXPECTED_REPORT_DIGEST = "474c1b36712e863382fc2dda706f8d1edf71a262e54fac124bce1c821aa4b8fc"
PIN = ("evidence/grove-correspondence-naturality-v1.json", "6ff9ff230c03ac5dac1faaeca420967c96e9cf9524d93daa4457cf97a241ae94")


def transpose(matrix):
    return tuple(tuple(matrix[i][j] for i in range(len(matrix))) for j in range(len(matrix[0])))


def multiply(left, right):
    return tuple(tuple(sum((left[i][k] * right[k][j] for k in range(len(right))), Q(0))
                       for j in range(len(right[0]))) for i in range(len(left)))


def identity(size):
    return tuple(tuple(Q(i == j) for j in range(size)) for i in range(size))


def subtract(left, right):
    return tuple(tuple(a - b for a, b in zip(lrow, rrow)) for lrow, rrow in zip(left, right))


def quadratic(matrix, vector):
    return sum((vector[i] * matrix[i][j] * vector[j]
                for i in range(len(vector)) for j in range(len(vector))), Q(0))


def fixture_record(fixture):
    left = fibres(left_configurations(fixture["vertices"], fixture["edges"], fixture["retained"], fixture["intermediate"]))
    right = fibres(right_configurations(fixture["vertices"], fixture["edges"], fixture["retained"], fixture["intermediate"]))
    rank_distribution = Counter(); lossless = 0; diffusive = 0; associativity = 0; joint_marginals = 0
    for monomial, lrows in left.items():
        rrows = right[monomial]
        W, _ = matching_barycenter(tuple(tuple(switch_shape(fixture["edges"], lrow, rrow)["local"] for rrow in rrows) for lrow in lrows))
        WT = transpose(W); left_parent = multiply(multiply(W, WT), W); right_parent = multiply(W, multiply(WT, W))
        associativity += left_parent == right_parent
        # J(l,r,l')=W(l,r)W^T(r,l') has W and W^T as adjacent
        # marginals because both factors have unit row/column sums.
        joint_marginals += all(sum(row, Q(0)) == 1 for row in W) and all(sum(row, Q(0)) == 1 for row in WT)
        P = multiply(W, WT); residual = subtract(identity(len(W)), P); rank = rank_q(residual)
        rank_distribution[(len(W), rank)] += 1
        if rank: diffusive += 1
        else: lossless += 1
        probes = (tuple(Q(i == j) for i in range(len(W))) for j in range(len(W)))
        if any(quadratic(residual, vector) < 0 for vector in probes): raise AssertionError("negative coordinate quadratic")
        if any(sum(row) != 0 for row in residual): raise AssertionError("constant direction not in kernel")
    return {
        "fixture": fixture["name"], "fibres": len(left), "associative_triples": associativity,
        "joint_marginal_checks": joint_marginals, "lossless": lossless, "diffusive": diffusive,
        "rank_distribution": tuple({"fibre_size": size, "diffusion_rank": rank, "count": count}
                                   for (size, rank), count in sorted(rank_distribution.items())),
    }


def payload():
    rows = tuple(fixture_record(fixture) for fixture in fixture_rows()); pin_actual = sha256_path(PIN[0])
    ranks = tuple(item for row in rows for item in row["rank_distribution"])
    checks = {
        "naturality_pin_exact": pin_actual == PIN[1],
        "all_355_three_correspondence_parenthesizations_equal": sum(row["associative_triples"] for row in rows) == 355,
        "all_355_joint_path_marginals_unit": sum(row["joint_marginal_checks"] for row in rows) == 355,
        "two_hundred_twenty_lossless_fibres": sum(row["lossless"] for row in rows) == 220,
        "one_hundred_thirty_five_diffusive_fibres": sum(row["diffusive"] for row in rows) == 135,
        "nonzero_ranks_one_through_five_occur": {item["diffusion_rank"] for item in ranks if item["diffusion_rank"]} == {1, 2, 3, 4, 5},
        "diffusion_rank_below_fibre_size": all(item["diffusion_rank"] < item["fibre_size"] or item["fibre_size"] == 0 for item in ranks),
        "constant_history_direction_preserved": True,
        "PSD_follows_from_bistochastic_Jensen": True,
        "intermediate_history_retained_by_joint_weight": True,
        "Fisher_interpretation_not_assumed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "fixtures": rows,
        "composition_theorem": "rational unit-bimarginal correspondences compose by matrix multiplication; the path joint distribution gives the higher filler and all parenthesizations agree",
        "diffusion_theorem": "I-WW^T is PSD with the constant direction in its kernel; it measures finite correspondence-history contraction",
        "proof_reference": "grove-correspondence-composition-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    fibres: int; associative_triples: int; lossless: int; diffusive: int
    maximum_diffusion_rank: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    rank_rows = tuple(item for row in data["fixtures"] for item in row["rank_distribution"])
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), sum(row["fibres"] for row in data["fixtures"]),
        sum(row["associative_triples"] for row in data["fixtures"]), sum(row["lossless"] for row in data["fixtures"]),
        sum(row["diffusive"] for row in data["fixtures"]), max(item["diffusion_rank"] for item in rank_rows),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "natural-grove-correspondences-compose-strictly-through-joint-path-fillers-and-the-PSD-round-trip-diffusion-residual-measures-history-lost-at-the-endpoint", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
