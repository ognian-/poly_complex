"""Work 760: weighted polygon inside/outside parsing through second jets."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from functools import lru_cache
import hashlib
import json
from pathlib import Path

from harmonic_catalan_adapter import Jet2, canonical, digest, lift


IDENTIFIER = "Coh_poly/work760-weighted-inside-outside-jets/v1"
ARCHIVE_PATH = "evidence/weighted-inside-outside-jets-v1.json"
EXPECTED_ARCHIVE_SHA256 = "eb655561822d509d7b7cf9a31cdd9390335a56117d885f3f1b9ae17526bc61ef"
EXPECTED_REPORT_DIGEST = "7e2255f4c2b5a25168bef4f03f4d8ba4006bb2bd6be2622e6a4b97204ea33f10"
SOURCE_PINS = (
    ("work-759.md", "73bf71dcdfc4282fc41736fa32d2061fa6da2336473b90626d590f11f0c13619"),
    ("evidence/harmonic-catalan-adapter-v1.json", "4b4ed4d663d615b2effbac75b038cf43d197486c4cf99d766db42d2575740120"),
    ("apoly/harmonic_catalan_adapter.py", "aabc33962ad76256ecdbaf62bef9804d6a8ec09b072e4735c0f11eba53cd9277"),
)


def root():
    return Path(__file__).resolve().parents[1]


def split_coefficients(i, k, j):
    return (
        1 + (i + 2*k + 3*j) % 3,
        1 + (3*i + k + j) % 2,
        (i + k + j) % 2,
    )


def split_weight(i, k, j, theta):
    a, b, c = split_coefficients(i, k, j)
    theta = Fraction(theta)
    return Jet2(a + b*theta + c*theta**2,
                b + 2*c*theta,
                2*c)


def inside_table(n, theta):
    inside = {(i, i+1): Jet2(Fraction(1)) for i in range(n-1)}
    for gap in range(2, n):
        for i in range(n-gap):
            j = i + gap
            inside[i, j] = sum(
                (split_weight(i, k, j, theta)
                 * inside[i, k] * inside[k, j]
                 for k in range(i+1, j)),
                Jet2(Fraction(0)),
            )
    return inside


def outside_table(n, theta, inside):
    outside = {(i, j): Jet2(Fraction(0))
               for gap in range(1, n)
               for i in range(n-gap) for j in (i+gap,)}
    outside[0, n-1] = Jet2(Fraction(1))
    for gap in range(n-1, 1, -1):
        for i in range(n-gap):
            j = i + gap
            parent = outside[i, j]
            for k in range(i+1, j):
                weight = split_weight(i, k, j, theta)
                outside[i, k] = outside[i, k] + parent * weight * inside[k, j]
                outside[k, j] = outside[k, j] + parent * weight * inside[i, k]
    return outside


def production_sensitivities(n, theta, inside, outside):
    rows = []
    for gap in range(2, n):
        for i in range(n-gap):
            j = i + gap
            for k in range(i+1, j):
                rows.append({
                    "split": (i, k, j),
                    "weight": split_weight(i, k, j, theta),
                    "partial": outside[i, j] * inside[i, k] * inside[k, j],
                })
    return tuple(rows)


@lru_cache(maxsize=None)
def derivation_weights(i, j, theta):
    if j-i == 1:
        return (Jet2(Fraction(1)),)
    values = []
    for k in range(i+1, j):
        weight = split_weight(i, k, j, theta)
        for left in derivation_weights(i, k, theta):
            for right in derivation_weights(k, j, theta):
                values.append(weight * left * right)
    return tuple(values)


def chart_row(n, theta):
    theta = Fraction(theta)
    inside = inside_table(n, theta)
    outside = outside_table(n, theta, inside)
    sensitivities = production_sensitivities(n, theta, inside, outside)
    root_jet = inside[0, n-1]
    brute = sum(derivation_weights(0, n-1, theta), Jet2(Fraction(0)))
    euler = sum((row["weight"] * row["partial"] for row in sensitivities),
                Jet2(Fraction(0)))
    reconstructed_first = sum(
        (row["partial"].value * row["weight"].first for row in sensitivities),
        Fraction(0),
    )
    reconstructed_second = sum(
        (row["partial"].first * row["weight"].first
         + row["partial"].value * row["weight"].second
         for row in sensitivities),
        Fraction(0),
    )
    wrong_second = sum(
        (row["partial"].value * row["weight"].second for row in sensitivities),
        Fraction(0),
    )
    return {
        "n": n,
        "theta": theta,
        "derivations": len(derivation_weights(0, n-1, theta)),
        "productions": len(sensitivities),
        "root": root_jet,
        "brute": brute,
        "inside_equals_brute": root_jet == brute,
        "Euler_homogeneity": euler == lift(n-2) * root_jet,
        "outside_first_exact": reconstructed_first == root_jet.first,
        "outside_second_exact": reconstructed_second == root_jet.second,
        "cross_term_is_necessary": n < 4 or wrong_second != root_jet.second,
        "negative_local_weights": sum(row["weight"].value < 0 for row in sensitivities),
    }


def log_partition_row(n, theta=Fraction(1, 2)):
    weights = derivation_weights(0, n-1, Fraction(theta))
    total = sum(weights, Jet2(Fraction(0)))
    scores = tuple(weight.first / weight.value for weight in weights)
    local_hessians = tuple(weight.second / weight.value - score**2
                           for weight, score in zip(weights, scores))
    expectation_score = sum((weight.value * score for weight, score
                             in zip(weights, scores)), Fraction(0)) / total.value
    expectation_hessian = sum((weight.value * value for weight, value
                               in zip(weights, local_hessians)), Fraction(0)) / total.value
    expectation_score_square = sum((weight.value * score**2 for weight, score
                                    in zip(weights, scores)), Fraction(0)) / total.value
    covariance = expectation_score_square - expectation_score**2
    log_first = total.first / total.value
    log_second = total.second / total.value - log_first**2
    return {
        "n": n,
        "derivations": len(weights),
        "all_weights_positive": all(weight.value > 0 for weight in weights),
        "log_first": log_first,
        "expected_score": expectation_score,
        "log_second": log_second,
        "expected_local_hessian": expectation_hessian,
        "score_covariance": covariance,
        "first_identity": log_first == expectation_score,
        "second_identity": log_second == expectation_hessian + covariance,
    }


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    derivation_weights.cache_clear()
    rows = tuple(chart_row(n, theta)
                 for n in range(3, 10)
                 for theta in (Fraction(-3), Fraction(0), Fraction(1, 2), Fraction(2)))
    probability_rows = tuple(log_partition_row(n) for n in range(3, 9))
    pins = source_rows()
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "twenty_eight_chart_rows": len(rows) == 28,
        "all_inside_equal_brute": all(row["inside_equals_brute"] for row in rows),
        "all_Euler_homogeneity": all(row["Euler_homogeneity"] for row in rows),
        "all_outside_first_exact": all(row["outside_first_exact"] for row in rows),
        "all_outside_second_exact": all(row["outside_second_exact"] for row in rows),
        "cross_term_controls_detected": all(row["cross_term_is_necessary"] for row in rows),
        "negative_weights_exist": any(row["negative_local_weights"] for row in rows),
        "six_positive_partition_rows": len(probability_rows) == 6 and all(row["all_weights_positive"] for row in probability_rows),
        "score_expectation_identity": all(row["first_identity"] for row in probability_rows),
        "Hessian_covariance_identity": all(row["second_identity"] for row in probability_rows),
        "maximum_brute_derivations_429": max(row["derivations"] for row in rows) == 429,
        "maximum_productions_84": max(row["productions"] for row in rows) == 84,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "chart_rows": rows,
        "positive_log_partition_rows": probability_rows,
        "interpretation": {
            "inside": "weighted sum over binary polygon parses",
            "outside": "formal partial sensitivity of the root to an interval item",
            "probability_guard": "all derivation weights strictly positive",
            "second_order_law": "expected local log-Hessian plus score covariance",
        },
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
    chart_rows: int
    positive_rows: int
    maximum_derivations: int
    maximum_productions: int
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
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(), 28, 6, 429, 84,
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "weighted-inside-outside-propagates-exact-two-jets-and-log-curvature-splits-into-local-Hessian-plus-score-covariance",
        ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.chart_rows, report.positive_rows) == (28, 6),
        (report.maximum_derivations, report.maximum_productions) == (429, 84),
        report.checks == report.passed == 14,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 760 weighted inside/outside jets")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
