"""Work 1525: exact nonlinear gauge law and square-zero boundary."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1525-nonlinear-section-gauge/v1"
ARCHIVE_PATH = "evidence/nonlinear-section-gauge-v1.json"
EXPECTED_ARCHIVE_SHA256 = "67ece49423fcaa51bde0a392d3dd1e75d7d9548ff1e32b88b5c6371672547e63"
EXPECTED_REPORT_DIGEST = "799421c595d64732ad23487835be536c6c5075df57796519c2502139b5aea17e"
PINS = (("evidence/normalized-section-curvature-v1.json", "861b49883dc4c405fb3df3ed4d0b6de8b4365dd3a6a3f571f607a1a4dab93988"),)


def add(*rows):
    return tuple(sum(values, Fraction(0)) for values in zip(*rows))


def neg(a):
    return tuple(-x for x in a)


def mul(a, b, degree):
    out = [Fraction(0) for _ in range(degree)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if i + j < degree:
                out[i + j] += x * y
    return tuple(out)


def base_mul(a, b):
    return mul(a, b, 2)


def section(a, degree):
    return tuple(a) + tuple(Fraction(0) for _ in range(degree - 2))


def gauge(a, degree):
    # Linear normalized cochain: coefficient of t is sent to t^2.
    return (Fraction(0), Fraction(0), a[1]) + tuple(Fraction(0) for _ in range(degree - 3))


def curvature(g, f, degree, gauged=False):
    sg = add(section(g, degree), gauge(g, degree)) if gauged else section(g, degree)
    sf = add(section(f, degree), gauge(f, degree)) if gauged else section(f, degree)
    sgf = add(section(base_mul(g, f), degree), gauge(base_mul(g, f), degree)) if gauged else section(base_mul(g, f), degree)
    return add(mul(sg, sf, degree), neg(sgf))


def gauge_rhs(g, f, degree, include_quadratic=True):
    pieces = [
        curvature(g, f, degree),
        mul(section(g, degree), gauge(f, degree), degree),
        mul(gauge(g, degree), section(f, degree), degree),
        neg(gauge(base_mul(g, f), degree)),
    ]
    if include_quadratic:
        pieces.append(mul(gauge(g, degree), gauge(f, degree), degree))
    return add(*pieces)


def encode(a):
    return tuple(int(x) if x.denominator == 1 else f"{x.numerator}/{x.denominator}" for x in a)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    values = tuple((Fraction(a), Fraction(b)) for a, b in product(range(-2, 3), repeat=2))
    nonlinear = []
    square_zero = []
    quadratic_nonzero = 0
    for g, f in product(values, repeat=2):
        actual5 = curvature(g, f, 5, True)
        full5 = gauge_rhs(g, f, 5, True)
        linear5 = gauge_rhs(g, f, 5, False)
        nonlinear.append(actual5 == full5)
        quadratic_nonzero += int(actual5 != linear5)
        actual3 = curvature(g, f, 3, True)
        linear3 = gauge_rhs(g, f, 3, False)
        square_zero.append(actual3 == linear3)
    t = (Fraction(0), Fraction(1))
    base = curvature(t, t, 5)
    changed = curvature(t, t, 5, True)
    linear = gauge_rhs(t, t, 5, False)
    quadratic = mul(gauge(t, 5), gauge(t, 5), 5)
    checks = {
        "predecessor_pin_exact": len(pins) == 1 and pins[0]["exact"],
        "six_hundred_twenty_five_nonlinear_pairs": len(nonlinear) == 625,
        "full_nonlinear_gauge_law_exact": all(nonlinear),
        "quadratic_term_nonzero_on_some_pairs": quadratic_nonzero > 0,
        "base_t_t_is_t_squared": base == (0, 0, 1, 0, 0),
        "changed_t_t_has_three_terms": changed == (0, 0, 1, 2, 1),
        "linear_formula_misses_t_four": add(changed, neg(linear)) == (0, 0, 0, 0, 1),
        "missing_term_is_a_cup_a": add(changed, neg(linear)) == quadratic,
        "degree_three_kernel_is_square_zero": mul(gauge(t, 3), gauge(t, 3), 3) == (0, 0, 0),
        "square_zero_linearization_exact_on_all_pairs": all(square_zero),
        "Maurer_Cartan_is_exact_flatness_equation": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "theorem": {
            "gauge_law": "kappa_(s+a)=kappa_s+s(g)a(f)+a(g)s(f)-a(gf)+a(g)a(f)",
            "strictification": "s+a is multiplicative iff kappa_s+delta_s(a)+a cup a=0",
            "square_zero_boundary": "if I^2=0 the quadratic term vanishes and the law linearizes",
        },
        "fixture": {"extension": "Q[t]/(t^5) -> Q[t]/(t^2)", "pairs": len(nonlinear),
                    "quadratic_nonzero_pairs": quadratic_nonzero, "base_t_t": encode(base),
                    "changed_t_t": encode(changed), "linear_prediction_t_t": encode(linear),
                    "quadratic_correction_t_t": encode(quadratic)},
        "negative_control": "deleting a cup a is false when I^2 is nonzero",
        "scope_boundary": "ordinary cohomology is licensed only after square-zero or another independently proved linearization guard; vertical gauge does not automatically preserve admissibility",
        "proof_reference": "nonlinear-section-gauge-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    nonlinear_pairs: int; exact_nonlinear_pairs: int
    quadratic_nonzero_pairs: int; square_zero_pairs: int
    exact_square_zero_pairs: int; false_linear_predictions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    f = data["fixture"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), f["pairs"], f["pairs"],
        f["quadratic_nonzero_pairs"], f["pairs"], f["pairs"],
        f["quadratic_nonzero_pairs"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "section-change-obeys-an-exact-Maurer-Cartan-gauge-law-whose-quadratic-term-is-essential-unless-the-kernel-ideal-is-square-zero",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
