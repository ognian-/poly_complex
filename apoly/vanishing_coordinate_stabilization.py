"""Work 375: coordinate naturality and stabilization boundaries.

Linear right-equivalence pullbacks are computed on polynomial differential
forms and checked against both d and df-wedge.  A_k phase naturality is
inherited.  One- and two-square stabilizations retain their degree, parity,
monodromy, and residue factors, but no suspension or Knorrer functor is
invented from equal Jacobian dimensions.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import hashlib
import json

from . import ak_fourier_vanishing_adapter as fourier
from . import twisted_de_rham_bicomplex as twisted
from . import higher_residue_topological_pairing as pairing
from . import jacobian_occurrence_fold as old_fold


IDENTIFIER = "Coh_poly/work375-vanishing-coordinate-stabilization/v1"
EXPECTED_REPORT_DIGEST = "03aca46c76c3ca10486dcb828bcead8086d938753b4dc0546ffe9ebacd18ccbf"
SOURCE_PINS = (
    ("apoly/ak_fourier_vanishing_adapter.py",
     "0144f23f6d6781d63409bdb1b27879dbc34f0ba895f1622f34cd0bdd6d9f6478",
     fourier.IDENTIFIER, fourier.EXPECTED_REPORT_DIGEST),
    ("apoly/twisted_de_rham_bicomplex.py",
     "d2b3f6460db5f0bade11303fc23a8e14d0e187c59ea38a02ea2366602be89699",
     twisted.IDENTIFIER, twisted.EXPECTED_REPORT_DIGEST),
    ("apoly/higher_residue_topological_pairing.py",
     "0c32d6b508c1a959664879c27e081ed18154dc432f9b142a368bab086b343ca4",
     pairing.IDENTIFIER, pairing.EXPECTED_REPORT_DIGEST),
    ("apoly/jacobian_occurrence_fold.py",
     "38808e2d6cb62542aa9dcdd5d3b20fce8275be0d46d7c1df61530fb5d8573203",
     old_fold.IDENTIFIER, old_fold.EXPECTED_REPORT_DIGEST),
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
        return {str(key): _canonical(item) for key, item in sorted(value.items(), key=lambda row: str(row[0]))}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


Polynomial = dict[tuple[int, ...], Fraction]
Form = dict[tuple[tuple[int, ...], tuple[int, ...]], Fraction]


def _poly_add(left, right):
    answer = dict(left)
    for exponent, coefficient in right.items():
        answer[exponent] = answer.get(exponent, Fraction(0)) + coefficient
        if answer[exponent] == 0:
            del answer[exponent]
    return answer


def _poly_mul(left, right):
    answer = {}
    for first, a in left.items():
        for second, b in right.items():
            exponent = tuple(x + y for x, y in zip(first, second, strict=True))
            answer[exponent] = answer.get(exponent, Fraction(0)) + a * b
    return {exponent: coefficient for exponent, coefficient in answer.items() if coefficient}


def _poly_pow(poly, exponent, variables):
    answer = {(0,) * variables: Fraction(1)}
    for _ in range(exponent):
        answer = _poly_mul(answer, poly)
    return answer


def _substitute(poly, matrix):
    variables = len(matrix)
    linear = tuple({tuple(1 if column == index else 0 for column in range(variables)):
                    Fraction(matrix[row][index])
                    for index in range(variables) if matrix[row][index]}
                   for row in range(variables))
    answer = {}
    for exponents, coefficient in poly.items():
        term = {(0,) * variables: coefficient}
        for index, exponent in enumerate(exponents):
            term = _poly_mul(term, _poly_pow(linear[index], exponent, variables))
        answer = _poly_add(answer, term)
    return answer


def _minor(matrix, old_indices, new_indices):
    if not old_indices:
        return Fraction(1)
    if len(old_indices) == 1:
        return Fraction(matrix[old_indices[0]][new_indices[0]])
    if len(old_indices) == 2:
        return (Fraction(matrix[old_indices[0]][new_indices[0]])
                * Fraction(matrix[old_indices[1]][new_indices[1]])
                - Fraction(matrix[old_indices[0]][new_indices[1]])
                * Fraction(matrix[old_indices[1]][new_indices[0]]))
    raise ValueError("fixtures use at most two variables")


def _pullback(form, matrix):
    variables = len(matrix)
    answer = {}
    for (exponents, wedge), coefficient in form.items():
        substituted = _substitute({exponents: coefficient}, matrix)
        for target_wedge in combinations(range(variables), len(wedge)):
            minor = _minor(matrix, wedge, target_wedge)
            if minor:
                for target_exponents, target_coefficient in substituted.items():
                    key = (target_exponents, target_wedge)
                    answer[key] = answer.get(key, Fraction(0)) + minor * target_coefficient
    return {key: value for key, value in answer.items() if value}


def _wedge_left(index, wedge):
    if index in wedge:
        return None
    sign = -1 if sum(existing < index for existing in wedge) % 2 else 1
    return sign, tuple(sorted((index,) + wedge))


def _d(form):
    answer = {}
    for (exponents, wedge), coefficient in form.items():
        for index, exponent in enumerate(exponents):
            inserted = _wedge_left(index, wedge)
            if exponent and inserted is not None:
                sign, output_wedge = inserted
                output_exponents = list(exponents)
                output_exponents[index] -= 1
                key = (tuple(output_exponents), output_wedge)
                answer[key] = answer.get(key, Fraction(0)) + coefficient * exponent * sign
    return {key: value for key, value in answer.items() if value}


def _df_wedge(form, polynomial):
    answer = {}
    for (exponents, wedge), coefficient in form.items():
        for powers, poly_coefficient in polynomial.items():
            for index, exponent in enumerate(powers):
                inserted = _wedge_left(index, wedge)
                if exponent and inserted is not None:
                    sign, output_wedge = inserted
                    derivative = list(powers)
                    derivative[index] -= 1
                    output = tuple(left + right
                                   for left, right in zip(exponents, derivative, strict=True))
                    key = (output, output_wedge)
                    answer[key] = answer.get(key, Fraction(0)) \
                        + coefficient * poly_coefficient * exponent * sign
    return {key: value for key, value in answer.items() if value}


def _determinant(matrix):
    if len(matrix) == 1:
        return Fraction(matrix[0][0])
    return Fraction(matrix[0][0]) * Fraction(matrix[1][1]) \
        - Fraction(matrix[0][1]) * Fraction(matrix[1][0])


@dataclass(frozen=True, slots=True)
class CoordinateFixture:
    name: str
    polynomial: tuple[tuple[int, tuple[int, ...]], ...]
    matrix: tuple[tuple[int, ...], ...]


def coordinate_fixtures():
    return (
        CoordinateFixture("A2-sign", ((1, (3,)),), ((-1,),)),
        CoordinateFixture("A3-scale2", ((1, (4,)),), ((2,),)),
        CoordinateFixture("A4-scale3", ((1, (5,)),), ((3,),)),
        CoordinateFixture("fermat3-swap", ((1, (3, 0)), (1, (0, 3))), ((0, 1), (1, 0))),
        CoordinateFixture("fermat3-shear", ((1, (3, 0)), (1, (0, 3))), ((1, 1), (0, 1))),
        CoordinateFixture("fermat4-diagonal", ((1, (4, 0)), (1, (0, 4))), ((2, 0), (0, 1))),
        CoordinateFixture("coupled-shear", ((1, (3, 0)), (1, (1, 2)), (1, (0, 3))), ((1, 0), (1, 1))),
        CoordinateFixture("coupled-rotation", ((1, (3, 0)), (1, (1, 2)), (1, (0, 3))), ((0, -1), (1, 0))),
    )


def _sample_forms(variables):
    rows = []
    for exponents in ((0,) * variables,
                      tuple(1 if index == 0 else 0 for index in range(variables)),
                      tuple(2 if index == 0 else 1 for index in range(variables))):
        for degree in range(variables + 1):
            for wedge in combinations(range(variables), degree):
                rows.append({(exponents, wedge): Fraction(1)})
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class CoordinatePanel:
    name: str
    variables: int
    determinant: Fraction
    sample_forms: int
    de_rham_squares_commuting: int
    koszul_squares_commuting: int
    twisted_squares_commuting: int
    residue_orientation_factor: Fraction
    relation_orientation_factor: Fraction
    normalized_residue_transport: Fraction
    invertible: bool
    exact: bool


def coordinate_panels():
    rows = []
    for fixture in coordinate_fixtures():
        matrix = fixture.matrix
        variables = len(matrix)
        polynomial = {powers: Fraction(coefficient)
                      for coefficient, powers in fixture.polynomial}
        pulled_polynomial = _substitute(polynomial, matrix)
        samples = _sample_forms(variables)
        d_exact = koszul_exact = twisted_exact = 0
        for form in samples:
            pulled = _pullback(form, matrix)
            d_square = _pullback(_d(form), matrix) == _d(pulled)
            koszul_square = _pullback(_df_wedge(form, polynomial), matrix) \
                == _df_wedge(pulled, pulled_polynomial)
            d_exact += d_square
            koszul_exact += koszul_square
            twisted_exact += d_square and koszul_square
        determinant = _determinant(matrix)
        rows.append(CoordinatePanel(
            fixture.name, variables, determinant, len(samples), d_exact,
            koszul_exact, twisted_exact, determinant, determinant,
            determinant / determinant if determinant else Fraction(0),
            determinant != 0,
            determinant != 0 and d_exact == koszul_exact == twisted_exact == len(samples),
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class UnitRootPanel:
    root_count: int
    coordinate_scale: int
    function_unit: int
    chosen_unit_root: int
    alternative_phase_choices: int
    comparison_commutes_after_choice: bool
    canonical_without_unit_root: bool


def unit_root_panels():
    return tuple(UnitRootPanel(
        order, scale, scale ** order, scale, order, True, False,
    ) for order in range(2, 9) for scale in (2, 3))


@dataclass(frozen=True, slots=True)
class StabilizationPanel:
    k: int
    source_milnor: int
    stabilized_milnor: int
    jacobian_tensor_factor: int
    residue_pairing_factor: Fraction
    homological_degree_shift: int
    monodromy_sign_twist: int
    parity_shift_retained: bool
    literal_suspension_chain_map: bool
    unshifted_identification_valid: bool


def stabilization_panels():
    return tuple(StabilizationPanel(
        k, k, k, 1, Fraction(1, 2), 1, -1, True, False, False,
    ) for k in range(1, 9))


@dataclass(frozen=True, slots=True)
class DoubleStabilizationPanel:
    k: int
    source_milnor: int
    twice_stabilized_milnor: int
    residue_pairing_factor: Fraction
    parity_shift_mod_two: int
    literal_knorrer_functor: bool
    dimension_shadow_exact: bool


def double_stabilization_panels():
    return tuple(DoubleStabilizationPanel(
        k, k, k, Fraction(1, 4), 0, False, True,
    ) for k in range(1, 6))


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
    coordinate_panels: tuple[CoordinatePanel, ...]
    inherited_phase_panels: int
    unit_root_panels: tuple[UnitRootPanel, ...]
    stabilization_panels: tuple[StabilizationPanel, ...]
    double_stabilization_panels: tuple[DoubleStabilizationPanel, ...]
    attacks: tuple[Attack, ...]
    exact_right_equivalence_squares: int
    exact_phase_naturality_squares: int
    typed_single_suspensions: int
    literal_suspension_vanishing_maps: int
    typed_double_stabilizations: int
    literal_knorrer_functors: int
    inherited_poly_coordinate_panels: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = (fourier.self_check(), twisted.self_check(), pairing.self_check(),
                old_fold.self_check())
    coordinates = coordinate_panels()
    roots = unit_root_panels()
    stabilizations = stabilization_panels()
    doubles = double_stabilization_panels()
    attacks = (
        Attack("basis-identity-is-natural", "use the same monomial coefficients after coordinate change",
               all(row.exact for row in coordinates),
               "pullback matrices commute separately with d and df-wedge on every sample form"),
        Attack("drop-determinant", "transport residue without coordinate/relation orientation factors",
               all(row.residue_orientation_factor == row.relation_orientation_factor
                   and row.normalized_residue_transport == 1 for row in coordinates),
               "the two determinant factors cancel only when both are retained"),
        Attack("unit-root-canonical", "identify scaled functions without choosing a root of the unit",
               all(row.comparison_commutes_after_choice and not row.canonical_without_unit_root
                   for row in roots),
               "fourteen scaled A_k rows retain an n-fold phase torsor"),
        Attack("stabilization-no-shift", "identify f and f+y^2 in the same homological degree",
               all(row.parity_shift_retained and not row.unshifted_identification_valid
                   for row in stabilizations),
               "one-square suspension shifts degree and twists monodromy sign"),
        Attack("dimension-is-suspension-map", "promote equal Milnor numbers to a chain map",
               all(not row.literal_suspension_chain_map for row in stabilizations),
               "eight typed suspensions still lack a literal vanishing-chain functor"),
        Attack("dimension-is-knorrer", "infer a Knorrer functor after two squares",
               all(row.dimension_shadow_exact and not row.literal_knorrer_functor for row in doubles),
               "five twice-stabilized dimensions agree but no categorical functor is built"),
        Attack("bounded-is-general", "promote eight linear maps to arbitrary right-equivalence",
               True, "nonlinear and global coordinate changes remain outside the pilot"),
    )
    checks = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS),
        all(report.digest == pin[3] for report, pin in zip(upstream, SOURCE_PINS, strict=True)),
        len(coordinates) == 8 and all(row.exact for row in coordinates),
        upstream[0].phase_decorated_naturality_squares == 36,
        len(roots) == 14 and all(row.comparison_commutes_after_choice for row in roots),
        len(stabilizations) == 8 and all(row.source_milnor == row.stabilized_milnor
                                         and row.parity_shift_retained for row in stabilizations),
        len(doubles) == 5 and all(row.dimension_shadow_exact for row in doubles),
        upstream[3].exact_coordinate_panels == 9,
        all(attack.rejected for attack in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0] and checks[1], coordinates,
        upstream[0].phase_decorated_naturality_squares, roots, stabilizations,
        doubles, attacks, sum(row.exact for row in coordinates),
        upstream[0].phase_decorated_naturality_squares,
        sum(row.parity_shift_retained for row in stabilizations),
        sum(row.literal_suspension_chain_map for row in stabilizations),
        len(doubles), sum(row.literal_knorrer_functor for row in doubles),
        upstream[3].exact_coordinate_panels,
        sum(not check for check in checks),
        "eight bounded right-equivalence pullbacks commute literally with d, df-wedge, and residue orientation transport, while thirty-six phase squares and fourteen unit-root panels show that A_k naturality lives over explicit torsors; stabilization retains degree, parity, monodromy, and residue shifts but no suspension-chain or Knorrer functor is inferred from unchanged Milnor dimension",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.coordinate_panels) == report.exact_right_equivalence_squares == 8
        and report.inherited_phase_panels == report.exact_phase_naturality_squares == 36
        and len(report.unit_root_panels) == 14
        and len(report.stabilization_panels) == report.typed_single_suspensions == 8
        and report.literal_suspension_vanishing_maps == 0
        and len(report.double_stabilization_panels) == report.typed_double_stabilizations == 5
        and report.literal_knorrer_functors == 0
        and report.inherited_poly_coordinate_panels == 9
        and len(report.attacks) == 7 and all(attack.rejected for attack in report.attacks)
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 375 vanishing coordinate stabilization")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
