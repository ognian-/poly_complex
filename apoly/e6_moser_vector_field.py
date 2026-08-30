"""Work 396: exact Moser derivations for the E6 deformation.

For f_t=x^3+y^4+t*x^2*y^2 the parameter tangent is in the Jacobian
ideal over the local ring in which 1-t^2*x/3 is inverted.  The resulting
time-dependent vector field solves the Moser equation exactly.  This module
constructs the derivation, not its flow.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import moser_fold_charter as charter


IDENTIFIER = "Coh_poly/work396-e6-moser-vector-field/v1"
EXPECTED_REPORT_DIGEST = "3eb3b4e86916ee0832d1b4e80f1fa49003043a0c91ace3a332cb953e42daf0f9"
SOURCE_PINS = ((
    "apoly/moser_fold_charter.py",
    "abce694e300a6b5dcdd1a44f354df439d3a1b36aab77140216eff4cbf83c13e5",
    charter.IDENTIFIER, charter.EXPECTED_REPORT_DIGEST,
),)


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return (value.numerator, value.denominator)
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


# Sparse polynomials in (t,x,y).
Poly = dict[tuple[int, int, int], Fraction]


def clean(poly):
    return {key: Fraction(value) for key, value in poly.items() if value}


def monomial(t, x, y, coefficient=1):
    coefficient = Fraction(coefficient)
    return {(t, x, y): coefficient} if coefficient else {}


def add(*rows):
    answer = {}
    for row in rows:
        for key, value in row.items():
            answer[key] = answer.get(key, Fraction(0)) + value
            if not answer[key]:
                del answer[key]
    return answer


def scale(poly, scalar):
    return clean({key: Fraction(scalar) * value for key, value in poly.items()})


def mul(left, right):
    answer = {}
    for first_power, first in left.items():
        for second_power, second in right.items():
            key = tuple(a + b for a, b in zip(first_power, second_power, strict=True))
            answer[key] = answer.get(key, Fraction(0)) + first * second
    return clean(answer)


def derivative(poly, variable):
    answer = {}
    for powers, coefficient in poly.items():
        exponent = powers[variable]
        if exponent:
            output = list(powers)
            output[variable] -= 1
            key = tuple(output)
            answer[key] = answer.get(key, Fraction(0)) + coefficient * exponent
    return clean(answer)


FAMILY = add(monomial(0, 3, 0), monomial(0, 0, 4), monomial(1, 2, 2))
TANGENT = derivative(FAMILY, 0)
FX = derivative(FAMILY, 1)
FY = derivative(FAMILY, 2)
UNIT = add(monomial(0, 0, 0), monomial(2, 1, 0, Fraction(-1, 3)))
A_NUMERATOR = monomial(0, 0, 2, Fraction(1, 3))
B_NUMERATOR = monomial(1, 1, 1, Fraction(-1, 6))
VX_NUMERATOR = scale(A_NUMERATOR, -1)
VY_NUMERATOR = scale(B_NUMERATOR, -1)


@dataclass(frozen=True, slots=True)
class SyzygyPanel:
    family: str
    tangent: str
    unit: str
    a_numerator: str
    b_numerator: str
    polynomial_terms_checked: int
    residual_terms: int
    unit_constant: Fraction
    tangent_in_local_jacobian_ideal: bool
    source_vector_field_only: bool
    exact: bool


def primary_syzygy():
    left = mul(UNIT, TANGENT)
    right = add(mul(A_NUMERATOR, FX), mul(B_NUMERATOR, FY))
    residual = add(left, scale(right, -1))
    return SyzygyPanel(
        "x^3+y^4+t*x^2*y^2", "x^2*y^2", "1-t^2*x/3",
        "y^2/3", "-t*x*y/6", len(set(left) | set(right)), len(residual),
        UNIT.get((0, 0, 0), Fraction(0)), not residual, True,
        not residual and UNIT.get((0, 0, 0)) == 1,
    )


@dataclass(frozen=True, slots=True)
class MoserPanel:
    vector_field: str
    equation: str
    cleared_residual_terms: int
    fixes_origin: bool
    identity_linearization_at_origin_expected: bool
    denominator_unit_at_origin: bool
    divergence_numerator: tuple[tuple[tuple[int, int, int], Fraction], ...]
    flow_integrated: bool
    exact_derivation: bool


def moser_panel():
    # U*(partial_t f+V(f))=U*q+Vx_num*f_x+Vy_num*f_y.
    residual = add(mul(UNIT, TANGENT), mul(VX_NUMERATOR, FX),
                   mul(VY_NUMERATOR, FY))
    # div(V)=d_x(Vx_num/U)+d_y(Vy_num/U); report numerator over U^2.
    divergence_numerator = add(
        mul(derivative(VX_NUMERATOR, 1), UNIT),
        scale(mul(VX_NUMERATOR, derivative(UNIT, 1)), -1),
        mul(derivative(VY_NUMERATOR, 2), UNIT),
        scale(mul(VY_NUMERATOR, derivative(UNIT, 2)), -1),
    )
    fixes = all(x + y > 0 for (_, x, y) in VX_NUMERATOR | VY_NUMERATOR)
    nonlinear = all(x + y >= 2 for (_, x, y) in VX_NUMERATOR | VY_NUMERATOR)
    return MoserPanel(
        "V_t=-(y^2/(3U))*partial_x+(t*x*y/(6U))*partial_y",
        "partial_t(f_t)+V_t(f_t)=0", len(residual), fixes, nonlinear,
        UNIT.get((0, 0, 0)) == 1, tuple(sorted(divergence_numerator.items())),
        False, not residual,
    )


@dataclass(frozen=True, slots=True)
class GaugeSyzygyPanel:
    gauges: int
    gauge_parameters: tuple[str, ...]
    residual_failures: int
    base_gauge_distinct: bool
    semantic_tangent_unchanged: bool
    flow_equivalence_proved: bool


def gauge_panel():
    gauges = (
        ("0", {}), ("1", monomial(0, 0, 0)),
        ("x", monomial(0, 1, 0)), ("y", monomial(0, 0, 1)),
        ("t", monomial(1, 0, 0)),
    )
    failures = 0
    distinct = False
    for name, c in gauges:
        a = add(A_NUMERATOR, mul(c, FY))
        b = add(B_NUMERATOR, scale(mul(c, FX), -1))
        residual = add(mul(a, FX), mul(b, FY), scale(mul(UNIT, TANGENT), -1))
        failures += bool(residual)
        distinct |= name != "0" and (a != A_NUMERATOR or b != B_NUMERATOR)
    return GaugeSyzygyPanel(
        len(gauges), tuple(name for name, _ in gauges), failures, distinct,
        not failures, False,
    )


@dataclass(frozen=True, slots=True)
class ControlPanel:
    name: str
    tangent_normal_form: str
    tangent_zero_in_jacobian: bool
    discriminant: str
    exact_moser_derivation: bool
    role: str


def controls():
    # At t=0 the modal Jacobian ideal is (x^3,y^3); x^2*y^2 survives.
    modal = ControlPanel(
        "quartic-modal", "x^2*y^2", False, "t^2-4", False,
        "reject universal tangent-ideal and path-independent flow",
    )
    # g_t=(x+t*y^2)^3+y^4, q=y^2*g_x and V=-y^2*d_x.
    shifted_x = add(monomial(0, 1, 0), monomial(1, 0, 2))
    square = mul(shifted_x, shifted_x)
    twin_fx = scale(square, 3)
    twin_tangent = mul(monomial(0, 0, 2, 3), square)
    twin_residual = add(twin_tangent, mul(monomial(0, 0, 2, -1), twin_fx))
    twin = ControlPanel(
        "triangular-coordinate-twin", "0", True, "none", not twin_residual,
        "positive exact-polynomial coordinate-flow control",
    )
    nonisolated = ControlPanel(
        "nonisolated-x2y", "infinite y tower", False, "whole singular stratum",
        False, "reject finite minimal-carrier inference",
    )
    bad = ControlPanel(
        "characteristic-2-or-3", "rational coefficients undefined", False,
        "arithmetic fork", False, "reject reuse of denominators 1/3 and 1/6",
    )
    return (modal, twin, nonisolated, bad)


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    syzygy: SyzygyPanel
    moser: MoserPanel
    gauge_syzygies: GaugeSyzygyPanel
    controls: tuple[ControlPanel, ...]
    attacks: tuple[Attack, ...]
    exact_syzygies: int
    modal_obstructions: int
    integrated_flows: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    pins = all(_sha(path) == digest for path, digest, _, _ in SOURCE_PINS) \
        and charter.IDENTIFIER == SOURCE_PINS[0][2] \
        and charter.EXPECTED_REPORT_DIGEST == SOURCE_PINS[0][3]
    syzygy = primary_syzygy()
    moser = moser_panel()
    gauges = gauge_panel()
    control_rows = controls()
    attacks = (
        Attack("tangent-to-flow", "call a solved Moser equation an integrated flow",
               not moser.flow_integrated, "Work 397 must solve the time ODE"),
        Attack("unit-erasure", "drop 1-t^2*x/3", syzygy.unit_constant == 1,
               "the syzygy is in a declared local ring"),
        Attack("syzygy-canonical", "treat A,B as unique", gauges.base_gauge_distinct,
               "five exact Koszul-syzygy gauges are literal"),
        Attack("gauge-flows-equal", "infer equal flows from equal f action",
               not gauges.flow_equivalence_proved, "tangent vector fields may differ along level sets"),
        Attack("modal-trivial", "reuse the E6 formula on x^4+y^4+t*x^2*y^2",
               not control_rows[0].tangent_zero_in_jacobian,
               "x^2*y^2 survives in Q[x,y]/(x^3,y^3)"),
        Attack("twin-by-rank", "certify the triangular twin only by Milnor number",
               control_rows[1].exact_moser_derivation,
               "q=y^2*g_x gives a polynomial derivation"),
        Attack("nonisolated-fold", "construct a finite minimal carrier for x^2*y",
               not control_rows[2].exact_moser_derivation,
               "the y tower remains infinite"),
        Attack("bad-characteristic", "divide by 3 and 6 in characteristic 2 or 3",
               not control_rows[3].exact_moser_derivation,
               "the arithmetic fork is explicit"),
    )
    checks = (pins, syzygy.exact, moser.exact_derivation,
              gauges.residual_failures == 0, all(row.rejected for row in attacks))
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, syzygy, moser, gauges, control_rows,
        attacks, 1 + gauges.gauges + int(control_rows[1].exact_moser_derivation),
        int(not control_rows[0].tangent_zero_in_jacobian), 0,
        sum(not check for check in checks),
        "exact-local-moser-derivation-with-syzygy-gauge-family; flow-not-yet-integrated", "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.syzygy.exact and report.moser.exact_derivation
        and report.gauge_syzygies.residual_failures == 0
        and report.exact_syzygies == 7 and report.modal_obstructions == 1
        and report.integrated_flows == 0 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 396 E6 Moser vector field")
    return report
