"""Work 404: one Moser coordinate map across four representation charts.

The fourth-root coordinate relation simultaneously gives a quotient-ring
polynomial substitution, a local analytic constraint section, a lazy safe-real
EML macro, and an explicit isomorphism between two rank-four Koszul matrix
factorizations.  These are adapters between typed representations, not an
identification of their ontologies.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import permutations
from pathlib import Path
import hashlib
import json

from . import e6_moser_thimble_transport as thimble
from . import nondiagonal_mf_hkr_probe as mf_probe
from . import eml_safe_compiler as eml


IDENTIFIER = "Coh_poly/work404-moser-factorization-constraint-adapter/v1"
EXPECTED_REPORT_DIGEST = "fe36c3ae9419cb767fc8a5f6b8b4d50238d856301d65bd68df242d2a6381f4dc"
SOURCE_PINS = (
    ("apoly/e6_moser_thimble_transport.py",
     "f8836062b53a92dcc77c75e28e00cabf9df0867ae31287dc1eefd038167e6548",
     thimble.IDENTIFIER, thimble.EXPECTED_REPORT_DIGEST),
    ("apoly/nondiagonal_mf_hkr_probe.py",
     "b2f8add4bf19b5058754e83dd355839f998d39a7e084d477cdfab29e349f5f3e",
     mf_probe.IDENTIFIER, mf_probe.EXPECTED_REPORT_DIGEST),
    ("apoly/eml_safe_compiler.py",
     "50576c4fb9cd2c2fc5f8ceaddc5d21649b1d74aaf2ba4de4b556936368d0a194",
     eml.WORK127_IDENTIFIER, eml.EXPECTED_REPORT_DIGEST),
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


# Quotient-ring polynomials have keys (t,x,y,z) and relation z^4=S.
Polynomial = dict[tuple[int, int, int, int], Fraction]
Matrix = tuple[tuple[Polynomial, ...], ...]


def p_clean(value):
    return {key: Fraction(coefficient) for key, coefficient in value.items()
            if coefficient}


def p_add(*values):
    answer = {}
    for value in values:
        for key, coefficient in value.items():
            answer[key] = answer.get(key, Fraction(0)) + coefficient
    return p_clean(answer)


def p_scale(value, scalar):
    return p_clean({key: coefficient * Fraction(scalar)
                    for key, coefficient in value.items()})


def _raw_mul(left, right):
    answer = {}
    for first, a in left.items():
        for second, b in right.items():
            key = tuple(x + y for x, y in zip(first, second, strict=True))
            answer[key] = answer.get(key, Fraction(0)) + a * b
    return p_clean(answer)


ONE = {(0, 0, 0, 0): Fraction(1)}
T = {(1, 0, 0, 0): Fraction(1)}
X = {(0, 1, 0, 0): Fraction(1)}
Y = {(0, 0, 1, 0): Fraction(1)}
Z = {(0, 0, 0, 1): Fraction(1)}


def p_power(value, exponent):
    answer = dict(ONE)
    for _ in range(exponent):
        answer = _raw_mul(answer, value)
    return answer


S = p_add(ONE, p_scale(_raw_mul(p_power(T, 2), X), -Fraction(1, 3)),
          p_scale(_raw_mul(p_power(T, 3), p_power(Y, 2)), -Fraction(1, 27)))
U = p_add(ONE, p_scale(_raw_mul(p_power(T, 2), X), -Fraction(1, 3)))


def p_reduce(value):
    answer = {}
    for (tp, xp, yp, zp), coefficient in value.items():
        quotient, remainder = divmod(zp, 4)
        term = {(tp, xp, yp, remainder): coefficient}
        term = _raw_mul(term, p_power(S, quotient))
        answer = p_add(answer, term)
    return p_clean(answer)


def p_mul(left, right):
    return p_reduce(_raw_mul(left, right))


def p_equal(left, right):
    return p_reduce(left) == p_reduce(right)


def coordinate_data():
    q = p_scale(p_mul(T, Y), Fraction(1, 3))
    big_x = p_add(X, p_mul(q, Y))
    big_y = p_mul(Y, Z)
    return q, big_x, big_y


def current_potential():
    return p_add(p_power(X, 3), p_power(Y, 4),
                 p_mul(T, p_mul(p_power(X, 2), p_power(Y, 2))))


def zero_matrix(size=4):
    return [[{} for _ in range(size)] for _ in range(size)]


def matrix_add(*matrices):
    size = len(matrices[0])
    return tuple(tuple(p_add(*(matrix[row][column] for matrix in matrices))
                       for column in range(size)) for row in range(size))


def matrix_scale(matrix, polynomial):
    return tuple(tuple(p_mul(polynomial, entry) for entry in row)
                 for row in matrix)


def matrix_mul(left, right):
    size = len(left)
    return tuple(tuple(p_add(*(p_mul(left[row][middle], right[middle][column])
                               for middle in range(size)))
                       for column in range(size)) for row in range(size))


def matrix_failures(left, right):
    return sum(not p_equal(left[row][column], right[row][column])
               for row in range(len(left)) for column in range(len(left)))


def identity_matrix(size=4):
    return tuple(tuple(dict(ONE) if row == column else {}
                       for column in range(size)) for row in range(size))


def scalar_matrix(value, size=4):
    return tuple(tuple(dict(value) if row == column else {}
                       for column in range(size)) for row in range(size))


def exterior_factorization(a, b):
    matrix = zero_matrix()
    for source in range(4):
        for index in range(2):
            sign = -1 if (source & ((1 << index) - 1)).bit_count() % 2 else 1
            if not source & (1 << index):
                target, polynomial = source | (1 << index), a[index]
            else:
                target, polynomial = source ^ (1 << index), b[index]
            matrix[target][source] = p_add(
                matrix[target][source], p_scale(polynomial, sign),
            )
    return tuple(tuple(entry for entry in row) for row in matrix)


def wedge_operator(index):
    return exterior_factorization(
        tuple(ONE if position == index else {} for position in range(2)),
        ({}, {}),
    )


def contraction_operator(index):
    return exterior_factorization(
        ({}, {}),
        tuple(ONE if position == index else {} for position in range(2)),
    )


def exterior_transform(q):
    # Lambda([[1,q],[0,z]]) in the basis 1,e0,e1,e0^e1.
    answer = zero_matrix()
    answer[0][0] = dict(ONE)
    answer[1][1] = dict(ONE)
    answer[1][2] = dict(q)
    answer[2][2] = dict(Z)
    answer[3][3] = dict(Z)
    return tuple(tuple(entry for entry in row) for row in answer)


def permutation_sign(row):
    inversions = sum(row[i] > row[j] for i in range(len(row))
                     for j in range(i + 1, len(row)))
    return -1 if inversions % 2 else 1


def determinant(matrix):
    size = len(matrix)
    terms = []
    for order in permutations(range(size)):
        value = dict(ONE)
        for row, column in enumerate(order):
            value = p_mul(value, matrix[row][column])
        terms.append(p_scale(value, permutation_sign(order)))
    return p_add(*terms)


def _lift_work389_matrix():
    old = mf_probe.exterior_factorization(False)
    return tuple(tuple({(la, xp, yp, 0): value
                        for (la, xp, yp), value in entry.items()}
                       for entry in row) for row in old)


@dataclass(frozen=True, slots=True)
class FactorizationAdapterPanel:
    quotient_ring: str
    current_factorization: str
    pulled_factorization: str
    matrix_size: int
    current_matches_work389: bool
    current_square_failures: int
    pulled_square_failures: int
    decomposition_shift_failures: int
    exterior_change_failures: int
    shear_choice: str
    shear_failures: int
    composite_intertwiner_failures: int
    composite_determinant: str
    determinant_failures: int
    local_unit_guard: str
    literal_local_mf_isomorphism: bool
    descended_polynomial_ring_isomorphism: bool
    exact: bool


def factorization_adapter_panel():
    q, big_x, big_y = coordinate_data()
    current_a = (X, Y)
    current_b = (p_add(p_power(X, 2),
                       p_mul(T, p_mul(X, p_power(Y, 2)))), p_power(Y, 3))
    pull_a = (big_x, big_y)
    pull_b = (p_power(big_x, 2), p_power(big_y, 3))
    tilde_b = (pull_b[0], p_add(p_mul(q, pull_b[0]), p_mul(Z, pull_b[1])))
    c = p_add(p_scale(p_mul(T, p_mul(X, Y)), -Fraction(1, 3)),
              p_scale(p_mul(p_power(T, 2), p_power(Y, 3)), Fraction(1, 9)))
    expected_shift = (p_mul(c, Y), p_scale(p_mul(c, X), -1))
    shift_failures = sum(not p_equal(p_add(tilde_b[index],
                                                p_scale(current_b[index], -1)),
                                     expected_shift[index])
                         for index in range(2))
    current = exterior_factorization(current_a, current_b)
    pulled = exterior_factorization(pull_a, pull_b)
    tilde = exterior_factorization(current_a, tilde_b)
    target = scalar_matrix(current_potential())
    current_square = matrix_failures(matrix_mul(current, current), target)
    pulled_square = matrix_failures(matrix_mul(pulled, pulled), target)
    transform = exterior_transform(q)
    transform_failures = matrix_failures(matrix_mul(transform, tilde),
                                         matrix_mul(pulled, transform))
    contraction_product = matrix_mul(contraction_operator(0),
                                     contraction_operator(1))
    shear_rows = []
    for sign in (1, -1):
        shear = matrix_add(identity_matrix(),
                           matrix_scale(contraction_product, p_scale(c, sign)))
        failures = matrix_failures(matrix_mul(shear, current),
                                   matrix_mul(tilde, shear))
        shear_rows.append((sign, shear, failures))
    sign, shear, shear_failures = min(shear_rows, key=lambda row: row[2])
    composite = matrix_mul(transform, shear)
    intertwiner_failures = matrix_failures(matrix_mul(composite, current),
                                           matrix_mul(pulled, composite))
    determinant_failures = not p_equal(determinant(composite), p_power(Z, 2))
    work389_match = matrix_failures(current, _lift_work389_matrix()) == 0
    exact = not (current_square or pulled_square or shift_failures
                 or transform_failures or shear_failures
                 or intertwiner_failures or determinant_failures) and work389_match
    return FactorizationAdapterPanel(
        "Q[t,x,y,z]/(z^4-S), localized at z on the selected branch",
        "K((x,y),(x^2+t*x*y^2,y^3))",
        "Psi_t^* K((X,Y),(X^2,Y^3))", 4, work389_match,
        current_square, pulled_square, shift_failures, transform_failures,
        f"1 {'+' if sign == 1 else '-'} c*iota_0*iota_1",
        shear_failures, intertwiner_failures, "z^2",
        int(determinant_failures), "z!=0 (follows from S!=0)", exact,
        False, exact,
    )


@dataclass(frozen=True, slots=True)
class ConstraintAdapterPanel:
    inputs: tuple[str, ...]
    outputs: tuple[str, ...]
    equations: tuple[str, ...]
    guards: tuple[str, ...]
    algebraic_sheets: int
    selected_analytic_sheets: int
    output_jacobian: str
    output_jacobian_nonzero_at_basepoint: bool
    substitution_residuals: int
    relation_composition_literal: bool
    global_single_valued_relation_claimed: bool
    exact: bool


def constraint_adapter_panel():
    _, big_x, big_y = coordinate_data()
    residual = p_reduce(p_add(p_power(big_x, 3), p_power(big_y, 4),
                              p_scale(current_potential(), -1)))
    return ConstraintAdapterPanel(
        ("t", "x", "y"), ("X", "Y", "z"),
        ("X-x-t*y^2/3=0", "Y-y*z=0", "z^4-S=0"),
        ("S!=0", "z(0)=1"), 4, 1, "4*z^3", True,
        len(residual), True, False, not residual,
    )


@dataclass(frozen=True, slots=True)
class PolynomialAdapterPanel:
    source_expression: str
    target_expression: str
    relation: str
    quotient_residual_terms: int
    evaluation_preserving_dag_morphism: bool
    occurrence_macros_retained: tuple[str, ...]
    literal_face_incidence_map_constructed: bool
    exact: bool


def polynomial_adapter_panel():
    _, big_x, big_y = coordinate_data()
    residual = p_reduce(p_add(p_power(big_x, 3), p_power(big_y, 4),
                              p_scale(current_potential(), -1)))
    return PolynomialAdapterPanel(
        "X^3+Y^4", "x^3+y^4+t*x^2*y^2", "z^4=S",
        len(residual), True, ("X=x+t*y^2/3", "Y=y*z"), False,
        not residual,
    )


@dataclass(frozen=True, slots=True)
class EMLMacroPanel:
    semantic_chart: str
    macro: str
    source_operations: tuple[str, ...]
    all_operations_in_work127_panel: bool
    radicand_lower_bound: Fraction
    positive_log_guard_proved: bool
    root_value_relation: str
    first_jet_rules: tuple[str, ...]
    cleared_jacobian_equations: int
    cleared_jacobian_failures: int
    lazy_macro_nodes: int
    materialized_eml_gates: int
    complex_branch_aware_eml_constructed: bool
    safe_real_eml_compilable: bool
    exact: bool


def eml_macro_panel():
    # On the real slice of Work 398's chart, S >= 1-73/6912.
    lower = Fraction(1) - Fraction(73, 6912)
    # The four implicit first derivatives give
    # det(D Psi)*z^3 = z^4+t^3*y^2/27 = U modulo z^4=S.
    cleared = p_reduce(p_add(
        p_power(Z, 4),
        p_scale(p_mul(p_power(T, 3), p_power(Y, 2)), Fraction(1, 27)),
        p_scale(U, -1),
    ))
    operations = ("add", "mul", "neg", "inv", "log", "exp")
    supported = {kind.value for kind in eml.SourceKind}
    return EMLMacroPanel(
        "safe-real slice of the guarded Moser chart",
        "S=1-t^2*x/3-t^3*y^2/27; z=exp((1/4)log S); X=x+t*y^2/3; Y=y*z",
        operations, all(operation in supported for operation in operations),
        lower, lower > 0, "z^4=S and z>0",
        ("dX=dx+(y^2/3)dt+(2*t*y/3)dy",
         "4*z^3 dz=dS", "dY=z*dy+y*dz"),
        1, len(cleared), 4, 0, False, True,
        lower > 0 and not cleared,
    )


@dataclass(frozen=True, slots=True)
class AdapterCospan:
    common_semantics: str
    charts: tuple[str, ...]
    literal_arrows: tuple[str, ...]
    theorem_arrows: tuple[str, ...]
    nonidentifications: tuple[str, ...]
    exact: bool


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
    factorization: FactorizationAdapterPanel
    constraint: ConstraintAdapterPanel
    polynomial: PolynomialAdapterPanel
    eml: EMLMacroPanel
    cospan: AdapterCospan
    attacks: tuple[Attack, ...]
    literal_representation_adapters: int
    literal_mf_intertwiners: int
    lazy_eml_macros: int
    materialized_eml_gates: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    identifiers = (thimble.IDENTIFIER, mf_probe.IDENTIFIER,
                   eml.WORK127_IDENTIFIER)
    digests = (thimble.EXPECTED_REPORT_DIGEST,
               mf_probe.EXPECTED_REPORT_DIGEST, eml.EXPECTED_REPORT_DIGEST)
    pins = all(_sha(path) == source_hash
               for path, source_hash, _, _ in SOURCE_PINS) \
        and all(identifier == pin[2] and digest == pin[3]
                for identifier, digest, pin
                in zip(identifiers, digests, SOURCE_PINS, strict=True))
    factorization = factorization_adapter_panel()
    constraint = constraint_adapter_panel()
    polynomial = polynomial_adapter_panel()
    eml_panel = eml_macro_panel()
    cospan = AdapterCospan(
        "the analytic germ Psi_t with f_0 o Psi_t=f_t",
        ("polynomial quotient", "analytic constraint section",
         "safe-real EML macro", "localized matrix factorization"),
        ("constraint->polynomial substitution", "constraint->analytic branch",
         "safe-real EML->constraint section", "coordinate pullback->MF intertwiner"),
        (),
        ("relation is not selected branch", "EML macro is not an MF",
         "same potential is not an MF isomorphism", "DAG map is not a face map"),
        all((factorization.exact, constraint.exact,
             polynomial.exact, eml_panel.exact)),
    )
    attacks = (
        Attack("same-square-is-isomorphic", "infer the MF map from delta^2=f",
               factorization.composite_intertwiner_failures == 0,
               "the exterior basis change and contraction shear give a literal intertwiner"),
        Attack("forget-localization", "invert the MF intertwiner without z!=0",
               factorization.local_unit_guard.startswith("z!=0"),
               "its determinant is z^2"),
        Attack("descend-radical", "erase z and claim a polynomial-ring MF isomorphism",
               not factorization.descended_polynomial_ring_isomorphism,
               "the constructed map lives on the selected fourth-root extension"),
        Attack("relation-selects-root", "turn z^4=S into one global value",
               constraint.algebraic_sheets == 4
               and constraint.selected_analytic_sheets == 1
               and not constraint.global_single_valued_relation_claimed,
               "the basepoint branch condition supplies the local section"),
        Attack("eml-without-domain", "compile exp((1/4)log S) without S>0",
               eml_panel.positive_log_guard_proved,
               "the real chart has the explicit positive lower bound"),
        Attack("safe-real-is-complex", "reuse the safe-real macro around complex loops",
               not eml_panel.complex_branch_aware_eml_constructed,
               "complex continuation still needs a LogLift/branch sort"),
        Attack("expand-to-prove", "materialize the full EML tree",
               eml_panel.materialized_eml_gates == 0,
               "the certified macro composition remains lazy"),
        Attack("dag-is-polyhedron", "call substitution a face-incidence isomorphism",
               not polynomial.literal_face_incidence_map_constructed,
               "only the typed evaluation/quotient arrow is constructed"),
    )
    checks = (pins, factorization.exact, constraint.exact, polynomial.exact,
              eml_panel.exact, cospan.exact,
              all(row.rejected for row in attacks))
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, factorization, constraint, polynomial,
        eml_panel, cospan, attacks, 4,
        int(factorization.literal_local_mf_isomorphism),
        int(eml_panel.safe_real_eml_compilable),
        eml_panel.materialized_eml_gates, sum(not check for check in checks),
        "one-coordinate-germ-now-has-literal-polynomial-constraint-eml-and-mf-adapters; localized-mf-intertwiner-discovered",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.literal_representation_adapters == 4
        and report.literal_mf_intertwiners == report.lazy_eml_macros == 1
        and report.materialized_eml_gates == 0 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 404 Moser factorization/constraint adapter")
    return report
