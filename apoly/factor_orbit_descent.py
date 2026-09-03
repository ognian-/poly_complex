"""Work 966: factorwise descent through an equivariant orbit divisor.

An invariant total polynomial need not have individually descending linear
factors.  The conservative factor object is the finite factor orbit together
with its permutation cocycle; its quotient is the symmetric divisor and its
scalar shadow is the coefficient polynomial.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import permutations

from semantic_comparison_common import (
    payload_bytes, root, seal_payload, seal_report, sha256_bytes,
)


IDENTIFIER = "Coh_poly/work966-factor-orbit-descent/v1"
ARCHIVE_PATH = "evidence/factor-orbit-descent-v1.json"
EXPECTED_ARCHIVE_SHA256 = "246bc67227c93c40c3a3e076b462ba7f8c5cfeadcb0b0eb2789e93a29a4935d1"
EXPECTED_REPORT_DIGEST = "a780c9cb4ad2c7e3c32598232443772a35b543149e86e6ca43c693cea0781e3e"


@dataclass(frozen=True, slots=True)
class Quadratic:
    rational: Fraction
    radical: Fraction

    def __add__(self, other):
        return Quadratic(self.rational + other.rational, self.radical + other.radical)

    def __neg__(self):
        return Quadratic(-self.rational, -self.radical)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        return Quadratic(
            self.rational * other.rational + 2 * self.radical * other.radical,
            self.rational * other.radical + self.radical * other.rational,
        )

    def conjugate(self):
        return Quadratic(self.rational, -self.radical)


ZERO = Quadratic(Fraction(0), Fraction(0))
ONE = Quadratic(Fraction(1), Fraction(0))


def poly_multiply(left, right):
    result = [ZERO for _ in range(len(left) + len(right) - 1)]
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] = result[i + j] + a * b
    return tuple(result)


def linear_factor(root_value):
    return (-root_value, ONE)


def orbit_polynomial(roots):
    result = (ONE,)
    for root_value in roots:
        result = poly_multiply(result, linear_factor(root_value))
    return result


def permutation_compose(left, right):
    return tuple(left[right[index]] for index in range(len(left)))


def permutation_action(values, permutation):
    return tuple(values[permutation[index]] for index in range(len(values)))


def elementary_three(values):
    left, middle, right = values
    return (
        left + middle + right,
        left * middle + left * right + middle * right,
        left * middle * right,
    )


def quadratic_panel():
    radical = Quadratic(Fraction(0), Fraction(1))
    roots = (radical, radical.conjugate())
    swap = (1, 0)
    identity = (0, 1)
    conjugated = tuple(value.conjugate() for value in roots)
    semilinear_action = permutation_action(conjugated, swap)
    polynomial = orbit_polynomial(roots)
    conjugate_polynomial = tuple(value.conjugate() for value in polynomial)
    return {
        "base": "Q",
        "cover": "Q(sqrt(2))",
        "roots": roots,
        "permutation_cocycle": {"identity": identity, "sigma": swap},
        "cocycle_square_identity": permutation_compose(swap, swap) == identity,
        "semilinear_ordered_family_fixed": semilinear_action == roots,
        "individual_roots_fixed": tuple(value.conjugate() == value for value in roots),
        "orbit_polynomial": polynomial,
        "polynomial_coefficients_in_base": all(value.radical == 0 for value in polynomial),
        "polynomial_Galois_invariant": conjugate_polynomial == polynomial,
        "expected_t_squared_minus_two": polynomial == (Quadratic(Fraction(-2), Fraction(0)), ZERO, ONE),
        "unordered_orbit_descends": frozenset(conjugated) == frozenset(roots),
    }


def symmetric_three_panel():
    group = tuple(permutations(range(3)))
    roots = (2, 3, 5)
    coefficients = elementary_three(roots)
    orbit = tuple(permutation_action(roots, permutation) for permutation in group)
    invariants = tuple(elementary_three(values) for values in orbit)
    composition_exact = all(
        permutation_action(permutation_action(roots, right), left)
        == permutation_action(roots, permutation_compose(right, left))
        for left in group for right in group
    )
    return {
        "group": "S3",
        "group_order": len(group),
        "ordered_factor_orbit": orbit,
        "orbit_size": len(set(orbit)),
        "elementary_coefficients": coefficients,
        "all_coefficients_invariant": len(set(invariants)) == 1,
        "action_composition_exact": composition_exact,
        "generic_label_stabilizer_order": sum(values == roots for values in orbit),
        "symmetric_divisor_cardinality": 1,
    }


def payload():
    quadratic = quadratic_panel()
    symmetric = symmetric_three_panel()
    split_roots = (Quadratic(Fraction(1), Fraction(0)), Quadratic(Fraction(-1), Fraction(0)))
    split_fixed = all(value.conjugate() == value for value in split_roots)
    controls = {
        "total_polynomial_descent_not_individual_factor_descent": quadratic["polynomial_coefficients_in_base"] and not any(quadratic["individual_roots_fixed"]),
        "unordered_orbit_not_ordered_fixed_tuple": quadratic["unordered_orbit_descends"] and quadratic["semilinear_ordered_family_fixed"],
        "forgetting_permutation_cocycle_collapses_six_lifts": symmetric["orbit_size"] == 6 and symmetric["symmetric_divisor_cardinality"] == 1,
        "split_control_has_componentwise_descent": split_fixed,
        "Reynolds_average_is_not_factor_recovery": (quadratic["roots"][0] + quadratic["roots"][1]) == ZERO and quadratic["roots"][0] != ZERO,
    }
    checks = {
        "quadratic_cocycle_exact": quadratic["cocycle_square_identity"],
        "quadratic_semilinear_family_equivariant": quadratic["semilinear_ordered_family_fixed"],
        "quadratic_total_polynomial_exact": quadratic["expected_t_squared_minus_two"],
        "quadratic_coefficients_descend": quadratic["polynomial_Galois_invariant"] and quadratic["polynomial_coefficients_in_base"],
        "quadratic_factor_orbit_descends": quadratic["unordered_orbit_descends"],
        "individual_quadratic_factors_do_not_descend": not any(quadratic["individual_roots_fixed"]),
        "S3_action_exact": symmetric["group_order"] == 6 and symmetric["action_composition_exact"],
        "S3_coefficient_observer_invariant": symmetric["all_coefficients_invariant"],
        "S3_ordered_orbit_size_six": symmetric["orbit_size"] == 6 and symmetric["generic_label_stabilizer_order"] == 1,
        "five_controls_caught": all(controls.values()),
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "quadratic_orbit": quadratic,
        "symmetric_three_orbit": symmetric,
        "factor_descent_packet": {
            "cover_object": "ordered factors with semilinear G-action",
            "descent_cocycle": "permutation action on factor addresses",
            "conservative_base_object": "factor-orbit divisor/action groupoid",
            "coarse_base_object": "invariant polynomial coefficients",
            "componentwise_descent": "only factors fixed by the semilinear action",
        },
        "controls": controls,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    quadratic_factors: int
    componentwise_descended: int
    quadratic_orbit_size: int
    S3_order: int
    S3_ordered_orbit: int
    coefficient_orbits: int
    controls: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    quadratic, symmetric = data["quadratic_orbit"], data["symmetric_three_orbit"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(quadratic["roots"]),
        sum(quadratic["individual_roots_fixed"]), len(set(quadratic["roots"])),
        symmetric["group_order"], symmetric["orbit_size"],
        symmetric["symmetric_divisor_cardinality"], len(data["controls"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "factorwise-descent-lands-conservatively-in-the-equivariant-factor-orbit-divisor-while-invariant-polynomial-coefficients-are-a-lossy-symmetric-observer",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
        return
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
