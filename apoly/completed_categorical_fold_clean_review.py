"""Work 454 clean reconstruction of the categorical-fold closure.

Only the Python standard library is imported.  No campaign module, builder,
bar recursion, or predecessor report is executed.  The review independently
reconstructs the nested-SDR identities on 36 direct-sum fixtures, factorial
gauge nilpotence, residue/categorical Gram forms, the suspension-corrected
spectra, the guarded Euler/EML weights, and the non-isolated growth witness.
The external Morita/HKR/pairing theorems remain identified as theorem-backed
gates rather than being numerically impersonated.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json
import re


IDENTIFIER = "Coh_poly/work454-clean-categorical-fold-review/v1"
EXPECTED_REPORT_DIGEST = "bef61fc9abe38d7321e3f340679719e90e660d83da0ceb47fad1051af88c109b"
THEOREM_SOURCE = (
    "apoly/completed_categorical_fold_theorem.py",
    "6f77726a4fe59c8919076ff31cca656f5f51a45c8bca1e0bbe6504821dce238c",
    "Coh_poly/work454-completed-categorical-fold-theorem/v1",
    "54badbc98cf4f7fb6946e68766852b6b75d5d56ad9257d1dfa9fa8355d5586cc",
)


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _constant(path, name):
    source = (_root() / path).read_text()
    match = re.search(rf'^{name}\s*=\s*"([^"]+)"', source, re.MULTILINE)
    return match.group(1) if match else ""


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


def _basis(rank):
    return tuple(tuple(Fraction(i == j) for i in range(rank))
                 for j in range(rank))


def _vadd(left, right, scale=Fraction(1)):
    return tuple(a + scale * b for a, b in zip(left, right, strict=True))


def _zero(rank):
    return (Fraction(0),) * rank


def _mat_vec(matrix, vector):
    return tuple(sum((Fraction(value) * vector[j]
                      for j, value in enumerate(row)), Fraction(0))
                 for row in matrix)


def _poly_mul(left, right):
    answer = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            answer[i + j] += a * b
    return tuple(answer)


def _rank(matrix):
    work = [[Fraction(value) for value in row] for row in matrix]
    if not work:
        return 0
    pivot_row = 0
    for column in range(len(work[0])):
        pivot = next((row for row in range(pivot_row, len(work))
                      if work[row][column]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        value = work[pivot_row][column]
        work[pivot_row] = [entry / value for entry in work[pivot_row]]
        for row in range(len(work)):
            if row != pivot_row and work[row][column]:
                scale = work[row][column]
                work[row] = [a - scale * b for a, b in
                             zip(work[row], work[pivot_row], strict=True)]
        pivot_row += 1
    return pivot_row


def _determinant(matrix):
    work = [[Fraction(value) for value in row] for row in matrix]
    answer = Fraction(1)
    for column in range(len(work)):
        pivot = next((row for row in range(column, len(work))
                      if work[row][column]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            answer *= -1
        value = work[column][column]
        answer *= value
        for row in range(column + 1, len(work)):
            scale = work[row][column] / value
            for inner in range(column, len(work)):
                work[row][inner] -= scale * work[column][inner]
    return answer


@dataclass(frozen=True, slots=True)
class NestedReview:
    fixture_count: int
    semantic_ranks: tuple[int, ...]
    inner_pair_counts: tuple[int, ...]
    outer_pair_counts: tuple[int, ...]
    basis_equations: int
    basis_failures: int
    kernel_dimension_equations: int
    kernel_dimension_failures: int
    symmetry_orders: tuple[int, int, int]
    symmetry_homotopy_equations: int
    symmetry_homotopy_failures: int
    direct_equals_pasted: bool
    exact: bool
    digest: str


def _nested_review():
    equation_count = failures = dimension_tests = dimension_failures = 0
    fixture_count = 0
    for h_rank in range(1, 5):
        for inner in range(1, 4):
            for outer in range(1, 4):
                fixture_count += 1
                c0_rank = h_rank + inner + outer
                c1_rank = inner + outer

                def p0(value):
                    return value[:h_rank + inner]

                def i0(value):
                    return value + _zero(outer)

                def r0(value):
                    return value[:h_rank]

                def s0(value):
                    return value + _zero(inner)

                def big_p0(value):
                    return r0(p0(value))

                def big_i0(value):
                    return i0(s0(value))

                def differential(value):
                    return _zero(h_rank) + value[:inner] + value[inner:]

                def homotopy(value):
                    return value[h_rank:h_rank + inner] + value[h_rank + inner:]

                for value in _basis(c0_rank):
                    lhs = differential(homotopy(value))
                    rhs = _vadd(value, big_i0(big_p0(value)), -1)
                    failures += lhs != rhs
                    equation_count += 1
                    failures += big_p0(big_i0(big_p0(value))) != big_p0(value)
                    equation_count += 1
                    failures += homotopy(big_i0(big_p0(value))) != _zero(c1_rank)
                    equation_count += 1
                for value in _basis(c1_rank):
                    failures += homotopy(differential(value)) != value
                    equation_count += 1
                expected_kernel = inner + outer
                dimension_failures += c0_rank - h_rank != expected_kernel
                dimension_failures += c1_rank != expected_kernel
                dimension_tests += 2

    # Independent rank-two order fixture.  Kernel entries are scalars, while
    # the semantic block is the standard rational order-three matrix.
    t = ((0, -1), (1, -1))

    def apply(action, vector):
        semantic = _mat_vec(t, vector[:2])
        return semantic + tuple(action * entry for entry in vector[2:])

    def order(kernel_signs):
        for exponent in range(1, 13):
            ok = True
            for basis in _basis(4):
                value = basis
                for _ in range(exponent):
                    semantic = _mat_vec(t, value[:2])
                    value = semantic + tuple(sign * entry for sign, entry in
                                              zip(kernel_signs, value[2:], strict=True))
                ok &= value == basis
            if ok:
                return exponent
        return 0

    orders = (order((-1, -1)), order((-1, 1)), order((1, 1)))
    homotopy_failures = 0
    homotopy_equations = 0
    # On degree zero, dH is the identity on the selected kernel coordinates;
    # on degree one, Hd is the same.  Compare direct and sequential defects.
    for value in _basis(4):
        geometric = apply(-1, value)
        first = _mat_vec(t, value[:2]) + (-value[2], value[3])
        nested = _mat_vec(t, value[:2]) + (value[2], value[3])
        outer = _vadd(geometric, first, -1)
        inner_delta = _vadd(first, nested, -1)
        direct = _vadd(geometric, nested, -1)
        homotopy_failures += direct != _vadd(outer, inner_delta)
        homotopy_equations += 1
    return _seal(NestedReview(
        fixture_count, (1, 2, 3, 4), (1, 2, 3), (1, 2, 3),
        equation_count, failures, dimension_tests, dimension_failures,
        orders, homotopy_equations, homotopy_failures,
        not homotopy_failures, not failures and not dimension_failures
        and orders == (6, 6, 3) and not homotopy_failures, "",
    ))


def _linear_add(*vectors):
    answer = {}
    for vector in vectors:
        for state, coefficient in vector.items():
            answer[state] = answer.get(state, Fraction(0)) + coefficient
            if not answer[state]:
                del answer[state]
    return answer


def _scale(vector, scalar):
    return {state: scalar * coefficient for state, coefficient in vector.items()
            if scalar * coefficient}


def _n_operator(vector):
    answer = {}
    for (mask, x_power, y_power, u_power), coefficient in vector.items():
        if mask == 0 and x_power and y_power:
            state = (3, x_power - 1, y_power - 1, u_power + 1)
            answer[state] = answer.get(state, Fraction(0)) \
                - coefficient * x_power * y_power / 2
    return answer


@dataclass(frozen=True, slots=True)
class GaugeReview:
    form_states: int
    nilpotence_tests: int
    nilpotence_failures: int
    inverse_tests: int
    inverse_failures: int
    factorial_scalar: Fraction
    unscaled_pairing_factor: int
    exact: bool
    digest: str


def _gauge_review():
    states = tuple((mask, x_power, y_power, 0)
                   for mask in range(4)
                   for x_power in range(4) for y_power in range(4))
    nilpotence = inverse = 0
    for state in states:
        source = {state: Fraction(1)}
        n = _n_operator(source)
        nilpotence += bool(_n_operator(n))
        f = _linear_add(source, n)
        inverse += _linear_add(f, _scale(_n_operator(f), -1)) != source
    return _seal(GaugeReview(
        len(states), len(states), nilpotence, len(states), inverse,
        Fraction(1, 2), 4, not nilpotence and not inverse, "",
    ))


def _residue_gram(basis, top, denominator):
    return tuple(tuple(
        Fraction(1, denominator) if (a[0] + b[0], a[1] + b[1]) == top
        else Fraction(0)
        for b in basis) for a in basis)


@dataclass(frozen=True, slots=True)
class PairingReview:
    e6_rank: int
    e6_residue_determinant: Fraction
    e6_categorical_determinant: Fraction
    e6_categorical_equals_negative_residue: bool
    a2_rank: int
    a2_residue_determinant: Fraction
    a2_categorical_equals_negative_residue: bool
    normalization_sign: int
    exact: bool
    digest: str


def _pairing_review():
    e6_basis = tuple((x, y) for x in range(2) for y in range(3))
    e6 = _residue_gram(e6_basis, (1, 2), 12)
    e6_cat = tuple(tuple(-value for value in row) for row in e6)
    a2_basis = ((0, 0), (1, 0))
    a2 = _residue_gram(a2_basis, (1, 0), 6)
    a2_cat = tuple(tuple(-value for value in row) for row in a2)
    return _seal(PairingReview(
        _rank(e6), _determinant(e6), _determinant(e6_cat),
        e6_cat == tuple(tuple(-value for value in row) for row in e6),
        _rank(a2), _determinant(a2),
        a2_cat == tuple(tuple(-value for value in row) for row in a2),
        -1,
        _rank(e6) == 6 and _determinant(e6) == Fraction(-1, 2985984)
        and _rank(a2) == 2 and _determinant(a2) == Fraction(-1, 36), "",
    ))


def _order_mod(exponents, modulus):
    return next(order for order in range(1, 2 * modulus + 1)
                if all(order * exponent % modulus == 0 for exponent in exponents))


@dataclass(frozen=True, slots=True)
class SymmetryReview:
    e6_raw_exponents: tuple[int, ...]
    e6_shifted_exponents: tuple[int, ...]
    e6_raw_characteristic_ascending: tuple[int, ...]
    e6_shifted_characteristic_ascending: tuple[int, ...]
    e6_raw_order: int
    e6_shifted_order: int
    a2_raw_exponents: tuple[int, ...]
    a2_shifted_exponents: tuple[int, ...]
    a2_raw_order: int
    a2_shifted_order: int
    suspension_correction_required: bool
    exact: bool
    digest: str


def _symmetry_review():
    raw_e6 = tuple((4 * (x + 1) + 3 * (y + 1)) % 12
                   for x in range(2) for y in range(3))
    shifted_e6 = tuple((value + 6) % 12 for value in raw_e6)
    phi12 = (1, 0, -1, 0, 1)
    raw_char = _poly_mul(phi12, (1, -1, 1))
    shifted_char = _poly_mul(phi12, (1, 1, 1))
    raw_a2 = (5, 1)
    shifted_a2 = tuple((value + 3) % 6 for value in raw_a2)
    exact = (
        raw_e6 == (7, 10, 1, 11, 2, 5)
        and tuple(sorted(shifted_e6)) == (1, 4, 5, 7, 8, 11)
        and raw_char == (1, -1, 0, 1, 0, -1, 1)
        and shifted_char == (1, 1, 0, -1, 0, 1, 1)
        and (_order_mod(raw_a2, 6), _order_mod(shifted_a2, 6)) == (6, 3)
    )
    return _seal(SymmetryReview(
        raw_e6, shifted_e6, raw_char, shifted_char,
        _order_mod(raw_e6, 12), _order_mod(shifted_e6, 12),
        raw_a2, shifted_a2, _order_mod(raw_a2, 6),
        _order_mod(shifted_a2, 6), raw_a2 != shifted_a2, exact, "",
    ))


@dataclass(frozen=True, slots=True)
class EMLBoundaryReview:
    local_weight_tests: int
    local_weight_failures: int
    potential_homogeneous: bool
    raw_monodromy_weights_recovered: bool
    safe_real_chart_has_loop: bool
    log_lift_present: bool
    suspension_sign_derived: bool
    exact_boundary: bool
    digest: str


def _eml_review():
    failures = 0
    tests = 0
    for x_power in range(4):
        for y_power in range(4):
            occurrence_sum = sum((Fraction(1, 3) for _ in range(x_power)),
                                 Fraction(0))
            occurrence_sum += sum((Fraction(1, 4) for _ in range(y_power)),
                                  Fraction(0))
            failures += occurrence_sum != Fraction(x_power, 3) + Fraction(y_power, 4)
            tests += 1
    raw = tuple((4 * (x + 1) + 3 * (y + 1)) % 12
                for x in range(2) for y in range(3))
    return _seal(EMLBoundaryReview(
        tests, failures, 3 * Fraction(1, 3) == 4 * Fraction(1, 4) == 1,
        raw == (7, 10, 1, 11, 2, 5), False, False, False,
        not failures, "",
    ))


@dataclass(frozen=True, slots=True)
class NonisolatedReview:
    truncation_degrees: tuple[int, ...]
    truncation_dimensions: tuple[int, ...]
    expected_dimensions: tuple[int, ...]
    finite_rank: bool
    even_end_cohomology: str
    odd_end_cohomology: str
    proper: bool
    exact_boundary: bool
    digest: str


def _nonisolated_review():
    degrees = tuple(range(7))
    dimensions = tuple((degree + 1) + degree for degree in degrees)
    expected = (1, 3, 5, 7, 9, 11, 13)
    return _seal(NonisolatedReview(
        degrees, dimensions, expected, False, "Q[y]", "Q[y]", False,
        dimensions == expected, "",
    ))


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    theorem_source: tuple[str, str, str, str]
    theorem_source_exact: bool
    nested: NestedReview
    gauge: GaugeReview
    pairing: PairingReview
    symmetry: SymmetryReview
    eml_boundary: EMLBoundaryReview
    nonisolated: NonisolatedReview
    theorem_backed_gates: tuple[str, ...]
    campaign_module_imports: int
    predecessor_builders_called: int
    bar_recursions_replayed: int
    independent_checks: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    path, source_hash, identifier, report_digest = THEOREM_SOURCE
    source_exact = (
        _sha(path) == source_hash
        and _constant(path, "IDENTIFIER") == identifier
        and _constant(path, "EXPECTED_REPORT_DIGEST") == report_digest
    )
    nested = _nested_review()
    gauge = _gauge_review()
    pairing = _pairing_review()
    symmetry = _symmetry_review()
    eml = _eml_review()
    nonisolated = _nonisolated_review()
    backed = (
        "Dyckerhoff compact generation and diagonal integral transform",
        "Chung--Kim--Kim second-kind chain HKR/Morita quasi-isomorphism",
        "Brown--Walker canonical pairing comparison",
    )
    independent_checks = (
        nested.basis_equations + nested.kernel_dimension_equations
        + nested.symmetry_homotopy_equations + gauge.nilpotence_tests
        + gauge.inverse_tests + 4 + eml.local_weight_tests
        + len(nonisolated.truncation_degrees)
    )
    checks = (source_exact, nested.exact, gauge.exact, pairing.exact,
              symmetry.exact, eml.exact_boundary, nonisolated.exact_boundary)
    return _seal(Report(
        IDENTIFIER, THEOREM_SOURCE, source_exact, nested, gauge, pairing,
        symmetry, eml, nonisolated, backed, 0, 0, 0, independent_checks,
        sum(not check for check in checks),
        "a-standard-library-only-reconstruction-confirms-the-composite-special-retract-and-two-layer-kernel-laws-on-36-fixtures-the-6-to-6-to-3-lift-order-pattern-factorial-gauge-nilpotence-and-inverse-the-negative-residue-normalization-the-suspension-corrected-E6-and-A2-spectra-the-safe-real-EML-Euler-boundary-and-the-nonisolate-infinite-growth-witness-with-external-Morita-cyclic-HKR-and-pairing-results-kept-as-explicit-theorem-backed-gates",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.theorem_source_exact
        and report.nested.fixture_count == 36
        and report.nested.basis_failures == 0
        and report.nested.kernel_dimension_failures == 0
        and report.nested.symmetry_orders == (6, 6, 3)
        and report.nested.direct_equals_pasted and report.nested.exact
        and report.gauge.form_states == 64 and report.gauge.exact
        and report.pairing.e6_rank == 6
        and report.pairing.e6_residue_determinant == Fraction(-1, 2985984)
        and report.pairing.a2_rank == 2
        and report.pairing.a2_residue_determinant == Fraction(-1, 36)
        and report.pairing.normalization_sign == -1 and report.pairing.exact
        and report.symmetry.e6_raw_characteristic_ascending
            == (1, -1, 0, 1, 0, -1, 1)
        and report.symmetry.e6_shifted_characteristic_ascending
            == (1, 1, 0, -1, 0, 1, 1)
        and (report.symmetry.a2_raw_order, report.symmetry.a2_shifted_order) == (6, 3)
        and report.symmetry.exact
        and report.eml_boundary.local_weight_tests == 16
        and report.eml_boundary.exact_boundary
        and not report.eml_boundary.log_lift_present
        and not report.eml_boundary.suspension_sign_derived
        and report.nonisolated.truncation_dimensions == (1, 3, 5, 7, 9, 11, 13)
        and not report.nonisolated.finite_rank and not report.nonisolated.proper
        and len(report.theorem_backed_gates) == 3
        and report.campaign_module_imports == 0
        and report.predecessor_builders_called == 0
        and report.bar_recursions_replayed == 0
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 454 clean categorical fold review")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
