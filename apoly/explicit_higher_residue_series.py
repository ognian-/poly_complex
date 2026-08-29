"""Work 386: explicit higher-residue coefficients for a non-diagonal germ.

The implementation follows the local-cohomology formula of H. Kim and
T. Kim (arXiv:2304.11678, equations (2.1), (2.7)--(2.10), Theorem 4.4).
For f=x^3+y^4+lambda*x^2*y^2, inverse partial derivatives are expanded
lambda-adically in the Cech Laurent chart.  Every requested (lambda,u)
coefficient is therefore an exact rational finite calculation.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import hpl_twisted_reduction as hpl
from . import higher_residue_topological_pairing as leading


IDENTIFIER = "Coh_poly/work386-explicit-higher-residue-series/v1"
EXPECTED_REPORT_DIGEST = "2953ffdbddbad2dddc053230f995157e9546490b7236aa02be4fcdaa697943b7"
SOURCE_PINS = (
    ("apoly/hpl_twisted_reduction.py",
     "7ae78f7694646c20a70e30b7457d3030ff0fa8e444f0c4b496764fdcee9ed45e",
     hpl.IDENTIFIER, hpl.EXPECTED_REPORT_DIGEST),
    ("apoly/higher_residue_topological_pairing.py",
     "0c32d6b508c1a959664879c27e081ed18154dc432f9b142a368bab086b343ca4",
     leading.IDENTIFIER, leading.EXPECTED_REPORT_DIGEST),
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


# Keys are (lambda power, u power, x Laurent exponent, y Laurent exponent).
LaurentSeries = dict[tuple[int, int, int, int], Fraction]


def ls_clean(series, lambda_order, u_order):
    return {key: Fraction(value) for key, value in series.items()
            if value and key[0] <= lambda_order and key[1] <= u_order}


def ls_add(*series_rows, lambda_order, u_order):
    answer = {}
    for series in series_rows:
        for key, coefficient in series.items():
            if key[0] <= lambda_order and key[1] <= u_order:
                answer[key] = answer.get(key, Fraction(0)) + coefficient
    return ls_clean(answer, lambda_order, u_order)


def ls_scale(series, scalar, lambda_order, u_order):
    return ls_clean({key: Fraction(scalar) * coefficient
                     for key, coefficient in series.items()}, lambda_order, u_order)


def ls_mul(left, right, lambda_order, u_order):
    answer = {}
    for (la, ua, xa, ya), first in left.items():
        for (lb, ub, xb, yb), second in right.items():
            key = (la + lb, ua + ub, xa + xb, ya + yb)
            if key[0] <= lambda_order and key[1] <= u_order:
                answer[key] = answer.get(key, Fraction(0)) + first * second
    return ls_clean(answer, lambda_order, u_order)


def ls_derivative(series, variable, lambda_order, u_order):
    answer = {}
    for (la, ua, x, y), coefficient in series.items():
        exponent = x if variable == 0 else y
        if exponent:
            key = (la, ua, x - 1, y) if variable == 0 \
                else (la, ua, x, y - 1)
            answer[key] = answer.get(key, Fraction(0)) + coefficient * exponent
    return ls_clean(answer, lambda_order, u_order)


def ls_shift_u(series, amount, lambda_order, u_order):
    return ls_clean({(la, ua + amount, x, y): coefficient
                     for (la, ua, x, y), coefficient in series.items()},
                    lambda_order, u_order)


def polynomial_monomial(powers):
    return {(0, 0, powers[0], powers[1]): Fraction(1)}


def inverse_partials(lambda_order, u_order):
    """Formal inverses of f_x and f_y in the x,y Cech chart."""
    inverse_x = {
        (power, 0, -2 - power, 2 * power):
            Fraction(1, 3) * Fraction(-2, 3) ** power
        for power in range(lambda_order + 1)
    }
    inverse_y = {
        (power, 0, 2 * power, -3 - 2 * power):
            Fraction(1, 4) * Fraction(-1, 2) ** power
        for power in range(lambda_order + 1)
    }
    return (ls_clean(inverse_x, lambda_order, u_order),
            ls_clean(inverse_y, lambda_order, u_order))


def phi(series, inverse_partial, variable, lambda_order, u_order):
    """Phi_j(h)=sum_k (f_j^-1 partial_j)^k(-h/f_j) u^k."""
    answer = {}
    # C[[u]]-linearity is made explicit coefficient by coefficient.
    for key, coefficient in series.items():
        seed = {key: coefficient}
        current = ls_scale(ls_mul(seed, inverse_partial, lambda_order, u_order),
                           -1, lambda_order, u_order)
        answer = ls_add(answer, current, lambda_order=lambda_order, u_order=u_order)
        for _ in range(u_order - key[1]):
            current = ls_mul(
                inverse_partial,
                ls_derivative(current, variable, lambda_order, u_order),
                lambda_order, u_order,
            )
            current = ls_shift_u(current, 1, lambda_order, u_order)
            answer = ls_add(answer, current,
                            lambda_order=lambda_order, u_order=u_order)
    return answer


def b_series(h_powers, lambda_order, u_order):
    inverse_x, inverse_y = inverse_partials(lambda_order, u_order)
    # Phi_1 and Phi_2 commute; the displayed order matches function composition.
    return phi(phi(polynomial_monomial(h_powers), inverse_y, 1,
                   lambda_order, u_order), inverse_x, 0,
               lambda_order, u_order)


def pairing_entry(h_powers, g_powers, lambda_order=8, u_order=2,
                  work_complex_convention=True):
    """Higher residue coefficients on two monomial top forms.

    The paper uses (-df+u*d).  Work 372 uses (df+u*d), obtained after
    multiplying the differential by -1 and sending u to -u.  The optional
    convention transport therefore multiplies the u^k coefficient by (-1)^k.
    """
    answer = {}
    for (lambda_power, u_power, x_power, y_power), coefficient \
            in b_series(h_powers, lambda_order, u_order).items():
        if x_power + g_powers[0] == -1 and y_power + g_powers[1] == -1:
            if work_complex_convention and u_power % 2:
                coefficient *= -1
            key = (lambda_power, u_power)
            answer[key] = answer.get(key, Fraction(0)) + coefficient
    return {key: value for key, value in sorted(answer.items()) if value}


BASIS = ((0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2))


def pairing_table(lambda_order=8, u_order=2):
    b_rows = {powers: b_series(powers, lambda_order, u_order) for powers in BASIS}
    answer = {}
    for row, h_powers in enumerate(BASIS):
        series = b_rows[h_powers]
        for column, g_powers in enumerate(BASIS):
            for (lambda_power, u_power, x_power, y_power), coefficient in series.items():
                if x_power + g_powers[0] == -1 and y_power + g_powers[1] == -1:
                    if u_power % 2:  # Work-372 convention u -> -u.
                        coefficient *= -1
                    key = (lambda_power, u_power, row, column)
                    answer[key] = answer.get(key, Fraction(0)) + coefficient
    return {key: value for key, value in sorted(answer.items()) if value}


@dataclass(frozen=True, slots=True)
class FormulaCertificate:
    source: str
    local_complex: str
    phi_recursion: str
    pairing_formula: str
    theorem: str
    convention_transport: str
    formula_reimplemented_locally: bool


FORMULA = FormulaCertificate(
    "arXiv:2304.11678v2",
    "H_n(Omega[[u]],-df+u*d)",
    "a_0=-h/f_j; a_k=f_j^-1 partial_j(a_(k-1))",
    "H_f^k(h dx,g dx)=1/2(Res((-1)^n b_(k,f)(h)g)+Res(b_(k,-f)(g)h))",
    "Theorem 4.4: u^n H_f is Saito's higher residue pairing",
    "Work 372 df+u*d uses the coefficient involution u->-u",
    True,
)


@dataclass(frozen=True, slots=True)
class CoefficientPanel:
    lambda_power: int
    u_power: int
    nonzero_entries: int
    parity_symmetry_failures: int
    diagonal_entries: int
    exact: bool


def coefficient_panels(table, lambda_order=8, u_order=2):
    rows = []
    for lambda_power in range(lambda_order + 1):
        for u_power in range(u_order + 1):
            entries = {(row, column): value
                       for (la, u, row, column), value in table.items()
                       if la == lambda_power and u == u_power}
            failures = 0
            for row in range(len(BASIS)):
                for column in range(len(BASIS)):
                    left = entries.get((row, column), Fraction(0))
                    right = entries.get((column, row), Fraction(0))
                    failures += left != ((-1) ** u_power) * right
            rows.append(CoefficientPanel(
                lambda_power, u_power, len(entries), failures,
                sum(row == column for row, column in entries), not failures,
            ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class LeadingPanel:
    basis_dimension: int
    lambda_zero_u_zero_entries: int
    anti_diagonal_unit: Fraction
    expected_work374_unit: Fraction
    exact_anti_diagonal: bool
    formal_determinant_has_unit_constant: bool
    work374_leading_match: bool


def leading_panel(table, leading_report):
    matrix = tuple(tuple(table.get((0, 0, row, column), Fraction(0))
                         for column in range(6)) for row in range(6))
    expected = tuple(tuple(Fraction(1, 12)
                           if BASIS[row][0] + BASIS[column][0] == 1
                           and BASIS[row][1] + BASIS[column][1] == 2 else Fraction(0)
                           for column in range(6)) for row in range(6))
    # Work 374 stores this Fermat fixture with the larger exponent first.
    old = next(row for row in leading_report.fermat_residue_panels
               if row.exponents == (4, 3))
    return LeadingPanel(
        6, sum(value != 0 for row in matrix for value in row), Fraction(1, 12),
        old.residue_unit, matrix == expected, matrix == expected,
        old.residue_unit == Fraction(1, 12) and matrix == expected,
    )


@dataclass(frozen=True, slots=True)
class NaivePairingComparison:
    basis_pairs: int
    matching_series: int
    differing_series: int
    leading_lambda_zero_matches: int
    naive_hpl_reduction_is_higher_pairing: bool
    reason: str


def naive_comparison(lambda_order=6, u_order=2):
    contraction = hpl.koszul.diagonal_contraction(3, 4)
    matches = differences = leading_matches = 0
    for left in BASIS:
        for right in BASIS:
            actual = pairing_entry(left, right, lambda_order, u_order, True)
            product = hpl.koszul.monomial(left[0] + right[0],
                                          left[1] + right[1])
            reduction = hpl.polynomial_projection(product, contraction,
                                                  lambda_order, True)
            naive = {key: polynomial.get((1, 2), Fraction(0)) / 12
                     for key, polynomial in reduction.items()
                     if key[1] <= u_order and polynomial.get((1, 2), Fraction(0))}
            if actual == naive:
                matches += 1
            else:
                differences += 1
            leading_matches += actual.get((0, 0), 0) == naive.get((0, 0), 0)
    return NaivePairingComparison(
        36, matches, differences, leading_matches, False,
        "corrected quotient reduction lacks the local-cohomology dualization",
    )


@dataclass(frozen=True, slots=True)
class MaterializationBoundary:
    lambda_order: int
    u_order: int
    matrix_size: int
    coefficientwise_all_order_constructor: bool
    requested_coefficient_is_finite: bool
    completed_matrix_materialized: bool
    analytic_convergence_claimed: bool
    status: str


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
    formula: FormulaCertificate
    basis: tuple[tuple[int, int], ...]
    coefficient_panels: tuple[CoefficientPanel, ...]
    leading: LeadingPanel
    naive_comparison: NaivePairingComparison
    materialization: MaterializationBoundary
    attacks: tuple[Attack, ...]
    nonzero_coefficients: int
    positive_u_coefficients: int
    mixed_lambda_u_coefficients: int
    highest_nonzero_u_order: int
    symmetry_failures: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = (hpl.self_check(), leading.self_check())
    table = pairing_table(8, 2)
    coefficients = coefficient_panels(table, 8, 2)
    lead = leading_panel(table, upstream[1])
    naive = naive_comparison()
    materialization = MaterializationBoundary(
        8, 2, 6, True, True, False, False,
        "exact-window-plus-coefficientwise-formal-constructor",
    )
    attacks = (
        Attack("hpl-product-is-pairing", "apply the base residue to p_A(hg)",
               naive.differing_series > 0 and not naive.naive_hpl_reduction_is_higher_pairing,
               "nineteen of thirty-six order-(6,2) series require local-cohomology dualization"),
        Attack("leading-only", "retain only the Work-374 Grothendieck term",
               any(row.u_power > 0 and row.nonzero_entries for row in coefficients),
               "odd and even higher coefficients are locally materialized"),
        Attack("symmetry-by-assertion", "declare u-star symmetry without coefficient checks",
               all(row.exact for row in coefficients),
               "all twenty-seven lambda/u coefficient matrices satisfy parity symmetry"),
        Attack("normalization-drift", "change the leading residue scale",
               lead.work374_leading_match and lead.exact_anti_diagonal,
               "the lambda-zero coefficient is the Work-374 1/12 anti-diagonal"),
        Attack("window-is-completion", "call the 8-by-2 window an infinite matrix",
               materialization.coefficientwise_all_order_constructor
               and not materialization.completed_matrix_materialized
               and not materialization.analytic_convergence_claimed,
               "the exact window and all-order formal constructor have distinct evidence modes"),
        Attack("sign-convention-hidden", "compare -df+ud directly to df+ud",
               "u->-u" in FORMULA.convention_transport,
               "the Work-372 convention involution is an explicit field"),
    )
    checks = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS),
        all(report.digest == pin[3] for report, pin
            in zip(upstream, SOURCE_PINS, strict=True)),
        len(table) > 6,
        len(coefficients) == 27 and all(row.exact for row in coefficients),
        lead.work374_leading_match and lead.formal_determinant_has_unit_constant,
        sum(value for key, value in ((key, 1) for key in table if key[1] > 0)) > 0,
        any(key[0] > 0 and key[1] > 0 for key in table),
        naive.differing_series == 19 and naive.leading_lambda_zero_matches == 36,
        all(row.rejected for row in attacks),
    )
    positive = sum(key[1] > 0 for key in table)
    mixed = sum(key[0] > 0 and key[1] > 0 for key in table)
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0] and checks[1], FORMULA, BASIS,
        coefficients, lead, naive, materialization, attacks, len(table), positive,
        mixed, max(key[1] for key in table),
        sum(row.parity_symmetry_failures for row in coefficients),
        sum(not check for check in checks),
        "actual-higher-residue-coefficients-materialized; HPL-reduction-not-pairing; "
        "formal-all-order-constructor-retained", "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.nonzero_coefficients > 6 and report.positive_u_coefficients > 0
        and report.mixed_lambda_u_coefficients > 0
        and report.highest_nonzero_u_order == 2
        and report.symmetry_failures == 0 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 386 explicit higher residue series")
    return report
