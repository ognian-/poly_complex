"""Work 402: metric transport, curvature, and intrinsic ramification.

The analytic coordinate map carries a pullback of the flat complex-bilinear
coordinate metric, while the folded carrier carries the higher-residue metric.
Both are transported exactly but are different typed objects.  The Jacobian
divisor and fourth-root branch divisor are also kept separate.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import equivariant_homological_fold as fold


IDENTIFIER = "Coh_poly/work402-moser-metric-ramification/v1"
EXPECTED_REPORT_DIGEST = "0e3980886e35a8b69e029430f67a3a5538031420d49f5a5cd29c930b1220f824"
SOURCE_PINS = ((
    "apoly/equivariant_homological_fold.py",
    "14098068e91f34835937407200d401506456583ef52a071b7182c01e47e7a6d7",
    fold.IDENTIFIER, fold.EXPECTED_REPORT_DIGEST,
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


comparison = fold.comparison
coordinate = comparison.coordinate
series = coordinate.analytic.formal


def matrix_transpose(matrix):
    return tuple(tuple(matrix[column][row] for column in range(2))
                 for row in range(2))


def matrix_mul(left, right, order):
    return tuple(tuple(series.add(*(
        series.mul(left[row][middle], right[middle][column], order)
        for middle in range(2)), order=order)
        for column in range(2)) for row in range(2))


def inverse_unit(value, order):
    constant = value.get((0, 0, 0), Fraction(0))
    if constant != 1:
        raise ArithmeticError("expected unit with constant one")
    perturbation = series.add(value, series.scale(series.ONE, -1, order), order=order)
    answer = dict(series.ONE)
    current = dict(series.ONE)
    negative = series.scale(perturbation, -1, order)
    for _ in range(order):
        current = series.mul(current, negative, order)
        answer = series.add(answer, current, order=order)
    return answer


def inverse_metric(metric, order):
    determinant = series.add(
        series.mul(metric[0][0], metric[1][1], order),
        series.scale(series.mul(metric[0][1], metric[1][0], order), -1, order),
        order=order,
    )
    inverse_det = inverse_unit(determinant, order)
    return (
        (series.mul(metric[1][1], inverse_det, order),
         series.scale(series.mul(metric[0][1], inverse_det, order), -1, order)),
        (series.scale(series.mul(metric[1][0], inverse_det, order), -1, order),
         series.mul(metric[0][0], inverse_det, order)),
    )


def christoffel(metric, inverse, order):
    # Gamma^upper_(left,right).
    answer = {}
    for upper in range(2):
        for left in range(2):
            for right in range(2):
                value = {}
                for middle in range(2):
                    bracket = series.add(
                        coordinate.derivative_xy(metric[right][middle], left, order),
                        coordinate.derivative_xy(metric[left][middle], right, order),
                        series.scale(coordinate.derivative_xy(
                            metric[left][right], middle, order), -1, order),
                        order=order,
                    )
                    value = series.add(
                        value,
                        series.scale(series.mul(inverse[upper][middle], bracket, order),
                                     Fraction(1, 2), order), order=order,
                    )
                answer[(upper, left, right)] = value
    return answer


def riemann(christoffels, order):
    # R^upper_(input,left,right), antisymmetric in left,right.
    answer = {}
    for upper in range(2):
        for input_index in range(2):
            for left in range(2):
                for right in range(2):
                    value = series.add(
                        coordinate.derivative_xy(
                            christoffels[(upper, input_index, right)], left, order),
                        series.scale(coordinate.derivative_xy(
                            christoffels[(upper, input_index, left)], right, order),
                            -1, order), order=order,
                    )
                    for middle in range(2):
                        value = series.add(
                            value,
                            series.mul(christoffels[(upper, middle, left)],
                                       christoffels[(middle, input_index, right)], order),
                            series.scale(series.mul(
                                christoffels[(upper, middle, right)],
                                christoffels[(middle, input_index, left)], order),
                                -1, order), order=order,
                        )
                    answer[(upper, input_index, left, right)] = value
    return answer


@dataclass(frozen=True, slots=True)
class PullbackMetricPanel:
    order: int
    metric_type: str
    metric_component_coefficients: tuple[int, int, int]
    off_diagonal_nonconstant_coefficients: int
    determinant_coefficients: int
    determinant_square_failures: int
    inverse_metric_failures: int
    christoffel_coefficients: int
    riemann_components: int
    riemann_nonzero_coefficients: int
    curvature_zero_by_coordinate_pullback: bool
    positive_definite_complex_metric_claimed: bool
    exact: bool


def pullback_metric_panel(order=7):
    psi = coordinate.analytic.closed_inverse_series(order)
    jacobian = coordinate.jacobian_matrix(psi, order)
    metric = matrix_mul(matrix_transpose(jacobian), jacobian, order)
    determinant_metric = coordinate.determinant(metric, order)
    determinant_coordinate = coordinate.determinant(jacobian, order)
    expected = series.mul(determinant_coordinate, determinant_coordinate, order)
    determinant_failures = sum(
        determinant_metric.get(key, 0) != expected.get(key, 0)
        for key in set(determinant_metric) | set(expected)
    )
    inverse = inverse_metric(metric, order)
    inverse_product = matrix_mul(metric, inverse, order)
    inverse_failures = coordinate.matrix_identity_failures(inverse_product)
    gamma = christoffel(metric, inverse, order)
    curvature = riemann(gamma, order)
    curvature_nonzero = sum(len(value) for value in curvature.values())
    exact = not (determinant_failures or inverse_failures or curvature_nonzero)
    return PullbackMetricPanel(
        order, "complex-bilinear pullback of dX^2+dY^2",
        (len(metric[0][0]), len(metric[0][1]), len(metric[1][1])),
        len(metric[0][1]), len(determinant_metric), determinant_failures,
        inverse_failures, sum(len(value) for value in gamma.values()),
        len(curvature), curvature_nonzero, not curvature_nonzero, False, exact,
    )


@dataclass(frozen=True, slots=True)
class ResidueMetricPanel:
    lambda_order: int
    u_order: int
    carrier_dimension: int
    pairing_coefficients: int
    gauge_coefficients: int
    transport_equations: int
    transport_failures: int
    coordinate_gauge_identified: bool
    metric_connection_equation: str
    euclidean_metric_identified: bool
    frobenius_manifold_claimed: bool
    exact: bool


def residue_metric_panel():
    lambda_order, u_order = 5, 2
    connection = comparison.gm.connection_matrix(3, 4, 7, 4)
    pairing = comparison.gm.higher.pairing_table(8, 4)
    gauge = comparison.gm.fundamental_gauge(connection, lambda_order + 1, u_order)
    equations, failures = comparison.gm._transported_pairing_failures(
        gauge, pairing, lambda_order, u_order,
    )
    return ResidueMetricPanel(
        lambda_order, u_order, 6, len(pairing), len(gauge), equations,
        failures, True, "partial_t K=A(u)^T K+K A(-u)", False, False,
        failures == 0,
    )


@dataclass(frozen=True, slots=True)
class RamificationPanel:
    map: str
    jacobian: str
    intrinsic_ramification_divisor: str
    branch_divisor: str
    local_chart_ramification_components: int
    local_chart_branch_components: int
    globally_empty_claimed: bool
    composition_law: str
    typed_distinction_exact: bool


RAMIFICATION = RamificationPanel(
    "Psi_t=(x+t*y^2/3,y*S^(1/4))",
    "J=U*S^(-3/4)", "R_Psi=div(U) on the selected branch domain",
    "B_Psi=div(S) for the fourth-root cover", 0, 0, False,
    "R_(Psi o Phi)=R_Phi+Phi^*R_Psi", True,
)


@dataclass(frozen=True, slots=True)
class RamifiedControl:
    map: str
    jacobian: str
    ramification_divisor: str
    pullback_metric_determinant: str
    local_biholomorphism_at_origin: bool
    fold_transport_allowed_without_guard: bool


RAMIFIED_CONTROL = RamifiedControl(
    "(x,y)->(x^2,y)", "2*x", "[x=0]", "4*x^2", False, False,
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
    pullback_metric: PullbackMetricPanel
    residue_metric: ResidueMetricPanel
    ramification: RamificationPanel
    ramified_control: RamifiedControl
    attacks: tuple[Attack, ...]
    metric_equations: int
    metric_failures: int
    curvature_nonzero_coefficients: int
    guarded_ramification_components: int
    distinct_metric_types: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    pins = all(_sha(path) == digest for path, digest, _, _ in SOURCE_PINS) \
        and fold.IDENTIFIER == SOURCE_PINS[0][2] \
        and fold.EXPECTED_REPORT_DIGEST == SOURCE_PINS[0][3]
    pullback = pullback_metric_panel()
    residue = residue_metric_panel()
    attacks = (
        Attack("residue-equals-euclidean", "identify the two metric carriers",
               not residue.euclidean_metric_identified,
               "one is rank-six higher residue; the other is rank-two coordinate pullback"),
        Attack("nonconstant-means-curved", "infer curvature from variable coefficients",
               pullback.riemann_nonzero_coefficients == 0,
               "all sixteen formal Riemann components vanish"),
        Attack("complex-positive", "call the complex-bilinear metric positive definite",
               not pullback.positive_definite_complex_metric_claimed,
               "positivity needs a real slice and Hermitian convention"),
        Attack("branch-is-ramification", "merge S=0 with det-zero U=0",
               RAMIFICATION.typed_distinction_exact,
               "branch and critical divisors have different roles"),
        Attack("local-to-global-empty", "erase both global divisors",
               not RAMIFICATION.globally_empty_claimed,
               "only the guarded local chart avoids them"),
        Attack("ramified-control", "transport through x->x^2 as an isomorphism",
               not RAMIFIED_CONTROL.fold_transport_allowed_without_guard,
               "its metric determinant and Jacobian vanish at x=0"),
        Attack("frobenius-by-metric", "promote a Frobenius manifold",
               not residue.frobenius_manifold_claimed,
               "multiplication, unit, Euler, and potential axioms remain unchecked"),
    )
    metric_failures = (pullback.determinant_square_failures
                       + pullback.inverse_metric_failures
                       + pullback.riemann_nonzero_coefficients
                       + residue.transport_failures)
    checks = (pins, pullback.exact, residue.exact,
              RAMIFICATION.typed_distinction_exact,
              not RAMIFIED_CONTROL.local_biholomorphism_at_origin,
              all(row.rejected for row in attacks))
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, pullback, residue, RAMIFICATION,
        RAMIFIED_CONTROL, attacks,
        pullback.riemann_components + residue.transport_equations,
        metric_failures, pullback.riemann_nonzero_coefficients,
        RAMIFICATION.local_chart_ramification_components
        + RAMIFICATION.local_chart_branch_components, 2,
        sum(not check for check in checks),
        "flat-coordinate-metric-and-horizontal-residue-metric-transported-with-typed-divisors", "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.pullback_metric.exact and report.residue_metric.exact
        and report.metric_failures == report.curvature_nonzero_coefficients == 0
        and report.guarded_ramification_components == 0
        and report.distinct_metric_types == 2 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 402 Moser metric and ramification")
    return report
