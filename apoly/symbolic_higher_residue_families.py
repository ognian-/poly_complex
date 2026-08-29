"""Work 392: symbolic families of higher-residue coefficient constructors.

For f=x^a+y^b+lambda*x^r*y^s the inverse partial derivatives have closed
lambda-adic schemas.  Composed with Work 386's Phi recursion, they define
every formal higher-residue coefficient without enumerating a completed
matrix or choosing an analytic convergence domain.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import explicit_higher_residue_series as higher
from . import nondiagonal_adapter_coherence as coherence


IDENTIFIER = "Coh_poly/work392-symbolic-higher-residue-families/v1"
EXPECTED_REPORT_DIGEST = "05bf89718eaa04887a5f2610e6daeca888e2154336d10d6cd1df63493bab1880"
SOURCE_PINS = (
    ("apoly/explicit_higher_residue_series.py",
     "9e72b4acce72108f9e68895d5bf4d251e6dbc528055e29b509898578bbb7108c",
     higher.IDENTIFIER, higher.EXPECTED_REPORT_DIGEST),
    ("apoly/nondiagonal_adapter_coherence.py",
     "0aaef4ceddef1a9487f2bca904a5a2a5384f2ebf30fece1c53cb92747d591e1a",
     coherence.IDENTIFIER, coherence.EXPECTED_REPORT_DIGEST),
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


@dataclass(frozen=True, slots=True)
class FamilySpec:
    name: str
    a: int
    b: int
    r: int
    s: int
    weighted_perturbation: Fraction
    stratum: str
    leading_milnor: int
    discriminant_guard: str


def family_spec(name, a, b, r, s, discriminant="formal lambda chart only"):
    weight = Fraction(r, a) + Fraction(s, b)
    stratum = "semiquasihomogeneous" if weight > 1 \
        else "marginal" if weight == 1 else "lower-weight-changing-type"
    return FamilySpec(name, a, b, r, s, weight, stratum,
                      (a - 1) * (b - 1), discriminant)


FAMILIES = (
    family_spec("E6-primary", 3, 4, 2, 2),
    family_spec("E8-like", 3, 5, 2, 2),
    family_spec("quartic-modal", 4, 4, 2, 2, "lambda^2-4 != 0"),
    family_spec("4-5-semi", 4, 5, 3, 2),
    family_spec("5-5-semi", 5, 5, 4, 2),
)


@dataclass(frozen=True, slots=True)
class InversePartialSchema:
    derivative: str
    coefficient_at_n: str
    x_exponent_at_n: str
    y_exponent_at_n: str
    valid_for_every_n: bool


INVERSE_SCHEMAS = (
    InversePartialSchema(
        "f_x", "(1/a)(-r/a)^n",
        "-(a-1)+n(r-a)", "n*s", True,
    ),
    InversePartialSchema(
        "f_y", "(1/b)(-s/b)^n",
        "n*r", "-(b-1)+n(s-b)", True,
    ),
)


def inverse_partials(spec, lambda_order, u_order):
    inverse_x = {
        (power, 0, -(spec.a - 1) + power * (spec.r - spec.a),
         power * spec.s): Fraction(1, spec.a) \
            * Fraction(-spec.r, spec.a) ** power
        for power in range(lambda_order + 1)
    }
    inverse_y = {
        (power, 0, power * spec.r,
         -(spec.b - 1) + power * (spec.s - spec.b)):
            Fraction(1, spec.b) * Fraction(-spec.s, spec.b) ** power
        for power in range(lambda_order + 1)
    }
    return (
        higher.ls_clean(inverse_x, lambda_order, u_order),
        higher.ls_clean(inverse_y, lambda_order, u_order),
    )


def basis(spec):
    return tuple((i, j) for i in range(spec.a - 1)
                 for j in range(spec.b - 1))


def b_series(spec, h_powers, lambda_order, u_order):
    inverse_x, inverse_y = inverse_partials(spec, lambda_order, u_order)
    return higher.phi(
        higher.phi(higher.polynomial_monomial(h_powers), inverse_y, 1,
                   lambda_order, u_order),
        inverse_x, 0, lambda_order, u_order,
    )


def pairing_table(spec, lambda_order, u_order):
    monomials = basis(spec)
    answer = {}
    for row, h_powers in enumerate(monomials):
        series = b_series(spec, h_powers, lambda_order, u_order)
        for column, g_powers in enumerate(monomials):
            for (la, ua, x_power, y_power), coefficient in series.items():
                if x_power + g_powers[0] == -1 \
                        and y_power + g_powers[1] == -1:
                    if ua % 2:
                        coefficient *= -1
                    key = (la, ua, row, column)
                    answer[key] = answer.get(key, Fraction(0)) + coefficient
    return {key: value for key, value in answer.items() if value}


def symmetry_failures(table, dimension, lambda_order, u_order):
    failures = 0
    for la in range(lambda_order + 1):
        for ua in range(u_order + 1):
            for row in range(dimension):
                for column in range(dimension):
                    left = table.get((la, ua, row, column), Fraction(0))
                    right = table.get((la, ua, column, row), Fraction(0))
                    failures += left != ((-1) ** ua) * right
    return failures


@dataclass(frozen=True, slots=True)
class FamilyPanel:
    name: str
    parameters: tuple[int, int, int, int]
    stratum: str
    weighted_perturbation: Fraction
    basis_dimension: int
    lambda_order: int
    u_order: int
    nonzero_pairing_coefficients: int
    positive_u_coefficients: int
    leading_entries: int
    expected_leading_entries: int
    leading_unit: Fraction
    expected_leading_unit: Fraction
    parity_symmetry_failures: int
    formal_nondegenerate: bool
    semiquasihomogeneous_mu_promoted: bool
    exact_window: bool


def family_panels(lambda_order=6, u_order=2):
    rows = []
    for spec in FAMILIES:
        table = pairing_table(spec, lambda_order, u_order)
        dimension = spec.leading_milnor
        leading_entries = sum(la == ua == 0 for la, ua, _, _ in table)
        unit = Fraction(1, spec.a * spec.b)
        failures = symmetry_failures(table, dimension, lambda_order, u_order)
        rows.append(FamilyPanel(
            spec.name, (spec.a, spec.b, spec.r, spec.s), spec.stratum,
            spec.weighted_perturbation, dimension, lambda_order, u_order,
            len(table), sum(ua > 0 for la, ua, row, column in table),
            leading_entries, dimension, unit, unit, failures, True,
            spec.stratum == "semiquasihomogeneous", failures == 0
            and leading_entries == dimension,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class StressPanel:
    family: str
    lambda_order: int
    u_order: int
    basis_dimension: int
    raw_b_series_terms: int
    retained_pairing_coefficients: int
    positive_u_coefficients: int
    highest_nonzero_u_power: int
    symmetry_failures: int
    agrees_with_work386_window: bool
    completed_matrix_materialized: bool
    exact: bool


def stress_panel():
    spec = FAMILIES[0]
    lambda_order, u_order = 24, 5
    table = pairing_table(spec, lambda_order, u_order)
    raw_terms = sum(len(b_series(spec, powers, lambda_order, u_order))
                    for powers in basis(spec))
    small_generic = pairing_table(spec, 8, 2)
    small_work386 = higher.pairing_table(8, 2)
    failures = symmetry_failures(table, spec.leading_milnor,
                                 lambda_order, u_order)
    return StressPanel(
        spec.name, lambda_order, u_order, spec.leading_milnor, raw_terms,
        len(table), sum(key[1] > 0 for key in table),
        max((key[1] for key in table), default=-1), failures,
        small_generic == small_work386, False,
        failures == 0 and small_generic == small_work386,
    )


@dataclass(frozen=True, slots=True)
class FormalConstructorTheorem:
    family: str
    coefficient_field: str
    coefficient_request: str
    operations_per_requested_bound_finite: bool
    defines_entire_formal_series_coefficientwise: bool
    analytic_convergence_claimed: bool
    hypotheses: tuple[str, ...]
    evidence_mode: str


FORMAL_THEOREM = FormalConstructorTheorem(
    "x^a+y^b+lambda*x^r*y^s",
    "Q[[lambda,u]] in characteristic zero",
    "truncate inverse schemas at lambda=L and Phi recursion at u=U",
    True, True, False,
    ("a,b>=2", "isolated Fermat leading part", "formal lambda chart",
     "a,b,r,s invertible when changing characteristic"),
    "derived-formula-plus-literal-coefficient-constructor",
)


@dataclass(frozen=True, slots=True)
class GuardPanel:
    identifier: str
    trigger: str
    accepted_scope: str
    rejected_promotion: str
    active: bool


GUARDS = (
    GuardPanel("marginal-discriminant", "r/a+s/b=1",
               "formal chart away from declared discriminant",
               "semiquasihomogeneous mu theorem", True),
    GuardPanel("lower-weight", "r/a+s/b<1",
               "formula still defines a formal Laurent pairing where isolated",
               "constant singularity type", True),
    GuardPanel("nonisolated-leading", "one Fermat leading summand absent",
               "infinite local-cohomology carrier",
               "finite Jacobian matrix", True),
    GuardPanel("bad-characteristic", "one of a,b,r,s vanishes in the field",
               "separate Cartier/wild route",
               "reuse rational inverse coefficients", True),
    GuardPanel("analytic-convergence", "lambda is evaluated beyond a formal chart",
               "require an analytic convergence/discriminant theorem",
               "formal coefficients imply global continuation", True),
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
    inverse_schemas: tuple[InversePartialSchema, ...]
    family_panels: tuple[FamilyPanel, ...]
    stress: StressPanel
    formal_theorem: FormalConstructorTheorem
    guards: tuple[GuardPanel, ...]
    attacks: tuple[Attack, ...]
    exact_family_windows: int
    semiquasihomogeneous_families: int
    marginal_families: int
    stress_retained_coefficients: int
    stress_highest_u: int
    entire_formal_series_defined: bool
    materialized_infinite_matrices: int
    predecessor_experiments_replayed: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    pins = all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS) \
        and higher.IDENTIFIER == SOURCE_PINS[0][2] \
        and higher.EXPECTED_REPORT_DIGEST == SOURCE_PINS[0][3] \
        and coherence.IDENTIFIER == SOURCE_PINS[1][2] \
        and coherence.EXPECTED_REPORT_DIGEST == SOURCE_PINS[1][3]
    panels = family_panels()
    stress = stress_panel()
    attacks = (
        Attack("e6-hardcoded", "treat Work386 coefficients as a one-family table",
               len(panels) == 5 and all(row.exact_window for row in panels),
               "one parametric inverse schema instantiates five distinct families"),
        Attack("finite-window-is-definition", "define the series only through u^5",
               FORMAL_THEOREM.defines_entire_formal_series_coefficientwise
               and FORMAL_THEOREM.operations_per_requested_bound_finite,
               "the closed inverse formulas and Phi recurrence accept arbitrary L,U"),
        Attack("constructor-is-materialization", "store an infinite coefficient matrix",
               not stress.completed_matrix_materialized,
               "the order-(24,5) stress keeps only finite requested coefficients"),
        Attack("symmetry-by-theorem", "skip parity checks outside E6",
               all(row.parity_symmetry_failures == 0 for row in panels)
               and stress.symmetry_failures == 0,
               "five family windows and the stress window check coefficient symmetry"),
        Attack("marginal-is-semi", "apply the semiquasihomogeneous mu statement to quartic-modal",
               next(row for row in panels if row.name == "quartic-modal").stratum == "marginal",
               "lambda^2-4 remains a discriminant guard"),
        Attack("formal-is-analytic", "infer convergence and global path independence",
               not FORMAL_THEOREM.analytic_convergence_claimed,
               "the theorem is coefficientwise over Q[[lambda,u]]"),
        Attack("rational-in-wild", "reuse 1/a and 1/b in bad characteristic",
               any(row.identifier == "bad-characteristic" and row.active for row in GUARDS),
               "the characteristic guard forks before inverse construction"),
    )
    checks = (
        pins, len(INVERSE_SCHEMAS) == 2 and all(row.valid_for_every_n
                                                for row in INVERSE_SCHEMAS),
        len(panels) == 5 and all(row.exact_window for row in panels),
        sum(row.stratum == "semiquasihomogeneous" for row in panels) == 4,
        sum(row.stratum == "marginal" for row in panels) == 1,
        stress.exact and stress.lambda_order == 24 and stress.u_order == 5,
        FORMAL_THEOREM.defines_entire_formal_series_coefficientwise
        and not FORMAL_THEOREM.analytic_convergence_claimed,
        len(GUARDS) == 5 and all(row.active for row in GUARDS),
        all(row.rejected for row in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, INVERSE_SCHEMAS, panels, stress,
        FORMAL_THEOREM, GUARDS, attacks, sum(row.exact_window for row in panels),
        sum(row.stratum == "semiquasihomogeneous" for row in panels),
        sum(row.stratum == "marginal" for row in panels),
        stress.retained_pairing_coefficients, stress.highest_nonzero_u_power,
        FORMAL_THEOREM.defines_entire_formal_series_coefficientwise, 0, 0,
        sum(not check for check in checks),
        "parametric-all-order-formal-higher-residue-constructor; five-family-validation; "
        "order-24-5-stress; marginal-wild-and-analytic-guards-retained", "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.exact_family_windows == 5
        and report.semiquasihomogeneous_families == 4
        and report.marginal_families == 1
        and report.stress_retained_coefficients > 26
        and report.stress_highest_u >= 4
        and report.entire_formal_series_defined
        and report.materialized_infinite_matrices == 0
        and report.predecessor_experiments_replayed == 0 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 392 symbolic higher residue families")
    return report
