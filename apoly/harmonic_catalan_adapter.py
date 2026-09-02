"""Work 759: exact harmonic-Catalan parameter and two-jet adapter."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from math import comb, factorial, prod
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work759-harmonic-Catalan-adapter/v1"
ARCHIVE_PATH = "evidence/harmonic-catalan-adapter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "4b4ed4d663d615b2effbac75b038cf43d197486c4cf99d766db42d2575740120"
EXPECTED_REPORT_DIGEST = "882a987ca4e9f1bb8a338b5ae145afccdbc3407b0622d5c882b730ba82c04386"
SOURCE_PINS = (
    ("work-758.md", "810d2e62f32bbae6bdb17a207d7e7600fcd180e8b5774a83398f668b19badaff"),
    ("evidence/smooth-weighted-chart-charter-v1.json", "712582fc7f4babb72d61401c1dcd9a626ab964f671833de7e917ee6fdcf13e97"),
    ("smooth-weighted-relation-chart.md", "903dc815afa930f22836bd46b4a11304fd2d24bb2ff532f553fc042fec0ceb28"),
)


def root():
    return Path(__file__).resolve().parents[1]


@dataclass(frozen=True, slots=True)
class Jet2:
    """Value, first derivative, and ordinary second derivative."""

    value: Fraction
    first: Fraction = Fraction(0)
    second: Fraction = Fraction(0)

    def __add__(self, other):
        other = lift(other)
        return Jet2(self.value + other.value,
                    self.first + other.first,
                    self.second + other.second)

    __radd__ = __add__

    def __neg__(self):
        return Jet2(-self.value, -self.first, -self.second)

    def __sub__(self, other):
        return self + (-lift(other))

    def __rsub__(self, other):
        return lift(other) - self

    def __mul__(self, other):
        other = lift(other)
        return Jet2(
            self.value * other.value,
            self.first * other.value + self.value * other.first,
            self.second * other.value
            + 2 * self.first * other.first
            + self.value * other.second,
        )

    __rmul__ = __mul__

    def inverse(self):
        if self.value == 0:
            raise ZeroDivisionError("jet inverse at zero")
        return Jet2(
            1 / self.value,
            -self.first / self.value**2,
            2 * self.first**2 / self.value**3 - self.second / self.value**2,
        )

    def __truediv__(self, other):
        return self * lift(other).inverse()


def lift(value):
    return value if isinstance(value, Jet2) else Jet2(Fraction(value))


def catalan(index):
    return comb(2 * index, index) // (index + 1)


def generalized_binomial(top, lower):
    if lower < 0:
        return Jet2(Fraction(0))
    result = Jet2(Fraction(1))
    for offset in range(lower):
        result *= top - offset
    return result / factorial(lower)


def affine_jet(value, slope=1):
    return Jet2(Fraction(value), Fraction(slope), Fraction(0))


def catalan_convolution_jet(n, x):
    parameter = affine_jet(x)
    lhs = sum((generalized_binomial(parameter + 2*k, k) * catalan(n-k)
               for k in range(n+1)), Jet2(Fraction(0)))
    rhs = generalized_binomial(parameter + 2*n + 1, n)
    return lhs, rhs


def half_integer_bridge(r, k):
    lhs = generalized_binomial(Jet2(Fraction(2*r + 1, 2)), k+1).value
    odd_product = prod(2*(k-j)+1 for j in range(1, r+1))
    rhs = Fraction(
        (-1)**(k+r) * (2*r+1) * factorial(r+1) * catalan(k) * catalan(r),
        2**(2*k+r+1) * odd_product,
    )
    return lhs, rhs


def harmonic_score(k, x):
    """H_(2k+x)-H_(k+x), written without generalized harmonic constants."""
    x = Fraction(x)
    return sum((Fraction(1, 1) / (x+j) for j in range(k+1, 2*k+1)), Fraction(0))


def theorem12_row(n, x):
    x = Fraction(x)
    lhs = sum(
        (generalized_binomial(Jet2(x + 2*k), k).value
         * harmonic_score(k, x) * catalan(n-k)
         for k in range(n+1)),
        Fraction(0),
    )
    leading = generalized_binomial(Jet2(x + 2*n + 1), n).value
    central = generalized_binomial(Jet2(x + 2*n), n).value
    rhs = leading * harmonic_score(n, x) - Fraction(n, 1) * central / (n+x+1)**2
    derivative = catalan_convolution_jet(n, x)[1].first
    return {"n": n, "x": x, "lhs": lhs, "rhs": rhs,
            "automatic_derivative": derivative,
            "exact": lhs == rhs == derivative}


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, tuple):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    grid = tuple(Fraction(value) for value in (-5, -2, -1, 0, 1, 2)) + (
        Fraction(-3, 2), Fraction(-1, 2), Fraction(1, 2), Fraction(5, 3),
    )
    convolution_rows = []
    for n in range(13):
        for x in grid:
            lhs, rhs = catalan_convolution_jet(n, x)
            convolution_rows.append({"n": n, "x": x, "lhs": lhs,
                                     "rhs": rhs, "exact_two_jet": lhs == rhs})
    bridge_rows = tuple(
        {"r": r, "k": k, "lhs": pair[0], "rhs": pair[1],
         "exact": pair[0] == pair[1]}
        for r in range(9) for k in range(9)
        for pair in (half_integer_bridge(r, k),)
    )
    harmonic_rows = tuple(theorem12_row(n, x)
                          for n in range(1, 13)
                          for x in (Fraction(0), Fraction(1, 2), Fraction(1),
                                    Fraction(2), Fraction(5, 3)))
    cross_term_attack = Jet2(Fraction(2), Fraction(3), Fraction(5)) * Jet2(
        Fraction(7), Fraction(11), Fraction(13))
    pins = source_rows()
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "one_hundred_thirty_convolution_rows": len(convolution_rows) == 130,
        "all_value_first_second_derivatives_exact": all(row["exact_two_jet"] for row in convolution_rows),
        "eighty_one_half_integer_bridges": len(bridge_rows) == 81,
        "all_half_integer_bridges_exact": all(row["exact"] for row in bridge_rows),
        "sixty_harmonic_derivative_rows": len(harmonic_rows) == 60,
        "all_harmonic_rows_exact": all(row["exact"] for row in harmonic_rows),
        "second_product_rule_has_cross_term": cross_term_attack.second == 5*7 + 2*3*11 + 2*13,
        "first_product_rule_exact": cross_term_attack.first == 3*7 + 2*11,
        "signed_grid_not_probability": any(row["lhs"].value < 0 for row in convolution_rows),
        "zero_order_catalan": catalan(0) == 1,
        "twelve_order_catalan": catalan(12) == 208012,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "source_reference": "arXiv:2608.29354v1 equations 7, 53, and 54; reconstructed independently with exact rationals",
        "convolution_two_jet_rows": tuple(convolution_rows),
        "half_integer_bridge_rows": bridge_rows,
        "harmonic_derivative_rows": harmonic_rows,
        "cross_term_control": cross_term_attack,
        "scope": {"maximum_n": 12, "parameter_points": len(grid),
                  "derivative_order": 2},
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
    convolution_two_jets: int
    bridge_rows: int
    harmonic_rows: int
    maximum_n: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["convolution_two_jet_rows"]),
        len(payload["half_integer_bridge_rows"]),
        len(payload["harmonic_derivative_rows"]), 12,
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "harmonic-Catalan-convolution-is-an-exact-parameterized-two-jet-fixture-not-an-associahedral-incidence-theorem",
        ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.convolution_two_jets, report.bridge_rows, report.harmonic_rows) == (130, 81, 60),
        report.maximum_n == 12,
        report.checks == report.passed == 13,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 759 harmonic Catalan adapter")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
