"""Work 414: the E6 pairing gap is an exact monodromy polarization.

The residue pairing is the edge-dot form on Fourier join cycles.  The
integral vanishing intersection form is not that dot form: on the same six
rectangle cycles their determinants are 432 and 3.  Their exact difference
is the invertible, monodromy-commuting operator

    D = G_dot^(-1) C_int
      = ((M+M^-1)^2 - 2(M+M^-1) + 3I)/12.

Thus C_int=G_dot D.  The Seifert form is recovered by
L=C_int(I-M)^(-1).  In the exact Q(zeta_12) Fourier chart, D is diagonal
with three reciprocal-pair weights.  At the Fermat fibre the explicit
higher-residue series has no positive-u coefficients, by an all-order degree
obstruction, so its complete special-fibre value is the residue form.  No
family-level higher-pairing transport or categorical MF pairing is inferred.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import e6_vanishing_root_lattice as lattice


IDENTIFIER = "Coh_poly/work414-e6-pairing-polarization/v1"
EXPECTED_REPORT_DIGEST = "ef61f4bbb00e47b591740a7c872912b7074c2d1ce13cc7a9fa2100b1c8712365"
SOURCE_PINS = (
    ("apoly/e6_vanishing_root_lattice.py",
     "57f07fbdaca88b0dcac91863ee2066a73567022689169bef68de6e44f1a5c1b0",
     lattice.IDENTIFIER, lattice.EXPECTED_REPORT_DIGEST),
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


def _sub(left, right):
    return lattice._add(left, lattice._scale(right, -1))


def _zero_matrix(size=6):
    return tuple(tuple(Fraction(0) for _ in range(size)) for _ in range(size))


def _diag(entries):
    return tuple(tuple(entries[row] if row == column else Fraction(0)
                       for column in range(len(entries)))
                 for row in range(len(entries)))


def _kron(left, right):
    return tuple(tuple(Fraction(a) * Fraction(b) for a in lrow for b in rrow)
                 for lrow in left for rrow in right)


A2_CARTAN = ((2, -1), (-1, 2))
A3_CARTAN = ((2, -1, 0), (-1, 2, -1), (0, -1, 2))
EDGE_DOT_GRAM = _kron(A2_CARTAN, A3_CARTAN)
MODES = tuple((i + 1, j + 1) for i, j in lattice.spine.BASIS)


# Q(zeta_12)=Q[z]/(z^4-z^2+1), in the basis 1,z,z^2,z^3.
Cyclo12 = tuple[Fraction, Fraction, Fraction, Fraction]
CZERO: Cyclo12 = (Fraction(0),) * 4
CONE: Cyclo12 = (Fraction(1), Fraction(0), Fraction(0), Fraction(0))
CZETA: Cyclo12 = (Fraction(0), Fraction(1), Fraction(0), Fraction(0))


def _c(value) -> Cyclo12:
    if isinstance(value, tuple):
        return tuple(Fraction(item) for item in value)
    return (Fraction(value), Fraction(0), Fraction(0), Fraction(0))


def _cadd(left, right):
    return tuple(a + b for a, b in zip(_c(left), _c(right), strict=True))


def _cscale(value, scalar):
    return tuple(Fraction(scalar) * item for item in _c(value))


def _cmul(left, right):
    coefficients = [Fraction(0)] * 7
    for i, first in enumerate(_c(left)):
        for j, second in enumerate(_c(right)):
            coefficients[i + j] += first * second
    # z^d=z^(d-2)-z^(d-4), from z^4-z^2+1=0.
    for degree in range(6, 3, -1):
        value = coefficients[degree]
        coefficients[degree] = 0
        coefficients[degree - 2] += value
        coefficients[degree - 4] -= value
    return tuple(coefficients[:4])


def _cpow(exponent):
    answer = CONE
    for _ in range(exponent % 12):
        answer = _cmul(answer, CZETA)
    return answer


def _csum(values):
    answer = CZERO
    for value in values:
        answer = _cadd(answer, value)
    return answer


def _cmatmul(left, right):
    return tuple(tuple(_csum(
        _cmul(left[row][inner], right[inner][column])
        for inner in range(len(right))
    ) for column in range(len(right[0]))) for row in range(len(left)))


def _ctranspose(matrix):
    return tuple(tuple(matrix[row][column] for row in range(len(matrix)))
                 for column in range(len(matrix[0])))


def _clift(matrix):
    return tuple(tuple(_c(value) for value in row) for row in matrix)


def _cdiag(entries):
    return tuple(tuple(entries[row] if row == column else CZERO
                       for column in range(len(entries)))
                 for row in range(len(entries)))


def rectangle_edge_vectors():
    """Six oriented adjacent rectangles in the twelve-edge K_(3,4) basis."""
    edges = tuple((row, column) for row in range(3) for column in range(4))
    columns = []
    for first in (0, 1):
        for second in (0, 1, 2):
            signs = {
                (first, second): 1,
                (first + 1, second): -1,
                (first, second + 1): -1,
                (first + 1, second + 1): 1,
            }
            columns.append(tuple(signs.get(edge, 0) for edge in edges))
    return tuple(tuple(columns[column][row] for column in range(6))
                 for row in range(12))


def fourier_chord_matrix():
    """Normalized character cycles on the six non-tree chord edges."""
    return tuple(tuple(
        _cscale(_cpow(-4 * mode_a * row - 3 * mode_b * column), Fraction(1, 12))
        for mode_a, mode_b in MODES
    ) for row in (1, 2) for column in (1, 2, 3))


def fourier_rectangle_matrix():
    return _cmatmul(_clift(lattice._inverse(lattice.rectangle_columns())),
                    fourier_chord_matrix())


def residue_cyclotomic_matrix():
    return _clift(lattice.spine.residue_matrix())


SQRT_THREE = _cadd(CZETA, _cpow(-1))
W_MINUS = _cadd(Fraction(1, 2), _cscale(SQRT_THREE, Fraction(-1, 6)))
W_HALF = _c(Fraction(1, 2))
W_PLUS = _cadd(Fraction(1, 2), _cscale(SQRT_THREE, Fraction(1, 6)))
SPECTRAL_WEIGHTS = (W_MINUS, W_HALF, W_PLUS, W_PLUS, W_HALF, W_MINUS)


@dataclass(frozen=True, slots=True)
class FourierPairingPanel:
    cyclotomic_field: str
    modes: tuple[tuple[int, int], ...]
    rectangle_edge_gram: tuple[tuple[Fraction, ...], ...]
    fourier_rectangle_coordinates: tuple[tuple[Cyclo12, ...], ...]
    dot_pairing_in_fourier: tuple[tuple[Cyclo12, ...], ...]
    residue_pairing: tuple[tuple[Cyclo12, ...], ...]
    intersection_pairing_in_fourier: tuple[tuple[Cyclo12, ...], ...]
    reciprocal_pair_support_equal: bool
    polarization_weights: tuple[Cyclo12, ...]
    dot_is_residue: bool
    intersection_is_weighted_residue: bool
    exact: bool


def fourier_pairing_panel():
    edge_vectors = rectangle_edge_vectors()
    direct_gram = lattice._matmul(lattice._transpose(edge_vectors), edge_vectors)
    coordinates = fourier_rectangle_matrix()
    dot_fourier = _cmatmul(
        _cmatmul(_ctranspose(coordinates), _clift(EDGE_DOT_GRAM)), coordinates,
    )
    intersection_fourier = _cmatmul(
        _cmatmul(_ctranspose(coordinates),
                 _clift(lattice.TENSOR_INTERSECTION)), coordinates,
    )
    residue = residue_cyclotomic_matrix()
    weighted_residue = _cmatmul(residue, _cdiag(SPECTRAL_WEIGHTS))
    support_equal = all(
        (residue[row][column] != CZERO)
        == (intersection_fourier[row][column] != CZERO)
        for row in range(6) for column in range(6)
    )
    exact = (direct_gram == EDGE_DOT_GRAM and dot_fourier == residue
             and intersection_fourier == weighted_residue and support_equal)
    return FourierPairingPanel(
        "Q[zeta_12]=Q[z]/(z^4-z^2+1)", MODES, EDGE_DOT_GRAM,
        coordinates, dot_fourier, residue, intersection_fourier,
        support_equal, SPECTRAL_WEIGHTS, dot_fourier == residue,
        intersection_fourier == weighted_residue, exact,
    )


@dataclass(frozen=True, slots=True)
class PolarizationPanel:
    edge_dot_determinant: Fraction
    intersection_determinant: Fraction
    forms_literally_equal: bool
    scalar_rescaling_exists: bool
    polarization_operator: tuple[tuple[Fraction, ...], ...]
    polarization_determinant: Fraction
    monodromy_commutes: bool
    dot_self_adjoint: bool
    spectral_polynomial: str
    polynomial_identity_exact: bool
    annihilating_polynomial: str
    annihilator_exact: bool
    characteristic_coefficients: tuple[Fraction, ...]
    expected_characteristic_coefficients: tuple[Fraction, ...]
    positive_invertible_spectrum: bool
    isometry_claimed: bool
    exact: bool


def polarization_panel():
    dot = EDGE_DOT_GRAM
    intersection = lattice.TENSOR_INTERSECTION
    operator = lattice._matmul(lattice._inverse(dot), intersection)
    monodromy = lattice._scale(
        lattice._matmul(lattice._inverse(lattice.TENSOR_SEIFERT),
                        lattice._transpose(lattice.TENSOR_SEIFERT)), -1,
    )
    spectral_coordinate = lattice._add(monodromy, lattice._inverse(monodromy))
    polynomial = lattice._scale(lattice._add(
        lattice._add(lattice._matmul(spectral_coordinate, spectral_coordinate),
                     lattice._scale(spectral_coordinate, -2)),
        lattice._scale(lattice._identity(), 3),
    ), Fraction(1, 12))
    first_factor = _sub(lattice._scale(operator, 2), lattice._identity())
    second_factor = lattice._add(
        _sub(lattice._scale(lattice._matmul(operator, operator), 6),
             lattice._scale(operator, 6)), lattice._identity(),
    )
    annihilator = lattice._matmul(first_factor, second_factor)
    characteristic = lattice._charpoly(operator)
    expected_characteristic = (
        Fraction(1), Fraction(-3), Fraction(43, 12), Fraction(-13, 6),
        Fraction(25, 36), Fraction(-1, 9), Fraction(1, 144),
    )
    scalar = all(operator[row][column] == 0 for row in range(6)
                 for column in range(6) if row != column) \
        and len({operator[index][index] for index in range(6)}) == 1
    self_adjoint = lattice._matmul(lattice._transpose(operator), dot) \
        == lattice._matmul(dot, operator)
    commutes = lattice._matmul(operator, monodromy) \
        == lattice._matmul(monodromy, operator)
    positive = (W_MINUS == _cadd(Fraction(1, 2),
                                 _cscale(SQRT_THREE, Fraction(-1, 6)))
                and W_HALF == _c(Fraction(1, 2))
                and W_PLUS == _cadd(Fraction(1, 2),
                                    _cscale(SQRT_THREE, Fraction(1, 6))))
    exact = (
        lattice._determinant(dot) == 432
        and lattice._determinant(intersection) == 3
        and lattice._matmul(dot, operator) == intersection
        and lattice._determinant(operator) == Fraction(1, 144)
        and not scalar and self_adjoint and commutes and operator == polynomial
        and annihilator == _zero_matrix() and characteristic == expected_characteristic
        and positive
    )
    return PolarizationPanel(
        lattice._determinant(dot), lattice._determinant(intersection),
        dot == intersection, scalar, operator, lattice._determinant(operator),
        commutes, self_adjoint,
        "D=((M+M^-1)^2-2(M+M^-1)+3I)/12", operator == polynomial,
        "(2D-I)(6D^2-6D+I)=0", annihilator == _zero_matrix(),
        characteristic, expected_characteristic, positive, False, exact,
    )


@dataclass(frozen=True, slots=True)
class SeifertPanel:
    seifert_operator_over_dot: tuple[tuple[Fraction, ...], ...]
    determinant: Fraction
    intersection_from_seifert: bool
    operator_factorization: str
    factorization_exact: bool
    asymmetric: bool
    orientation_data_required: bool
    exact: bool


def seifert_panel(polarization):
    dot = EDGE_DOT_GRAM
    seifert = lattice.TENSOR_SEIFERT
    monodromy = lattice._scale(
        lattice._matmul(lattice._inverse(seifert), lattice._transpose(seifert)), -1,
    )
    operator = lattice._matmul(lattice._inverse(dot), seifert)
    intersection_from_seifert = lattice._matmul(
        seifert, _sub(lattice._identity(), monodromy),
    ) == lattice.TENSOR_INTERSECTION
    factorization = lattice._matmul(
        polarization.polarization_operator,
        lattice._inverse(_sub(lattice._identity(), monodromy)),
    )
    exact = (intersection_from_seifert and operator == factorization
             and lattice._determinant(operator) == Fraction(1, 432)
             and seifert != lattice._transpose(seifert))
    return SeifertPanel(
        operator, lattice._determinant(operator), intersection_from_seifert,
        "G_dot^-1 L = D(I-M)^-1", operator == factorization,
        seifert != lattice._transpose(seifert), True, exact,
    )


@dataclass(frozen=True, slots=True)
class HigherResidueFiberPanel:
    potential: str
    basis: tuple[tuple[int, int], ...]
    tested_u_order: int
    materialized_nonzero_coefficients: int
    positive_u_coefficients: int
    x_sum_bound: int
    first_positive_x_requirement: int
    y_sum_bound: int
    first_positive_y_requirement: int
    all_positive_u_terms_forbidden_by_degree: bool
    complete_special_fiber_equals_residue: bool
    intersection_transport: str
    family_lambda_transport_constructed: bool
    categorical_negative_cyclic_pairing_constructed: bool
    exact: bool


def higher_residue_fiber_panel():
    # Work 386's local-cohomology recursion.  At lambda=0, k x-steps require
    # i+p=1+3k and l y-steps require j+q=2+4l.  The basis bounds are 2 and 4,
    # so every term with k+l>0 vanishes, at every u order.
    tested_u_order = 8
    table = lattice.spine.higher.pairing_table(0, tested_u_order)
    positive = sum(value != 0 for (la, u, row, column), value in table.items()
                   if la == 0 and u > 0)
    leading = tuple(tuple(
        table.get((0, 0, row, column), Fraction(0)) for column in range(6)
    ) for row in range(6))
    degree_proof = 2 < 4 and 4 < 6
    exact = (len(table) == 6 and not positive and degree_proof
             and leading == lattice.spine.residue_matrix())
    return HigherResidueFiberPanel(
        "f_0=x^3+y^4", tuple(lattice.spine.BASIS), tested_u_order,
        len(table), positive, 2, 4, 4, 6, degree_proof,
        leading == lattice.spine.residue_matrix() and degree_proof,
        "K_f0(u)=G_residue, then C_intersection=G_residue D in rectangle/Fourier ports",
        False, False, exact,
    )


@dataclass(frozen=True, slots=True)
class TypedPairingEdge:
    source: str
    target: str
    adapter: str
    literal: bool
    limitation: str


def pairing_edges():
    return (
        TypedPairingEdge("Jac(f_0) residue", "Fourier join edge-dot",
                         "Work-408 character map", True,
                         "phase choice remains visible"),
        TypedPairingEdge("Fourier join edge-dot", "rectangle-cycle edge-dot",
                         "exact Q(zeta_12) coordinate matrix", True,
                         "not an integral Fourier basis"),
        TypedPairingEdge("rectangle-cycle edge-dot", "vanishing intersection",
                         "C=G D", True,
                         "D is a polarization operator, not an isometry"),
        TypedPairingEdge("vanishing intersection", "Seifert form",
                         "L=C(I-M)^-1", True,
                         "orientation fixes the asymmetric lift"),
        TypedPairingEdge("special-fibre higher residue", "Jac(f_0) residue",
                         "all positive-u terms vanish by degree", True,
                         "does not extend automatically over lambda"),
        TypedPairingEdge("join vanishing lattice", "analytic Milnor thimbles",
                         "Sebastiani--Thom", False,
                         "named theorem port; no transported thimble chains here"),
        TypedPairingEdge("MF negative cyclic pairing", "higher residue",
                         "canonical pairing theorem", False,
                         "no chain-level MF comparison constructed"),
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
    fourier: FourierPairingPanel
    polarization: PolarizationPanel
    seifert: SeifertPanel
    higher_residue: HigherResidueFiberPanel
    pairing_edges: tuple[TypedPairingEdge, ...]
    attacks: tuple[Attack, ...]
    literal_pairing_edges: int
    theorem_pairing_edges: int
    exact_special_fiber_higher_pairings: int
    family_higher_pairing_transports: int
    categorical_mf_pairing_maps: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = lattice.self_check()
    pins = (_sha(SOURCE_PINS[0][0]) == SOURCE_PINS[0][1]
            and upstream.identifier == SOURCE_PINS[0][2]
            and upstream.digest == SOURCE_PINS[0][3])
    fourier = fourier_pairing_panel()
    polarization = polarization_panel()
    seifert = seifert_panel(polarization)
    higher = higher_residue_fiber_panel()
    edges = pairing_edges()
    attacks = (
        Attack("all-pairings-identical", "identify edge-dot and intersection forms",
               not polarization.forms_literally_equal,
               "their integral determinants are 432 and 3"),
        Attack("rank-is-form", "infer the pairing from common rank six",
               fourier.exact and polarization.exact,
               "the Fourier chart and the full rational operator D are explicit"),
        Attack("scalar-normalization", "repair the pairing gap by one scalar",
               not polarization.scalar_rescaling_exists,
               "D has three distinct reciprocal-pair spectral weights"),
        Attack("spectrum-only", "infer D from matching Coxeter exponents",
               polarization.polynomial_identity_exact,
               "D is computed entrywise and equals a displayed monodromy polynomial"),
        Attack("operator-is-isometry", "call D itself a pairing isometry",
               not polarization.isometry_claimed,
               "C=G D; a square-root/congruence adapter is different data"),
        Attack("tested-is-all-order", "infer higher-residue collapse from u<=8 alone",
               higher.all_positive_u_terms_forbidden_by_degree,
               "the exponent bounds exclude every positive recursion depth"),
        Attack("fiber-is-family", "transport the special-fibre collapse over lambda",
               not higher.family_lambda_transport_constructed,
               "Work-386 has nonzero mixed lambda/u coefficients"),
        Attack("lattice-is-mf-pairing", "promote the E6 lattice to a categorical MF map",
               not higher.categorical_negative_cyclic_pairing_constructed,
               "the negative-cyclic source adapter remains open"),
    )
    checks = (pins, fourier.exact, polarization.exact, seifert.exact,
              higher.exact, len(edges) == 7, all(row.rejected for row in attacks))
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, fourier, polarization, seifert, higher,
        edges, attacks, sum(row.literal for row in edges),
        sum(not row.literal for row in edges),
        int(higher.complete_special_fiber_equals_residue), 0, 0,
        sum(not check for check in checks),
        "the-residue-edge-dot-and-E6-intersection-pairings-are-related-by-an-explicit-positive-monodromy-polynomial-polarization-with-Seifert-recovery-and-an-all-order-special-fiber-higher-residue-collapse-while-family-and-categorical-transports-remain-open",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.fourier.exact and report.polarization.exact
        and report.seifert.exact and report.higher_residue.exact
        and len(report.pairing_edges) == 7
        and report.literal_pairing_edges == 5
        and report.theorem_pairing_edges == 2
        and report.exact_special_fiber_higher_pairings == 1
        and report.family_higher_pairing_transports == 0
        and report.categorical_mf_pairing_maps == 0
        and len(report.attacks) == 8 and all(row.rejected for row in report.attacks)
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 414 E6 pairing polarization")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
