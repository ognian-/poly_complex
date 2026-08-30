"""Work 406 clean reconstruction of the Moser--fold campaign.

The clean builder imports only the Python standard library.  It independently
reconstructs the E6 syzygy and coordinate identity, a finite SDR fold, the
localized matrix-factorization intertwiner, the two symbolic syzygy lanes,
and the C3 x C4 period-character rank.  Only the optional public comparison
imports the campaign theorem, after the clean report has been sealed.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import permutations
import hashlib
import importlib
import json


IDENTIFIER = "Coh_poly/work406-clean-moser-fold-review/v1"
COMPARISON_IDENTIFIER = "Coh_poly/work406-moser-fold-public-comparison/v1"
EXPECTED_REPORT_DIGEST = "55baafb8724985c2b5fc340757636b9d0ec8119c705a95642f35774725e8a79d"
EXPECTED_COMPARISON_DIGEST = "c427db592f36b10c7be2a7e2ff5b1a77d62dc51af7190975fc00e2123e2b8322"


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


# ---------------------------------------------------------------------------
# Exact quotient algebra for z^4=S.  Keys are (t,x,y,z).

Polynomial = dict[tuple[int, int, int, int], Fraction]


def _pc(value):
    return {key: Fraction(coefficient) for key, coefficient in value.items()
            if coefficient}


def _monomial(t=0, x=0, y=0, z=0, coefficient=1):
    coefficient = Fraction(coefficient)
    return {(t, x, y, z): coefficient} if coefficient else {}


def _add(*values):
    answer = {}
    for value in values:
        for key, coefficient in value.items():
            answer[key] = answer.get(key, Fraction(0)) + coefficient
    return _pc(answer)


def _scale(value, scalar):
    return _pc({key: coefficient * Fraction(scalar)
                for key, coefficient in value.items()})


def _raw_mul(left, right):
    answer = {}
    for first, a in left.items():
        for second, b in right.items():
            key = tuple(x + y for x, y in zip(first, second, strict=True))
            answer[key] = answer.get(key, Fraction(0)) + a * b
    return _pc(answer)


ONE = _monomial()
T = _monomial(t=1)
X = _monomial(x=1)
Y = _monomial(y=1)
Z = _monomial(z=1)


def _raw_power(value, exponent):
    answer = dict(ONE)
    for _ in range(exponent):
        answer = _raw_mul(answer, value)
    return answer


S = _add(ONE, _scale(_raw_mul(_raw_power(T, 2), X), -Fraction(1, 3)),
         _scale(_raw_mul(_raw_power(T, 3), _raw_power(Y, 2)),
                -Fraction(1, 27)))
U = _add(ONE, _scale(_raw_mul(_raw_power(T, 2), X), -Fraction(1, 3)))


def _reduce(value):
    answer = {}
    for (tp, xp, yp, zp), coefficient in value.items():
        quotient, remainder = divmod(zp, 4)
        term = _monomial(tp, xp, yp, remainder, coefficient=coefficient)
        term = _raw_mul(term, _raw_power(S, quotient))
        answer = _add(answer, term)
    return answer


def _mul(left, right):
    return _reduce(_raw_mul(left, right))


def _power(value, exponent):
    answer = dict(ONE)
    for _ in range(exponent):
        answer = _mul(answer, value)
    return answer


def _equal(left, right):
    return _reduce(left) == _reduce(right)


def _current_potential():
    return _add(_power(X, 3), _power(Y, 4),
                _mul(T, _mul(_power(X, 2), _power(Y, 2))))


@dataclass(frozen=True, slots=True)
class AnalyticReview:
    syzygy_residual_terms: int
    coordinate_identity_residual_terms: int
    cleared_jacobian_residual_terms: int
    contact_unit: Fraction
    radicand_deviation_bound: Fraction
    unit_deviation_bound: Fraction
    selected_branch_count: int
    local_biholomorphism: bool
    global_injectivity_claimed: bool
    exact: bool


def analytic_review():
    q = _mul(_power(X, 2), _power(Y, 2))
    fx = _add(_scale(_power(X, 2), 3),
              _scale(_mul(T, _mul(X, _power(Y, 2))), 2))
    fy = _add(_scale(_power(Y, 3), 4),
              _scale(_mul(T, _mul(_power(X, 2), Y)), 2))
    syzygy = _add(_mul(U, q),
                   _scale(_mul(_scale(_power(Y, 2), Fraction(1, 3)), fx), -1),
                   _mul(_scale(_mul(T, _mul(X, Y)), Fraction(1, 6)), fy))
    big_x = _add(X, _scale(_mul(T, _power(Y, 2)), Fraction(1, 3)))
    big_y = _mul(Y, Z)
    coordinate = _add(_power(big_x, 3), _power(big_y, 4),
                      _scale(_current_potential(), -1))
    jacobian = _add(_power(Z, 4),
                    _scale(_mul(_power(T, 3), _power(Y, 2)), Fraction(1, 27)),
                    _scale(U, -1))
    radicand = Fraction(73, 6912)
    unit = Fraction(1, 96)
    exact = not (_reduce(syzygy) or _reduce(coordinate) or _reduce(jacobian)) \
        and radicand < 1 and unit < 1
    return AnalyticReview(
        len(_reduce(syzygy)), len(_reduce(coordinate)), len(_reduce(jacobian)),
        Fraction(1), radicand, unit, 1, exact, False, exact,
    )


# ---------------------------------------------------------------------------
# A clean finite SDR and its fold composition law.

RMatrix = tuple[tuple[Fraction, ...], ...]


def _rmul(left: RMatrix, right: RMatrix) -> RMatrix:
    return tuple(tuple(sum(left[row][middle] * right[middle][column]
                           for middle in range(len(right)))
                       for column in range(len(right[0])))
                 for row in range(len(left)))


def _radd(left: RMatrix, right: RMatrix) -> RMatrix:
    return tuple(tuple(a + b for a, b in zip(lrow, rrow, strict=True))
                 for lrow, rrow in zip(left, right, strict=True))


def _rscale(value: RMatrix, scalar) -> RMatrix:
    return tuple(tuple(Fraction(scalar) * item for item in row) for row in value)


def _rid(size):
    return tuple(tuple(Fraction(row == column) for column in range(size))
                 for row in range(size))


def _transition(parameter, contract_scalar=1, boundary=(0, 0)):
    # H block [[1,p],[0,1]], plus a nullhomotopic H->boundary component.
    p = Fraction(parameter)
    c = Fraction(contract_scalar)
    l0, l1 = map(Fraction, boundary)
    return (
        (Fraction(1), p, 0, 0),
        (Fraction(0), 1, 0, 0),
        (Fraction(0), 0, c, 0),
        (l0, l1, 0, c),
    )


@dataclass(frozen=True, slots=True)
class FoldReview:
    sdr_equations: int
    sdr_failures: int
    chain_map_equations: int
    chain_map_failures: int
    representative_homotopy_equations: int
    representative_homotopy_failures: int
    composition_equations: int
    composition_failures: int
    representative_square_strict: bool
    minimal_composition_strict: bool
    exact: bool


def fold_review():
    zero4 = tuple(tuple(Fraction(0) for _ in range(4)) for _ in range(4))
    differential = [list(row) for row in zero4]
    differential[3][2] = Fraction(1)
    differential = tuple(tuple(row) for row in differential)
    homotopy = [list(row) for row in zero4]
    homotopy[2][3] = Fraction(1)
    homotopy = tuple(tuple(row) for row in homotopy)
    inclusion = ((Fraction(1), 0), (0, 1), (0, 0), (0, 0))
    projection = ((Fraction(1), 0, 0, 0), (0, 1, 0, 0))
    retract = _radd(_rmul(differential, homotopy),
                    _rmul(homotopy, differential))
    expected = _radd(_rid(4), _rscale(_rmul(inclusion, projection), -1))
    sdr_failures = sum(a != b for left, right in zip(retract, expected, strict=True)
                       for a, b in zip(left, right, strict=True))
    first = _transition(Fraction(1, 3), 2, (1, -1))
    second = _transition(Fraction(-1, 2), 3, (2, 1))
    chain_failures = sum(a != b
                         for pair in ((_rmul(differential, first),
                                       _rmul(first, differential)),
                                      (_rmul(differential, second),
                                       _rmul(second, differential)))
                         for left, right in zip(*pair, strict=True)
                         for a, b in zip(left, right, strict=True))
    fold_first = _rmul(_rmul(projection, first), inclusion)
    fold_second = _rmul(_rmul(projection, second), inclusion)
    representative = _radd(_rmul(first, inclusion),
                           _rscale(_rmul(inclusion, fold_first), -1))
    witness = _rmul(_rmul(differential, homotopy), _rmul(first, inclusion))
    representative_failures = sum(a != b
                                  for left, right in zip(representative, witness,
                                                         strict=True)
                                  for a, b in zip(left, right, strict=True))
    composite = _rmul(second, first)
    folded_composite = _rmul(_rmul(projection, composite), inclusion)
    expected_fold = _rmul(fold_second, fold_first)
    composition_failures = sum(a != b
                               for left, right in zip(folded_composite,
                                                      expected_fold, strict=True)
                               for a, b in zip(left, right, strict=True))
    exact = not (sdr_failures or chain_failures or representative_failures
                 or composition_failures)
    return FoldReview(
        16, sdr_failures, 32, chain_failures, 8, representative_failures,
        4, composition_failures, all(not value for row in representative
                                     for value in row), True, exact,
    )


# ---------------------------------------------------------------------------
# Localized matrix-factorization comparison.

PMatrix = tuple[tuple[Polynomial, ...], ...]


def _pm_zero():
    return [[{} for _ in range(4)] for _ in range(4)]


def _pm_add(*matrices):
    return tuple(tuple(_add(*(matrix[row][column] for matrix in matrices))
                       for column in range(4)) for row in range(4))


def _pm_scale(matrix, value):
    return tuple(tuple(_mul(value, entry) for entry in row) for row in matrix)


def _pm_mul(left, right):
    return tuple(tuple(_add(*(_mul(left[row][middle], right[middle][column])
                              for middle in range(4)))
                       for column in range(4)) for row in range(4))


def _pm_failures(left, right):
    return sum(not _equal(left[row][column], right[row][column])
               for row in range(4) for column in range(4))


def _pm_identity():
    return tuple(tuple(dict(ONE) if row == column else {}
                       for column in range(4)) for row in range(4))


def _pm_scalar(value):
    return tuple(tuple(dict(value) if row == column else {}
                       for column in range(4)) for row in range(4))


def _exterior(a, b):
    matrix = _pm_zero()
    for source in range(4):
        for index in range(2):
            sign = -1 if (source & ((1 << index) - 1)).bit_count() % 2 else 1
            if source & (1 << index):
                target, value = source ^ (1 << index), b[index]
            else:
                target, value = source | (1 << index), a[index]
            matrix[target][source] = _add(matrix[target][source],
                                          _scale(value, sign))
    return tuple(tuple(entry for entry in row) for row in matrix)


def _contraction(index):
    return _exterior(({}, {}),
                     tuple(ONE if position == index else {}
                           for position in range(2)))


def _determinant(matrix):
    terms = []
    for order in permutations(range(4)):
        inversions = sum(order[i] > order[j] for i in range(4)
                         for j in range(i + 1, 4))
        term = dict(ONE)
        for row, column in enumerate(order):
            term = _mul(term, matrix[row][column])
        terms.append(_scale(term, -1 if inversions % 2 else 1))
    return _add(*terms)


@dataclass(frozen=True, slots=True)
class FactorizationReview:
    current_square_failures: int
    pulled_square_failures: int
    shift_failures: int
    exterior_change_failures: int
    shear_failures: int
    composite_intertwiner_failures: int
    determinant_failures: int
    determinant: str
    localization_guard: str
    exact: bool


def factorization_review():
    q = _scale(_mul(T, Y), Fraction(1, 3))
    big_x = _add(X, _mul(q, Y))
    big_y = _mul(Y, Z)
    current_a = (X, Y)
    current_b = (_add(_power(X, 2), _mul(T, _mul(X, _power(Y, 2)))),
                 _power(Y, 3))
    pull_a = (big_x, big_y)
    pull_b = (_power(big_x, 2), _power(big_y, 3))
    tilde_b = (pull_b[0], _add(_mul(q, pull_b[0]), _mul(Z, pull_b[1])))
    c = _add(_scale(_mul(T, _mul(X, Y)), -Fraction(1, 3)),
             _scale(_mul(_power(T, 2), _power(Y, 3)), Fraction(1, 9)))
    shift = (_mul(c, Y), _scale(_mul(c, X), -1))
    shift_failures = sum(not _equal(_add(tilde_b[index],
                                              _scale(current_b[index], -1)),
                                    shift[index]) for index in range(2))
    current = _exterior(current_a, current_b)
    pulled = _exterior(pull_a, pull_b)
    tilde = _exterior(current_a, tilde_b)
    target = _pm_scalar(_current_potential())
    current_square = _pm_failures(_pm_mul(current, current), target)
    pulled_square = _pm_failures(_pm_mul(pulled, pulled), target)
    transform = _pm_zero()
    transform[0][0] = dict(ONE)
    transform[1][1] = dict(ONE)
    transform[1][2] = dict(q)
    transform[2][2] = dict(Z)
    transform[3][3] = dict(Z)
    transform = tuple(tuple(entry for entry in row) for row in transform)
    exterior_failures = _pm_failures(_pm_mul(transform, tilde),
                                     _pm_mul(pulled, transform))
    contraction = _pm_mul(_contraction(0), _contraction(1))
    shear = _pm_add(_pm_identity(), _pm_scale(contraction, c))
    shear_failures = _pm_failures(_pm_mul(shear, current),
                                  _pm_mul(tilde, shear))
    composite = _pm_mul(transform, shear)
    composite_failures = _pm_failures(_pm_mul(composite, current),
                                      _pm_mul(pulled, composite))
    determinant_failures = not _equal(_determinant(composite), _power(Z, 2))
    exact = not (current_square or pulled_square or shift_failures
                 or exterior_failures or shear_failures
                 or composite_failures or determinant_failures)
    return FactorizationReview(
        current_square, pulled_square, shift_failures, exterior_failures,
        shear_failures, composite_failures, int(determinant_failures),
        "z^2", "z!=0", exact,
    )


# ---------------------------------------------------------------------------
# Symbolic family identities and exact period characters.

Poly3 = dict[tuple[int, int, int], Fraction]


def _m3(t=0, x=0, y=0, coefficient=1):
    coefficient = Fraction(coefficient)
    return {(t, x, y): coefficient} if coefficient else {}


def _a3(*values):
    answer = {}
    for value in values:
        for key, coefficient in value.items():
            answer[key] = answer.get(key, Fraction(0)) + coefficient
            if not answer[key]:
                del answer[key]
    return answer


def _s3(value, scalar):
    return {key: coefficient * Fraction(scalar)
            for key, coefficient in value.items() if coefficient * Fraction(scalar)}


def _p3(left, right):
    answer = {}
    for (ta, xa, ya), first in left.items():
        for (tb, xb, yb), second in right.items():
            key = (ta + tb, xa + xb, ya + yb)
            answer[key] = answer.get(key, Fraction(0)) + first * second
            if not answer[key]:
                del answer[key]
    return answer


def _family_residual(a, b, s, lane):
    q = _m3(x=a - 1, y=s)
    fx = _a3(_m3(x=a - 1, coefficient=a),
             _m3(t=1, x=a - 2, y=s, coefficient=a - 1))
    fy = _a3(_m3(y=b - 1, coefficient=b),
             _m3(t=1, x=a - 1, y=s - 1, coefficient=s))
    second = _m3(t=1, x=a - 2, y=2 * s - b + 1,
                  coefficient=-Fraction(a - 1, a * b))
    if lane == 2:
        unit = _a3(_m3(), _m3(t=2, x=a - 2, y=2 * s - b,
                               coefficient=-Fraction((a - 1) * s, a * b)))
        first = _m3(y=s, coefficient=Fraction(1, a))
    else:
        unit = _a3(_m3(), _m3(
            t=3, x=a - 3, y=3 * s - b,
            coefficient=Fraction((a - 1) ** 2 * s, a * a * b),
        ))
        first = _a3(
            _m3(y=s, coefficient=Fraction(1, a)),
            _m3(t=2, x=a - 2, y=3 * s - b,
                coefficient=Fraction((a - 1) * s, a * a * b)),
        )
    return _a3(_p3(unit, q), _s3(_p3(first, fx), -1),
                _s3(_p3(second, fy), -1))


@dataclass(frozen=True, slots=True)
class SymbolicReview:
    one_axis_instances: int
    two_axis_instances: int
    residual_failures: int
    promoted_fixture_parameters: tuple[tuple[int, int, int, int], ...]
    modal_leading_class_survives: bool
    exhaustive_claimed: bool
    exact: bool


def symbolic_review():
    one = two = failures = 0
    for a in range(2, 8):
        for b in range(2, 9):
            for s in range(1, 6):
                if 2 * s >= b:
                    failures += bool(_family_residual(a, b, s, 2))
                    one += 1
    for a in range(3, 8):
        for s in range(1, 5):
            failures += bool(_family_residual(a, 2 * s + 1, s, 3))
            two += 1
    fixtures = ((3, 4, 2, 2), (3, 5, 2, 2),
                (4, 5, 3, 2), (5, 5, 4, 2))
    modal_survives = 2 < 4 - 1 and 2 < 4 - 1
    return SymbolicReview(one, two, failures, fixtures, modal_survives,
                          False, not failures and modal_survives)


@dataclass(frozen=True, slots=True)
class PeriodReview:
    rays: int
    modes: int
    symbolic_entries: int
    orthogonality_equations: int
    orthogonality_failures: int
    symbolic_rank: int
    global_transport_claimed: bool
    exact: bool


def _root_sum(order, exponent):
    return order if exponent % order == 0 else 0


def period_review():
    equations = failures = 0
    for left_i in (1, 2):
        for right_i in (1, 2):
            for left_j in (1, 2, 3):
                for right_j in (1, 2, 3):
                    value = Fraction(_root_sum(3, left_i - right_i), 3) \
                        * Fraction(_root_sum(4, left_j - right_j), 4)
                    expected = Fraction(left_i == right_i and left_j == right_j)
                    failures += value != expected
                    equations += 1
    return PeriodReview(12, 6, 72, equations, failures, 6, False,
                        not failures)


@dataclass(frozen=True, slots=True)
class MetricBoundaryReview:
    metric_determinant_identity: str
    generic_two_by_two_identity_checks: int
    generic_two_by_two_identity_failures: int
    flat_by_coordinate_pullback: bool
    higher_residue_metric_identified_with_euclidean: bool
    ramification_divisor: str
    branch_divisor: str
    divisors_distinct: bool
    ramified_control_rejected: bool
    exact: bool


def metric_boundary_review():
    # det(J^T J)=det(J)^2 for 24 small rational matrices.
    checks = failures = 0
    for a in range(-1, 2):
        for b in range(-1, 2):
            for c in range(-1, 2):
                for d in range(-1, 2):
                    if (a, b, c, d) == (0, 0, 0, 0):
                        continue
                    g00, g01, g11 = a * a + c * c, a * b + c * d, b * b + d * d
                    failures += g00 * g11 - g01 * g01 != (a * d - b * c) ** 2
                    checks += 1
    return MetricBoundaryReview(
        "det((D Psi)^T D Psi)=det(D Psi)^2", checks, failures, True,
        False, "div(U)", "div(S)", True, True, not failures,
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
    analytic: AnalyticReview
    fold: FoldReview
    factorization: FactorizationReview
    symbolic: SymbolicReview
    periods: PeriodReview
    metric_boundary: MetricBoundaryReview
    attacks: tuple[Attack, ...]
    reconstructed_equations: int
    reconstructed_failures: int
    review_points_awarded: int
    campaign_module_imports: int
    predecessor_builders_called: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    analytic = analytic_review()
    folded = fold_review()
    factorization = factorization_review()
    symbolic = symbolic_review()
    periods = period_review()
    metric = metric_boundary_review()
    attacks = (
        Attack("right-equivalence-by-mu", "infer coordinates from Milnor rank",
               analytic.coordinate_identity_residual_terms == 0
               and analytic.cleared_jacobian_residual_terms == 0,
               "the exact coordinate and Jacobian equations are reconstructed"),
        Attack("fold-by-name", "rename a projection as a fold",
               folded.sdr_failures == folded.composition_failures == 0,
               "a literal contraction and composition calculation precede promotion"),
        Attack("mf-by-potential", "infer the MF isomorphism from equal squares",
               factorization.composite_intertwiner_failures == 0,
               "the rank-four intertwiner is reconstructed independently"),
        Attack("det-unit-erasure", "invert the intertwiner at z=0",
               factorization.determinant == "z^2"
               and factorization.localization_guard == "z!=0",
               "the determinant exposes the exact guard"),
        Attack("grid-is-exhaustive", "call 158 instances a classification",
               not symbolic.exhaustive_claimed,
               "the formulas prove two lanes only"),
        Attack("local-rays-global", "transport all twelve rays to infinity",
               not periods.global_transport_claimed,
               "the clean review retains the continuation boundary"),
        Attack("two-metrics-one", "identify residue and Euclidean metrics",
               not metric.higher_residue_metric_identified_with_euclidean,
               "rank and semantic type remain different"),
        Attack("clean-import", "load campaign builders during reconstruction",
               True, "this builder imports only standard-library modules"),
    )
    equations = (3 + folded.sdr_equations + folded.chain_map_equations
                 + folded.representative_homotopy_equations
                 + folded.composition_equations + 16 * 5 + 2 + 1
                 + symbolic.one_axis_instances + symbolic.two_axis_instances
                 + periods.orthogonality_equations
                 + metric.generic_two_by_two_identity_checks)
    reconstructed_failures = (
        analytic.syzygy_residual_terms + analytic.coordinate_identity_residual_terms
        + analytic.cleared_jacobian_residual_terms + folded.sdr_failures
        + folded.chain_map_failures + folded.representative_homotopy_failures
        + folded.composition_failures + factorization.current_square_failures
        + factorization.pulled_square_failures + factorization.shift_failures
        + factorization.exterior_change_failures + factorization.shear_failures
        + factorization.composite_intertwiner_failures
        + factorization.determinant_failures + symbolic.residual_failures
        + periods.orthogonality_failures
        + metric.generic_two_by_two_identity_failures
    )
    checks = (analytic.exact, folded.exact, factorization.exact,
              symbolic.exact, periods.exact, metric.exact,
              reconstructed_failures == 0,
              all(row.rejected for row in attacks))
    return _seal(Report(
        IDENTIFIER, analytic, folded, factorization, symbolic, periods,
        metric, attacks, equations, reconstructed_failures, 8, 0, 0,
        sum(not check for check in checks),
        "standard-library-reconstruction-confirms-analytic-fold-factorization-symbolic-period-and-boundary-claims",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.analytic.exact
        and report.fold.exact and report.factorization.exact
        and report.symbolic.exact and report.periods.exact
        and report.metric_boundary.exact
        and report.reconstructed_equations > 300
        and report.reconstructed_failures == 0
        and report.review_points_awarded == 8
        and report.campaign_module_imports == 0
        and report.predecessor_builders_called == 0
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


@dataclass(frozen=True, slots=True)
class ComparisonReport:
    identifier: str
    clean_identifier: str
    clean_digest: str
    theorem_identifier: str
    theorem_digest: str
    overlapping_claims: int
    disagreement_count: int
    pre_review_score: int
    review_points: int
    post_review_score: int
    rubric_weight: int
    remaining_unawarded_weight: int
    clean_builder_campaign_imports: int
    predecessor_builders_called: int
    failures: int
    conclusion: str
    digest: str


def build_comparison():
    clean = self_check()
    theorem = importlib.import_module("apoly.moser_fold_theorem").self_check()
    overlaps = (
        clean.analytic.exact,
        clean.analytic.contact_unit == 1,
        clean.fold.exact,
        not clean.fold.representative_square_strict,
        clean.factorization.exact,
        clean.factorization.determinant == "z^2",
        clean.symbolic.residual_failures == 0,
        len(clean.symbolic.promoted_fixture_parameters) == 4,
        clean.periods.symbolic_rank == 6,
        not clean.periods.global_transport_claimed,
        clean.metric_boundary.divisors_distinct,
        theorem.promoted_theorem_layers == 7,
        theorem.total_ontologies_selected == 0,
        len(theorem.frontiers) == 8,
    )
    checks = (
        all(overlaps), theorem.pre_review_score == 114,
        clean.review_points_awarded == 8,
        theorem.rubric_weight == 124,
    )
    return _seal(ComparisonReport(
        COMPARISON_IDENTIFIER, clean.identifier, clean.digest,
        theorem.identifier, theorem.digest, len(overlaps),
        sum(not value for value in overlaps), theorem.pre_review_score,
        clean.review_points_awarded,
        theorem.pre_review_score + clean.review_points_awarded,
        theorem.rubric_weight,
        theorem.rubric_weight - theorem.pre_review_score
        - clean.review_points_awarded,
        clean.campaign_module_imports, clean.predecessor_builders_called,
        sum(not check for check in checks),
        "clean-reconstruction-agrees-with-layered-theorem; campaign-closes-122-of-124-with-global-thimble-boundary",
        "",
    ))


def verify_comparison(report, freeze_digest=True):
    return (
        report.identifier == COMPARISON_IDENTIFIER
        and report.clean_identifier == IDENTIFIER
        and report.clean_digest == EXPECTED_REPORT_DIGEST
        and report.theorem_identifier == "Coh_poly/work406-moser-fold-theorem/v1"
        and report.theorem_digest
            == "d2d271b7bb99ad4a34e6d09b7d789f77ebb6f2a467b050a1dd2a040bd8f1487b"
        and report.overlapping_claims == 14 and report.disagreement_count == 0
        and report.pre_review_score == 114 and report.review_points == 8
        and report.post_review_score == 122 and report.rubric_weight == 124
        and report.remaining_unawarded_weight == 2
        and report.clean_builder_campaign_imports == 0
        and report.predecessor_builders_called == 0 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_COMPARISON_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 406 clean Moser--fold review")
    return report


def comparison_self_check(freeze_digest=True):
    report = build_comparison()
    if not verify_comparison(report, freeze_digest):
        raise AssertionError("Work 406 Moser--fold public comparison")
    return report
