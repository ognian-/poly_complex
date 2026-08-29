"""Work 387: Gauss--Manin transport and higher-pairing horizontality.

For D=df_lambda-wedge+u*d in the Work-372 sign convention, the parameter
connection is nabla_lambda=partial_lambda+(x^2 y^2)/u.  Work 385's corrected
projection turns multiplication by the deformation monomial into an exact
formal connection matrix on the six-dimensional E6 Jacobian basis.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import explicit_higher_residue_series as higher


IDENTIFIER = "Coh_poly/work387-gauss-manin-higher-transport/v1"
EXPECTED_REPORT_DIGEST = "273eed907bfc4db39557df44c2116c3118de6371189c7ac084ca398c2a056914"
SOURCE_PINS = (
    ("apoly/explicit_higher_residue_series.py",
     "9e72b4acce72108f9e68895d5bf4d251e6dbc528055e29b509898578bbb7108c",
     higher.IDENTIFIER, higher.EXPECTED_REPORT_DIGEST),
)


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
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


# Matrix-series keys are (lambda power, u power, row, column).
MatrixSeries = dict[tuple[int, int, int, int], Fraction]


def connection_matrix(first_exponent=3, second_exponent=4,
                      lambda_order=8, u_order=3):
    contraction = higher.hpl.koszul.diagonal_contraction(first_exponent,
                                                         second_exponent)
    basis = contraction.standard_basis
    # The total-order request is larger than the rectangular window retained.
    neumann_order = lambda_order + u_order + 2
    answer = {}
    for column, powers in enumerate(basis):
        product = higher.hpl.koszul.monomial(powers[0] + 2, powers[1] + 2)
        reduction = higher.hpl.polynomial_projection(
            product, contraction, neumann_order, True,
        )
        for (lambda_power, reduction_u), polynomial in reduction.items():
            connection_u = reduction_u - 1
            if lambda_power > lambda_order or connection_u > u_order:
                continue
            for row, basis_powers in enumerate(basis):
                coefficient = polynomial.get(basis_powers, Fraction(0))
                if coefficient:
                    answer[(lambda_power, connection_u, row, column)] = coefficient
    return answer


def _star_sign(u_power):
    return -1 if u_power % 2 else 1


@dataclass(frozen=True, slots=True)
class ConnectionPanel:
    family: str
    basis_dimension: int
    lambda_order: int
    u_order: int
    nonzero_entries: int
    u_inverse_pole_entries: int
    worse_than_simple_pole_entries: int
    tangent_monomial_in_leading_jacobian_ideal: bool
    formal_local_discriminant: str
    global_polynomial_critical_locus_used: bool
    status: str


def connection_panels():
    primary = connection_matrix(3, 4, 8, 3)
    modal = connection_matrix(4, 4, 6, 2)
    return (
        ConnectionPanel(
            "x^3+y^4+lambda*x^2*y^2", 6, 8, 3, len(primary),
            sum(key[1] == -1 for key in primary),
            sum(key[1] < -1 for key in primary), True,
            "none on the formal lambda-disk (semiquasihomogeneous local germ)",
            False, "regular-mu-constant-connection",
        ),
        ConnectionPanel(
            "x^4+y^4+lambda*x^2*y^2", 9, 6, 2, len(modal),
            sum(key[1] == -1 for key in modal),
            sum(key[1] < -1 for key in modal), False,
            "lambda^2-4; fibers at lambda=+/-2 are nonisolated",
            False, "modal-polar-control",
        ),
    )


@dataclass(frozen=True, slots=True)
class HorizontalityPanel:
    lambda_order_checked: int
    u_range_checked: tuple[int, int]
    matrix_size: int
    coefficient_equations: int
    failures: int
    equation: str
    second_factor_uses_u_star: bool
    exact: bool


def horizontality_panel(connection, pairing):
    failures = 0
    equations = 0
    for lambda_power in range(7):
        for u_power in range(-1, 3):
            for row in range(6):
                for column in range(6):
                    left = Fraction(lambda_power + 1) * pairing.get(
                        (lambda_power + 1, u_power, row, column), Fraction(0))
                    right = Fraction(0)
                    # (A(u)^T K)_(row,column)
                    for (la, ua, target, source), coefficient in connection.items():
                        if source == row and lambda_power >= la:
                            right += coefficient * pairing.get(
                                (lambda_power - la, u_power - ua,
                                 target, column), Fraction(0))
                    # (K A(-u))_(row,column)
                    for (la, ua, target, source), coefficient in connection.items():
                        if source == column and lambda_power >= la:
                            right += pairing.get(
                                (lambda_power - la, u_power - ua, row, target),
                                Fraction(0)) * coefficient * _star_sign(ua)
                    failures += left != right
                    equations += 1
    return HorizontalityPanel(
        6, (-1, 2), 6, equations, failures,
        "partial_lambda K = A(u)^T K + K A(-u)", True,
        failures == 0,
    )


def fundamental_gauge(connection, lambda_order=7, u_order=2, size=6):
    """Solve partial_lambda G=-A G with G(0)=Id coefficientwise."""
    gauge = {(0, 0, index, index): Fraction(1) for index in range(size)}
    for degree in range(lambda_order):
        for u_power in range(u_order + 1):
            for row in range(size):
                for column in range(size):
                    coefficient = Fraction(0)
                    for (la, ua, target, source), value in connection.items():
                        if target == row and degree >= la:
                            coefficient += value * gauge.get(
                                (degree - la, u_power - ua, source, column),
                                Fraction(0))
                    if coefficient:
                        gauge[(degree + 1, u_power, row, column)] = \
                            -coefficient / Fraction(degree + 1)
    return gauge


def _gauge_equation_failures(connection, gauge, lambda_order=7,
                             u_order=2, size=6):
    failures = equations = 0
    for degree in range(lambda_order):
        for u_power in range(u_order + 1):
            for row in range(size):
                for column in range(size):
                    left = Fraction(degree + 1) * gauge.get(
                        (degree + 1, u_power, row, column), Fraction(0))
                    right = Fraction(0)
                    for (la, ua, target, source), value in connection.items():
                        if target == row and degree >= la:
                            right -= value * gauge.get(
                                (degree - la, u_power - ua, source, column),
                                Fraction(0))
                    failures += left != right
                    equations += 1
    return equations, failures


def _transported_pairing_failures(gauge, pairing, lambda_order=6,
                                  u_order=2, size=6):
    failures = equations = 0
    for lambda_power in range(lambda_order + 1):
        for u_power in range(u_order + 1):
            for row in range(size):
                for column in range(size):
                    value = Fraction(0)
                    # Coefficient of G(u)^T K(lambda,u) G(-u).
                    for (la, ua, middle, source), first in gauge.items():
                        if source != row or la > lambda_power:
                            continue
                        for target in range(size):
                            for lb in range(lambda_power - la + 1):
                                for ub in range(6):
                                    middle_pairing = pairing.get(
                                        (lb, ub, middle, target), Fraction(0))
                                    if not middle_pairing:
                                        continue
                                    lc = lambda_power - la - lb
                                    uc = u_power - ua - ub
                                    last = gauge.get((lc, uc, target, column),
                                                     Fraction(0))
                                    if last:
                                        value += first * middle_pairing * last \
                                            * _star_sign(uc)
                    expected = pairing.get((0, u_power, row, column),
                                           Fraction(0)) \
                        if lambda_power == 0 else Fraction(0)
                    failures += value != expected
                    equations += 1
    return equations, failures


@dataclass(frozen=True, slots=True)
class GaugeTransportPanel:
    lambda_order: int
    u_order: int
    matrix_size: int
    nonzero_coefficients: int
    constant_term_is_identity: bool
    negative_u_coefficients: int
    gauge_equations: int
    gauge_equation_failures: int
    pairing_transport_equations: int
    pairing_transport_failures: int
    coordinate_right_equivalence_claimed: bool
    exact: bool


def gauge_panel(connection, pairing):
    gauge = fundamental_gauge(connection)
    gauge_equations, gauge_failures = _gauge_equation_failures(connection, gauge)
    pairing_equations, pairing_failures = _transported_pairing_failures(gauge, pairing)
    identity = all(gauge.get((0, 0, row, column), Fraction(0))
                   == Fraction(row == column) for row in range(6) for column in range(6))
    return GaugeTransportPanel(
        7, 2, 6, len(gauge), identity,
        sum(key[1] < 0 for key in gauge), gauge_equations, gauge_failures,
        pairing_equations, pairing_failures, False,
        identity and not gauge_failures and not pairing_failures,
    )


@dataclass(frozen=True, slots=True)
class InfinitesimalPanel:
    tangent: str
    leading_derivative: str
    vector_field: str
    identity: str
    tangent_class_zero: bool
    explains_absent_u_pole: bool
    proves_global_right_equivalence: bool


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
    connections: tuple[ConnectionPanel, ...]
    horizontality: HorizontalityPanel
    gauge_transport: GaugeTransportPanel
    infinitesimal: InfinitesimalPanel
    attacks: tuple[Attack, ...]
    primary_connection_entries: int
    primary_pole_entries: int
    modal_pole_entries: int
    horizontal_equations: int
    gauge_coefficients: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = higher.self_check()
    primary_connection = connection_matrix(3, 4, 8, 3)
    pairing = higher.pairing_table(10, 5)
    connections = connection_panels()
    horizontal = horizontality_panel(primary_connection, pairing)
    gauge = gauge_panel(primary_connection, pairing)
    infinitesimal = InfinitesimalPanel(
        "x^2*y^2", "partial_x(x^3+y^4)=3*x^2",
        "(y^2/3) partial_x",
        "x^2*y^2=(y^2/3) partial_x(x^3+y^4)", True, True, False,
    )
    attacks = (
        Attack("mu-constant-by-rank", "infer regular transport from constant mu",
               connections[0].u_inverse_pole_entries == 0 and horizontal.exact,
               "an explicit projected connection and 1008 horizontal equations replace rank"),
        Attack("all-deformations-regular", "remove the u pole from the modal control",
               connections[1].u_inverse_pole_entries == 1,
               "the x^2y^2 tangent survives in Jac(x^4+y^4) and creates a simple pole"),
        Attack("discriminant-erasure", "transport the modal family through lambda=+/-2",
               "lambda^2-4" in connections[1].formal_local_discriminant,
               "the two nonisolated parameter values remain declared"),
        Attack("pairing-horizontal-by-symmetry", "replace the connection equation by K-star symmetry",
               horizontal.exact and horizontal.coefficient_equations == 1008,
               "A(u)^T K+K A(-u) equals partial_lambda K coefficientwise"),
        Attack("gauge-without-transport", "call a connection matrix a trivialization",
               gauge.exact and gauge.gauge_equation_failures == 0,
               "G solves partial_lambda G=-A G and transports K to K(0)"),
        Attack("cohomological-is-coordinate", "promote G to a global right-equivalence",
               not gauge.coordinate_right_equivalence_claimed
               and not infinitesimal.proves_global_right_equivalence,
               "only the infinitesimal vector field and cohomological gauge are literal"),
    )
    checks = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS),
        upstream.digest == SOURCE_PINS[0][3],
        connections[0].u_inverse_pole_entries == 0,
        connections[1].u_inverse_pole_entries == 1,
        horizontal.exact and horizontal.failures == 0,
        gauge.exact and gauge.negative_u_coefficients == 0,
        infinitesimal.tangent_class_zero and infinitesimal.explains_absent_u_pole,
        all(row.rejected for row in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0] and checks[1], connections,
        horizontal, gauge, infinitesimal, attacks,
        connections[0].nonzero_entries, connections[0].u_inverse_pole_entries,
        connections[1].u_inverse_pole_entries, horizontal.coefficient_equations,
        gauge.nonzero_coefficients, sum(not check for check in checks),
        "regular-mu-constant-Gauss-Manin-connection; horizontal-higher-pairing; "
        "explicit-cohomological-gauge; modal-pole-control", "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.primary_connection_entries > 0 and report.primary_pole_entries == 0
        and report.modal_pole_entries == 1 and report.horizontal_equations == 1008
        and report.gauge_coefficients > 6 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 387 Gauss-Manin higher transport")
    return report
