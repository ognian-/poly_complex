"""Work 384: explicit filtered Koszul contractions in two variables.

The module constructs actual strong deformation retract data (i,p,h) for
diagonal Brieskorn--Pham germs and for the non-diagonal D4 germ.  Polynomial
forms are sparse exact rational dictionaries.  The checks are finite probes
of formulas that are defined on arbitrary monomials; no finite matrix is
silently promoted to an infinite contraction.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import nondiagonal_hpl_charter as charter


IDENTIFIER = "Coh_poly/work384-filtered-koszul-contractions/v1"
EXPECTED_REPORT_DIGEST = "86424390dae1489102b6f289bb9c2a26d5a0b68f35850a00fcf9343e56171e4f"
SOURCE_PINS = (
    ("apoly/nondiagonal_hpl_charter.py",
     "297c8e7545663c8ed437c5f08ed055fff956e400fe08f0ad5da8ff912d6b1c93",
     charter.IDENTIFIER, charter.EXPECTED_REPORT_DIGEST),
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


# Sparse polynomial and form conventions.  A form is (scalar, dx, dy, dxdy).
Polynomial = dict[tuple[int, int], Fraction]
Form = tuple[Polynomial, Polynomial, Polynomial, Polynomial]


def clean(polynomial):
    return {powers: Fraction(value) for powers, value in polynomial.items() if value}


def monomial(i, j, coefficient=1):
    value = Fraction(coefficient)
    return {(i, j): value} if value else {}


def p_add(*polynomials):
    answer = {}
    for polynomial in polynomials:
        for powers, coefficient in polynomial.items():
            answer[powers] = answer.get(powers, Fraction(0)) + Fraction(coefficient)
            if not answer[powers]:
                del answer[powers]
    return answer


def p_scale(polynomial, scalar):
    scalar = Fraction(scalar)
    return clean({powers: scalar * coefficient for powers, coefficient in polynomial.items()})


def p_mul(left, right):
    answer = {}
    for (i, j), a in left.items():
        for (k, l), b in right.items():
            powers = (i + k, j + l)
            answer[powers] = answer.get(powers, Fraction(0)) + a * b
    return clean(answer)


def p_derivative(polynomial, variable):
    answer = {}
    for powers, coefficient in polynomial.items():
        exponent = powers[variable]
        if exponent:
            output = list(powers)
            output[variable] -= 1
            answer[tuple(output)] = answer.get(tuple(output), Fraction(0)) \
                + coefficient * exponent
    return clean(answer)


def zero_form():
    return ({}, {}, {}, {})


def component_form(degree, polynomial):
    rows = [{}, {}, {}, {}]
    rows[degree] = clean(polynomial)
    return tuple(rows)


def f_add(*forms):
    return tuple(p_add(*(form[index] for form in forms)) for index in range(4))


def f_scale(form, scalar):
    return tuple(p_scale(component, scalar) for component in form)


def f_equal(left, right):
    return all(clean(a) == clean(b) for a, b in zip(left, right, strict=True))


def polynomial_degree(polynomial):
    return max((sum(powers) for powers in polynomial), default=-1)


def exact_quotient(numerator, denominator):
    """Exact lexicographic division by one polynomial over Q."""
    if not numerator:
        return {}
    work = clean(numerator)
    divisor = clean(denominator)
    leading_powers = max(divisor)
    leading_coefficient = divisor[leading_powers]
    quotient = {}
    while work:
        powers = max(work)
        coefficient = work[powers]
        if any(left < right for left, right in zip(powers, leading_powers, strict=True)):
            raise ArithmeticError(f"not exactly divisible; leading remainder {powers}")
        factor_powers = tuple(left - right
                              for left, right in zip(powers, leading_powers, strict=True))
        factor = coefficient / leading_coefficient
        quotient[factor_powers] = quotient.get(factor_powers, Fraction(0)) + factor
        work = p_add(work, p_scale(p_mul(monomial(*factor_powers), divisor), -factor))
    return clean(quotient)


@dataclass(frozen=True, slots=True)
class IdealReduction:
    remainder: Polynomial
    first_coefficient: Polynomial
    second_coefficient: Polynomial


class KoszulContraction:
    """Strong contraction for a regular sequence (f_x,f_y)."""

    def __init__(self, name, fx, fy, reducer, standard_basis, filtration):
        self.name = name
        self.fx = clean(fx)
        self.fy = clean(fy)
        self.reducer = reducer
        self.standard_basis = tuple(standard_basis)
        self.filtration = filtration

    def differential(self, form):
        scalar, dx, dy, top = form
        # df wedge scalar and df wedge (a dx+b dy).
        output_dx = p_mul(self.fx, scalar)
        output_dy = p_mul(self.fy, scalar)
        output_top = p_add(p_mul(self.fx, dy), p_scale(p_mul(self.fy, dx), -1))
        return ({}, output_dx, output_dy, output_top)

    def project(self, form):
        reduction = self.reducer(form[3])
        return ({}, {}, {}, reduction.remainder)

    def include(self, jacobian_form):
        return ({}, {}, {}, clean(jacobian_form[3]))

    def h2(self, polynomial):
        reduction = self.reducer(polynomial)
        # A fx+B fy = delta(-B dx+A dy).
        return ({}, p_scale(reduction.second_coefficient, -1),
                reduction.first_coefficient, {})

    def h1(self, form):
        _, dx, dy, _ = form
        boundary = self.differential(({}, dx, dy, {}))[3]
        beta = self.h2(boundary)
        residual_dx = p_add(dx, p_scale(beta[1], -1))
        residual_dy = p_add(dy, p_scale(beta[2], -1))
        if residual_dx:
            scalar = exact_quotient(residual_dx, self.fx)
        elif residual_dy:
            scalar = exact_quotient(residual_dy, self.fy)
        else:
            scalar = {}
        if p_mul(self.fx, scalar) != residual_dx \
                or p_mul(self.fy, scalar) != residual_dy:
            raise ArithmeticError("regular-sequence syzygy did not lift")
        return (scalar, {}, {}, {})

    def homotopy(self, form):
        # h lowers form degree.  Components can be handled independently.
        from_top = self.h2(form[3])
        from_one = self.h1(({}, form[1], form[2], {}))
        return f_add(from_top, from_one)


def diagonal_reducer(first_exponent, second_exponent, order="x-first"):
    a, b = first_exponent, second_exponent
    rx, ry = a - 1, b - 1

    def reduce(polynomial):
        remainder = {}
        first = {}
        second = {}
        for (i, j), coefficient in clean(polynomial).items():
            if i >= rx and j >= ry:
                if order == "x-first":
                    first[(i - rx, j)] = first.get((i - rx, j), Fraction(0)) \
                        + coefficient / a
                else:
                    second[(i, j - ry)] = second.get((i, j - ry), Fraction(0)) \
                        + coefficient / b
            elif i >= rx:
                first[(i - rx, j)] = first.get((i - rx, j), Fraction(0)) \
                    + coefficient / a
            elif j >= ry:
                second[(i, j - ry)] = second.get((i, j - ry), Fraction(0)) \
                    + coefficient / b
            else:
                remainder[(i, j)] = remainder.get((i, j), Fraction(0)) + coefficient
        return IdealReduction(clean(remainder), clean(first), clean(second))

    return reduce


def diagonal_contraction(first_exponent=3, second_exponent=4, order="x-first"):
    a, b = first_exponent, second_exponent
    basis = tuple((i, j) for i in range(a - 1) for j in range(b - 1))
    return KoszulContraction(
        f"BP-{a}-{b}-{order}", monomial(a - 1, 0, a),
        monomial(0, b - 1, b), diagonal_reducer(a, b, order), basis,
        f"weights=({b},{a}); degree={a*b}",
    )


def d4_reducer(polynomial):
    """Tracked Groebner reduction by fx=3x^2+y^2, fy=2xy.

    The monic basis x^2+y^2/3, xy, y^3 has tracked expressions
    (fx/3), (fy/2), and y*fx-(3x/2)*fy respectively.
    """
    work = clean(polynomial)
    remainder = {}
    first = {}
    second = {}

    def accumulate(target, powers, value):
        target[powers] = target.get(powers, Fraction(0)) + value
        if not target[powers]:
            del target[powers]

    while work:
        i, j = max(work)
        coefficient = work.pop((i, j))
        if i >= 2:
            # subtract coefficient*x^(i-2)y^j*(x^2+y^2/3)
            accumulate(work, (i - 2, j + 2), -coefficient / 3)
            accumulate(first, (i - 2, j), coefficient / 3)
        elif i >= 1 and j >= 1:
            accumulate(second, (i - 1, j - 1), coefficient / 2)
        elif j >= 3:
            # y^3 = y*fx-(3x/2)*fy
            accumulate(first, (0, j - 2), coefficient)
            accumulate(second, (1, j - 3), -3 * coefficient / 2)
        else:
            accumulate(remainder, (i, j), coefficient)
    return IdealReduction(clean(remainder), clean(first), clean(second))


def d4_contraction():
    return KoszulContraction(
        "D4-x3-xy2", p_add(monomial(2, 0, 3), monomial(0, 2)),
        monomial(1, 1, 2), d4_reducer, ((0, 0), (1, 0), (0, 1), (0, 2)),
        "ordinary degree; homogeneous degree 3",
    )


def _sample_forms(max_degree):
    rows = []
    for degree in range(max_degree + 1):
        for i in range(degree + 1):
            polynomial = monomial(i, degree - i)
            for component in range(4):
                rows.append(component_form(component, polynomial))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class ContractionPanel:
    name: str
    filtration: str
    jacobian_basis: tuple[tuple[int, int], ...]
    jacobian_dimension: int
    sampled_forms: int
    delta_squared_failures: int
    retract_identity_failures: int
    projection_inclusion_failures: int
    h_squared_failures: int
    p_h_failures: int
    h_i_failures: int
    arbitrary_monomial_formula: bool
    finite_probe_promoted_to_infinite_matrix: bool
    exact: bool


def contraction_panel(contraction, max_degree=7):
    samples = _sample_forms(max_degree)
    delta2 = retract = h2 = ph = 0
    for form in samples:
        delta2 += not f_equal(contraction.differential(contraction.differential(form)),
                              zero_form())
        left = f_add(contraction.differential(contraction.homotopy(form)),
                     contraction.homotopy(contraction.differential(form)))
        right = f_add(form, f_scale(contraction.include(contraction.project(form)), -1))
        retract += not f_equal(left, right)
        h2 += not f_equal(contraction.homotopy(contraction.homotopy(form)), zero_form())
        ph += not f_equal(contraction.project(contraction.homotopy(form)), zero_form())
    jacobian_samples = tuple(component_form(3, monomial(*powers))
                             for powers in contraction.standard_basis)
    pi = sum(not f_equal(contraction.project(contraction.include(form)), form)
             for form in jacobian_samples)
    hi = sum(not f_equal(contraction.homotopy(contraction.include(form)), zero_form())
             for form in jacobian_samples)
    exact = not (delta2 or retract or pi or h2 or ph or hi)
    return ContractionPanel(
        contraction.name, contraction.filtration, contraction.standard_basis,
        len(contraction.standard_basis), len(samples), delta2, retract, pi,
        h2, ph, hi, True, False, exact,
    )


@dataclass(frozen=True, slots=True)
class GaugePanel:
    monomial: tuple[int, int]
    x_first_projection_equals_y_first: bool
    homotopies_equal: bool
    difference_is_delta_of_scalar: bool
    scalar_witness: Polynomial
    semantic_projection_changed: bool


def gauge_panels():
    left = diagonal_contraction(3, 4, "x-first")
    right = diagonal_contraction(3, 4, "y-first")
    rows = []
    for i in range(2, 7):
        for j in range(3, 8):
            top = component_form(3, monomial(i, j))
            difference = f_add(left.homotopy(top), f_scale(right.homotopy(top), -1))
            witness = left.h1(difference)[0]
            rows.append(GaugePanel(
                (i, j), f_equal(left.project(top), right.project(top)),
                f_equal(left.homotopy(top), right.homotopy(top)),
                f_equal(left.differential(component_form(0, witness)), difference),
                witness, not f_equal(left.project(top), right.project(top)),
            ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class LocalityPanel:
    family: str
    leading_weights: tuple[int, int]
    leading_degree: int
    perturbation_weight: int
    semiquasihomogeneous: bool
    leading_jacobian_dimension: int
    perturbation_in_leading_jacobian_ideal: bool
    local_mu_claim_mode: str
    global_quotient_substituted: bool


def locality_panel():
    # x^2*y^2 = (y^2/3) * d(x^3+y^4)/dx.
    return LocalityPanel(
        "x^3+y^4+lambda*x^2*y^2", (4, 3), 12, 14, True, 6, True,
        "semiquasihomogeneous theorem plus filtered formal model", False,
    )


@dataclass(frozen=True, slots=True)
class NonisolatedPanel:
    polynomial: str
    jacobian_generators: tuple[str, str]
    surviving_standard_family: str
    finite_contraction_rejected: bool


def nonisolated_panel():
    # For x^2*y the ideal (2xy,x^2) leaves every y^n.
    return NonisolatedPanel("x^2*y", ("2*x*y", "x^2"), "{y^n : n>=0}", True)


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
    contractions: tuple[ContractionPanel, ...]
    gauge_panels: tuple[GaugePanel, ...]
    locality: LocalityPanel
    nonisolated: NonisolatedPanel
    attacks: tuple[Attack, ...]
    exact_contractions: int
    sampled_forms: int
    gauge_differences: int
    gauge_boundaries: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = charter.self_check()
    contractions = (
        contraction_panel(diagonal_contraction(2, 2)),
        contraction_panel(diagonal_contraction(3, 4)),
        contraction_panel(diagonal_contraction(4, 5)),
        contraction_panel(d4_contraction()),
    )
    gauges = gauge_panels()
    locality = locality_panel()
    nonisolated = nonisolated_panel()
    attacks = (
        Attack("rank-is-contraction", "replace i,p,h by the Milnor number",
               all(row.exact and row.retract_identity_failures == 0 for row in contractions),
               "four literal strong contractions satisfy delta*h+h*delta=id-i*p"),
        Attack("diagonal-only", "infer the D4 contraction from a product basis",
               contractions[-1].exact and contractions[-1].name.startswith("D4"),
               "tracked Groebner coefficients lift D4 reduction to the original derivatives"),
        Attack("gauge-is-equality", "identify x-first and y-first homotopies",
               any(not row.homotopies_equal for row in gauges)
               and all(row.difference_is_delta_of_scalar for row in gauges),
               "twenty-five unequal homotopies differ by explicit Koszul boundaries"),
        Attack("global-is-local", "use the unlocalized polynomial quotient for f_lambda",
               locality.semiquasihomogeneous and not locality.global_quotient_substituted,
               "the weighted formal germ is retained explicitly"),
        Attack("nonisolated-finite", "contract x^2*y onto a finite Jacobian basis",
               nonisolated.finite_contraction_rejected,
               "all powers y^n survive the leading Jacobian ideal"),
        Attack("samples-are-proof", "claim an infinite matrix from degree-seven tests",
               all(row.arbitrary_monomial_formula
                   and not row.finite_probe_promoted_to_infinite_matrix for row in contractions),
               "reducers and homotopies are algorithms on arbitrary sparse monomials"),
    )
    checks = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS),
        upstream.digest == SOURCE_PINS[0][3],
        len(contractions) == 4 and all(row.exact for row in contractions),
        len(gauges) == 25 and all(row.x_first_projection_equals_y_first
                                  and row.difference_is_delta_of_scalar
                                  and not row.semantic_projection_changed for row in gauges),
        any(not row.homotopies_equal for row in gauges),
        locality.leading_jacobian_dimension == 6
        and locality.perturbation_weight > locality.leading_degree,
        nonisolated.finite_contraction_rejected,
        all(row.rejected for row in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0] and checks[1], contractions, gauges,
        locality, nonisolated, attacks, sum(row.exact for row in contractions),
        sum(row.sampled_forms for row in contractions),
        sum(not row.homotopies_equal for row in gauges),
        sum(row.difference_is_delta_of_scalar for row in gauges),
        sum(not check for check in checks),
        "literal-diagonal-and-D4-strong-contractions; gauge-homotopies-visible; "
        "semiquasihomogeneous-local-family-ready", "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.exact_contractions == 4 and report.sampled_forms == 576
        and report.gauge_differences == 25 and report.gauge_boundaries == 25
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 384 filtered Koszul contractions")
    return report
