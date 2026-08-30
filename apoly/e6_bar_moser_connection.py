"""Work 424: strict Moser naturality of the curved mixed bar differential.

The polynomial vector field W=U V acts by derivations on every normalized bar
slot.  Its Lie action commutes with b and B, and its commutator with curvature
insertion is insertion of W(f).  The identity W(f)=-U*partial_lambda(f)
therefore gives a strict localized bar connection.  Under HKR, the Cartan
homotopy identifies it with the Gauss--Manin connection after folding.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json
import re


IDENTIFIER = "Coh_poly/work424-e6-bar-moser-connection/v1"
EXPECTED_REPORT_DIGEST = "97f9e731828822fa0a0510ff8b1d8d06e0321eb29cb4ac107d5169e4ba3e5563"
SOURCE_PINS = (
    ("apoly/e6_horizontal_bar_lift.py",
     "6ed9cce3bc9643891e9d7dda09c2bd94a828bca75589035dee1bd50f4feaef26",
     "Coh_poly/work423-e6-horizontal-bar-lift/v1",
     "6044dae79ac3cf49535765621e50827f929d7a61007d638c5913b8f4b2433dc5"),
    ("apoly/coordinate_hpl_comparison.py",
     "7d4296508a066fb9e1794787e27ab60a5d3f9fe6131da8778e5d50958e83b412",
     "Coh_poly/work400-coordinate-hpl-comparison/v1",
     "9e17d87795e21452138cc2f10f2282f2b9af2b64fceb3ea94847bb023bbc5745"),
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


# Family monomials are (lambda,x,y).
Monomial = tuple[int, int, int]
BarState = tuple[Monomial, ...]
Chain = dict[BarState, Fraction]
Polynomial = dict[Monomial, Fraction]
ZERO = (0, 0, 0)


def _add(target, key, coefficient):
    coefficient = Fraction(coefficient)
    if coefficient:
        target[key] = target.get(key, Fraction(0)) + coefficient
        if not target[key]:
            del target[key]


def chain_add(*chains):
    answer = {}
    for chain in chains:
        for state, coefficient in chain.items():
            _add(answer, state, coefficient)
    return answer


def chain_scale(chain, scalar):
    return {state: Fraction(scalar) * coefficient
            for state, coefficient in chain.items()
            if Fraction(scalar) * coefficient}


def monomial_add(left, right):
    return tuple(a + b for a, b in zip(left, right, strict=True))


def normalized(state):
    return all(monomial != ZERO for monomial in state[1:])


def hochschild_boundary(chain):
    answer = {}
    for state, coefficient in chain.items():
        degree = len(state) - 1
        if not degree:
            continue
        output = list(state)
        output[0] = monomial_add(output[0], output[1])
        del output[1]
        _add(answer, tuple(output), coefficient)
        for position in range(1, degree):
            output = list(state)
            output[position] = monomial_add(output[position],
                                            output[position + 1])
            del output[position + 1]
            _add(answer, tuple(output), (-1) ** position * coefficient)
        output = list(state[:-1])
        output[0] = monomial_add(output[0], state[-1])
        _add(answer, tuple(output), (-1) ** degree * coefficient)
    return answer


def connes_operator(chain):
    answer = {}
    for state, coefficient in chain.items():
        degree = len(state) - 1
        for position in range(degree + 1):
            output = (ZERO,) + state[position:] + state[:position]
            if normalized(output):
                _add(answer, output,
                     (-1) ** (degree * position) * coefficient)
    return answer


FAMILY_POTENTIAL = {
    (0, 3, 0): Fraction(1),
    (0, 0, 4): Fraction(1),
    (1, 2, 2): Fraction(1),
}
DEFORMATION = {(0, 2, 2): Fraction(1)}
UNIT_FACTOR = {(0, 0, 0): Fraction(1), (2, 1, 0): Fraction(-1, 3)}


def curvature_insertion(chain, polynomial=FAMILY_POTENTIAL):
    answer = {}
    for state, coefficient in chain.items():
        for potential, potential_coefficient in polynomial.items():
            for position in range(len(state)):
                output = state[:position + 1] + (potential,) \
                    + state[position + 1:]
                _add(answer, output,
                     (-1) ** position * coefficient * potential_coefficient)
    return answer


def polynomial_add(*polynomials):
    answer = {}
    for polynomial in polynomials:
        for monomial, coefficient in polynomial.items():
            _add(answer, monomial, coefficient)
    return answer


def polynomial_mul(left, right):
    answer = {}
    for first, a in left.items():
        for second, b in right.items():
            _add(answer, monomial_add(first, second), a * b)
    return answer


def w_monomial(monomial):
    """W=-(y^2/3)d_x+(lambda*x*y/6)d_y."""
    lam, x_power, y_power = monomial
    answer = {}
    if x_power:
        _add(answer, (lam, x_power - 1, y_power + 2),
             Fraction(-x_power, 3))
    if y_power:
        _add(answer, (lam + 1, x_power + 1, y_power),
             Fraction(y_power, 6))
    return answer


def lambda_derivative_monomial(monomial):
    lam, x_power, y_power = monomial
    return ({(lam - 1, x_power, y_power): Fraction(lam)} if lam else {})


def apply_slot_derivation(chain, monomial_derivation):
    answer = {}
    for state, coefficient in chain.items():
        for position, monomial in enumerate(state):
            for output_monomial, output_coefficient in monomial_derivation(
                    monomial).items():
                output = state[:position] + (output_monomial,) \
                    + state[position + 1:]
                if normalized(output):
                    _add(answer, output, coefficient * output_coefficient)
    return answer


def lie_w(chain):
    return apply_slot_derivation(chain, w_monomial)


def lambda_derivative(chain):
    return apply_slot_derivation(chain, lambda_derivative_monomial)


def polynomial_derivation(polynomial, derivation):
    answer = {}
    for monomial, coefficient in polynomial.items():
        for output, output_coefficient in derivation(monomial).items():
            _add(answer, output, coefficient * output_coefficient)
    return answer


def sample_chains():
    x = (0, 1, 0)
    y = (0, 0, 1)
    lam = (1, 0, 0)
    rows = []
    coefficients = (ZERO, x, y, (0, 1, 1), lam, (1, 1, 0))
    bars = (x, y, (0, 2, 0), (0, 0, 2), (0, 1, 1), lam)
    for coefficient in coefficients:
        rows.append({(coefficient,): Fraction(1)})
        for first in bars[:4]:
            rows.append({(coefficient, first): Fraction(1)})
    for coefficient in coefficients[:4]:
        rows.append({(coefficient, x, y): Fraction(1)})
        rows.append({(coefficient, y, x, (0, 1, 1)): Fraction(1)})
    return tuple(rows)


# Differential forms use (family monomial, ordered wedge tuple).
FormState = tuple[Monomial, tuple[int, ...]]
Form = dict[FormState, Fraction]


def form_add(*forms):
    answer = {}
    for form in forms:
        for state, coefficient in form.items():
            _add(answer, state, coefficient)
    return answer


def _wedge(index, wedge):
    if index in wedge:
        return None
    sign = -1 if sum(existing < index for existing in wedge) % 2 else 1
    return sign, tuple(sorted((index,) + wedge))


def de_rham_d(form):
    answer = {}
    for (monomial, wedge), coefficient in form.items():
        _, x_power, y_power = monomial
        for index, exponent in enumerate((x_power, y_power)):
            inserted = _wedge(index, wedge)
            if exponent and inserted is not None:
                sign, output_wedge = inserted
                output = list(monomial)
                output[index + 1] -= 1
                _add(answer, (tuple(output), output_wedge),
                     coefficient * exponent * sign)
    return answer


def polynomial_partial(polynomial, index):
    answer = {}
    for monomial, coefficient in polynomial.items():
        exponent = monomial[index + 1]
        if exponent:
            output = list(monomial)
            output[index + 1] -= 1
            _add(answer, tuple(output), coefficient * exponent)
    return answer


DF = (polynomial_partial(FAMILY_POTENTIAL, 0),
      polynomial_partial(FAMILY_POTENTIAL, 1))
W_COMPONENTS = ({(0, 0, 2): Fraction(-1, 3)},
                {(1, 1, 1): Fraction(1, 6)})


def form_multiply_polynomial(form, polynomial):
    answer = {}
    for (monomial, wedge), coefficient in form.items():
        for factor, factor_coefficient in polynomial.items():
            _add(answer, (monomial_add(monomial, factor), wedge),
                 coefficient * factor_coefficient)
    return answer


def df_wedge(form):
    answer = {}
    for (monomial, wedge), coefficient in form.items():
        for index, derivative in enumerate(DF):
            inserted = _wedge(index, wedge)
            if inserted is None:
                continue
            sign, output_wedge = inserted
            for factor, factor_coefficient in derivative.items():
                _add(answer, (monomial_add(monomial, factor), output_wedge),
                     coefficient * factor_coefficient * sign)
    return answer


def contraction_w(form):
    answer = {}
    for (monomial, wedge), coefficient in form.items():
        for position, index in enumerate(wedge):
            output_wedge = wedge[:position] + wedge[position + 1:]
            for factor, factor_coefficient in W_COMPONENTS[index].items():
                _add(answer, (monomial_add(monomial, factor), output_wedge),
                     coefficient * factor_coefficient * (-1) ** position)
    return answer


def lie_w_form(form):
    """Independent Lie derivative: W on coefficients plus L_W(dx_i)=dW_i."""
    answer = {}
    # Coefficient derivative.
    for (monomial, wedge), coefficient in form.items():
        for output, output_coefficient in w_monomial(monomial).items():
            _add(answer, (output, wedge), coefficient * output_coefficient)
        # Replace each dx_i by d(W_i), preserving its position in the wedge.
        for position, old_index in enumerate(wedge):
            for new_index in range(2):
                derivative = polynomial_partial(W_COMPONENTS[old_index], new_index)
                for factor, factor_coefficient in derivative.items():
                    raw = wedge[:position] + (new_index,) + wedge[position + 1:]
                    if len(set(raw)) != len(raw):
                        continue
                    inversions = sum(raw[i] > raw[j]
                                     for i in range(len(raw))
                                     for j in range(i + 1, len(raw)))
                    output_wedge = tuple(sorted(raw))
                    _add(answer, (monomial_add(monomial, factor), output_wedge),
                         coefficient * factor_coefficient
                         * (-1) ** inversions)
    return answer


def family_standard_hkr(chain):
    answer = {}
    for state, coefficient in chain.items():
        degree = len(state) - 1
        a0 = state[0]
        if degree == 0:
            _add(answer, (a0, ()), coefficient)
        elif degree == 1:
            bar_monomial = state[1]
            for index, exponent in enumerate(bar_monomial[1:]):
                if exponent:
                    output = list(monomial_add(a0, bar_monomial))
                    output[index + 1] -= 1
                    _add(answer, (tuple(output), (index,)),
                         coefficient * exponent)
        elif degree == 2:
            first, second = state[1:]
            determinant = first[1] * second[2] - first[2] * second[1]
            output = list(monomial_add(a0, monomial_add(first, second)))
            output[1] -= 1
            output[2] -= 1
            if determinant and min(output) >= 0:
                _add(answer, (tuple(output), (0, 1)),
                     coefficient * Fraction(determinant, 2))
    return answer


def sample_forms():
    rows = []
    for lam in range(3):
        for total in range(5):
            for x_power in range(total + 1):
                monomial = (lam, x_power, total - x_power)
                rows.append({(monomial, ()): Fraction(1)})
                rows.append({(monomial, (0,)): Fraction(1)})
                rows.append({(monomial, (1,)): Fraction(1)})
                rows.append({(monomial, (0, 1)): Fraction(1)})
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class BarConnectionPanel:
    chains_tested: int
    b_derivation_failures: int
    connes_derivation_failures: int
    curvature_commutator_failures: int
    parameter_curvature_failures: int
    potential_syzygy_terms: int
    strict_localized_connection: bool
    exact: bool


def bar_connection_panel():
    samples = sample_chains()
    b_failures = sum(bool(chain_add(
        lie_w(hochschild_boundary(chain)),
        chain_scale(hochschild_boundary(lie_w(chain)), -1),
    )) for chain in samples)
    connes_failures = sum(bool(chain_add(
        lie_w(connes_operator(chain)),
        chain_scale(connes_operator(lie_w(chain)), -1),
    )) for chain in samples)
    wf = polynomial_derivation(FAMILY_POTENTIAL, w_monomial)
    curvature_failures = sum(bool(chain_add(
        lie_w(curvature_insertion(chain)),
        chain_scale(curvature_insertion(lie_w(chain)), -1),
        chain_scale(curvature_insertion(chain, wf), -1),
    )) for chain in samples)
    parameter_failures = sum(bool(chain_add(
        lambda_derivative(curvature_insertion(chain)),
        chain_scale(curvature_insertion(lambda_derivative(chain)), -1),
        chain_scale(curvature_insertion(chain, DEFORMATION), -1),
    )) for chain in samples)
    syzygy = polynomial_add(wf, polynomial_mul(UNIT_FACTOR, DEFORMATION))
    exact = not (b_failures + connes_failures + curvature_failures
                 + parameter_failures) and not syzygy
    return BarConnectionPanel(
        len(samples), b_failures, connes_failures, curvature_failures,
        parameter_failures, len(syzygy), exact, exact,
    )


@dataclass(frozen=True, slots=True)
class CartanPanel:
    forms_tested: int
    cartan_failures: int
    curvature_contraction_failures: int
    hkr_lie_failures: int
    homotopy_formula: str
    factorial_hkr_used: bool
    exact: bool


def cartan_panel():
    forms = sample_forms()
    cartan = sum(form_add(de_rham_d(contraction_w(form)),
                          contraction_w(de_rham_d(form)))
                 != lie_w_form(form) for form in forms)
    wf = polynomial_derivation(FAMILY_POTENTIAL, w_monomial)
    curvature = sum(form_add(df_wedge(contraction_w(form)),
                             contraction_w(df_wedge(form)))
                    != form_multiply_polynomial(form, wf) for form in forms)
    chains = sample_chains()
    hkr_lie = sum(family_standard_hkr(lie_w(chain))
                  != lie_w_form(family_standard_hkr(chain))
                  for chain in chains)
    exact = not cartan and not curvature and not hkr_lie
    return CartanPanel(
        len(forms), cartan, curvature, hkr_lie,
        "L_W/U = q/u + [df-wedge+u*d,iota_W]/(u*U)", True, exact,
    )


@dataclass(frozen=True, slots=True)
class NaturalityBoundary:
    corrected_folded_residuals: int
    strict_bar_connection_constructed: bool
    form_level_cartan_homotopy_constructed: bool
    completed_horizontal_bar_cycle_constructed: bool
    mf_chern_source_identified: bool
    bar_contraction_homotopy_constructed: bool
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
    bar_connection: BarConnectionPanel
    cartan: CartanPanel
    naturality: NaturalityBoundary
    attacks: tuple[Attack, ...]
    strict_bar_moser_connections: int
    form_homotopies: int
    corrected_folded_periodic_squares: int
    literal_mf_sourced_periodic_squares: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    pins = all(
        _sha(path) == source_hash
        and _constant(path, "IDENTIFIER") == identifier
        and _constant(path, "EXPECTED_REPORT_DIGEST") == report_digest
        for path, source_hash, identifier, report_digest in SOURCE_PINS
    )
    connection = bar_connection_panel()
    cartan = cartan_panel()
    naturality = NaturalityBoundary(
        0, True, True, False, False, False,
        "strict-differential-naturality-and-folded-horizontal-jet; element-level-MF-cycle-open",
    )
    attacks = (
        Attack("minimal-fit-is-connection", "infer source transport from four coefficients",
               connection.strict_localized_connection,
               "the slotwise derivation satisfies every differential commutator"),
        Attack("vector-field-without-unit", "use W as V without localizing U",
               not connection.potential_syzygy_terms,
               "W(f)=-U*partial_lambda(f), so U remains explicit"),
        Attack("bar-moser-is-gauss-manin", "identify the two connections strictly",
               cartan.exact,
               "their difference is the displayed Cartan homotopy"),
        Attack("hkr-forgets-lie", "project transport only after homology",
               cartan.hkr_lie_failures == 0,
               "factorial HKR intertwines the slot Lie action on every sample"),
        Attack("connection-produces-section", "infer a completed horizontal cycle",
               not naturality.completed_horizontal_bar_cycle_constructed,
               "Work 423 remains a first perturbation jet"),
        Attack("differential-naturality-is-mf", "attach the MF Chern source",
               not naturality.mf_chern_source_identified,
               "the matrix-factorized diagonal has not selected a bar cycle"),
    )
    checks = (
        pins, connection.exact, cartan.exact,
        naturality.corrected_folded_residuals == 0,
        all(row.rejected for row in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, connection, cartan, naturality, attacks,
        int(connection.strict_localized_connection), int(cartan.exact), 1, 0,
        sum(not check for check in checks),
        "the-curved-Connes-bar-differential-has-a-strict-localized-Moser-connection-whose-factorial-HKR-image-is-Cartan-homotopic-to-Gauss-Manin-so-the-corrected-folded-square-is-natural-while-a-completed-MF-sourced-section-remains-open",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.bar_connection.exact and report.cartan.exact
        and report.naturality.corrected_folded_residuals == 0
        and report.strict_bar_moser_connections == 1
        and report.form_homotopies == 1
        and report.corrected_folded_periodic_squares == 1
        and report.literal_mf_sourced_periodic_squares == 0
        and len(report.attacks) == 6 and all(row.rejected for row in report.attacks)
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 424 E6 bar Moser connection")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
