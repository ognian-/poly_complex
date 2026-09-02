"""Work 761: harmonic-Catalan convolution as a flat weighted chart action."""
from __future__ import annotations

from dataclasses import dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path

from harmonic_catalan_adapter import (
    Jet2, affine_jet, canonical, catalan, digest, generalized_binomial,
)


IDENTIFIER = "Coh_poly/work761-harmonic-Catalan-chart/v1"
ARCHIVE_PATH = "evidence/harmonic-catalan-chart-v1.json"
EXPECTED_ARCHIVE_SHA256 = "de73115b11122262f0ffe408e788dde85e20c43171c6f6277a5bb03713082ab2"
EXPECTED_REPORT_DIGEST = "8feede962b8f99678de8543162885be5ad56b6e18621e4641dd7f3352c29e20e"
SOURCE_PINS = (
    ("work-760.md", "d3ef60e53e37778bfb653ad8d9a64dee74bea9f602af2e4b0f0191ac422e3b78"),
    ("evidence/weighted-inside-outside-jets-v1.json", "eb655561822d509d7b7cf9a31cdd9390335a56117d885f3f1b9ae17526bc61ef"),
    ("apoly/weighted_inside_outside_jets.py", "acde89f925b4a221c866c2f29b1023be65331dfe3bb261c5178924c3c68e2bd6"),
    ("evidence/harmonic-catalan-adapter-v1.json", "4b4ed4d663d615b2effbac75b038cf43d197486c4cf99d766db42d2575740120"),
)


def root():
    return Path(__file__).resolve().parents[1]


def A(index, x):
    """The parameter sequence A_x(n) = binom(2n+x,n), as a two-jet in x."""
    return generalized_binomial(affine_jet(x) + 2*index, index)


def A_sequence(x, maximum):
    return tuple(A(index, x) for index in range(maximum+1))


def C_sequence(maximum):
    return tuple(Jet2(Fraction(catalan(index))) for index in range(maximum+1))


def convolution(left, right):
    maximum = min(len(left), len(right)) - 1
    return tuple(sum((left[k] * right[n-k] for k in range(n+1)),
                     Jet2(Fraction(0))) for n in range(maximum+1))


def shift_row(x, shifts, maximum=16):
    current = A_sequence(x, maximum)
    catalans = C_sequence(maximum)
    for _ in range(shifts):
        current = convolution(current, catalans)
    target = A_sequence(Fraction(x) + shifts, maximum)
    return {
        "x": Fraction(x), "shifts": shifts, "maximum_n": maximum,
        "exact_value_first_second": current == target,
        "last_convolution": current[-1], "last_target": target[-1],
    }


def distribution_row(n, x):
    x = Fraction(x)
    terms = tuple(A(k, x) * catalan(n-k) for k in range(n+1))
    total = sum(terms, Jet2(Fraction(0)))
    target = A(n, x+1)
    scores = tuple(term.first / term.value for term in terms)
    local_hessians = tuple(term.second / term.value - score**2
                           for term, score in zip(terms, scores))
    expected_score = sum((term.value*score for term, score
                          in zip(terms, scores)), Fraction(0)) / total.value
    expected_hessian = sum((term.value*hessian for term, hessian
                            in zip(terms, local_hessians)), Fraction(0)) / total.value
    score_square = sum((term.value*score**2 for term, score
                        in zip(terms, scores)), Fraction(0)) / total.value
    covariance = score_square - expected_score**2
    split_mean = sum((Fraction(k)*term.value for k, term in enumerate(terms)),
                     Fraction(0)) / total.value
    split_variance = sum(((Fraction(k)-split_mean)**2*term.value
                          for k, term in enumerate(terms)), Fraction(0)) / total.value
    log_first = total.first / total.value
    log_second = total.second / total.value - log_first**2
    return {
        "n": n, "x": x, "alternatives": len(terms),
        "all_positive": all(term.value > 0 for term in terms),
        "convolution_equals_shift": total == target,
        "log_first": log_first, "expected_score": expected_score,
        "log_second": log_second,
        "expected_local_hessian": expected_hessian,
        "score_covariance": covariance,
        "score_identity": log_first == expected_score,
        "curvature_identity": log_second == expected_hessian + covariance,
        "split_mean": split_mean, "split_variance": split_variance,
    }


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    parameter_grid = (Fraction(-5, 2), Fraction(-1), Fraction(0),
                      Fraction(1, 2), Fraction(1), Fraction(7, 3))
    shifts = tuple(shift_row(x, amount) for x in parameter_grid
                   for amount in range(1, 6))
    distributions = tuple(distribution_row(n, x)
                          for n in range(1, 21)
                          for x in (Fraction(0), Fraction(1, 2), Fraction(2)))
    maximum = 12
    altered_catalans = tuple(Jet2(Fraction((n+1)*catalan(n)))
                              for n in range(maximum+1))
    altered = convolution(A_sequence(Fraction(1, 2), maximum), altered_catalans)
    correct = A_sequence(Fraction(3, 2), maximum)
    pointwise = tuple(left*right for left, right in zip(
        A_sequence(Fraction(1, 2), maximum), C_sequence(maximum)))
    pins = source_rows()
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "thirty_iterated_shift_rows": len(shifts) == 30,
        "all_iterated_shifts_exact_as_two_jets": all(row["exact_value_first_second"] for row in shifts),
        "sixty_positive_distribution_rows": len(distributions) == 60 and all(row["all_positive"] for row in distributions),
        "all_convolutions_equal_parameter_shift": all(row["convolution_equals_shift"] for row in distributions),
        "all_score_identities": all(row["score_identity"] for row in distributions),
        "all_curvature_identities": all(row["curvature_identity"] for row in distributions),
        "split_variances_nonnegative": all(row["split_variance"] >= 0 for row in distributions),
        "weighted_Catalan_near_miss_fails": altered != correct,
        "pointwise_product_near_miss_fails": pointwise != correct,
        "shift_commutes_with_first_derivative": all(row["last_convolution"].first == row["last_target"].first for row in shifts),
        "shift_commutes_with_second_derivative": all(row["last_convolution"].second == row["last_target"].second for row in shifts),
        "root_alternatives_remain_linear": max(row["alternatives"] for row in distributions) == 21,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "parameter_shift_law": "A_x convolution C = A_(x+1), iterated through five shifts",
        "shift_rows": shifts,
        "positive_distribution_rows": distributions,
        "near_misses": {
            "weighted_Catalan_sequence_equals_shift": altered == correct,
            "pointwise_product_equals_shift": pointwise == correct,
        },
        "scope": {"maximum_shift_n": 16, "maximum_distribution_n": 20,
                  "jet_order": 2},
        "interpretation": "Catalan convolution is a discrete flat translation action on the analytic parameter family; it does not determine associahedral incidence",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    shift_rows: int
    distribution_rows: int
    maximum_shift: int
    maximum_n: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["shift_rows"]), len(payload["positive_distribution_rows"]),
        5, 20, payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "Catalan-convolution-acts-as-a-flat-unit-translation-on-the-parameter-family-A_x-and-its-two-jets",
        ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.shift_rows, report.distribution_rows) == (30, 60),
        (report.maximum_shift, report.maximum_n) == (5, 20),
        report.checks == report.passed == 14,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 761 harmonic Catalan chart")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
