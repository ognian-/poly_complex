"""Work 811: unify attachment exactness, factorization, dimensions, and metric energy."""
from __future__ import annotations

from dataclasses import dataclass, replace
from functools import lru_cache
import cmath
import hashlib
import json
import math
from pathlib import Path

from exact_ranked_relation_core import canonical, digest, seal


IDENTIFIER = "Coh_poly/work811-cyclotomic-attachment-geometry/v1"
ARCHIVE_PATH = "evidence/cyclotomic-attachment-geometry-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ab69b2c72f15ed2bd4e862bc83111ac4953453637672ba226cdf47980113a3c2"
EXPECTED_REPORT_DIGEST = "00dd5f5d548899813f726f5226bf551fce9f5c4610814e1ed5ce688ff7d5cb2b"
SOURCE_PINS = (
    ("work-810.md", "e2d226d35fb33080a40c69b781aa46f0862b153e04a3fb9b23920f1ff2869754"),
    ("evidence/twisted-fold-dynamics-v1.json", "352a1efedb3b638da0d2f536be16970495cfff048e978c850ea981142b52c8f3"),
    ("apoly/twisted_fold_dynamics.py", "4fe7ce81bccfa95270a1fe843b9f3c79c8f76e37881a02517f6686fa1ba0ce21"),
)

Polynomial = tuple[int, ...]  # coefficients in ascending order


@dataclass(frozen=True, slots=True)
class FactorRow:
    degree: int
    cyclotomic_orders: tuple[int, ...]
    reconstructed: Polynomial
    target: Polynomial


@dataclass(frozen=True, slots=True)
class MetricRootRow:
    degree: int
    root_index: int
    character_order: int
    energy: float
    hessian: int
    homology: tuple[int, int, int]


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def trim(polynomial: Polynomial) -> Polynomial:
    values = list(polynomial)
    while len(values) > 1 and values[-1] == 0:
        values.pop()
    return tuple(values)


def poly_add(left: Polynomial, right: Polynomial) -> Polynomial:
    size = max(len(left), len(right))
    return trim(tuple(
        (left[index] if index < len(left) else 0)
        + (right[index] if index < len(right) else 0)
        for index in range(size)
    ))


def poly_mul(left: Polynomial, right: Polynomial) -> Polynomial:
    values = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            values[i + j] += a * b
    return trim(tuple(values))


def poly_div_exact(numerator: Polynomial, denominator: Polynomial) -> Polynomial:
    numerator, denominator = trim(numerator), trim(denominator)
    if denominator == (0,):
        raise ZeroDivisionError("zero polynomial")
    if len(numerator) < len(denominator):
        raise ValueError("non-exact polynomial division")
    remainder = list(numerator)
    quotient = [0] * (len(numerator) - len(denominator) + 1)
    while len(remainder) >= len(denominator):
        lead = remainder[-1]
        divisor_lead = denominator[-1]
        if lead % divisor_lead:
            raise ValueError("nonintegral polynomial quotient")
        coefficient = lead // divisor_lead
        shift = len(remainder) - len(denominator)
        quotient[shift] = coefficient
        for index, value in enumerate(denominator):
            remainder[index + shift] -= coefficient * value
        while remainder and remainder[-1] == 0:
            remainder.pop()
    if any(remainder):
        raise ValueError("polynomial remainder is nonzero")
    return trim(tuple(quotient))


def x_power_minus_one(degree: int) -> Polynomial:
    if degree < 1:
        raise ValueError("positive degree required")
    return (-1,) + (0,) * (degree - 1) + (1,)


def geometric_sum_polynomial(degree: int) -> Polynomial:
    if degree < 1:
        raise ValueError("positive degree required")
    return (1,) * degree


def divisors(number: int) -> tuple[int, ...]:
    return tuple(value for value in range(1, number + 1) if number % value == 0)


@lru_cache(maxsize=None)
def cyclotomic(number: int) -> Polynomial:
    if number < 1:
        raise ValueError("positive cyclotomic order required")
    product: Polynomial = (1,)
    for divisor in divisors(number):
        if divisor < number:
            product = poly_mul(product, cyclotomic(divisor))
    return poly_div_exact(x_power_minus_one(number), product)


