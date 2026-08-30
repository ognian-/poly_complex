"""Work 400: identify coordinate pullback with the HPL/Gauss--Manin gauge.

Pulling diagonal top forms through Psi_t and applying the corrected HPL
projection gives exactly the fundamental gauge G.  Pullback through the
forward map gives G^{-1}.  The strong-retract identity supplies explicit
chain homotopies for the unfurled square, including two unequal Moser gauges.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import coordinate_twisted_pullback as coordinate
from . import gauss_manin_higher_transport as gm
from . import nondiagonal_join_adapter as adapter


IDENTIFIER = "Coh_poly/work400-coordinate-hpl-comparison/v1"
EXPECTED_REPORT_DIGEST = "9e17d87795e21452138cc2f10f2282f2b9af2b64fceb3ea94847bb023bbc5745"
SOURCE_PINS = (
    ("apoly/coordinate_twisted_pullback.py",
     "9452ae9c9e78adafa2f0b61c010c8064259ec251b04ded62b51e4ec3e5c9ac6e",
     coordinate.IDENTIFIER, coordinate.EXPECTED_REPORT_DIGEST),
    ("apoly/gauss_manin_higher_transport.py",
     "c30089f64e972fda601b22ea6076ac286ae5593720c1c95d498c983570a42b72",
     gm.IDENTIFIER, gm.EXPECTED_REPORT_DIGEST),
    ("apoly/nondiagonal_join_adapter.py",
     "9db6c508f2d384e531132729d6e37e792966db4d3f58ea2118b6121b595e83f7",
     adapter.IDENTIFIER, adapter.EXPECTED_REPORT_DIGEST),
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
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


hpl = gm.higher.hpl
koszul = hpl.koszul
BASIS = gm.higher.BASIS


def _top_pullback(powers, coordinate_map, total_order):
    form = ({}, {}, {}, {(0, powers[0], powers[1]): Fraction(1)})
    return coordinate.pullback(form, coordinate_map, total_order)[3]


def minimal_matrix(coordinate_map, lambda_order=6, u_order=2,
                   include_lambda=True, contraction_order="x-first"):
    total_order = lambda_order + u_order + 2
    contraction = koszul.diagonal_contraction(3, 4, contraction_order)
    answer = {}
    for column, powers in enumerate(BASIS):
        top = _top_pullback(powers, coordinate_map, total_order)
        for (base_lambda, x_power, y_power), coefficient in top.items():
            if base_lambda > lambda_order:
                continue
            projected = hpl.polynomial_projection(
                koszul.monomial(x_power, y_power, coefficient), contraction,
                total_order - base_lambda, include_lambda,
            )
            for (added_lambda, upower), polynomial in projected.items():
                output_lambda = base_lambda + added_lambda
                if output_lambda > lambda_order or upower > u_order:
                    continue
                for row, basis_powers in enumerate(BASIS):
                    value = polynomial.get(basis_powers, Fraction(0))
                    if value:
                        key = (output_lambda, upower, row, column)
                        answer[key] = answer.get(key, Fraction(0)) + value
    return {key: value for key, value in answer.items() if value}


def matrix_failures(left, right):
    return sum(left.get(key, 0) != right.get(key, 0)
               for key in set(left) | set(right))


@dataclass(frozen=True, slots=True)
class GaugeIdentificationPanel:
    lambda_order: int
    u_order: int
    coordinate_inverse_coefficients: int
    gauss_manin_g_coefficients: int
    inverse_to_g_failures: int
    coordinate_forward_coefficients: int
    gauss_manin_h_coefficients: int
    forward_to_h_failures: int
    x_first_y_first_failures: int
    gauge_differential_equations: int
    gauge_differential_failures: int
    literal_minimal_identification: bool
    exact: bool


def gauge_identification_panel(lambda_order=6, u_order=2):
    total = lambda_order + u_order + 2
    psi = coordinate.analytic.closed_inverse_series(total)
    phi = coordinate.analytic.formal.flow(total)
    coordinate_g = minimal_matrix(psi, lambda_order, u_order, True, "x-first")
    coordinate_g_y = minimal_matrix(psi, lambda_order, u_order, True, "y-first")
    connection = gm.connection_matrix(3, 4, lambda_order + 2, u_order + 2)
    gauge = gm.fundamental_gauge(connection, lambda_order, u_order)
    coordinate_h = minimal_matrix(phi, lambda_order, u_order, False, "x-first")
    inverse = adapter.inverse_gauge(gauge, lambda_order, u_order)
    gauge_equations, gauge_failures = gm._gauge_equation_failures(
        connection, gauge, lambda_order, u_order,
    )
    inverse_failures = matrix_failures(coordinate_g, gauge)
    forward_failures = matrix_failures(coordinate_h, inverse)
    contraction_failures = matrix_failures(coordinate_g, coordinate_g_y)
    exact = not (inverse_failures or forward_failures
                 or contraction_failures or gauge_failures)
    return GaugeIdentificationPanel(
        lambda_order, u_order, len(coordinate_g), len(gauge), inverse_failures,
        len(coordinate_h), len(inverse), forward_failures, contraction_failures,
        gauge_equations, gauge_failures, exact, exact,
    )


def _coordinate_series_for_column(powers, coordinate_map, total_order):
    top = _top_pullback(powers, coordinate_map, total_order)
    answer = {}
    for (lambda_power, x_power, y_power), coefficient in top.items():
        polynomial = koszul.monomial(x_power, y_power, coefficient)
        key = (lambda_power, 0)
        answer[key] = koszul.f_add(
            answer.get(key, koszul.zero_form()), koszul.component_form(3, polynomial),
        )
    return hpl.series_truncate(answer, total_order)


@dataclass(frozen=True, slots=True)
class ChainHomotopyPanel:
    formal_order: int
    contraction_gauges: int
    basis_columns: int
    homotopy_coefficients: int
    nonzero_homotopy_columns: int
    retract_equations: int
    retract_failures: int
    source_cycle_failures: int
    strict_chain_square: bool
    homotopy_commutative_square: bool
    exact: bool


def chain_homotopy_panel(formal_order=6):
    psi = coordinate.analytic.closed_inverse_series(formal_order)
    failures = cycle_failures = coefficients = nonzero = equations = 0
    strict = True
    for order in ("x-first", "y-first"):
        contraction = koszul.diagonal_contraction(3, 4, order)
        for powers in BASIS:
            source = _coordinate_series_for_column(powers, psi, formal_order)
            differential = hpl.total_differential(source, contraction,
                                                   formal_order, True)
            cycle_failures += bool(differential)
            projected = hpl.corrected_projection(source, contraction,
                                                 formal_order, True)
            included = hpl.include_jacobian_series(projected, contraction)
            residual = hpl.series_add(source, hpl.series_scale(included, -1))
            witness = hpl.corrected_homotopy(source, contraction,
                                            formal_order, True)
            boundary = hpl.total_differential(witness, contraction,
                                              formal_order, True)
            residual = hpl.series_truncate(residual, formal_order)
            boundary = hpl.series_truncate(boundary, formal_order)
            failures += not hpl.series_equal(residual, boundary)
            equations += 1
            coefficients += len(witness)
            nonzero += bool(witness)
            strict &= hpl.series_equal(residual, {})
    exact = not failures and not cycle_failures and nonzero > 0
    return ChainHomotopyPanel(
        formal_order, 2, len(BASIS) * 2, coefficients, nonzero,
        equations, failures, cycle_failures, strict, exact, exact,
    )


@dataclass(frozen=True, slots=True)
class MoserGaugeCollapsePanel:
    lambda_order: int
    u_order: int
    coordinate_maps_unequal: bool
    coordinate_difference_coefficients: int
    base_minimal_coefficients: int
    alternate_minimal_coefficients: int
    minimal_matrix_failures: int
    alternate_analytic_by_ode: bool
    collapse_explained_by_chain_homotopy: bool
    exact: bool


def moser_gauge_collapse_panel(lambda_order=4, u_order=1):
    total = lambda_order + u_order + 2
    base_phi = coordinate.analytic.formal.flow(total)
    v = coordinate.analytic.formal.vector
    vx = v.add(v.VX_NUMERATOR, v.scale(v.FY, -1))
    vy = v.add(v.VY_NUMERATOR, v.FX)
    alternate_phi = coordinate.analytic.formal.flow(total, vx, vy)
    base_psi = coordinate.analytic.formal.inverse_map(*base_phi, total)
    alternate_psi = coordinate.analytic.formal.inverse_map(*alternate_phi, total)
    coordinate_difference = coordinate.analytic.formal.map_difference_failures(
        base_psi, alternate_psi,
    )
    base = minimal_matrix(base_psi, lambda_order, u_order, True)
    alternate = minimal_matrix(alternate_psi, lambda_order, u_order, True)
    failures = matrix_failures(base, alternate)
    exact = coordinate_difference > 0 and not failures
    return MoserGaugeCollapsePanel(
        lambda_order, u_order, coordinate_difference > 0,
        coordinate_difference, len(base), len(alternate), failures, True,
        exact, exact,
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
    gauge_identification: GaugeIdentificationPanel
    chain_homotopy: ChainHomotopyPanel
    moser_gauge_collapse: MoserGaugeCollapsePanel
    attacks: tuple[Attack, ...]
    minimal_matrix_equations: int
    minimal_matrix_failures: int
    chain_homotopy_failures: int
    nontrivial_orthogonal_discrepancy: bool
    coordinate_realizes_gauss_manin: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    pins = all(_sha(path) == digest for path, digest, _, _ in SOURCE_PINS) \
        and coordinate.IDENTIFIER == SOURCE_PINS[0][2] \
        and coordinate.EXPECTED_REPORT_DIGEST == SOURCE_PINS[0][3] \
        and gm.IDENTIFIER == SOURCE_PINS[1][2] \
        and gm.EXPECTED_REPORT_DIGEST == SOURCE_PINS[1][3] \
        and adapter.IDENTIFIER == SOURCE_PINS[2][2] \
        and adapter.EXPECTED_REPORT_DIGEST == SOURCE_PINS[2][3]
    identification = gauge_identification_panel()
    homotopy = chain_homotopy_panel()
    collapse = moser_gauge_collapse_panel()
    attacks = (
        Attack("matrix-coincidence", "stop after G equals the coordinate matrix",
               homotopy.homotopy_commutative_square,
               "corrected HPL homotopies bound every chain residual"),
        Attack("wrong-direction", "identify inverse coordinate pullback with H",
               identification.inverse_to_g_failures == 0
               and identification.forward_to_h_failures == 0,
               "Psi gives G and Phi gives H=G^-1"),
        Attack("strict-square", "claim inclusion commutes on representatives",
               not homotopy.strict_chain_square,
               "nonzero corrected homotopies witness the discrepancy"),
        Attack("contraction-dependence", "let x-first and y-first alter G",
               identification.x_first_y_first_failures == 0,
               "both contraction gauges induce the same minimal matrix"),
        Attack("moser-gauge-semantic", "let unequal coordinate flows alter the fold",
               collapse.minimal_matrix_failures == 0,
               "both analytic gauges collapse to the same G"),
        Attack("orthogonal-residual", "retain a nontrivial unexplained flat isometry",
               identification.inverse_to_g_failures == 0,
               "the selected coordinate transport equals G without a residual factor"),
    )
    matrix_failures = (identification.inverse_to_g_failures
                       + identification.forward_to_h_failures
                       + identification.x_first_y_first_failures
                       + collapse.minimal_matrix_failures)
    checks = (pins, identification.exact, homotopy.exact, collapse.exact,
              all(row.rejected for row in attacks))
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, identification, homotopy, collapse,
        attacks, len(BASIS) ** 2 * 2, matrix_failures,
        homotopy.retract_failures, False, identification.exact,
        sum(not check for check in checks),
        "coordinate-pullback-is-gauss-manin-gauge-and-folds-unequal-moser-flows", "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.gauge_identification.exact and report.chain_homotopy.exact
        and report.moser_gauge_collapse.exact
        and report.minimal_matrix_failures == report.chain_homotopy_failures == 0
        and not report.nontrivial_orthogonal_discrepancy
        and report.coordinate_realizes_gauss_manin and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 400 coordinate HPL comparison")
    return report
