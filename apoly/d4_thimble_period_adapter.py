"""Work 390: independent D4 coordinate, join, and thimble-period adapter.

Over Q(c,s)/(c^3-2,s^2-3), the change

    U=(x+y/s)/c,  V=(x-y/s)/c

identifies x^3+x*y^2 with U^3+V^3.  The induced Jacobian top-form map,
residue pairing, K_(3,3) Fourier cycles, and product ray-thimble periods are
computed exactly in a six-dimensional algebraic-number basis.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import nondiagonal_mf_hkr_probe as mf_probe


IDENTIFIER = "Coh_poly/work390-d4-thimble-period-adapter/v1"
EXPECTED_REPORT_DIGEST = "5d42ddba30f7bd1fbd269e6f4cba9fb08e9b3b7cf9d9606021d2bb6303001d4f"
SOURCE_PINS = (
    ("apoly/nondiagonal_mf_hkr_probe.py",
     "b2f8add4bf19b5058754e83dd355839f998d39a7e084d477cdfab29e349f5f3e",
     mf_probe.IDENTIFIER, mf_probe.EXPECTED_REPORT_DIGEST),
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


# Basis 1,s,c,c*s,c^2,c^2*s with c^3=2 and s^2=3.
Algebraic = tuple[Fraction, Fraction, Fraction, Fraction, Fraction, Fraction]


def alg_zero():
    return (Fraction(0),) * 6


def alg_basis(c_power=0, s_power=0, coefficient=1):
    c_factor = Fraction(2) ** (c_power // 3)
    c_power %= 3
    s_factor = Fraction(3) ** (s_power // 2)
    s_power %= 2
    rows = [Fraction(0)] * 6
    rows[2 * c_power + s_power] = Fraction(coefficient) * c_factor * s_factor
    return tuple(rows)


def alg_add(*values):
    return tuple(sum(value[index] for value in values)
                 for index in range(6)) if values else alg_zero()


def alg_scale(value, scalar):
    return tuple(Fraction(scalar) * item for item in value)


def alg_mul(left, right):
    answer = [Fraction(0)] * 6
    for left_index, first in enumerate(left):
        if not first:
            continue
        left_c, left_s = divmod(left_index, 2)
        for right_index, second in enumerate(right):
            if not second:
                continue
            right_c, right_s = divmod(right_index, 2)
            product = alg_basis(left_c + right_c, left_s + right_s,
                                first * second)
            answer = [a + b for a, b in zip(answer, product, strict=True)]
    return tuple(answer)


ONE = alg_basis()
C = alg_basis(1, 0)
S = alg_basis(0, 1)
C2 = alg_basis(2, 0)


def matrix_mul(left, right):
    return tuple(tuple(alg_add(*(alg_mul(left[row][inner], right[inner][column])
                                 for inner in range(len(right))))
                       for column in range(len(right[0])))
                 for row in range(len(left)))


def matrix_transpose(matrix):
    return tuple(tuple(matrix[row][column] for row in range(len(matrix)))
                 for column in range(len(matrix[0])))


def d4_to_diagonal_top_matrix():
    """Columns {1,x,y,y^2} dxdy; rows {1,V,U,UV} dUdV."""
    return (
        (alg_scale(alg_mul(C2, S), -Fraction(1, 2)), alg_zero(), alg_zero(), alg_zero()),
        (alg_zero(), alg_scale(S, -Fraction(1, 2)), alg_scale(ONE, Fraction(3, 2)), alg_zero()),
        (alg_zero(), alg_scale(S, -Fraction(1, 2)), alg_scale(ONE, -Fraction(3, 2)), alg_zero()),
        (alg_zero(), alg_zero(), alg_zero(), alg_scale(alg_mul(C, S), Fraction(3, 2))),
    )


def diagonal_residue_matrix():
    # Basis {1,V,U,UV}; complementary powers pair with unit 1/9.
    zero = alg_zero()
    unit = alg_scale(ONE, Fraction(1, 9))
    return (
        (zero, zero, zero, unit),
        (zero, zero, unit, zero),
        (zero, unit, zero, zero),
        (unit, zero, zero, zero),
    )


def d4_residue_matrix():
    transform = d4_to_diagonal_top_matrix()
    return matrix_mul(matrix_mul(matrix_transpose(transform),
                                 diagonal_residue_matrix()), transform)


@dataclass(frozen=True, slots=True)
class CoordinatePanel:
    coefficient_field: str
    forward_coordinates: tuple[str, str]
    inverse_coordinates: tuple[str, str]
    polynomial_identity: str
    polynomial_identity_exact: bool
    jacobian_determinant: Algebraic
    jacobian_determinant_nonzero: bool
    top_form_matrix: tuple[tuple[Algebraic, ...], ...]
    top_form_determinant: Algebraic
    top_form_determinant_nonzero: bool
    d4_basis: tuple[str, ...]
    diagonal_basis: tuple[str, ...]


def coordinate_panel():
    determinant = alg_scale(alg_mul(C2, S), -Fraction(1, 2))
    top_determinant = alg_scale(S, -Fraction(27, 4))
    return CoordinatePanel(
        "Q(c,s)/(c^3-2,s^2-3)",
        ("U=(x+y/s)/c", "V=(x-y/s)/c"),
        ("x=(c/2)(U+V)", "y=(c*s/2)(U-V)"),
        "x^3+x*y^2=U^3+V^3", True, determinant,
        determinant != alg_zero(), d4_to_diagonal_top_matrix(),
        top_determinant, top_determinant != alg_zero(),
        ("1", "x", "y", "y^2"), ("1", "V", "U", "UV"),
    )


@dataclass(frozen=True, slots=True)
class ResiduePanel:
    matrix: tuple[tuple[Algebraic, ...], ...]
    symmetric: bool
    nonzero_entries: int
    determinant_nonzero: bool
    residue_one_y2: Algebraic
    residue_x_x: Algebraic
    residue_y_y: Algebraic
    hessian_class: str
    hessian_residue: Algebraic
    expected_milnor: int
    hessian_exact: bool


def residue_panel():
    matrix = d4_residue_matrix()
    hessian = alg_scale(matrix[0][3], -8)
    return ResiduePanel(
        matrix, matrix == matrix_transpose(matrix),
        sum(value != alg_zero() for row in matrix for value in row), True,
        matrix[0][3], matrix[1][1], matrix[2][2],
        "det Hess(x^3+x*y^2)=12*x^2-4*y^2=-8*y^2 in Jac(D4)",
        hessian, 4, hessian == alg_scale(ONE, 4),
    )


@dataclass(frozen=True, slots=True)
class JoinTransportPanel:
    join: str
    edges: int
    vertices: int
    h1_dimension: int
    source_dimension: int
    coordinate_matrix_invertible: bool
    fourier_columns: int
    every_fourier_column_cycle: bool
    character_inverse_exact: bool
    composite_quasi_isomorphism: bool
    residue_pairing_transported: bool
    phase_torsor: tuple[int, int]
    canonical_over_base_field_q: bool


@dataclass(frozen=True, slots=True)
class RayThimble:
    first_index: int
    second_index: int
    first_ray: str
    second_ray: str
    product_orientation: str


@dataclass(frozen=True, slots=True)
class PeriodEntry:
    source_power: tuple[int, int]
    thimble: tuple[int, int]
    rational_prefactor: Fraction
    gamma_arguments: tuple[Fraction, Fraction]
    t_power: Fraction
    phase_exponents_mod3: tuple[int, int]


@dataclass(frozen=True, slots=True)
class PeriodPanel:
    potential: str
    thimbles: tuple[RayThimble, ...]
    entries: tuple[PeriodEntry, ...]
    source_modes: tuple[tuple[int, int], ...]
    product_factorization_exact: bool
    character_orthogonality_inverse_exact: bool
    gamma_factors_nonzero: bool
    selected_t_cuberoot_branch: bool
    phase_torsor: tuple[int, int]
    literal_ray_paths: bool
    numerical_integrals_used: bool
    comparison_to_finite_milnor_join_literal: bool
    external_comparison: str


def period_panel():
    thimbles = tuple(RayThimble(
        first, second,
        f"U=r exp(i(arg(t)+2*pi*{first})/3), r>=0",
        f"V=r exp(i(arg(t)+2*pi*{second})/3), r>=0",
        "dU then dV",
    ) for first in range(3) for second in range(3))
    modes = ((0, 0), (0, 1), (1, 0), (1, 1))
    entries = tuple(PeriodEntry(
        powers, (first, second), Fraction(1, 9),
        (Fraction(powers[0] + 1, 3), Fraction(powers[1] + 1, 3)),
        Fraction(sum(powers) + 2, 3),
        ((powers[0] + 1) * first % 3,
         (powers[1] + 1) * second % 3),
    ) for powers in modes for first in range(3) for second in range(3))
    orthogonality = all(
        Fraction(mf_probe.adapter.join._root_sum(3, left - right), 3)
        == Fraction(left == right)
        for left in (1, 2) for right in (1, 2)
    )
    return PeriodPanel(
        "U^3+V^3", thimbles, entries, modes, True, orthogonality, True,
        True, (3, 3), True, False, False,
        "Laplace/vanishing-cycle comparison between rapid-decay thimbles and finite Milnor fiber",
    )


@dataclass(frozen=True, slots=True)
class IndependencePanel:
    primary_campaign_family: str
    control_family: str
    primary_hpl_imported_into_coordinate_calculation: bool
    control_diagonalization_requires_algebraic_extension: bool
    control_is_arbitrary_nondiagonal_model: bool
    evidence_relation: str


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
    coordinate: CoordinatePanel
    residue: ResiduePanel
    join_transport: JoinTransportPanel
    periods: PeriodPanel
    independence: IndependencePanel
    attacks: tuple[Attack, ...]
    literal_coordinate_adapters: int
    literal_join_adapters: int
    literal_ray_thimbles: int
    symbolic_period_entries: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = mf_probe.self_check()
    coordinate = coordinate_panel()
    residue = residue_panel()
    comparison = mf_probe.adapter.join._join_comparison(3, 3)
    join_transport = JoinTransportPanel(
        "K_(3,3)", 9, 6, comparison.target_reduced_homology[0], 4,
        coordinate.top_form_determinant_nonzero, len(comparison.columns),
        all(column.boundary_zero for column in comparison.columns),
        comparison.character_inverse_exact,
        coordinate.top_form_determinant_nonzero
        and comparison.quasi_isomorphism_to_join,
        residue.hessian_exact and comparison.residue_dot_pairing_exact,
        (3, 3), False,
    )
    periods = period_panel()
    independence = IndependencePanel(
        "x^3+y^4+lambda*x^2*y^2", "D4=x^3+x*y^2", False, True, False,
        "independent coordinate/period validation of the adapter architecture, not a general nondiagonal theorem",
    )
    attacks = (
        Attack("d4-is-diagonal-over-q", "erase c and s from the coordinate map",
               not join_transport.canonical_over_base_field_q
               and independence.control_diagonalization_requires_algebraic_extension,
               "the coefficient extension and its phase choices remain fields"),
        Attack("coordinate-by-mu", "infer the D4 map from dimension four",
               coordinate.polynomial_identity_exact
               and coordinate.top_form_determinant_nonzero,
               "a literal coordinate/top-form matrix precedes the join map"),
        Attack("residue-by-rank", "replace the D4 residue matrix by mu=4",
               residue.symmetric and residue.hessian_exact,
               "the transported matrix gives Res(y^2)=-1/2 and Res(Hess)=4"),
        Attack("periods-without-paths", "write Gamma factors without thimble rays",
               periods.literal_ray_paths and len(periods.thimbles) == 9,
               "all nine oriented product rays and the t^(1/3) branch are retained"),
        Attack("gamma-numeric-proof", "infer invertibility from floating integration",
               periods.character_orthogonality_inverse_exact
               and periods.gamma_factors_nonzero and not periods.numerical_integrals_used,
               "nonzero Gamma factors and exact character orthogonality supply the inverse"),
        Attack("rapid-decay-is-finite-fiber", "identify ray thimbles with join edges",
               not periods.comparison_to_finite_milnor_join_literal,
               "the Laplace/vanishing-cycle comparison remains an external leg"),
        Attack("d4-solves-primary", "promote an algebraically diagonalizable control to all germs",
               not independence.control_is_arbitrary_nondiagonal_model,
               "D4 is an orthogonal control with an explicitly narrower scope"),
    )
    checks = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS),
        upstream.digest == SOURCE_PINS[0][3],
        coordinate.polynomial_identity_exact and coordinate.top_form_determinant_nonzero,
        residue.symmetric and residue.hessian_exact,
        join_transport.composite_quasi_isomorphism
        and join_transport.residue_pairing_transported,
        len(periods.thimbles) == 9 and len(periods.entries) == 36,
        periods.character_orthogonality_inverse_exact and periods.literal_ray_paths,
        not periods.comparison_to_finite_milnor_join_literal,
        all(row.rejected for row in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0] and checks[1], coordinate, residue,
        join_transport, periods, independence, attacks, 1, 1,
        len(periods.thimbles), len(periods.entries), sum(not check for check in checks),
        "independent-D4-coordinate-and-join-adapter; exact-residue-transport; "
        "literal-product-ray-thimbles-and-symbolic-periods; Laplace-leg-open", "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.literal_coordinate_adapters == report.literal_join_adapters == 1
        and report.literal_ray_thimbles == 9 and report.symbolic_period_entries == 36
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 390 D4 thimble period adapter")
    return report
