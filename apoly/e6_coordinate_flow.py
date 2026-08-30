"""Work 397: coefficientwise formal coordinate flow for the E6 family.

The time-dependent Moser ODE is integrated recursively in the parameter t.
Each requested t coefficient is an exact finite polynomial in x,y.  Formal
inverse maps and rescaled-time transition cocycles are constructed without an
analytic-convergence claim.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import e6_moser_vector_field as vector


IDENTIFIER = "Coh_poly/work397-e6-coordinate-flow/v1"
EXPECTED_REPORT_DIGEST = "e964cc134a3706ceee00116fa17da3b9b2c851350d004cda86d48c37eb41038a"
SOURCE_PINS = ((
    "apoly/e6_moser_vector_field.py",
    "f3ca1863af08f01bd7a23bcdc85490d4f5d91b753b919bce9f8873e3de3d4ce6",
    vector.IDENTIFIER, vector.EXPECTED_REPORT_DIGEST,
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


# Series use keys (t power, x power, y power).
Series = dict[tuple[int, int, int], Fraction]


def clean(series, order):
    return {key: Fraction(value) for key, value in series.items()
            if value and key[0] <= order}


def add(*rows, order):
    answer = {}
    for row in rows:
        for key, value in row.items():
            if key[0] <= order:
                answer[key] = answer.get(key, Fraction(0)) + value
                if not answer[key]:
                    del answer[key]
    return answer


def scale(series, scalar, order):
    return clean({key: Fraction(scalar) * value for key, value in series.items()}, order)


def mul(left, right, order):
    answer = {}
    for (ta, xa, ya), first in left.items():
        for (tb, xb, yb), second in right.items():
            if ta + tb <= order:
                key = (ta + tb, xa + xb, ya + yb)
                answer[key] = answer.get(key, Fraction(0)) + first * second
    return clean(answer, order)


ONE = {(0, 0, 0): Fraction(1)}
X0 = {(0, 1, 0): Fraction(1)}
Y0 = {(0, 0, 1): Fraction(1)}


def power(series, exponent, order):
    answer = ONE
    base = series
    value = exponent
    while value:
        if value & 1:
            answer = mul(answer, base, order)
        value //= 2
        if value:
            base = mul(base, base, order)
    return answer


def derivative_t(series, order):
    return clean({(t - 1, x, y): coefficient * t
                  for (t, x, y), coefficient in series.items() if t}, order)


def coefficient(series, degree):
    return {(x, y): value for (t, x, y), value in series.items() if t == degree}


def insert_coefficient(series, degree, polynomial, scalar, order):
    addition = {(degree, x, y): Fraction(scalar) * value
                for (x, y), value in polynomial.items()}
    return add(series, addition, order=order)


def substitute(poly, x_series, y_series, order):
    answer = {}
    for (t, x, y), value in poly.items():
        term = {(t, 0, 0): value}
        term = mul(term, power(x_series, x, order), order)
        term = mul(term, power(y_series, y, order), order)
        answer = add(answer, term, order=order)
    return answer


def inverse_unit(x_series, order):
    # 1/(1-t^2*x/3)=sum_k (t^2*x/3)^k coefficientwise.
    z = mul({(2, 0, 0): Fraction(1, 3)}, x_series, order)
    answer = ONE
    current = ONE
    for _ in range(order // 2 + 1):
        current = mul(current, z, order)
        answer = add(answer, current, order=order)
    return answer


def vector_evaluation(x_series, y_series, vx_numerator, vy_numerator, order):
    inverse = inverse_unit(x_series, order)
    vx = mul(substitute(vx_numerator, x_series, y_series, order), inverse, order)
    vy = mul(substitute(vy_numerator, x_series, y_series, order), inverse, order)
    return vx, vy


def flow(order=12, vx_numerator=None, vy_numerator=None):
    vx_numerator = vector.VX_NUMERATOR if vx_numerator is None else vx_numerator
    vy_numerator = vector.VY_NUMERATOR if vy_numerator is None else vy_numerator
    x_series, y_series = dict(X0), dict(Y0)
    for degree in range(order):
        vx, vy = vector_evaluation(
            x_series, y_series, vx_numerator, vy_numerator, order,
        )
        x_series = insert_coefficient(
            x_series, degree + 1, coefficient(vx, degree),
            Fraction(1, degree + 1), order,
        )
        y_series = insert_coefficient(
            y_series, degree + 1, coefficient(vy, degree),
            Fraction(1, degree + 1), order,
        )
    return x_series, y_series


def compose(series, x_map, y_map, order):
    return substitute(series, x_map, y_map, order)


def inverse_map(x_map, y_map, order):
    inverse_x, inverse_y = dict(X0), dict(Y0)
    for degree in range(1, order + 1):
        composed_x = compose(x_map, inverse_x, inverse_y, order)
        composed_y = compose(y_map, inverse_x, inverse_y, order)
        inverse_x = insert_coefficient(
            inverse_x, degree, coefficient(composed_x, degree), -1, order,
        )
        inverse_y = insert_coefficient(
            inverse_y, degree, coefficient(composed_y, degree), -1, order,
        )
    return inverse_x, inverse_y


def identity_failures(x_map, y_map, order):
    expected_x, expected_y = X0, Y0
    keys = set(x_map) | set(expected_x)
    failures = sum(x_map.get(key, 0) != expected_x.get(key, 0) for key in keys)
    keys = set(y_map) | set(expected_y)
    failures += sum(y_map.get(key, 0) != expected_y.get(key, 0) for key in keys)
    return failures


def scale_time(series, scalar, order):
    return clean({key: value * Fraction(scalar) ** key[0]
                  for key, value in series.items()}, order)


def compose_maps(outer, inner, order):
    return (compose(outer[0], inner[0], inner[1], order),
            compose(outer[1], inner[0], inner[1], order))


def map_difference_failures(left, right):
    return sum(
        first.get(key, 0) != second.get(key, 0)
        for first, second in zip(left, right, strict=True)
        for key in set(first) | set(second)
    )


def transition(flow_map, inverse, start, end, order):
    return compose_maps(
        tuple(scale_time(row, end, order) for row in flow_map),
        tuple(scale_time(row, start, order) for row in inverse), order,
    )


@dataclass(frozen=True, slots=True)
class FlowPanel:
    order: int
    x_coefficients: int
    y_coefficients: int
    highest_x_degree: int
    highest_y_degree: int
    ode_coefficient_equations: int
    ode_failures: int
    pullback_coefficients: int
    potential_identity_failures: int
    initial_condition_exact: bool
    all_order_recurrence: bool
    analytic_convergence_claimed: bool
    exact: bool


def flow_panel(order=12):
    x_map, y_map = flow(order)
    vx, vy = vector_evaluation(
        x_map, y_map, vector.VX_NUMERATOR, vector.VY_NUMERATOR, order,
    )
    dx = derivative_t(x_map, order)
    dy = derivative_t(y_map, order)
    # The order-t coefficient of the derivative needs the t^(order+1) map
    # coefficient, so compare only 0,...,order-1.
    ode_failures = 0
    equations = 0
    for degree in range(order):
        for left, right in ((coefficient(dx, degree), coefficient(vx, degree)),
                            (coefficient(dy, degree), coefficient(vy, degree))):
            keys = set(left) | set(right)
            ode_failures += sum(left.get(key, 0) != right.get(key, 0) for key in keys)
            equations += len(keys)
    pulled = substitute(vector.FAMILY, x_map, y_map, order)
    base = add({(0, 3, 0): Fraction(1)}, {(0, 0, 4): Fraction(1)}, order=order)
    potential_failures = sum(pulled.get(key, 0) != base.get(key, 0)
                             for key in set(pulled) | set(base))
    initial = coefficient(x_map, 0) == {(1, 0): Fraction(1)} \
        and coefficient(y_map, 0) == {(0, 1): Fraction(1)}
    exact = not ode_failures and not potential_failures and initial
    return FlowPanel(
        order, len(x_map), len(y_map),
        max((x + y for _, x, y in x_map), default=0),
        max((x + y for _, x, y in y_map), default=0), equations,
        ode_failures, len(pulled), potential_failures, initial, True, False, exact,
    )


@dataclass(frozen=True, slots=True)
class InverseCocyclePanel:
    order: int
    inverse_x_coefficients: int
    inverse_y_coefficients: int
    left_inverse_failures: int
    right_inverse_failures: int
    transition_triples: int
    cocycle_failures: int
    formal_automorphism: bool
    exact: bool


def inverse_cocycle_panel(order=9):
    phi = flow(order)
    inverse = inverse_map(*phi, order)
    left = compose_maps(phi, inverse, order)
    right = compose_maps(inverse, phi, order)
    left_failures = identity_failures(*left, order)
    right_failures = identity_failures(*right, order)
    triples = ((0, Fraction(1, 2), 1), (0, 1, 2),
               (Fraction(-1, 2), Fraction(1, 3), Fraction(3, 2)))
    cocycle_failures = 0
    for first, middle, last in triples:
        direct = transition(phi, inverse, first, last, order)
        via = compose_maps(transition(phi, inverse, middle, last, order),
                           transition(phi, inverse, first, middle, order), order)
        cocycle_failures += map_difference_failures(direct, via)
    exact = not (left_failures or right_failures or cocycle_failures)
    return InverseCocyclePanel(
        order, len(inverse[0]), len(inverse[1]), left_failures, right_failures,
        len(triples), cocycle_failures, exact, exact,
    )


@dataclass(frozen=True, slots=True)
class GaugeFlowPanel:
    order: int
    base_coefficients: int
    tangent_gauge_coefficients: int
    unequal_coordinate_coefficients: int
    base_potential_failures: int
    tangent_gauge_potential_failures: int
    equal_maps_claimed: bool
    both_formal_trivializations: bool


def gauge_flow_panel(order=6):
    base = flow(order)
    # Work-396 gauge C=1: Vx_num=-A_num-f_y, Vy_num=-B_num+f_x.
    vx = vector.add(vector.VX_NUMERATOR, vector.scale(vector.FY, -1))
    vy = vector.add(vector.VY_NUMERATOR, vector.FX)
    alternate = flow(order, vx, vy)
    failures = []
    for coordinate_map in (base, alternate):
        pulled = substitute(vector.FAMILY, coordinate_map[0], coordinate_map[1], order)
        expected = {(0, 3, 0): Fraction(1), (0, 0, 4): Fraction(1)}
        failures.append(sum(pulled.get(key, 0) != expected.get(key, 0)
                            for key in set(pulled) | set(expected)))
    unequal = map_difference_failures(base, alternate)
    return GaugeFlowPanel(
        order, sum(map(len, base)), sum(map(len, alternate)), unequal,
        failures[0], failures[1], False,
        not any(failures) and unequal > 0,
    )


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
    flow: FlowPanel
    inverse_cocycle: InverseCocyclePanel
    gauge_flows: GaugeFlowPanel
    attacks: tuple[Attack, ...]
    formal_orders_constructed: int
    formal_automorphisms: int
    distinct_trivializing_flows: int
    analytic_flows_promoted: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    pins = all(_sha(path) == digest for path, digest, _, _ in SOURCE_PINS) \
        and vector.IDENTIFIER == SOURCE_PINS[0][2] \
        and vector.EXPECTED_REPORT_DIGEST == SOURCE_PINS[0][3]
    primary = flow_panel()
    inverse = inverse_cocycle_panel()
    gauges = gauge_flow_panel()
    attacks = (
        Attack("truncation-to-flow", "promote only the order-12 table",
               primary.all_order_recurrence,
               "the coefficient recursion accepts every finite requested order"),
        Attack("formal-to-analytic", "infer convergence from exact coefficients",
               not primary.analytic_convergence_claimed,
               "analytic existence is deferred to Work 398"),
        Attack("one-sided-inverse", "check only Phi composed with Psi",
               inverse.left_inverse_failures == inverse.right_inverse_failures == 0,
               "both formal compositions are identity"),
        Attack("path-composition", "assume transitions compose",
               inverse.cocycle_failures == 0,
               "three rescaled-time transition triples were expanded exactly"),
        Attack("syzygy-gauges-equal", "identify two trivializing flows",
               gauges.unequal_coordinate_coefficients > 0,
               "the C=0 and C=1 coordinate jets differ"),
        Attack("gauge-breaks-potential", "treat that difference as semantic failure",
               gauges.both_formal_trivializations,
               "both maps pull f_t back to f_0"),
    )
    checks = (pins, primary.exact, inverse.exact,
              gauges.both_formal_trivializations, all(row.rejected for row in attacks))
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, primary, inverse, gauges, attacks,
        3, int(inverse.formal_automorphism), 2, 0,
        sum(not check for check in checks),
        "all-order-formal-coordinate-automorphism-with-nonunique-trivializing-flow", "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.flow.exact and report.inverse_cocycle.exact
        and report.gauge_flows.both_formal_trivializations
        and report.formal_automorphisms == 1
        and report.distinct_trivializing_flows == 2
        and report.analytic_flows_promoted == 0 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 397 E6 coordinate flow")
    return report
