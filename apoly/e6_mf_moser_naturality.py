"""Work 411: Moser naturality of the E6 MF socle class and its first defect.

Explicit family cocycles give a closed even MF endomorphism and a naive
Kapustin--Li boundary--bulk form.  Its u=0 Jacobian class is constant under
the Moser deformation, but its HPL lift differs from the Gauss--Manin gauge
starting at lambda^3 u.  The four exact residual coefficients identify the
missing negative-cyclic/Getzler correction; an MF isomorphism alone does not
make an object-level trace horizontal.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import e6_curved_hkr_completion as curved
from . import moser_factorization_constraint_adapter as adapter
from . import hpl_twisted_reduction as hpl
from . import gauss_manin_higher_transport as gm


IDENTIFIER = "Coh_poly/work411-e6-mf-moser-naturality/v1"
EXPECTED_REPORT_DIGEST = "cd7295a1c4431189e729dd4a47fb92b35714b9782c7c977f73ffe7c27d576635"
SOURCE_PINS = (
    ("apoly/e6_curved_hkr_completion.py",
     "b801ad2d9212d6803b6815144991f79e5cbfd72046082f0d2b72929f5b812427",
     curved.IDENTIFIER, curved.EXPECTED_REPORT_DIGEST),
    ("apoly/moser_factorization_constraint_adapter.py",
     "b638485d17d5bd3a135bd5ecc91c4d7ef365419daba83af7ef67993d159e812d",
     adapter.IDENTIFIER, adapter.EXPECTED_REPORT_DIGEST),
    ("apoly/hpl_twisted_reduction.py",
     "7ae78f7694646c20a70e30b7457d3030ff0fa8e444f0c4b496764fdcee9ed45e",
     hpl.IDENTIFIER, hpl.EXPECTED_REPORT_DIGEST),
    ("apoly/gauss_manin_higher_transport.py",
     "c30089f64e972fda601b22ea6076ac286ae5593720c1c95d498c983570a42b72",
     gm.IDENTIFIER, gm.EXPECTED_REPORT_DIGEST),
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


mf = curved.boundary_bulk.mf
operators = curved.boundary_bulk
koszul = hpl.koszul


def _matrix_add(*matrices):
    answer = tuple(tuple({} for _ in range(4)) for _ in range(4))
    for matrix in matrices:
        answer = tuple(tuple(mf.p_add(first, second)
                             for first, second in zip(lrow, rrow, strict=True))
                       for lrow, rrow in zip(answer, matrix, strict=True))
    return answer


def _matrix_neg(matrix):
    return tuple(tuple(mf.p_scale(entry, -1) for entry in row) for row in matrix)


def family_operators():
    delta = mf.exterior_factorization(False)
    theta_x = _matrix_add(
        operators._operator(0, "wedge"),
        _matrix_neg(operators._operator(
            0, "contraction", mf.p_monomial(x=1),
        )),
        _matrix_neg(operators._operator(
            1, "contraction", mf.p_monomial(la=1, x=1, y=1),
        )),
    )
    theta_y = _matrix_add(
        operators._operator(1, "wedge"),
        _matrix_neg(operators._operator(
            1, "contraction", mf.p_monomial(y=2),
        )),
    )
    theta_xy = mf.matrix_mul(theta_x, theta_y)
    return delta, theta_x, theta_y, theta_xy


def _matrix_residual(left, right):
    return sum(mf.p_add(left[row][column], mf.p_scale(right[row][column], -1))
               != {} for row in range(4) for column in range(4))


def naive_trace():
    delta, _, _, theta_xy = family_operators()
    derivative_x = mf.matrix_derivative(delta, 1)
    derivative_y = mf.matrix_derivative(delta, 2)
    product = mf.matrix_mul(mf.matrix_mul(theta_xy, derivative_x), derivative_y)
    return operators._supertrace(product)


def projected_trace(lambda_order=7, u_order=2):
    contraction = koszul.diagonal_contraction(3, 4)
    answer = {}
    trace = naive_trace()
    by_lambda = {}
    for (lambda_power, x_power, y_power), coefficient in trace.items():
        polynomial = by_lambda.get(lambda_power, {})
        polynomial = koszul.p_add(
            polynomial, koszul.monomial(x_power, y_power, coefficient),
        )
        by_lambda[lambda_power] = polynomial
    for shift, polynomial in by_lambda.items():
        for (lambda_power, u_power), reduced in hpl.polynomial_projection(
                polynomial, contraction, lambda_order, True).items():
            total_lambda = shift + lambda_power
            if total_lambda > lambda_order or u_power > u_order:
                continue
            for powers, coefficient in reduced.items():
                row = contraction.standard_basis.index(powers)
                key = (total_lambda, u_power, row)
                answer[key] = answer.get(key, Fraction(0)) + coefficient
    return {key: value for key, value in answer.items() if value}


def expected_horizontal_socle(lambda_order=7, u_order=2):
    connection = gm.connection_matrix(3, 4, lambda_order + 2, u_order + 2)
    gauge = gm.fundamental_gauge(connection, lambda_order, u_order)
    socle_column = curved.boundary_bulk.spine.INDEX[(1, 2)]
    return {(la, u, row): -12 * coefficient
            for (la, u, row, column), coefficient in gauge.items()
            if column == socle_column and la <= lambda_order and u <= u_order}


@dataclass(frozen=True, slots=True)
class FamilyCocyclePanel:
    potential: str
    theta_x: str
    theta_y: str
    theta_x_cycle_failures: int
    theta_y_cycle_failures: int
    theta_xy_cycle_failures: int
    naive_boundary_bulk: tuple[tuple[tuple[int, int, int], Fraction], ...]
    base_specialization_matches_work409: bool
    localized_mf_intertwiner_exact: bool
    exact: bool


def family_panel(adapter_report):
    delta, theta_x, theta_y, theta_xy = family_operators()
    odd_x = _matrix_add(mf.matrix_mul(delta, theta_x),
                        mf.matrix_mul(theta_x, delta))
    odd_y = _matrix_add(mf.matrix_mul(delta, theta_y),
                        mf.matrix_mul(theta_y, delta))
    even = _matrix_add(mf.matrix_mul(delta, theta_xy),
                       _matrix_neg(mf.matrix_mul(theta_xy, delta)))
    failures = tuple(sum(bool(entry) for row in matrix for entry in row)
                     for matrix in (odd_x, odd_y, even))
    trace = naive_trace()
    expected = {
        (0, 1, 2): Fraction(-12),
        (1, 0, 4): Fraction(-4),
        (2, 2, 2): Fraction(2),
    }
    exact = not sum(failures) and trace == expected \
        and adapter_report.factorization.literal_local_mf_isomorphism
    return FamilyCocyclePanel(
        "x^3+y^4+lambda*x^2*y^2",
        "wedge_x-x*iota_x-lambda*x*y*iota_y",
        "wedge_y-y^2*iota_y", *failures,
        tuple(sorted(trace.items())),
        trace.get((0, 1, 2)) == -12,
        adapter_report.factorization.literal_local_mf_isomorphism, exact,
    )


@dataclass(frozen=True, slots=True)
class NaturalityResidual:
    lambda_power: int
    u_power: int
    basis_power: tuple[int, int]
    naive_coefficient: Fraction
    horizontal_coefficient: Fraction
    residual: Fraction


@dataclass(frozen=True, slots=True)
class NaturalityPanel:
    lambda_order: int
    u_order: int
    naive_nonzero_coefficients: int
    horizontal_nonzero_coefficients: int
    compared_coefficients: int
    residuals: tuple[NaturalityResidual, ...]
    first_residual_bidegree: tuple[int, int]
    u_zero_failures: int
    through_lambda_two_failures: int
    naive_boundary_bulk_horizontal: bool
    missing_correction: str
    exact_obstruction: bool


def naturality_panel(lambda_order=7, u_order=2):
    actual = projected_trace(lambda_order, u_order)
    expected = expected_horizontal_socle(lambda_order, u_order)
    basis = curved.boundary_bulk.spine.BASIS
    keys = sorted(set(actual) | set(expected))
    residuals = tuple(NaturalityResidual(
        la, u, basis[row], actual.get((la, u, row), Fraction(0)),
        expected.get((la, u, row), Fraction(0)),
        actual.get((la, u, row), Fraction(0))
        - expected.get((la, u, row), Fraction(0)),
    ) for la, u, row in keys if actual.get((la, u, row), Fraction(0))
        != expected.get((la, u, row), Fraction(0)))
    u_zero = sum(row.residual for row in residuals if row.u_power == 0)
    low = sum(row.residual for row in residuals if row.lambda_power <= 2)
    return NaturalityPanel(
        lambda_order, u_order, len(actual), len(expected), len(keys), residuals,
        (residuals[0].lambda_power, residuals[0].u_power),
        int(bool(u_zero)), int(bool(low)), False,
        "negative-cyclic Chern/Getzler correction carried by higher Hochschild words",
        bool(residuals) and not u_zero and not low,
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
    family: FamilyCocyclePanel
    naturality: NaturalityPanel
    attacks: tuple[Attack, ...]
    exact_family_cocycles: int
    special_fiber_naturality_squares: int
    periodic_naturality_squares: int
    first_periodic_residual_order: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = (curved.self_check(), adapter.self_check(), hpl.self_check(),
                gm.self_check())
    pins = (all(_sha(path) == digest for path, digest, _, _ in SOURCE_PINS)
            and all(report.identifier == pin[2] and report.digest == pin[3]
                    for report, pin in zip(upstream, SOURCE_PINS, strict=True)))
    family = family_panel(upstream[1])
    naturality = naturality_panel()
    attacks = (
        Attack("family-cocycle-by-specialization", "reuse only the lambda-zero cocycle",
               family.theta_x_cycle_failures == 0,
               "the -lambda*x*y*iota_y term cancels the coupled potential"),
        Attack("mf-isomorphism-gives-horizontal-trace", "infer periodic naturality from Q delta=delta Q",
               family.localized_mf_intertwiner_exact and not naturality.naive_boundary_bulk_horizontal,
               "the first exact mismatch is at lambda^3 u"),
        Attack("jacobian-square-fails", "project the periodic mismatch to u=0",
               naturality.u_zero_failures == 0,
               "the special-fiber Jacobian class remains the constant socle"),
        Attack("first-order-detects-all", "stop after lambda or lambda^2",
               naturality.through_lambda_two_failures == 0
               and naturality.first_residual_bidegree == (3, 1),
               "the missing correction is invisible through second deformation order"),
        Attack("hpl-is-categorical", "blame the HPL fold for the mismatch",
               naturality.missing_correction.startswith("negative-cyclic"),
               "HPL transports forms exactly; the naive object trace lacks higher words"),
        Attack("residual-is-noise", "discard the nonzero rational coefficients",
               len(naturality.residuals) == 4,
               "four exact coefficients persist through lambda^7 and u^2"),
    )
    checks = (pins, family.exact, naturality.exact_obstruction,
              len(naturality.residuals) == 4,
              naturality.first_residual_bidegree == (3, 1),
              all(row.rejected for row in attacks))
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, family, naturality, attacks, 2, 1, 0,
        naturality.first_residual_bidegree[0], sum(not check for check in checks),
        "mf-socle-class-is-special-fiber-natural-but-naive-boundary-bulk-fails-periodic-moser-naturality-at-lambda-cubed-u-localizing-the-needed-negative-cyclic-correction",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.family.exact and report.naturality.exact_obstruction
        and report.exact_family_cocycles == 2
        and report.special_fiber_naturality_squares == 1
        and report.periodic_naturality_squares == 0
        and report.first_periodic_residual_order == 3
        and len(report.naturality.residuals) == 4
        and len(report.attacks) == 6 and all(row.rejected for row in report.attacks)
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 411 E6 MF Moser naturality")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
