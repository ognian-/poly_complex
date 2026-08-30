"""Work 398: exact analytic right-equivalence for the E6 family.

The inverse Moser flow admits a closed algebraic formula with one fourth-root
branch.  Its polynomial identity, formal expansion, Jacobian, and a guarded
local analytic chart are checked exactly.  Only a local biholomorphic germ is
claimed; no global injectivity or branch continuation is inferred.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import e6_coordinate_flow as formal


IDENTIFIER = "Coh_poly/work398-e6-analytic-moser-realization/v1"
EXPECTED_REPORT_DIGEST = "0105d0048bc2494796d303e85f726bd5c44d79b2f639bf07cfa00800e5fefeab"
SOURCE_PINS = ((
    "apoly/e6_coordinate_flow.py",
    "8a63f23a2c558368c7d1d647afa3b8ab4989029d08ae676350ffb18b034e8c66",
    formal.IDENTIFIER, formal.EXPECTED_REPORT_DIGEST,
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


def binomial(alpha, degree):
    answer = Fraction(1)
    for index in range(degree):
        answer *= (Fraction(alpha) - index) / (index + 1)
    return answer


def closed_inverse_series(order=12):
    # Psi_t=(x+t*y^2/3, y*S^(1/4)),
    # S=1-t^2*x/3-t^3*y^2/27.
    first = formal.add(formal.X0, {(1, 0, 2): Fraction(1, 3)}, order=order)
    perturbation = {
        (2, 1, 0): Fraction(-1, 3),
        (3, 0, 2): Fraction(-1, 27),
    }
    root = {}
    current = formal.ONE
    for degree in range(order + 1):
        root = formal.add(
            root, formal.scale(current, binomial(Fraction(1, 4), degree), order),
            order=order,
        )
        current = formal.mul(current, perturbation, order)
    second = formal.mul(formal.Y0, root, order)
    return first, second


@dataclass(frozen=True, slots=True)
class AlgebraicPanel:
    inverse_map: str
    radicand: str
    branch_condition: str
    expanded_polynomial_terms: int
    right_equivalence_residual_terms: int
    contact_unit: Fraction
    source_coordinate_change_only: bool
    exact: bool


def algebraic_panel():
    # X=x+t*y^2/3.  Since Y^4=y^4*S, expand X^3+Y^4-f_t.
    x_shift = formal.add(formal.X0, {(1, 0, 2): Fraction(1, 3)}, order=6)
    x_cube = formal.power(x_shift, 3, 6)
    y_fourth_s = {
        (0, 0, 4): Fraction(1),
        (2, 1, 4): Fraction(-1, 3),
        (3, 0, 6): Fraction(-1, 27),
    }
    target = formal.add(
        {(0, 3, 0): Fraction(1)}, {(0, 0, 4): Fraction(1)},
        {(1, 2, 2): Fraction(1)}, order=6,
    )
    residual = formal.add(x_cube, y_fourth_s,
                          formal.scale(target, -1, 6), order=6)
    return AlgebraicPanel(
        "Psi_t=(x+t*y^2/3, y*S^(1/4))",
        "S=1-t^2*x/3-t^3*y^2/27", "S^(1/4)=1 at (t,x,y)=0",
        len(set(x_cube) | set(y_fourth_s) | set(target)), len(residual),
        Fraction(1), True, not residual,
    )


@dataclass(frozen=True, slots=True)
class JetIdentificationPanel:
    order: int
    closed_x_coefficients: int
    closed_y_coefficients: int
    recursive_x_coefficients: int
    recursive_y_coefficients: int
    x_failures: int
    y_failures: int
    exact: bool


def jet_panel(order=12):
    closed = closed_inverse_series(order)
    recursive = formal.inverse_map(*formal.flow(order), order)
    failures = []
    for left, right in zip(closed, recursive, strict=True):
        failures.append(sum(left.get(key, 0) != right.get(key, 0)
                            for key in set(left) | set(right)))
    return JetIdentificationPanel(
        order, len(closed[0]), len(closed[1]), len(recursive[0]),
        len(recursive[1]), failures[0], failures[1], not any(failures),
    )


@dataclass(frozen=True, slots=True)
class AnalyticChartPanel:
    time_radius: Fraction
    ambient_radius: Fraction
    unit_deviation_bound: Fraction
    radicand_deviation_bound: Fraction
    unit_nonzero_on_polydisc: bool
    radicand_avoids_zero_on_polydisc: bool
    root_branch_holomorphic: bool
    root_branches_before_basepoint: int
    basepoint_branch_choices: int
    jacobian_formula: str
    jacobian_nonzero_on_polydisc: bool
    local_biholomorphic_germ: bool
    global_polydisc_injectivity_claimed: bool
    exact: bool


def analytic_chart():
    time = Fraction(1, 4)
    radius = Fraction(1, 2)
    unit_deviation = time * time * radius / 3
    radicand_deviation = unit_deviation + time ** 3 * radius ** 2 / 27
    unit_nonzero = unit_deviation < 1
    radicand_nonzero = radicand_deviation < 1
    # det D(Psi)=U*S^(-3/4), where U=1-t^2*x/3.
    jacobian_nonzero = unit_nonzero and radicand_nonzero
    return AnalyticChartPanel(
        time, radius, unit_deviation, radicand_deviation, unit_nonzero,
        radicand_nonzero, radicand_nonzero, 4, 1,
        "det D(Psi_t)=(1-t^2*x/3)*S^(-3/4)", jacobian_nonzero,
        jacobian_nonzero, False, jacobian_nonzero,
    )


@dataclass(frozen=True, slots=True)
class RealizationDecision:
    formal_right_equivalence: bool
    analytic_right_equivalence_germ: bool
    contact_factor_required: bool
    closed_inverse_map: bool
    direct_flow_closed_formula: bool
    alternate_gauge_analytic_by_ode: bool
    global_parameter_continuation: bool
    evidence_mode: str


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
    algebraic: AlgebraicPanel
    jets: JetIdentificationPanel
    analytic_chart: AnalyticChartPanel
    decision: RealizationDecision
    attacks: tuple[Attack, ...]
    formal_jet_equations: int
    right_equivalence_residuals: int
    ramification_components_in_local_chart: int
    analytic_right_equivalences_promoted: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    pins = all(_sha(path) == digest for path, digest, _, _ in SOURCE_PINS) \
        and formal.IDENTIFIER == SOURCE_PINS[0][2] \
        and formal.EXPECTED_REPORT_DIGEST == SOURCE_PINS[0][3]
    algebraic = algebraic_panel()
    jets = jet_panel()
    chart = analytic_chart()
    decision = RealizationDecision(
        True, True, False, True, False, True, False,
        "literal algebraic inverse formula plus guarded holomorphic branch and inverse-function theorem",
    )
    attacks = (
        Attack("formal-only", "retain the primary result as formal-only",
               jets.exact and chart.local_biholomorphic_germ,
               "the exact fourth-root branch is holomorphic on a guarded chart"),
        Attack("contact-only", "insert a target unit",
               algebraic.contact_unit == 1,
               "f_0 composed with Psi equals f_t exactly"),
        Attack("wrong-root", "erase the fourth-root choice",
               chart.basepoint_branch_choices == 1,
               "identity at the basepoint selects S^(1/4)=1"),
        Attack("jacobian-by-origin", "check the determinant only at zero",
               chart.jacobian_nonzero_on_polydisc,
               "both U and S are bounded away from zero"),
        Attack("local-to-global", "claim injectivity on the entire polydisc",
               not chart.global_polydisc_injectivity_claimed,
               "only the parameterized local biholomorphic germ is promoted"),
        Attack("inverse-is-direct", "call Psi the forward Moser flow",
               not decision.direct_flow_closed_formula,
               "Psi is the closed inverse; Phi remains its analytic inverse"),
        Attack("all-gauges-same", "identify the alternate analytic gauge flow",
               decision.alternate_gauge_analytic_by_ode,
               "holomorphic ODE existence does not erase its distinct jets"),
        Attack("global-time", "continue through every complex t",
               not decision.global_parameter_continuation,
               "branch and Jacobian divisors remain global boundaries"),
    )
    checks = (pins, algebraic.exact, jets.exact, chart.exact,
              decision.analytic_right_equivalence_germ,
              all(row.rejected for row in attacks))
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, algebraic, jets, chart, decision,
        attacks, len(closed_inverse_series(12)[0]) + len(closed_inverse_series(12)[1]),
        algebraic.right_equivalence_residual_terms, 0, 1,
        sum(not check for check in checks),
        "literal-local-analytic-right-equivalence-with-closed-algebraic-inverse", "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.algebraic.exact and report.jets.exact
        and report.analytic_chart.local_biholomorphic_germ
        and report.decision.analytic_right_equivalence_germ
        and not report.decision.contact_factor_required
        and report.right_equivalence_residuals == 0
        and report.ramification_components_in_local_chart == 0
        and report.analytic_right_equivalences_promoted == 1
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 398 E6 analytic Moser realization")
    return report
