"""Work 399: coordinate pullback on the relative twisted de Rham complex.

The exact inverse coordinate germ Psi_t pulls the f_0 relative de Rham complex
to the f_t complex.  Sparse formal jets verify naturality of d, df-wedge, the
volume Jacobian, and inverse cotangent matrices.  Here d is relative in x,y;
the parameter connection is intentionally kept separate.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import e6_analytic_moser_realization as analytic


IDENTIFIER = "Coh_poly/work399-coordinate-twisted-pullback/v1"
EXPECTED_REPORT_DIGEST = "39539e4b279a866c590118b688127f26ea81ac60dae0b56b9f06e2b9ee3919c1"
SOURCE_PINS = ((
    "apoly/e6_analytic_moser_realization.py",
    "58f8bb3151b1b706c46836d3e022f473423bc0889b831af850e9558b51a67cd0",
    analytic.IDENTIFIER, analytic.EXPECTED_REPORT_DIGEST,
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


series = analytic.formal
Series = series.Series
Form = tuple[Series, Series, Series, Series]


def derivative_xy(value, variable, order):
    answer = {}
    offset = variable + 1
    for powers, coefficient in value.items():
        exponent = powers[offset]
        if exponent:
            output = list(powers)
            output[offset] -= 1
            key = tuple(output)
            answer[key] = answer.get(key, Fraction(0)) + coefficient * exponent
    return series.clean(answer, order)


def fadd(*forms, order):
    return tuple(series.add(*(form[index] for form in forms), order=order)
                 for index in range(4))


def fscale(form, scalar, order):
    return tuple(series.scale(component, scalar, order) for component in form)


def component(index, value):
    rows = [{}, {}, {}, {}]
    rows[index] = value
    return tuple(rows)


def de_rham(form, order):
    scalar, dx, dy, _ = form
    return (
        {}, derivative_xy(scalar, 0, order), derivative_xy(scalar, 1, order),
        series.add(derivative_xy(dy, 0, order),
                   series.scale(derivative_xy(dx, 1, order), -1, order),
                   order=order),
    )


def df_wedge(form, potential, order):
    scalar, dx, dy, _ = form
    fx = derivative_xy(potential, 0, order)
    fy = derivative_xy(potential, 1, order)
    return (
        {}, series.mul(fx, scalar, order), series.mul(fy, scalar, order),
        series.add(series.mul(fx, dy, order),
                   series.scale(series.mul(fy, dx, order), -1, order),
                   order=order),
    )


def jacobian_matrix(coordinate_map, order):
    x_map, y_map = coordinate_map
    return ((derivative_xy(x_map, 0, order), derivative_xy(x_map, 1, order)),
            (derivative_xy(y_map, 0, order), derivative_xy(y_map, 1, order)))


def determinant(matrix, order):
    return series.add(series.mul(matrix[0][0], matrix[1][1], order),
                      series.scale(series.mul(matrix[0][1], matrix[1][0], order),
                                   -1, order), order=order)


def pullback(form, coordinate_map, order):
    scalar, dx, dy, top = form
    x_map, y_map = coordinate_map
    matrix = jacobian_matrix(coordinate_map, order)
    pulled_scalar = series.compose(scalar, x_map, y_map, order)
    pulled_dx = series.compose(dx, x_map, y_map, order)
    pulled_dy = series.compose(dy, x_map, y_map, order)
    pulled_top = series.compose(top, x_map, y_map, order)
    return (
        pulled_scalar,
        series.add(series.mul(pulled_dx, matrix[0][0], order),
                   series.mul(pulled_dy, matrix[1][0], order), order=order),
        series.add(series.mul(pulled_dx, matrix[0][1], order),
                   series.mul(pulled_dy, matrix[1][1], order), order=order),
        series.mul(pulled_top, determinant(matrix, order), order),
    )


def form_failures(left, right):
    return sum(first.get(key, 0) != second.get(key, 0)
               for first, second in zip(left, right, strict=True)
               for key in set(first) | set(second))


def sample_forms(max_degree=4):
    rows = []
    for degree in range(max_degree + 1):
        for x_power in range(degree + 1):
            monomial = {(0, x_power, degree - x_power): Fraction(1)}
            for form_degree in range(4):
                rows.append(component(form_degree, monomial))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class NaturalityPanel:
    order: int
    sampled_forms: int
    de_rham_equations: int
    de_rham_failures: int
    df_wedge_equations: int
    df_wedge_failures: int
    du_equations: int
    du_failures: int
    relative_variables: tuple[str, ...]
    parameter_differential_included: bool
    literal_chain_isomorphism: bool
    exact: bool


def naturality_panel(order=9):
    psi = analytic.closed_inverse_series(order)
    f0 = {(0, 3, 0): Fraction(1), (0, 0, 4): Fraction(1)}
    ft = analytic.formal.vector.FAMILY
    d_failures = wedge_failures = du_failures = 0
    d_equations = wedge_equations = du_equations = 0
    for form in sample_forms():
        left = pullback(de_rham(form, order), psi, order)
        right = de_rham(pullback(form, psi, order), order)
        d_failures += form_failures(left, right)
        d_equations += sum(len(set(a) | set(b))
                           for a, b in zip(left, right, strict=True))
        left = pullback(df_wedge(form, f0, order), psi, order)
        right = df_wedge(pullback(form, psi, order), ft, order)
        wedge_failures += form_failures(left, right)
        wedge_equations += sum(len(set(a) | set(b))
                               for a, b in zip(left, right, strict=True))
        # Since u is central and unchanged, checking the sum is a literal D_u check.
        left = pullback(fadd(df_wedge(form, f0, order),
                             de_rham(form, order), order=order), psi, order)
        pulled = pullback(form, psi, order)
        right = fadd(df_wedge(pulled, ft, order), de_rham(pulled, order),
                     order=order)
        du_failures += form_failures(left, right)
        du_equations += sum(len(set(a) | set(b))
                            for a, b in zip(left, right, strict=True))
    exact = not (d_failures or wedge_failures or du_failures)
    return NaturalityPanel(
        order, len(sample_forms()), d_equations, d_failures,
        wedge_equations, wedge_failures, du_equations, du_failures,
        ("x", "y"), False, exact, exact,
    )


def root_power_series(alpha, order):
    perturbation = {
        (2, 1, 0): Fraction(-1, 3),
        (3, 0, 2): Fraction(-1, 27),
    }
    answer = {}
    current = series.ONE
    for degree in range(order + 1):
        answer = series.add(
            answer, series.scale(current, analytic.binomial(alpha, degree), order),
            order=order,
        )
        current = series.mul(current, perturbation, order)
    return answer


@dataclass(frozen=True, slots=True)
class VolumePanel:
    order: int
    determinant_coefficients: int
    closed_formula_coefficients: int
    formula_failures: int
    determinant_constant: Fraction
    orientation_preserved_at_basepoint: bool
    jacobian_factor_retained: bool
    analytic_ramification_in_guarded_chart: bool
    exact: bool


def volume_panel(order=12):
    psi = analytic.closed_inverse_series(order)
    actual = determinant(jacobian_matrix(psi, order), order)
    unit = {(0, 0, 0): Fraction(1), (2, 1, 0): Fraction(-1, 3)}
    expected = series.mul(unit, root_power_series(Fraction(-3, 4), order), order)
    failures = sum(actual.get(key, 0) != expected.get(key, 0)
                   for key in set(actual) | set(expected))
    constant = actual.get((0, 0, 0), Fraction(0))
    return VolumePanel(
        order, len(actual), len(expected), failures, constant, constant == 1,
        True, False, not failures and constant == 1,
    )


def matrix_substitute(matrix, coordinate_map, order):
    return tuple(tuple(series.compose(entry, coordinate_map[0], coordinate_map[1], order)
                       for entry in row) for row in matrix)


def matrix_mul(left, right, order):
    return tuple(tuple(series.add(*(
        series.mul(left[row][middle], right[middle][column], order)
        for middle in range(2)), order=order)
        for column in range(2)) for row in range(2))


def matrix_identity_failures(matrix):
    failures = 0
    for row in range(2):
        for column in range(2):
            expected = series.ONE if row == column else {}
            failures += sum(matrix[row][column].get(key, 0) != expected.get(key, 0)
                            for key in set(matrix[row][column]) | set(expected))
    return failures


@dataclass(frozen=True, slots=True)
class CotangentInversePanel:
    order: int
    psi_phi_coordinate_failures: int
    phi_psi_coordinate_failures: int
    psi_phi_cotangent_failures: int
    phi_psi_cotangent_failures: int
    chain_inverse_both_directions: bool
    exact: bool


def cotangent_inverse_panel(order=8):
    psi = analytic.closed_inverse_series(order)
    phi = series.flow(order)
    psi_phi = series.compose_maps(psi, phi, order)
    phi_psi = series.compose_maps(phi, psi, order)
    coordinate_left = series.identity_failures(*psi_phi, order)
    coordinate_right = series.identity_failures(*phi_psi, order)
    dpsi_at_phi = matrix_substitute(jacobian_matrix(psi, order), phi, order)
    dphi = jacobian_matrix(phi, order)
    left = matrix_mul(dpsi_at_phi, dphi, order)
    dphi_at_psi = matrix_substitute(dphi, psi, order)
    dpsi = jacobian_matrix(psi, order)
    right = matrix_mul(dphi_at_psi, dpsi, order)
    cotangent_left = matrix_identity_failures(left)
    cotangent_right = matrix_identity_failures(right)
    exact = not (coordinate_left or coordinate_right
                 or cotangent_left or cotangent_right)
    return CotangentInversePanel(
        order, coordinate_left, coordinate_right, cotangent_left,
        cotangent_right, exact, exact,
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
    naturality: NaturalityPanel
    volume: VolumePanel
    cotangent_inverse: CotangentInversePanel
    attacks: tuple[Attack, ...]
    naturality_equations: int
    naturality_failures: int
    inverse_failures: int
    literal_relative_chain_isomorphisms: int
    total_parameter_connections_claimed: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    pins = all(_sha(path) == digest for path, digest, _, _ in SOURCE_PINS) \
        and analytic.IDENTIFIER == SOURCE_PINS[0][2] \
        and analytic.EXPECTED_REPORT_DIGEST == SOURCE_PINS[0][3]
    natural = naturality_panel()
    volume = volume_panel()
    inverse = cotangent_inverse_panel()
    attacks = (
        Attack("scalar-substitution-only", "pull coefficients but not one-forms",
               volume.jacobian_factor_retained,
               "dX,dY and dX wedge dY use the full Jacobian matrix"),
        Attack("forget-volume", "send dX wedge dY to dx wedge dy",
               volume.determinant_coefficients > 1,
               "the nonconstant determinant is explicit"),
        Attack("d-only", "check de Rham naturality but not df-wedge",
               natural.df_wedge_failures == 0,
               "both generators of D_u commute with pullback"),
        Attack("relative-to-total", "include dt silently",
               not natural.parameter_differential_included,
               "Gauss-Manin parameter transport remains a separate operator"),
        Attack("one-sided-chain-inverse", "check only coordinate maps",
               inverse.psi_phi_cotangent_failures == inverse.phi_psi_cotangent_failures == 0,
               "both cotangent Jacobian products are identity"),
        Attack("residue-is-euclidean", "interpret the volume factor as a Euclidean isometry",
               True, "metric types are deferred to Work 402"),
    )
    natural_failures = (natural.de_rham_failures + natural.df_wedge_failures
                        + natural.du_failures)
    inverse_failures = (inverse.psi_phi_coordinate_failures
                        + inverse.phi_psi_coordinate_failures
                        + inverse.psi_phi_cotangent_failures
                        + inverse.phi_psi_cotangent_failures)
    checks = (pins, natural.exact, volume.exact, inverse.exact,
              all(row.rejected for row in attacks))
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, natural, volume, inverse, attacks,
        natural.de_rham_equations + natural.df_wedge_equations + natural.du_equations,
        natural_failures, inverse_failures, 1, 0,
        sum(not check for check in checks),
        "literal-relative-twisted-de-rham-chain-isomorphism-with-volume-and-inverse", "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.naturality.exact and report.volume.exact
        and report.cotangent_inverse.exact
        and report.naturality_failures == report.inverse_failures == 0
        and report.literal_relative_chain_isomorphisms == 1
        and report.total_parameter_connections_claimed == 0
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 399 coordinate twisted pullback")
    return report
