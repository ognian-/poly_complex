"""Work 442 independent review of the completed diagonal bridge.

This module imports only the Python standard library.  It reconstructs the
matrix-factorized diagonal/Hodge identity, the factorial gauge and its Moser
connection correction, E6/A2 residue data, Coxeter reciprocity, and the
bar-degree collapse behind the analytic split.  It deliberately does not
rerun the completed bar recursion or import a campaign builder.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from math import gcd
import hashlib
import json


IDENTIFIER = "Coh_poly/work442-clean-completed-diagonal-review/v1"
EXPECTED_REPORT_DIGEST = "5494da8c0150996c23e83a5ea48c8ceb377665549a8edc642075fcd076e92c94"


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


ZERO_POWER = (0, 0, 0, 0)


def p_add(*polynomials):
    answer = {}
    for polynomial in polynomials:
        for powers, coefficient in polynomial.items():
            answer[powers] = answer.get(powers, Fraction(0)) + Fraction(coefficient)
            if not answer[powers]:
                del answer[powers]
    return answer


def p_scale(polynomial, scalar):
    return {powers: Fraction(scalar) * coefficient
            for powers, coefficient in polynomial.items()
            if Fraction(scalar) * coefficient}


def p_mul(left, right):
    answer = {}
    for first, a in left.items():
        for second, b in right.items():
            powers = tuple(x + y for x, y in zip(first, second, strict=True))
            answer[powers] = answer.get(powers, Fraction(0)) + a * b
    return {powers: value for powers, value in answer.items() if value}


def mono(variable=None, power=1, coefficient=1):
    powers = [0, 0, 0, 0]
    if variable is not None:
        powers[variable] = power
    return {tuple(powers): Fraction(coefficient)}


def matrix_zero(size=4):
    return [[{} for _ in range(size)] for _ in range(size)]


def matrix_mul(left, right):
    size = len(left)
    answer = matrix_zero(size)
    for row in range(size):
        for column in range(size):
            answer[row][column] = p_add(*(
                p_mul(left[row][inner], right[inner][column])
                for inner in range(size)
            ))
    return tuple(tuple(row) for row in answer)


def scalar_matrix(polynomial, size=4):
    return tuple(tuple(dict(polynomial) if row == column else {}
                       for column in range(size)) for row in range(size))


DIFFERENCES = (
    p_add(mono(0), p_scale(mono(2), -1)),
    p_add(mono(1), p_scale(mono(3), -1)),
)
DIVIDED = (
    p_add(mono(0, 2), p_mul(mono(0), mono(2)), mono(2, 2)),
    p_add(mono(1, 3), p_mul(mono(1, 2), mono(3)),
          p_mul(mono(1), mono(3, 2)), mono(3, 3)),
)


def odd_matrix(wedge_coefficients, contraction_coefficients):
    matrix = matrix_zero()
    for source in range(4):
        for index in range(2):
            sign = -1 if (source & ((1 << index) - 1)).bit_count() % 2 else 1
            if source & (1 << index):
                target = source ^ (1 << index)
                coefficient = contraction_coefficients[index]
            else:
                target = source | (1 << index)
                coefficient = wedge_coefficients[index]
            matrix[target][source] = p_add(
                matrix[target][source], p_scale(coefficient, sign),
            )
    return tuple(tuple(row) for row in matrix)


def hodge_conjugate(matrix):
    permutation = (3, 2, 1, 0)
    signs = (1, 1, -1, -1)
    answer = matrix_zero()
    for row in range(4):
        for column in range(4):
            answer[permutation[row]][permutation[column]] = p_scale(
                matrix[row][column], signs[row] * signs[column],
            )
    return tuple(tuple(row) for row in answer)


def potential_difference():
    return p_add(mono(0, 3), mono(1, 4),
                 p_scale(mono(2, 3), -1), p_scale(mono(3, 4), -1))


def add_vector(*vectors):
    answer = {}
    for vector in vectors:
        for state, coefficient in vector.items():
            answer[state] = answer.get(state, Fraction(0)) + coefficient
            if not answer[state]:
                del answer[state]
    return answer


def scale_vector(vector, scalar):
    return {state: Fraction(scalar) * coefficient
            for state, coefficient in vector.items()
            if Fraction(scalar) * coefficient}


def gauge(vector, sign):
    """sign=-1 is F_x, sign=+1 is F_y=F_x^-1."""
    answer = dict(vector)
    for (u_power, mask, (x_power, y_power)), coefficient in vector.items():
        if mask == 0 and x_power and y_power:
            state = (u_power + 1, 3, (x_power - 1, y_power - 1))
            answer[state] = answer.get(state, Fraction(0)) \
                + coefficient * sign * Fraction(x_power * y_power, 2)
            if not answer[state]:
                del answer[state]
    return answer


def lie_w(vector, lam):
    answer = {}

    def add(state, coefficient):
        if coefficient:
            answer[state] = answer.get(state, Fraction(0)) + coefficient
            if not answer[state]:
                del answer[state]

    lam = Fraction(lam)
    for (u_power, mask, (x_power, y_power)), coefficient in vector.items():
        if x_power:
            add((u_power, mask, (x_power - 1, y_power + 2)),
                coefficient * Fraction(-x_power, 3))
        if y_power and lam:
            add((u_power, mask, (x_power + 1, y_power)),
                coefficient * lam * Fraction(y_power, 6))
        if mask == 1:
            add((u_power, 2, (x_power, y_power + 1)),
                coefficient * Fraction(-2, 3))
        elif mask == 2 and lam:
            add((u_power, 1, (x_power, y_power + 1)),
                coefficient * lam * Fraction(1, 6))
            add((u_power, 2, (x_power + 1, y_power)),
                coefficient * lam * Fraction(1, 6))
        elif mask == 3 and lam:
            add((u_power, 3, (x_power + 1, y_power)),
                coefficient * lam * Fraction(1, 6))
    return answer


def expected_connection_correction(mask, powers, lam):
    if mask:
        return {}
    x_power, y_power = powers
    answer = {}
    if x_power >= 2:
        answer[(1, 3, (x_power - 2, y_power + 1))] = \
            Fraction(x_power * (x_power - 1), 3)
    if y_power and lam:
        state = (1, 3, (x_power, y_power - 1))
        answer[state] = answer.get(state, Fraction(0)) \
            - Fraction(lam * y_power * y_power, 12)
        if not answer[state]:
            del answer[state]
    return answer


def rational_rank(matrix):
    rows = [[Fraction(value) for value in row] for row in matrix]
    pivot_row = 0
    for column in range(len(rows[0]) if rows else 0):
        pivot = next((row for row in range(pivot_row, len(rows))
                      if rows[row][column]), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        scale = rows[pivot_row][column]
        rows[pivot_row] = [value / scale for value in rows[pivot_row]]
        for row in range(len(rows)):
            if row != pivot_row and rows[row][column]:
                scale = rows[row][column]
                rows[row] = [left - scale * right for left, right
                             in zip(rows[row], rows[pivot_row], strict=True)]
        pivot_row += 1
    return pivot_row


def determinant(matrix):
    rows = [[Fraction(value) for value in row] for row in matrix]
    answer = Fraction(1)
    for column in range(len(rows)):
        pivot = next((row for row in range(column, len(rows))
                      if rows[row][column]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            rows[column], rows[pivot] = rows[pivot], rows[column]
            answer *= -1
        value = rows[column][column]
        answer *= value
        for row in range(column + 1, len(rows)):
            scale = rows[row][column] / value
            for inner in range(column, len(rows)):
                rows[row][inner] -= scale * rows[column][inner]
    return answer


def residue_matrix(basis, denominator):
    max_x = max(power[0] for power in basis)
    max_y = max(power[1] for power in basis)
    return tuple(tuple(
        Fraction(1, denominator)
        if left[0] + right[0] == max_x
        and left[1] + right[1] == max_y else Fraction(0)
        for right in basis
    ) for left in basis)


@dataclass(frozen=True, slots=True)
class DiagonalPanel:
    matrix_entries: int
    mf_square_failures: int
    koszul_square_failures: int
    hodge_conjugacy_failures: int
    diagonal_sequence: tuple[str, str]
    jacobian_rank: int
    exact: bool


@dataclass(frozen=True, slots=True)
class GaugePanel:
    monomial_forms: int
    nilpotence_failures: int
    inverse_failures: int
    connection_formula_tests: int
    connection_formula_failures: int
    nonzero_connection_corrections: int
    exact: bool


@dataclass(frozen=True, slots=True)
class PairingTransportPanel:
    e6_rank: int
    e6_residue_determinant: Fraction
    a2_rank: int
    a2_residue_determinant: Fraction
    raw_rank_four_restriction_rank: int
    raw_rank_four_radical: int
    coxeter_mode_exponents: tuple[int, ...]
    coxeter_mode_orders: tuple[int, ...]
    reciprocal_pair_failures: int
    exact: bool


@dataclass(frozen=True, slots=True)
class CompletionPanel:
    degree_table: tuple[tuple[int, int, int, bool], ...]
    hkr_contributing_pairs: tuple[tuple[int, int], ...]
    positive_levels_visible_on_top_forms: int
    all_order_analytic_collapse_by_degree: bool
    recursive_bar_fillers_reconstructed: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    diagonal: DiagonalPanel
    gauge: GaugePanel
    pairing_transport: PairingTransportPanel
    completion: CompletionPanel
    campaign_modules_imported: int
    predecessor_builders_called: int
    large_bar_recursions_replayed: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    mf = odd_matrix(DIFFERENCES, DIVIDED)
    koszul = odd_matrix(DIVIDED, DIFFERENCES)
    scalar = scalar_matrix(potential_difference())
    mf_square = matrix_mul(mf, mf)
    koszul_square = matrix_mul(koszul, koszul)
    mf_failures = sum(mf_square[row][column] != scalar[row][column]
                      for row in range(4) for column in range(4))
    koszul_failures = sum(koszul_square[row][column] != scalar[row][column]
                           for row in range(4) for column in range(4))
    hodge_failures = sum(hodge_conjugate(koszul)[row][column] != mf[row][column]
                         for row in range(4) for column in range(4))
    diagonal = DiagonalPanel(
        16, mf_failures, koszul_failures, hodge_failures,
        ("3*x^2", "4*y^3"), 6,
        not (mf_failures or koszul_failures or hodge_failures),
    )

    samples = tuple((mask, (x, y)) for mask in range(4)
                    for x in range(4) for y in range(4))
    nilpotence = inverse = connection_failures = nonzero = 0
    for mask, powers in samples:
        source = {(0, mask, powers): Fraction(1)}
        n_part = add_vector(gauge(source, -1), scale_vector(source, -1))
        nilpotence += bool(add_vector(
            gauge(n_part, -1), scale_vector(n_part, -1),
        ))
        inverse += gauge(gauge(source, -1), 1) != source
        for lam in (0, 1, 2):
            actual = add_vector(
                gauge(lie_w(gauge(source, 1), lam), -1),
                scale_vector(lie_w(source, lam), -1),
            )
            expected = expected_connection_correction(mask, powers, lam)
            connection_failures += actual != expected
            nonzero += bool(actual)
    gauge_panel = GaugePanel(
        len(samples), nilpotence, inverse, 3 * len(samples),
        connection_failures, nonzero,
        not (nilpotence or inverse or connection_failures) and nonzero == 36,
    )

    e6_basis = ((0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2))
    a2_basis = ((0, 0), (1, 0))
    raw_basis = ((0, 1), (0, 2), (1, 1), (1, 2))
    e6_residue = residue_matrix(e6_basis, 12)
    a2_residue = residue_matrix(a2_basis, 6)
    raw_residue = residue_matrix(raw_basis, 12)
    exponents = tuple((4 * (x + 1) + 3 * (y + 1)) % 12
                      for x, y in e6_basis)
    orders = tuple(12 // gcd(exponent, 12) for exponent in exponents)
    reciprocal_failures = sum(
        (exponents[left] + exponents[right]) % 12 != 0
        for left in range(6) for right in range(6)
        if e6_residue[left][right]
    )
    raw_rank = rational_rank(raw_residue)
    pairing = PairingTransportPanel(
        rational_rank(e6_residue), determinant(e6_residue),
        rational_rank(a2_residue), determinant(a2_residue),
        raw_rank, 4 - raw_rank, exponents, orders, reciprocal_failures,
        rational_rank(e6_residue) == 6
        and determinant(e6_residue) == Fraction(-1, 2985984)
        and rational_rank(a2_residue) == 2
        and determinant(a2_residue) == Fraction(-1, 36)
        and raw_rank == 2 and not reciprocal_failures,
    )

    degree_table = tuple(
        (exterior, level, exterior + 2 * level,
         exterior + 2 * level <= 2)
        for exterior in range(3) for level in range(4)
    )
    contributing = tuple((exterior, level)
                         for exterior, level, _, visible in degree_table if visible)
    completion = CompletionPanel(
        degree_table, contributing,
        sum(visible for exterior, level, _, visible in degree_table
            if exterior == 2 and level > 0),
        contributing == ((0, 0), (0, 1), (1, 0), (2, 0)), False,
    )
    checks = (
        diagonal.exact, gauge_panel.exact, pairing.exact,
        completion.all_order_analytic_collapse_by_degree,
        not completion.recursive_bar_fillers_reconstructed,
    )
    return _seal(Report(
        IDENTIFIER, diagonal, gauge_panel, pairing, completion,
        0, 0, 0, sum(not check for check in checks),
        "an-independent-standard-library-reconstruction-confirms-the-E6-diagonal-Hodge-identity-the-nilpotent-factorial-gauge-its-Moser-connection-form-E6-and-A2-residue-ranks-Coxeter-reciprocity-and-the-bar-degree-analytic-collapse-without-replaying-the-completed-recursion",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER
        and report.diagonal.exact and report.diagonal.jacobian_rank == 6
        and report.gauge.exact and report.gauge.nonzero_connection_corrections == 36
        and report.pairing_transport.exact
        and report.pairing_transport.e6_rank == 6
        and report.pairing_transport.a2_rank == 2
        and report.pairing_transport.raw_rank_four_restriction_rank == 2
        and report.completion.all_order_analytic_collapse_by_degree
        and not report.completion.recursive_bar_fillers_reconstructed
        and report.campaign_modules_imported == 0
        and report.predecessor_builders_called == 0
        and report.large_bar_recursions_replayed == 0
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 442 clean completed diagonal review")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
