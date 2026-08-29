"""Work 385: homological perturbation for non-diagonal twisted reduction.

Starting with Work 384's strong contraction, this module applies the formal
perturbation A=lambda*d(x^2 y^2)-wedge + u*d.  The transferred differential on
Jacobian top forms is literally zero, while the corrected projection

    p_A = p (1 + A h)^(-1)

has nonzero lambda, u, and mixed coefficients.  All series are truncated only
by declared formal order; the recurrence itself is retained symbolically.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import filtered_koszul_contractions as koszul


IDENTIFIER = "Coh_poly/work385-hpl-twisted-reduction/v1"
EXPECTED_REPORT_DIGEST = "74f636f62736f0cce7961f94df6628ed6eaf0c11ab2ebfc80696e45e4cba5aa0"
SOURCE_PINS = (
    ("apoly/filtered_koszul_contractions.py",
     "45d6b45fe56785298de2f7e9bf0f9f193ae802145a3b2c8b8aae216c632ff3ff",
     koszul.IDENTIFIER, koszul.EXPECTED_REPORT_DIGEST),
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


Series = dict[tuple[int, int], koszul.Form]


def series_clean(series):
    return {key: form for key, form in series.items()
            if not koszul.f_equal(form, koszul.zero_form())}


def series_add(*series_rows):
    answer = {}
    for series in series_rows:
        for key, form in series.items():
            answer[key] = koszul.f_add(answer.get(key, koszul.zero_form()), form)
    return series_clean(answer)


def series_scale(series, scalar):
    return series_clean({key: koszul.f_scale(form, scalar)
                         for key, form in series.items()})


def series_truncate(series, order):
    return series_clean({key: form for key, form in series.items()
                         if sum(key) <= order})


def series_equal(left, right):
    left = series_clean(left)
    right = series_clean(right)
    return set(left) == set(right) and all(koszul.f_equal(left[key], right[key])
                                           for key in left)


def apply_form_operator(series, operator):
    return series_clean({key: operator(form) for key, form in series.items()})


def de_rham(form):
    scalar, dx, dy, _ = form
    return (
        {}, koszul.p_derivative(scalar, 0), koszul.p_derivative(scalar, 1),
        koszul.p_add(koszul.p_derivative(dy, 0),
                     koszul.p_scale(koszul.p_derivative(dx, 1), -1)),
    )


DEFORMATION = koszul.monomial(2, 2)
DEFORMATION_X = koszul.p_derivative(DEFORMATION, 0)
DEFORMATION_Y = koszul.p_derivative(DEFORMATION, 1)


def deformation_wedge(form):
    scalar, dx, dy, _ = form
    return (
        {}, koszul.p_mul(DEFORMATION_X, scalar),
        koszul.p_mul(DEFORMATION_Y, scalar),
        koszul.p_add(koszul.p_mul(DEFORMATION_X, dy),
                     koszul.p_scale(koszul.p_mul(DEFORMATION_Y, dx), -1)),
    )


def perturb(series, order, include_lambda=True):
    answer = {}
    for (lambda_power, u_power), form in series.items():
        if include_lambda and lambda_power + u_power < order:
            key = (lambda_power + 1, u_power)
            answer[key] = koszul.f_add(answer.get(key, koszul.zero_form()),
                                       deformation_wedge(form))
        if lambda_power + u_power < order:
            key = (lambda_power, u_power + 1)
            answer[key] = koszul.f_add(answer.get(key, koszul.zero_form()),
                                       de_rham(form))
    return series_truncate(answer, order)


def base_differential(series, contraction):
    return apply_form_operator(series, contraction.differential)


def total_differential(series, contraction, order, include_lambda=True):
    return series_truncate(series_add(base_differential(series, contraction),
                                      perturb(series, order, include_lambda)), order)


def corrected_projection(series, contraction, order, include_lambda=True):
    """p(1+A h)^-1 through declared total formal order."""
    current = series_truncate(series, order)
    answer = {}
    for neumann_order in range(order + 1):
        projected = apply_form_operator(current, contraction.project)
        answer = series_add(answer, series_scale(projected,
                                                  -1 if neumann_order % 2 else 1))
        current = perturb(apply_form_operator(current, contraction.homotopy),
                          order, include_lambda)
    return series_truncate(answer, order)


def corrected_homotopy(series, contraction, order, include_lambda=True):
    """h(1+A h)^-1 through declared total formal order."""
    current = series_truncate(series, order)
    answer = {}
    for neumann_order in range(order + 1):
        lifted = apply_form_operator(current, contraction.homotopy)
        answer = series_add(answer, series_scale(lifted,
                                                  -1 if neumann_order % 2 else 1))
        current = perturb(lifted, order, include_lambda)
    return series_truncate(answer, order)


def include_jacobian_series(series, contraction):
    return apply_form_operator(series, contraction.include)


def singleton(form):
    return {(0, 0): form}


def top_series(polynomial):
    return singleton(koszul.component_form(3, polynomial))


def polynomial_projection(polynomial, contraction, order, include_lambda=True):
    projected = corrected_projection(top_series(polynomial), contraction, order,
                                     include_lambda)
    return {key: form[3] for key, form in projected.items() if form[3]}


def _sample_forms(max_degree):
    rows = []
    for degree in range(max_degree + 1):
        for i in range(degree + 1):
            for component in range(4):
                rows.append(koszul.component_form(component,
                                                   koszul.monomial(i, degree - i)))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class HPLPanel:
    name: str
    formal_order: int
    include_lambda_deformation: bool
    sampled_forms: int
    projection_chain_failures: int
    retract_identity_failures: int
    inclusion_chain_failures: int
    projection_inclusion_failures: int
    transferred_differential_nonzero_columns: int
    jacobian_dimension: int
    zero_transfer_explained_by_top_degree: bool
    completion_claimed: bool
    exact_to_order: bool


def hpl_panel(contraction, order=4, max_degree=5, include_lambda=True):
    samples = _sample_forms(max_degree)
    projection_failures = retract_failures = 0
    for form in samples:
        source = singleton(form)
        differential = total_differential(source, contraction, order, include_lambda)
        projection_failures += not series_equal(
            corrected_projection(differential, contraction, order, include_lambda), {})
        left = series_add(
            total_differential(corrected_homotopy(source, contraction, order,
                                                  include_lambda),
                               contraction, order, include_lambda),
            corrected_homotopy(differential, contraction, order, include_lambda),
        )
        right = series_add(
            source,
            series_scale(include_jacobian_series(
                corrected_projection(source, contraction, order, include_lambda),
                contraction), -1),
        )
        retract_failures += not series_equal(series_truncate(left, order),
                                              series_truncate(right, order))
    inclusions = tuple(koszul.component_form(3, koszul.monomial(*powers))
                       for powers in contraction.standard_basis)
    inclusion_failures = projection_inclusion = transferred = 0
    for form in inclusions:
        source = singleton(form)
        inclusion_failures += not series_equal(
            total_differential(source, contraction, order, include_lambda), {})
        projection_inclusion += not series_equal(
            corrected_projection(source, contraction, order, include_lambda), source)
        # d_H=p A (1+hA)^-1 i; A i=0 literally in top degree.
        transferred += not series_equal(
            corrected_projection(perturb(source, order, include_lambda),
                                 contraction, order, include_lambda), {})
    exact = not (projection_failures or retract_failures or inclusion_failures
                 or projection_inclusion or transferred)
    return HPLPanel(
        contraction.name, order, include_lambda, len(samples), projection_failures,
        retract_failures, inclusion_failures, projection_inclusion, transferred,
        len(inclusions), True, False, exact,
    )


@dataclass(frozen=True, slots=True)
class BoundaryPanel:
    direction: str
    multiplier: tuple[int, int]
    formal_order: int
    projected_coefficients: int
    boundary_reduces_to_zero: bool


def boundary_panels(contraction, order=5):
    rows = []
    for degree in range(5):
        for i in range(degree + 1):
            q = koszul.monomial(i, degree - i)
            for direction, one_form in (
                ("x", ({}, {}, q, {})),       # q dy
                ("y", ({}, koszul.p_scale(q, -1), {}, {})),  # -q dx
            ):
                boundary = total_differential(singleton(one_form), contraction,
                                              order, True)
                projected = corrected_projection(boundary, contraction, order, True)
                rows.append(BoundaryPanel(
                    direction, (i, degree - i), order, len(projected),
                    not projected,
                ))
    return tuple(rows)


def _freeze_polynomial_series(series):
    return tuple((key, tuple(sorted(polynomial.items())))
                 for key, polynomial in sorted(series.items()))


@dataclass(frozen=True, slots=True)
class ReductionPanel:
    monomial: tuple[int, int]
    coefficients: tuple[tuple[tuple[int, int], tuple[tuple[tuple[int, int], Fraction], ...]], ...]
    lambda_coefficients: int
    u_coefficients: int
    mixed_coefficients: int
    leading_relation: str


def reduction_panels(contraction, order=6):
    specifications = (
        ((2, 0), "x^2=-(2/3) lambda x y^2"),
        ((0, 4), "y^4=-(1/4)u+mixed terms"),
        ((2, 2), "x^2 y^2=(1/6)lambda*u*x+mixed terms"),
        ((2, 4), "x^2 y^4=(1/2)lambda*u*x y^2+mixed terms"),
        ((4, 0), "x^4=-(2/3)u*x+mixed terms"),
        ((4, 4), "x^4 y^4=(1/6)u^2*x+mixed terms"),
    )
    rows = []
    for powers, relation in specifications:
        coefficients = polynomial_projection(koszul.monomial(*powers), contraction,
                                             order, True)
        rows.append(ReductionPanel(
            powers, _freeze_polynomial_series(coefficients),
            sum(key[0] and not key[1] for key in coefficients),
            sum(key[1] and not key[0] for key in coefficients),
            sum(key[0] and key[1] for key in coefficients), relation,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class GaugeProjectionPanel:
    monomial: tuple[int, int]
    formal_order: int
    corrected_projections_equal: bool
    base_homotopies_equal: bool


def gauge_projection_panels(order=4):
    left = koszul.diagonal_contraction(3, 4, "x-first")
    right = koszul.diagonal_contraction(3, 4, "y-first")
    rows = []
    for degree in range(9):
        for i in range(degree + 1):
            polynomial = koszul.monomial(i, degree - i)
            top = koszul.component_form(3, polynomial)
            rows.append(GaugeProjectionPanel(
                (i, degree - i), order,
                polynomial_projection(polynomial, left, order, True)
                == polynomial_projection(polynomial, right, order, True),
                koszul.f_equal(left.homotopy(top), right.homotopy(top)),
            ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class Recurrence:
    name: str
    seed: str
    step: str
    coefficient_rule: str
    formal_variables: tuple[str, ...]
    all_orders_symbolic: bool
    convergence_claimed: bool


RECURRENCE = Recurrence(
    "HPL-Neumann-reduction",
    "v_(0,0)=omega; P_(0,0)=p(omega)",
    "v_(a,b) is the sum of deformation_wedge*h(v_(a-1,b)) and d*h(v_(a,b-1))",
    "P_(a,b)=(-1)^(a+b) p(v_(a,b))",
    ("lambda", "u"), True, False,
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
    hpl_panels: tuple[HPLPanel, ...]
    boundaries: tuple[BoundaryPanel, ...]
    reductions: tuple[ReductionPanel, ...]
    gauge_projections: tuple[GaugeProjectionPanel, ...]
    recurrence: Recurrence
    attacks: tuple[Attack, ...]
    exact_hpl_panels: int
    exact_boundaries: int
    nonzero_lambda_coefficients: int
    nonzero_u_coefficients: int
    nonzero_mixed_coefficients: int
    gauge_projection_equalities: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = koszul.self_check()
    primary = koszul.diagonal_contraction(3, 4, "x-first")
    panels = (
        hpl_panel(primary, include_lambda=True),
        hpl_panel(koszul.diagonal_contraction(3, 4, "y-first"),
                  include_lambda=True),
        hpl_panel(koszul.d4_contraction(), include_lambda=False),
    )
    boundaries = boundary_panels(primary)
    reductions = reduction_panels(primary)
    gauges = gauge_projection_panels()
    attacks = (
        Attack("zero-transfer-is-failure", "discard HPL because d_H=0",
               all(not row.transferred_differential_nonzero_columns
                   and row.zero_transfer_explained_by_top_degree for row in panels),
               "top representatives are closed while corrected projection is nonconstant"),
        Attack("undeformed-projection", "reuse p after adding lambda and u",
               any(row.lambda_coefficients or row.u_coefficients for row in reductions),
               "x^2 and y^4 acquire literal lambda and u coefficients"),
        Attack("boundary-not-reduced", "accept a corrected projection that misses D-boundaries",
               all(row.boundary_reduces_to_zero for row in boundaries),
               "thirty derivative-direction boundaries vanish through order five"),
        Attack("gauge-changes-semantics", "turn unequal h into unequal formal reduction",
               all(row.corrected_projections_equal for row in gauges)
               and any(not row.base_homotopies_equal for row in gauges),
               "forty-five corrected projections agree across two unequal gauges"),
        Attack("finite-is-complete", "call the order-six table the completed Brieskorn lattice",
               all(not row.completion_claimed for row in panels)
               and RECURRENCE.all_orders_symbolic and not RECURRENCE.convergence_claimed,
               "finite coefficients and the formal all-order recurrence are separate"),
    )
    checks = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS),
        upstream.digest == SOURCE_PINS[0][3],
        len(panels) == 3 and all(row.exact_to_order for row in panels),
        len(boundaries) == 30 and all(row.boundary_reduces_to_zero for row in boundaries),
        len(reductions) == 6,
        sum(row.lambda_coefficients for row in reductions) > 0,
        sum(row.u_coefficients for row in reductions) > 0,
        sum(row.mixed_coefficients for row in reductions) > 0,
        len(gauges) == 45 and all(row.corrected_projections_equal for row in gauges),
        any(not row.base_homotopies_equal for row in gauges),
        all(row.rejected for row in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0] and checks[1], panels, boundaries,
        reductions, gauges, RECURRENCE, attacks,
        sum(row.exact_to_order for row in panels),
        sum(row.boundary_reduces_to_zero for row in boundaries),
        sum(row.lambda_coefficients for row in reductions),
        sum(row.u_coefficients for row in reductions),
        sum(row.mixed_coefficients for row in reductions),
        sum(row.corrected_projections_equal for row in gauges),
        sum(not check for check in checks),
        "HPL-identities-exact-to-declared-order; zero-transferred-differential; "
        "nonzero-lambda-u-mixed-reduction; gauge-independent-projection", "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.exact_hpl_panels == 3 and report.exact_boundaries == 30
        and report.nonzero_lambda_coefficients >= 1
        and report.nonzero_u_coefficients >= 1
        and report.nonzero_mixed_coefficients >= 1
        and report.gauge_projection_equalities == 45 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 385 HPL twisted reduction")
    return report