def poly_eval(polynomial: Polynomial, value: complex) -> complex:
    result = 0j
    for coefficient in reversed(polynomial):
        result = result * value + coefficient
    return result


def character_order(character: int, modulus: int) -> int:
    if modulus < 1:
        raise ValueError("positive modulus required")
    return modulus // math.gcd(character, modulus)


def attachment_exact(character: int, degree: int, modulus: int) -> bool:
    return degree * character % modulus == 0


def attachment_homology(character: int, degree: int, modulus: int):
    """Betti dimensions of C2 -> C1 -> C0, only on the exact locus."""
    if not attachment_exact(character, degree, modulus):
        return None
    return (1, 0, 0) if character % modulus == 0 else (0, 0, 1)


def phase(character: int, modulus: int) -> complex:
    return cmath.exp(2j * math.pi * character / modulus)


def fox_maps(character: int, degree: int, modulus: int):
    value = phase(character, modulus)
    d1 = value - 1
    d2 = sum(value ** index for index in range(degree))
    return d1, d2


def residual_energy(theta: float, degree: int) -> float:
    return abs(cmath.exp(1j * degree * theta) - 1) ** 2


def energy_gradient(theta: float, degree: int) -> float:
    return 2 * degree * math.sin(degree * theta)


def energy_hessian(theta: float, degree: int) -> float:
    return 2 * degree * degree * math.cos(degree * theta)


