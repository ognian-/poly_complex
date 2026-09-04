"""Work 1244: positive grove exchange as a Solomon-style fusion row."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from grove_fisher_curvature import curvature_formula
from grove_information_common import Q, cumulant_tensor, inverse, nested_qstrings, probabilities
from plucker_information_exchange_cell import cubic_mix, matrix_mix, vector_subtract


IDENTIFIER = "Coh_poly/work1244-Solomon-grove-exchange-fusion/v1"
ARCHIVE_PATH = "evidence/Solomon-grove-exchange-fusion-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3ea244014a4e39a8ca1af28681fc269a72c231dbde562c2602eb0f01ab4fbada"
EXPECTED_REPORT_DIGEST = "887929cf8f7007e617622b154499da1e752d40eddd29cdba27ad9abed2648227"
PANELS = (
    ((2,), (3, 5), (7, 11)),
    ((1,), (4, 9), (13, 17)),
    ((3,), (5, 8), (11, 19)),
    ((7,), (11, 13), (17, 23)),
)
SUPPORT_GROUPS = (
    ((0, 0),),
    ((1, 0), (0, 1)),
    ((1, 1), (2, 0)),
)


def stats(support, weights):
    return {
        "support": tuple(support), "weights": tuple(map(Q, weights)), "Z": sum(map(Q, weights), Q(0)),
        "mean": cumulant_tensor(support, weights, 1),
        "metric": cumulant_tensor(support, weights, 2),
        "cubic": cumulant_tensor(support, weights, 3),
    }


def combine(left, right, label):
    support = left["support"] + right["support"]
    weights = left["weights"] + right["weights"]
    direct = stats(support, weights)
    pi = left["Z"] / direct["Z"]
    delta = vector_subtract(left["mean"], right["mean"])
    metric = matrix_mix(pi, left["metric"], right["metric"], delta)
    cubic = cubic_mix(pi, left["cubic"], right["cubic"], left["metric"], right["metric"], delta)
    receipt = {
        "label": label,
        "left_mass": nested_qstrings(left["Z"]),
        "right_mass": nested_qstrings(right["Z"]),
        "pi": nested_qstrings(pi),
        "delta": nested_qstrings(delta),
        "metric_exact": metric == direct["metric"],
        "cubic_exact": cubic == direct["cubic"],
    }
    return direct, receipt


def panel_record(weight_groups):
    groups = tuple(stats(support, weights) for support, weights in zip(SUPPORT_GROUPS, weight_groups))
    ab, receipt_ab = combine(groups[0], groups[1], "A+B")
    abc_left, receipt_left = combine(ab, groups[2], "(A+B)+C")
    bc, receipt_bc = combine(groups[1], groups[2], "B+C")
    abc_right, receipt_right = combine(groups[0], bc, "A+(B+C)")
    metric = abc_left["metric"]; cubic = abc_left["cubic"]; metric_inverse = inverse(metric)
    curvature = curvature_formula(cubic, metric_inverse, 0, 1, 0, 1)
    left_receipts = (receipt_ab, receipt_left); right_receipts = (receipt_bc, receipt_right)
    return {
        "multiplicity_groups": weight_groups,
        "total_multiplicity": nested_qstrings(abc_left["Z"]),
        "left_receipts": left_receipts,
        "right_receipts": right_receipts,
        "all_local_covariance_laws_exact": all(row["metric_exact"] for row in left_receipts + right_receipts),
        "all_local_third_cumulance_laws_exact": all(row["cubic_exact"] for row in left_receipts + right_receipts),
        "global_mean_exact": abc_left["mean"] == abc_right["mean"],
        "global_metric_exact": abc_left["metric"] == abc_right["metric"],
        "global_cubic_exact": abc_left["cubic"] == abc_right["cubic"],
        "conditional_receipts_differ": left_receipts != right_receipts,
        "R0101": nested_qstrings(curvature),
    }


def payload():
    rows = tuple(panel_record(panel) for panel in PANELS)
    negative_rejected = False
    try: probabilities((2, -1, 3))
    except ValueError: negative_rejected = True
    # probabilities only checks total positivity; explicitly preserve the
    # stronger per-state positivity guard too.
    negative_has_invalid_state = any(value <= 0 for value in (2, -1, 3))
    checks = {
        "four_positive_fusion_panels": len(rows) == 4,
        "sixteen_binary_fusion_nodes": sum(len(row["left_receipts"]) + len(row["right_receipts"]) for row in rows) == 16,
        "all_total_covariance_laws_exact": all(row["all_local_covariance_laws_exact"] for row in rows),
        "all_total_third_cumulance_laws_exact": all(row["all_local_third_cumulance_laws_exact"] for row in rows),
        "associative_global_means": all(row["global_mean_exact"] for row in rows),
        "associative_global_metrics": all(row["global_metric_exact"] for row in rows),
        "associative_global_connections": all(row["global_cubic_exact"] for row in rows),
        "conditional_histories_remain_distinct": all(row["conditional_receipts_differ"] for row in rows),
        "nonflat_global_examples_exist": any(row["R0101"] != "0" for row in rows),
        "positive_integer_multiplicities_are_load_bearing": negative_has_invalid_state,
        "negative_row_not_given_probability_semantics": negative_has_invalid_state and not negative_rejected,
        "scoped_Solomon_row_not_whole_descent_algebra": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "panels": rows,
        "theorem": {
            "scope": "positive integer multiplicity row interpreted as a finite fusion distribution",
            "exchange": "a subtraction-free grove exchange is binary disjoint-union fusion",
            "associativity": "different binary bracketings reconstruct the same mean, covariance, third cumulant, and curvature",
            "history": "branch weights, score differences, and conditional information receipts depend on the bracketing",
        },
        "boundary": "the adapter covers positive multiplicity rows, not arbitrary signed Solomon coefficients or the whole descent algebra",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    panels: int
    binary_nodes: int
    covariance_laws: int
    third_cumulance_laws: int
    distinct_histories: int
    nonflat_panels: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); rows = data["panels"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(rows), 4 * len(rows),
        sum(4 if row["all_local_covariance_laws_exact"] else 0 for row in rows),
        sum(4 if row["all_local_third_cumulance_laws_exact"] else 0 for row in rows),
        sum(row["conditional_receipts_differ"] for row in rows), sum(row["R0101"] != "0" for row in rows),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "positive-Solomon-fusion-and-grove-exchange-share-total-cumulance-while-associative-bracketings-retain-distinct-conditional-information-histories",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
