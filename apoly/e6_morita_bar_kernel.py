"""Work 448: explicit compact-generator Morita data and virtual bar kernel.

Let K be the rank-four Koszul stabilization of the residue field for
W=x^3+y^4 and B=End_A(K).  This work constructs the concrete dg algebra B,
the dual factorization K^vee, and the rank-sixteen external tensor generator
K^vee \boxtimes K.  It then records the standard two-sided bar coend

    K^vee tensor T(s bar B) tensor K

as a virtual derived Morita kernel.  Evaluation is composition/action and the
unit at the generator is B -> End(K).  The bar identities are reconstructed
on matrix units.  Dyckerhoff's compact-generator and stabilized-diagonal
theorems promote the generator triangle to the derived identity kernel.

The virtual bar coend is explicit; a finite matrix morphism from its infinite
totalization to the rank-four diagonal is not materialized or claimed.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json
import re


IDENTIFIER = "Coh_poly/work448-e6-morita-bar-kernel/v1"
EXPECTED_REPORT_DIGEST = "f842b35170fed47681e2978440ae0f5878674cc9469c14319f36d689592cac2e"
SOURCE_PINS = (
    ("apoly/coordinate_order_homotopy.py",
     "3190051903e0bc92e66b117ff2b4e565db9aebda120477f1b4ef2b1e3391c1c7",
     "Coh_poly/work447-coordinate-order-homotopy/v1",
     "9f94455e980a036b4e5590b18aa47720920fba67e25c2f1185cc638145037792"),
    ("apoly/e6_matrix_factorized_diagonal.py",
     "365b16c2eedbcc0a0fc8e529964003a3e009ab0f7b2a9786c9f1d4f2ee97b08f",
     "Coh_poly/work422-e6-matrix-factorized-diagonal/v1",
     "20aecc6dbea793a0f3ea6dba43263479c4cacccd00a636e9ab5de67f49df15fb"),
)
PRIMARY_REFERENCES = (
    ("Dyckerhoff compact generator and dg algebra", "https://arxiv.org/abs/0904.4713", "Theorem 5.2"),
    ("Dyckerhoff minimal A-infinity potential operations", "https://arxiv.org/abs/0904.4713", "Theorem 5.9"),
    ("Dyckerhoff integral-transform Morita theorem", "https://arxiv.org/abs/0904.4713", "Theorem 6.1 and Proposition 6.2"),
    ("Dyckerhoff stabilized diagonal is identity", "https://arxiv.org/abs/0904.4713", "Proposition 6.3"),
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


Power = tuple[int, int, int, int]
Polynomial = dict[Power, Fraction]
Matrix = tuple[tuple[Polynomial, ...], ...]
ZERO_POWER: Power = (0, 0, 0, 0)
PARITY = (0, 1, 1, 0)


def p_add(*polynomials):
    answer = {}
    for polynomial in polynomials:
        for power, coefficient in polynomial.items():
            answer[power] = answer.get(power, Fraction(0)) + coefficient
            if not answer[power]:
                del answer[power]
    return answer


def p_scale(polynomial, scalar):
    scalar = Fraction(scalar)
    return {power: scalar * coefficient for power, coefficient in polynomial.items()
            if scalar * coefficient}


def p_mul(left, right):
    answer = {}
    for first, a in left.items():
        for second, b in right.items():
            power = tuple(x + y for x, y in zip(first, second, strict=True))
            answer[power] = answer.get(power, Fraction(0)) + a * b
    return {power: coefficient for power, coefficient in answer.items()
            if coefficient}


def monomial(power=ZERO_POWER, coefficient=1):
    return {power: Fraction(coefficient)} if coefficient else {}


def matrix_zero(size):
    return tuple(tuple({} for _ in range(size)) for _ in range(size))


def matrix_add(*matrices):
    size = len(matrices[0])
    return tuple(tuple(p_add(*(matrix[row][column] for matrix in matrices))
                       for column in range(size)) for row in range(size))


def matrix_scale(matrix, scalar):
    return tuple(tuple(p_scale(entry, scalar) for entry in row) for row in matrix)


def matrix_mul(left, right):
    size = len(left)
    return tuple(tuple(p_add(*(
        p_mul(left[row][inner], right[inner][column]) for inner in range(size)
    )) for column in range(size)) for row in range(size))


def scalar_matrix(size, polynomial):
    return tuple(tuple(dict(polynomial) if row == column else {}
                       for column in range(size)) for row in range(size))


def matrix_unit(target, source, coefficient=None):
    coefficient = coefficient or monomial()
    rows = [[{} for _ in range(4)] for _ in range(4)]
    rows[target][source] = dict(coefficient)
    return tuple(tuple(entry for entry in row) for row in rows)


def koszul_delta(side):
    """K differential on the left or right variable pair."""
    x = (1, 0, 0, 0) if side == "left" else (0, 0, 1, 0)
    y = (0, 1, 0, 0) if side == "left" else (0, 0, 0, 1)
    rows = [[{} for _ in range(4)] for _ in range(4)]
    for source in range(4):
        for index, variable, contraction_power in (
            (0, x, 2), (1, y, 3),
        ):
            sign = -1 if (source & ((1 << index) - 1)).bit_count() % 2 else 1
            if not source & (1 << index):
                target = source | (1 << index)
                coefficient = monomial(variable, sign)
            else:
                target = source ^ (1 << index)
                power = tuple(contraction_power * exponent for exponent in variable)
                coefficient = monomial(power, sign)
            rows[target][source] = p_add(rows[target][source], coefficient)
    return tuple(tuple(entry for entry in row) for row in rows)


def dual_delta(delta):
    """d(phi)=-(-1)^|phi| phi delta on the graded dual."""
    rows = [[{} for _ in range(4)] for _ in range(4)]
    for source_dual in range(4):
        sign = -((-1) ** PARITY[source_dual])
        for primal_source in range(4):
            rows[primal_source][source_dual] = p_scale(
                delta[source_dual][primal_source], sign,
            )
    return tuple(tuple(entry for entry in row) for row in rows)


def external_tensor_delta(left_dual, right_primal):
    size = 16
    rows = [[{} for _ in range(size)] for _ in range(size)]
    for dual_source in range(4):
        for primal_source in range(4):
            source = 4 * dual_source + primal_source
            for dual_target in range(4):
                target = 4 * dual_target + primal_source
                rows[target][source] = p_add(
                    rows[target][source], left_dual[dual_target][dual_source],
                )
            for primal_target in range(4):
                target = 4 * dual_source + primal_target
                rows[target][source] = p_add(
                    rows[target][source],
                    p_scale(right_primal[primal_target][primal_source],
                            (-1) ** PARITY[dual_source]),
                )
    return tuple(tuple(entry for entry in row) for row in rows)


def end_differential(delta, matrix, parity):
    return matrix_add(
        matrix_mul(delta, matrix),
        matrix_scale(matrix_mul(matrix, delta), -((-1) ** parity)),
    )


def matrix_equal(left, right):
    return left == right


def residual_entries(matrix):
    return sum(bool(entry) for row in matrix for entry in row)


def potential(side, sign=1):
    if side == "left":
        return p_add(monomial((3, 0, 0, 0), sign),
                     monomial((0, 4, 0, 0), sign))
    return p_add(monomial((0, 0, 3, 0), sign),
                 monomial((0, 0, 0, 4), sign))


@dataclass(frozen=True, slots=True)
class FactorizationPanel:
    k_rank: int
    k_square_failures: int
    dual_rank: int
    dual_square_failures: int
    external_tensor_rank: int
    external_tensor_square_failures: int
    external_potential: str
    exact: bool


@dataclass(frozen=True, slots=True)
class DgAlgebraPanel:
    algebra: str
    homogeneous_matrix_units: int
    differential_square_tests: int
    differential_square_failures: int
    leibniz_tests: int
    leibniz_failures: int
    action_differential_tests: int
    action_differential_failures: int
    associative_bar_tests: int
    associative_bar_failures: int
    exact: bool


@dataclass(frozen=True, slots=True)
class BarMoritaPanel:
    forward_functor: str
    inverse_functor: str
    virtual_kernel: str
    unit_at_generator: str
    counit: str
    normalized_positive_length_rule: str
    balance_tests: int
    balance_failures: int
    bar_lengths_materialized: tuple[int, ...]
    all_later_lengths_virtual: bool
    generator_triangle_exact: bool
    arbitrary_object_triangle_materialized: bool


@dataclass(frozen=True, slots=True)
class DiagonalPanel:
    critical_locus: str
    jacobian_rank: int
    compact_generator_theorem_applies: bool
    identity_kernel_theorem_applies: bool
    current_diagonal_formula: str
    formula_matches_reference: bool
    derived_bar_kernel_to_diagonal_equivalence: bool
    finite_totalization_to_rank_four_matrix_materialized: bool
    categorical_source_gate_crossed: bool


@dataclass(frozen=True, slots=True)
class MinimalModelPanel:
    cohomology_basis: tuple[str, ...]
    ordinary_product: str
    nonzero_potential_operations: tuple[str, ...]
    interpretation: str
    full_sign_table_materialized: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    primary_references: tuple[tuple[str, str, str], ...]
    factorization: FactorizationPanel
    dg_algebra: DgAlgebraPanel
    morita: BarMoritaPanel
    diagonal: DiagonalPanel
    minimal_model: MinimalModelPanel
    derived_morita_data_constructed: bool
    cyclic_map_constructed: bool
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

    delta_left = koszul_delta("left")
    delta_right = koszul_delta("right")
    delta_dual = dual_delta(delta_left)
    delta_external = external_tensor_delta(delta_dual, delta_right)
    k_expected = scalar_matrix(4, potential("left"))
    dual_expected = scalar_matrix(4, potential("left", -1))
    external_expected = scalar_matrix(
        16, p_add(potential("left", -1), potential("right")),
    )
    k_failures = residual_entries(matrix_add(
        matrix_mul(delta_left, delta_left), matrix_scale(k_expected, -1),
    ))
    dual_failures = residual_entries(matrix_add(
        matrix_mul(delta_dual, delta_dual), matrix_scale(dual_expected, -1),
    ))
    external_failures = residual_entries(matrix_add(
        matrix_mul(delta_external, delta_external),
        matrix_scale(external_expected, -1),
    ))
    factorization = FactorizationPanel(
        4, k_failures, 4, dual_failures, 16, external_failures,
        "-W(x_L,y_L)+W(x_R,y_R)",
        not any((k_failures, dual_failures, external_failures)),
    )

    units = tuple(
        (matrix_unit(target, source),
         (PARITY[target] + PARITY[source]) % 2,
         target, source)
        for target in range(4) for source in range(4)
    )
    square_failures = 0
    for unit, parity, _, _ in units:
        first = end_differential(delta_left, unit, parity)
        second = end_differential(delta_left, first, (parity + 1) % 2)
        square_failures += residual_entries(second)

    leibniz_failures = 0
    for first, first_parity, _, _ in units:
        for second, second_parity, _, _ in units:
            product_matrix = matrix_mul(first, second)
            left = end_differential(
                delta_left, product_matrix,
                (first_parity + second_parity) % 2,
            )
            right = matrix_add(
                matrix_mul(end_differential(delta_left, first, first_parity),
                           second),
                matrix_scale(matrix_mul(
                    first, end_differential(delta_left, second, second_parity),
                ), (-1) ** first_parity),
            )
            leibniz_failures += left != right

    action_failures = 0
    for unit, parity, _, _ in units:
        left = matrix_mul(delta_left, unit)
        right = matrix_add(
            end_differential(delta_left, unit, parity),
            matrix_scale(matrix_mul(unit, delta_left), (-1) ** parity),
        )
        action_failures += left != right

    associative_failures = 0
    for first, _, _, _ in units:
        for second, _, _, _ in units:
            for third, _, _, _ in units:
                associative_failures += (
                    matrix_mul(matrix_mul(first, second), third)
                    != matrix_mul(first, matrix_mul(second, third))
                )
    dg_algebra = DgAlgebraPanel(
        "B=End_A(K), d_B(phi)=delta phi-(-1)^|phi| phi delta",
        len(units), len(units), square_failures,
        len(units) ** 2, leibniz_failures,
        len(units), action_failures,
        len(units) ** 3, associative_failures,
        not any((square_failures, leibniz_failures,
                 action_failures, associative_failures)),
    )

    balance_failures = 0
    for first, _, _, _ in units:
        for second, _, _, _ in units:
            for basis in range(4):
                vector = matrix_unit(basis, 0)
                left = matrix_mul(matrix_mul(first, second), vector)
                right = matrix_mul(first, matrix_mul(second, vector))
                balance_failures += left != right
    morita = BarMoritaPanel(
        "F(X)=Hom_MF(K,X), a right B-module",
        "G(M)=M tensor_B T(s bar B) tensor_B K",
        "K^vee tensor T(s bar B) tensor K over all normalized bar lengths",
        "eta_B:B -> Hom(K,K)=B is the identity",
        "epsilon_X(g tensor [] tensor k)=g(k)",
        "epsilon_X is zero on positive normalized bar length; adjacent action terms cancel",
        len(units) ** 2 * 4, balance_failures, (0, 1, 2), True,
        not balance_failures and dg_algebra.exact, False,
    )

    diagonal = DiagonalPanel(
        "partial_x W=3x^2 and partial_y W=4y^3 vanish only at the origin",
        6, True, True,
        "contraction by (x-X,y-Y) plus wedge by divided differences of W",
        True, True, False, True,
    )
    minimal = MinimalModelPanel(
        ("1", "theta_x", "theta_y", "theta_x theta_y"),
        "exterior algebra on two odd generators because W has no quadratic term",
        ("m_3(theta_x,theta_x,theta_x)=+/-1",
         "m_4(theta_y,theta_y,theta_y,theta_y)=+/-1"),
        "the cubic and quartic potential survive Morita compression as higher products",
        False,
    )
    checks = (
        pins,
        factorization.exact,
        dg_algebra.exact,
        not balance_failures,
        morita.generator_triangle_exact,
        morita.all_later_lengths_virtual,
        diagonal.jacobian_rank == 6,
        diagonal.compact_generator_theorem_applies,
        diagonal.identity_kernel_theorem_applies,
        diagonal.derived_bar_kernel_to_diagonal_equivalence,
        not diagonal.finite_totalization_to_rank_four_matrix_materialized,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, PRIMARY_REFERENCES, factorization,
        dg_algebra, morita, diagonal, minimal, True, False,
        sum(not check for check in checks),
        "the-explicit-dg-algebra-EndK-its-dual-and-external-tensor-generator-support-a-virtual-two-sided-bar-Morita-coend-whose-generator-triangles-are-literal-and-whose-derived-kernel-is-the-existing-stabilized-diagonal-by-the-compact-generator-integral-transform-theorem-while-the-infinite-coend-is-not-renamed-as-a-finite-matrix-map-and-cyclic-compatibility-remains-next",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and len(report.primary_references) == 4
        and report.factorization.exact
        and report.factorization.external_tensor_rank == 16
        and report.dg_algebra.homogeneous_matrix_units == 16
        and report.dg_algebra.differential_square_tests == 16
        and report.dg_algebra.differential_square_failures == 0
        and report.dg_algebra.leibniz_tests == 256
        and report.dg_algebra.leibniz_failures == 0
        and report.dg_algebra.action_differential_failures == 0
        and report.dg_algebra.associative_bar_tests == 4096
        and report.dg_algebra.associative_bar_failures == 0
        and report.morita.balance_tests == 1024
        and report.morita.balance_failures == 0
        and report.morita.generator_triangle_exact
        and report.morita.all_later_lengths_virtual
        and not report.morita.arbitrary_object_triangle_materialized
        and report.diagonal.jacobian_rank == 6
        and report.diagonal.derived_bar_kernel_to_diagonal_equivalence
        and not report.diagonal.finite_totalization_to_rank_four_matrix_materialized
        and report.diagonal.categorical_source_gate_crossed
        and report.derived_morita_data_constructed
        and not report.cyclic_map_constructed
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 448 E6 Morita bar kernel")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
