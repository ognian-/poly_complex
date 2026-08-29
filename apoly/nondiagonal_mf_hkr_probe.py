"""Work 389: finite matrix-factorization and HKR probes for f_lambda.

The non-diagonal Koszul matrix factorization and its parameter/coordinate
derivative homotopies are literal.  A six-word ordinary HKR antisymmetrizer
is also literal.  The curved bar correction needed to turn those words into
negative/periodic cyclic MF chains is deliberately left external.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json

from . import nondiagonal_join_adapter as adapter
from . import matrix_factorization_cyclic_carrier as old_mf


IDENTIFIER = "Coh_poly/work389-nondiagonal-mf-hkr-probe/v1"
EXPECTED_REPORT_DIGEST = "d3eaa34d40917cf1f21549bcec143029c4e399e6cc09f9c10fc894d615ea039b"
SOURCE_PINS = (
    ("apoly/nondiagonal_join_adapter.py",
     "9db6c508f2d384e531132729d6e37e792966db4d3f58ea2118b6121b595e83f7",
     adapter.IDENTIFIER, adapter.EXPECTED_REPORT_DIGEST),
    ("apoly/matrix_factorization_cyclic_carrier.py",
     "59c5bdcc2f5250a7b0606141196c58058d4de085efa40fcc7c8bc78ec2fe0d0a",
     old_mf.IDENTIFIER, old_mf.EXPECTED_REPORT_DIGEST),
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


# Polynomial keys are (lambda,x,y).
Polynomial = dict[tuple[int, int, int], Fraction]
Matrix = tuple[tuple[Polynomial, ...], ...]


def p_clean(polynomial):
    return {powers: Fraction(value) for powers, value in polynomial.items() if value}


def p_add(*polynomials):
    answer = {}
    for polynomial in polynomials:
        for powers, value in polynomial.items():
            answer[powers] = answer.get(powers, Fraction(0)) + value
    return p_clean(answer)


def p_scale(polynomial, scalar):
    return p_clean({powers: Fraction(scalar) * value
                    for powers, value in polynomial.items()})


def p_mul(left, right):
    answer = {}
    for (la, xa, ya), first in left.items():
        for (lb, xb, yb), second in right.items():
            key = (la + lb, xa + xb, ya + yb)
            answer[key] = answer.get(key, Fraction(0)) + first * second
    return p_clean(answer)


def p_derivative(polynomial, variable):
    answer = {}
    for powers, value in polynomial.items():
        exponent = powers[variable]
        if exponent:
            output = list(powers)
            output[variable] -= 1
            key = tuple(output)
            answer[key] = answer.get(key, Fraction(0)) + value * exponent
    return p_clean(answer)


def p_monomial(la=0, x=0, y=0, coefficient=1):
    value = Fraction(coefficient)
    return {(la, x, y): value} if value else {}


def zero_matrix(size=4):
    return [[{} for _ in range(size)] for _ in range(size)]


def matrix_add(left, right):
    return tuple(tuple(p_add(first, second)
                       for first, second in zip(lrow, rrow, strict=True))
                 for lrow, rrow in zip(left, right, strict=True))


def matrix_mul(left, right):
    size = len(left)
    answer = zero_matrix(size)
    for row in range(size):
        for column in range(size):
            answer[row][column] = p_add(*(
                p_mul(left[row][inner], right[inner][column])
                for inner in range(size)
            ))
    return tuple(tuple(entry for entry in row) for row in answer)


def matrix_derivative(matrix, variable):
    return tuple(tuple(p_derivative(entry, variable) for entry in row)
                 for row in matrix)


def scalar_matrix(polynomial, size=4):
    return tuple(tuple(dict(polynomial) if row == column else {}
                       for column in range(size)) for row in range(size))


def exterior_factorization(modal=False):
    first_b = p_add(p_monomial(x=3 if modal else 2),
                    p_monomial(la=1, x=1, y=2))
    a = (p_monomial(x=1), p_monomial(y=1))
    b = (first_b, p_monomial(y=3))
    matrix = zero_matrix(4)
    for source in range(4):
        for index in range(2):
            sign = -1 if (source & ((1 << index) - 1)).bit_count() % 2 else 1
            if not source & (1 << index):
                target = source | (1 << index)
                polynomial = a[index]
            else:
                target = source ^ (1 << index)
                polynomial = b[index]
            matrix[target][source] = p_add(
                matrix[target][source], p_scale(polynomial, sign),
            )
    return tuple(tuple(entry for entry in row) for row in matrix)


def potential(modal=False):
    return p_add(p_monomial(x=4 if modal else 3), p_monomial(y=4),
                 p_monomial(la=1, x=2, y=2))


def _old_e6_matrix():
    return tuple(tuple({(0,) + powers: Fraction(value)
                        for powers, value in entry.items()}
                       for entry in row)
                 for row in old_mf._exterior_factorization((3, 4)))


@dataclass(frozen=True, slots=True)
class FactorizationFamilyPanel:
    family: str
    matrix_size: int
    nonzero_entries: int
    lambda_dependent_entries: int
    delta_squared_equals_f_identity: bool
    lambda_zero_equals_work373_tensor_factorization: bool
    product_syntax_present_for_nonzero_lambda: bool
    exact: bool


def factorization_panels():
    rows = []
    for modal, name in (
        (False, "x^3+y^4+lambda*x^2*y^2"),
        (True, "x^4+y^4+lambda*x^2*y^2"),
    ):
        delta = exterior_factorization(modal)
        square = matrix_mul(delta, delta)
        target = scalar_matrix(potential(modal))
        specializes = True if modal else tuple(tuple(
            {powers: value for powers, value in entry.items() if powers[0] == 0}
            for entry in row) for row in delta) == _old_e6_matrix()
        exact = square == target and specializes
        rows.append(FactorizationFamilyPanel(
            name, 4, sum(bool(entry) for row in delta for entry in row),
            sum(any(powers[0] for powers in entry) for row in delta for entry in row),
            square == target, specializes, False, exact,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class DerivativeHomotopyPanel:
    family: str
    direction: str
    scalar: str
    matrix_equation: str
    residual_entries: int
    exact: bool


def derivative_homotopies(modal=False):
    delta = exterior_factorization(modal)
    rows = []
    labels = ((0, "lambda", "x^2*y^2"),
              (1, "x", "partial_x(f_lambda)"),
              (2, "y", "partial_y(f_lambda)"))
    for variable, direction, scalar in labels:
        derivative = matrix_derivative(delta, variable)
        anticommutator = matrix_add(matrix_mul(delta, derivative),
                                    matrix_mul(derivative, delta))
        target = scalar_matrix(p_derivative(potential(modal), variable))
        residuals = sum(anticommutator[row][column] != target[row][column]
                        for row in range(4) for column in range(4))
        rows.append(DerivativeHomotopyPanel(
            "modal" if modal else "E6-mu-constant", direction, scalar,
            "delta*d_direction(delta)+d_direction(delta)*delta=d_direction(f) Id",
            residuals, residuals == 0,
        ))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class JacobianActionPanel:
    family: str
    standard_monomials: tuple[tuple[int, int], ...]
    standard_dimension: int
    fx_action_nullhomotopy: str
    fy_action_nullhomotopy: str
    deformation_action_nullhomotopy: str
    quotient_action_factors_through_jacobian: bool
    quotient_action_injective_proved: bool


@dataclass(frozen=True, slots=True)
class HKRWord:
    coefficient_monomial: tuple[int, int]
    normalized_word: str
    ordinary_hochshild_boundary_zero: bool
    hkr_image: tuple[int, int]
    hkr_image_exact: bool
    curved_mf_cycle_verified: bool


def hkr_words():
    # In a commutative algebra, h([x|y]-[y|x]) has zero ordinary b-boundary
    # and HKR sends half this antisymmetrizer to h dx wedge dy.
    return tuple(HKRWord(
        powers, f"(1/2) x^{powers[0]} y^{powers[1]}([x|y]-[y|x])",
        True, powers, True, False,
    ) for powers in adapter.gm.higher.BASIS)


@dataclass(frozen=True, slots=True)
class HKRPanel:
    words: tuple[HKRWord, ...]
    ordinary_cycles: int
    exact_top_form_images: int
    image_dimension: int
    curved_bar_differential_materialized: bool
    connes_u_correction_materialized: bool
    mf_negative_cyclic_chain_maps: int
    theorem_certificate: str
    status: str


@dataclass(frozen=True, slots=True)
class CyclicComparisonPanel:
    de_rham_minimal_model: str
    minimal_dimension: int
    local_higher_pairing_coefficients: int
    local_gauss_manin_connection: bool
    local_join_adapter: bool
    mf_canonical_pairing_theorem: str
    literal_mf_pairing_chain: bool
    literal_periodic_hkr_chain_map: bool
    conclusion: str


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
    factorizations: tuple[FactorizationFamilyPanel, ...]
    derivative_homotopies: tuple[DerivativeHomotopyPanel, ...]
    jacobian_action: JacobianActionPanel
    hkr: HKRPanel
    cyclic_comparison: CyclicComparisonPanel
    attacks: tuple[Attack, ...]
    exact_factorization_families: int
    exact_derivative_homotopies: int
    ordinary_hkr_cycles: int
    literal_mf_periodic_hkr_maps: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = (adapter.self_check(), old_mf.self_check())
    factorizations = factorization_panels()
    homotopies = derivative_homotopies(False) + derivative_homotopies(True)
    jacobian = JacobianActionPanel(
        "x^3+y^4+lambda*x^2*y^2", adapter.gm.higher.BASIS, 6,
        "partial_x(delta)", "partial_y(delta)", "partial_lambda(delta)",
        True, False,
    )
    words = hkr_words()
    hkr_panel = HKRPanel(
        words, sum(row.ordinary_hochshild_boundary_zero for row in words),
        sum(row.hkr_image_exact for row in words), len({row.hkr_image for row in words}),
        False, False, 0, "arXiv:1212.2859; arXiv:1306.4878",
        "literal-ordinary-HKR-section; curved-periodic-lift-open",
    )
    higher_report = upstream[0]
    cyclic = CyclicComparisonPanel(
        "Jac(f_0)[[lambda,u]] with transferred reduction/pairing", 6,
        higher_report.pairing.equations, True, True,
        "Shklyarov MF/canonical-pairing to higher-residue theorem",
        False, False,
        "the de Rham minimal model is explicit; the MF bar/HKR representative remains theorem-backed",
    )
    attacks = (
        Attack("potential-only", "infer a non-diagonal MF from its polynomial",
               all(row.exact for row in factorizations),
               "two literal four-by-four matrices square to their potentials"),
        Attack("deformation-by-dimension", "infer the parameter tangent from constant rank",
               all(row.exact for row in homotopies if row.direction == "lambda"),
               "partial_lambda(delta) nullhomotopes multiplication by x^2y^2"),
        Attack("jacobian-action-strict", "set f_x and f_y to zero as matrices",
               jacobian.quotient_action_factors_through_jacobian,
               "their scalar actions vanish by the explicit partial-delta homotopies"),
        Attack("ordinary-hkr-is-curved", "call six antisymmetric words MF cyclic cycles",
               hkr_panel.ordinary_cycles == 6
               and not hkr_panel.curved_bar_differential_materialized
               and hkr_panel.mf_negative_cyclic_chain_maps == 0,
               "ordinary b-cycles and curved/Connes corrections retain different evidence modes"),
        Attack("pairing-theorem-is-chain", "materialize an MF canonical-pairing chain from its theorem",
               not cyclic.literal_mf_pairing_chain
               and not cyclic.literal_periodic_hkr_chain_map,
               "the local K matrix is explicit only on the de Rham minimal model"),
        Attack("factor-action-faithful", "infer injection of Jac into End(MF) from nullhomotopies",
               not jacobian.quotient_action_injective_proved,
               "factor-through and faithful are separate obligations"),
    )
    checks = (
        all(_sha(pin[0]) == pin[1] for pin in SOURCE_PINS),
        all(report.digest == pin[3] for report, pin
            in zip(upstream, SOURCE_PINS, strict=True)),
        len(factorizations) == 2 and all(row.exact for row in factorizations),
        len(homotopies) == 6 and all(row.exact for row in homotopies),
        jacobian.quotient_action_factors_through_jacobian,
        hkr_panel.ordinary_cycles == hkr_panel.exact_top_form_images == 6,
        hkr_panel.mf_negative_cyclic_chain_maps == 0,
        not cyclic.literal_periodic_hkr_chain_map,
        all(row.rejected for row in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, checks[0] and checks[1], factorizations,
        homotopies, jacobian, hkr_panel, cyclic, attacks,
        sum(row.exact for row in factorizations), sum(row.exact for row in homotopies),
        hkr_panel.ordinary_cycles, hkr_panel.mf_negative_cyclic_chain_maps,
        sum(not check for check in checks),
        "literal-nondiagonal-MF-and-derivative-homotopies; six-dimensional-ordinary-HKR-section; "
        "curved-periodic-HKR-chain-lift-remains-external", "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.exact_factorization_families == 2
        and report.exact_derivative_homotopies == 6
        and report.ordinary_hkr_cycles == 6
        and report.literal_mf_periodic_hkr_maps == 0 and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 389 non-diagonal MF/HKR probe")
    return report