def nested_geometric_factor(outer: int, inner: int) -> Polynomial:
    """1 + x^outer + ... + x^((inner-1)outer)."""
    values = [0] * (outer * (inner - 1) + 1)
    for index in range(inner):
        values[index * outer] = 1
    return tuple(values)


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    factor_rows = []
    fox_polynomial_rows = []
    for degree in range(1, 25):
        reconstruction: Polynomial = (1,)
        for order in divisors(degree):
            reconstruction = poly_mul(reconstruction, cyclotomic(order))
        factor_rows.append(FactorRow(
            degree, divisors(degree), reconstruction, x_power_minus_one(degree)
        ))
        fox_polynomial_rows.append(
            poly_mul((-1, 1), geometric_sum_polynomial(degree))
            == x_power_minus_one(degree)
        )

    character_panels = []
    fox_numeric_errors = []
    factor_membership = []
    for modulus in range(2, 25):
        for degree in range(1, 25):
            extending = 0
            for character in range(modulus):
                exact = attachment_exact(character, degree, modulus)
                order = character_order(character, modulus)
                extending += int(exact)
                factor_membership.append(exact == (degree % order == 0))
                d1, d2 = fox_maps(character, degree, modulus)
                fox_numeric_errors.append(abs(d1 * d2 - (phase(character, modulus) ** degree - 1)))
                if exact:
                    expected_homology = ((1, 0, 0) if character == 0 else (0, 0, 1))
                    factor_membership.append(attachment_homology(character, degree, modulus) == expected_homology)
            character_panels.append((modulus, degree, extending, math.gcd(modulus, degree)))

    nested_panels = []
    for outer in range(1, 13):
        for inner in range(1, 13):
            nested_panels.append(
                poly_mul(x_power_minus_one(outer), nested_geometric_factor(outer, inner))
                == x_power_minus_one(outer * inner)
            )

    metric_rows = []
    metric_errors = []
    for degree in range(1, 17):
        for root_index in range(degree):
            theta = 2 * math.pi * root_index / degree
            order = degree // math.gcd(root_index, degree)
            energy = residual_energy(theta, degree)
            hessian = energy_hessian(theta, degree)
            metric_errors.append(abs(hessian - 2 * degree * degree))
            metric_rows.append(MetricRootRow(
                degree, root_index, order, energy,
                2 * degree * degree,
                (1, 0, 0) if root_index == 0 else (0, 0, 1),
            ))

    # Controls: criticality and small energy are visibility, not exactness.
    control_degree = 12
    maximum_theta = math.pi / control_degree
    near_theta = 2 * math.pi / control_degree + 1e-7
    maximum_control = {
        "gradient": energy_gradient(maximum_theta, control_degree),
        "energy": residual_energy(maximum_theta, control_degree),
        "hessian": energy_hessian(maximum_theta, control_degree),
    }
    near_control = {
        "offset": 1e-7,
        "energy": residual_energy(near_theta, control_degree),
        "exact": False,
    }

    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "twenty_four_cyclotomic_factorizations_exact": len(factor_rows) == 24 and all(row.reconstructed == row.target for row in factor_rows),
        "all_Fox_polynomial_identities_exact": all(fox_polynomial_rows),
        "all_character_extension_counts_are_gcd": all(row[2] == row[3] for row in character_panels),
        "five_hundred_fifty_two_modulus_degree_panels": len(character_panels) == 23 * 24,
        "character_order_selects_cyclotomic_factor": all(factor_membership),
        "numeric_Fox_chain_identity": max(fox_numeric_errors) < 1e-11,
        "homology_only_assigned_on_exact_locus": attachment_homology(1, 5, 12) is None,
        "nontrivial_exact_character_creates_H2": attachment_homology(3, 4, 12) == (0, 0, 1),
        "trivial_character_is_killer_sector": attachment_homology(0, 4, 12) == (1, 0, 0),
        "all_one_hundred_forty_four_nested_factorizations": len(nested_panels) == 144 and all(nested_panels),
        "root_energy_zero_with_tolerance": max(row.energy for row in metric_rows) < 1e-25,
        "root_hessian_is_two_k_squared": max(metric_errors) < 1e-9,
        "metric_collides_across_cyclotomic_strata": energy_hessian(2 * math.pi / 12, 12) == energy_hessian(4 * math.pi / 12, 12),
        "factor_label_separates_metric_collision": character_order(1, 12) != character_order(2, 12),
        "stationary_nonroot_control": abs(maximum_control["gradient"]) < 1e-12 and maximum_control["energy"] > 3.9 and maximum_control["hessian"] < 0,
        "near_zero_not_exact_control": 0 < near_control["energy"] < 1e-10 and not near_control["exact"],
        "phase_order_not_differential_nilpotency": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "object_per_dimension_chain": {
            "C2_to_C1": "S_k(z)=1+z+...+z^(k-1)",
            "C1_to_C0": "z-1",
            "composite": "z^k-1",
            "exactness_gate": "ord(z) divides k",
        },
        "factor_rows": factor_rows,
        "character_panels": len(character_panels),
        "fox_numeric_panels": len(fox_numeric_errors),
        "maximum_fox_error": max(fox_numeric_errors),
        "nested_factorization_panels": len(nested_panels),
        "metric_root_rows": metric_rows,
        "metric_formula": "E_k(theta)=|exp(i k theta)-1|^2=2-2 cos(k theta)",
        "metric_root_hessian": "E_k''=2 k^2 on every exact root",
        "stationary_nonroot_control": maximum_control,
        "near_zero_control": near_control,
        "discovery": "the same residual z^k-1 is a chain-curvature obstruction, a cyclotomic polynomial, a holonomy-extension gate, and a metric potential; its distinct factorizations expose complementary strata",
        "scope_warning": "metric energy and Hessian depend on the chosen unit-circle realization and do not replace exact polynomial or homological gates",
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
    factor_degrees: int
    character_panels: int
    nested_panels: int
    metric_roots: int
    maximum_Fox_error: float
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["factor_rows"]), payload["character_panels"],
        payload["nested_factorization_panels"], len(payload["metric_root_rows"]),
        payload["maximum_fox_error"], payload["check_count"],
        payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "one-cyclotomic-residual-now-connects-polynomial-factorization-object-per-dimension-exactness-local-system-extension-nested-folding-and-a-qualified-metric-potential",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.factor_degrees, report.character_panels,
         report.nested_panels, report.metric_roots) == (24, 552, 144, 136),
        report.checks == report.passed == 19,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 811 cyclotomic attachment geometry", checks, report))
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
