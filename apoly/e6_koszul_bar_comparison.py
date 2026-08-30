"""Work 432: an explicit uncurved Koszul--bar diagonal comparison.

For A=Q[x,y], the diagonal Koszul resolution includes into the normalized
two-sided bar resolution by antisymmetrization.  An ordered divided-difference
map retracts it.  A comparison homotopy is generated recursively from the
standard left bar contraction and is extended A^e-linearly from normalized
bar generators.

The implementation is standard-library exact arithmetic.  Its formulas work
for arbitrary monomial bars; the report exhausts a finite adversarial window.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from functools import lru_cache
from itertools import product
from pathlib import Path
import hashlib
import json
import re


IDENTIFIER = "Coh_poly/work432-e6-koszul-bar-comparison/v1"
EXPECTED_REPORT_DIGEST = "ac6da49371362043d37b89c4dcc661bd6e857a707dc29bce6b97b768c5f620d4"
SOURCE_PINS = (
    ("apoly/completed_diagonal_bridge_charter.py",
     "e402fd37fc92205a5305acb646982a4c97e46e71f90ce6bc692841f2f98f3e40",
     "Coh_poly/work431-completed-diagonal-bridge-charter/v1",
     "98e098f9b859605e8836958ba90d2620408d23834a93194d33b62bfba53b1718"),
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


Monomial = tuple[int, int]
AePower = tuple[int, int, int, int]
AePolynomial = dict[AePower, Fraction]
BarState = tuple[Monomial, tuple[Monomial, ...], Monomial]
BarChain = dict[BarState, Fraction]
KOne = tuple[AePolynomial, AePolynomial]
ONE: Monomial = (0, 0)
X: Monomial = (1, 0)
Y: Monomial = (0, 1)
AE_ONE: AePower = (0, 0, 0, 0)


def _madd(left: Monomial, right: Monomial) -> Monomial:
    return left[0] + right[0], left[1] + right[1]


def _ae_add_power(left: AePower, right: AePower) -> AePower:
    return tuple(a + b for a, b in zip(left, right, strict=True))


def _add_term(target, key, coefficient):
    coefficient = Fraction(coefficient)
    if coefficient:
        target[key] = target.get(key, Fraction(0)) + coefficient
        if not target[key]:
            del target[key]


def ae_add(*polynomials: AePolynomial) -> AePolynomial:
    answer = {}
    for polynomial in polynomials:
        for power, coefficient in polynomial.items():
            _add_term(answer, power, coefficient)
    return answer


def ae_scale(polynomial: AePolynomial, scalar) -> AePolynomial:
    return {power: Fraction(scalar) * coefficient
            for power, coefficient in polynomial.items()
            if Fraction(scalar) * coefficient}


def ae_mul(left: AePolynomial, right: AePolynomial) -> AePolynomial:
    answer = {}
    for first, a in left.items():
        for second, b in right.items():
            _add_term(answer, _ae_add_power(first, second), a * b)
    return answer


def ae_monomial(power: AePower = AE_ONE, coefficient=1) -> AePolynomial:
    return {power: Fraction(coefficient)} if coefficient else {}


LX = ae_monomial((1, 0, 0, 0))
LY = ae_monomial((0, 1, 0, 0))
RX = ae_monomial((0, 0, 1, 0))
RY = ae_monomial((0, 0, 0, 1))
DX = ae_add(LX, ae_scale(RX, -1))
DY = ae_add(LY, ae_scale(RY, -1))


def divided_difference(monomial: Monomial) -> KOne:
    """Ordered telescope: first x, then y.

    a(x,y)-a(X,Y)=(x-X)D_x(a)+(y-Y)D_y(a).
    """
    p, q = monomial
    dx = {(p - 1 - r, q, r, 0): Fraction(1) for r in range(p)}
    dy = {(0, q - 1 - s, p, s): Fraction(1) for s in range(q)}
    return dx, dy


def k1_add(*vectors: KOne) -> KOne:
    return ae_add(*(row[0] for row in vectors)), ae_add(*(row[1] for row in vectors))


def k1_scale(vector: KOne, scalar) -> KOne:
    return ae_scale(vector[0], scalar), ae_scale(vector[1], scalar)


def k1_action(left: Monomial, right: Monomial, vector: KOne) -> KOne:
    action = ae_monomial((left[0], left[1], right[0], right[1]))
    return ae_mul(action, vector[0]), ae_mul(action, vector[1])


def k1_boundary(vector: KOne) -> AePolynomial:
    return ae_add(ae_mul(DX, vector[0]), ae_mul(DY, vector[1]))


def k2_boundary(coefficient: AePolynomial) -> KOne:
    return ae_scale(ae_mul(DY, coefficient), -1), ae_mul(DX, coefficient)


def bar_add(*chains: BarChain) -> BarChain:
    answer = {}
    for chain in chains:
        for state, coefficient in chain.items():
            _add_term(answer, state, coefficient)
    return answer


def bar_scale(chain: BarChain, scalar) -> BarChain:
    return {state: Fraction(scalar) * coefficient
            for state, coefficient in chain.items()
            if Fraction(scalar) * coefficient}


def bar_boundary(chain: BarChain) -> BarChain:
    answer = {}
    for (left, bars, right), coefficient in chain.items():
        degree = len(bars)
        if not degree:
            continue
        _add_term(answer, (_madd(left, bars[0]), bars[1:], right), coefficient)
        for position in range(1, degree):
            merged = bars[:position - 1] + (
                _madd(bars[position - 1], bars[position]),
            ) + bars[position + 1:]
            _add_term(answer, (left, merged, right), (-1) ** position * coefficient)
        _add_term(answer, (left, bars[:-1], _madd(bars[-1], right)),
                  (-1) ** degree * coefficient)
    return answer


def bar_action(left: Monomial, right: Monomial, chain: BarChain) -> BarChain:
    answer = {}
    for (outer_left, bars, outer_right), coefficient in chain.items():
        _add_term(answer, (_madd(left, outer_left), bars,
                           _madd(outer_right, right)), coefficient)
    return answer


def ae_bar(polynomial: AePolynomial, bars: tuple[Monomial, ...], scalar=1) -> BarChain:
    answer = {}
    for (lx, ly, rx, ry), coefficient in polynomial.items():
        _add_term(answer, ((lx, ly), bars, (rx, ry)), coefficient * Fraction(scalar))
    return answer


def inclusion(degree: int, coefficient: AePolynomial) -> BarChain:
    if degree == 0:
        return ae_bar(coefficient, ())
    if degree == 1:
        raise ValueError("use inclusion_one for degree one")
    if degree == 2:
        return bar_add(ae_bar(coefficient, (X, Y)), ae_bar(coefficient, (Y, X), -1))
    return {}


def inclusion_one(vector: KOne) -> BarChain:
    return bar_add(ae_bar(vector[0], (X,)), ae_bar(vector[1], (Y,)))


def project_one(chain: BarChain) -> KOne:
    answer: KOne = ({}, {})
    for (left, bars, right), coefficient in chain.items():
        if len(bars) != 1:
            continue
        answer = k1_add(answer, k1_scale(
            k1_action(left, right, divided_difference(bars[0])), coefficient,
        ))
    return answer


def project_zero(chain: BarChain) -> AePolynomial:
    answer = {}
    for (left, bars, right), coefficient in chain.items():
        if not bars:
            _add_term(answer, (left[0], left[1], right[0], right[1]), coefficient)
    return answer


def divide_x_minus_X(polynomial: AePolynomial) -> AePolynomial:
    """Exact lexicographic division by x-X."""
    work = dict(polynomial)
    quotient = {}
    while work:
        candidates = [power for power in work if power[0] > 0]
        if not candidates:
            raise ValueError("polynomial is not divisible by x-X")
        power = max(candidates)
        coefficient = work[power]
        qpower = (power[0] - 1, power[1], power[2], power[3])
        _add_term(quotient, qpower, coefficient)
        _add_term(work, power, -coefficient)
        shifted = (qpower[0], qpower[1], qpower[2] + 1, qpower[3])
        _add_term(work, shifted, coefficient)
    return quotient


@lru_cache(maxsize=None)
def project_two_generator(first: Monomial, second: Monomial) -> tuple[tuple[AePower, Fraction], ...]:
    generator = {(ONE, (first, second), ONE): Fraction(1)}
    residual = project_one(bar_boundary(generator))
    coefficient = divide_x_minus_X(residual[1]) if residual[1] else {}
    if k2_boundary(coefficient) != residual:
        raise AssertionError("ordered degree-two projection does not lift")
    return tuple(sorted(coefficient.items()))


def project_two(chain: BarChain) -> AePolynomial:
    answer = {}
    for (left, bars, right), scalar in chain.items():
        if len(bars) != 2:
            continue
        coefficient = dict(project_two_generator(*bars))
        action = ae_monomial((left[0], left[1], right[0], right[1]))
        answer = ae_add(answer, ae_scale(ae_mul(action, coefficient), scalar))
    return answer


def inclusion_projection(chain: BarChain) -> BarChain:
    if not chain:
        return {}
    degrees = {len(state[1]) for state in chain}
    if len(degrees) != 1:
        raise ValueError("chain must be homogeneous")
    degree = next(iter(degrees))
    if degree == 0:
        return dict(chain)
    if degree == 1:
        return inclusion_one(project_one(chain))
    if degree == 2:
        return inclusion(2, project_two(chain))
    return {}


def left_bar_contraction(chain: BarChain) -> BarChain:
    answer = {}
    for (left, bars, right), coefficient in chain.items():
        if left != ONE:
            _add_term(answer, (ONE, (left,) + bars, right), coefficient)
    return answer


@lru_cache(maxsize=None)
def homotopy_generator(bars: tuple[Monomial, ...]) -> tuple[tuple[BarState, Fraction], ...]:
    generator = {(ONE, bars, ONE): Fraction(1)}
    defect = bar_add(generator, bar_scale(inclusion_projection(generator), -1))
    if bars:
        defect = bar_add(defect, bar_scale(homotopy(bar_boundary(generator)), -1))
    lifted = left_bar_contraction(defect)
    return tuple(sorted(lifted.items()))


def homotopy(chain: BarChain) -> BarChain:
    answer = {}
    for (left, bars, right), coefficient in chain.items():
        lifted = dict(homotopy_generator(bars))
        lifted = bar_action(left, right, lifted)
        answer = bar_add(answer, bar_scale(lifted, coefficient))
    return answer


def bar_augmentation(chain: BarChain) -> dict[Monomial, Fraction]:
    answer = {}
    for (left, bars, right), coefficient in chain.items():
        if not bars:
            _add_term(answer, _madd(left, right), coefficient)
    return answer


WINDOW = (X, Y, (2, 0), (1, 1), (0, 2), (3, 0), (0, 3))


@dataclass(frozen=True, slots=True)
class FormulaPanel:
    divided_difference_tests: int
    divided_difference_failures: int
    inclusion_chain_tests: int
    inclusion_chain_failures: int
    projection_chain_tests: int
    projection_chain_failures: int
    retract_tests: int
    retract_failures: int
    explicit_top_images: tuple[str, str]


@dataclass(frozen=True, slots=True)
class HomotopyPanel:
    degrees_tested: tuple[int, ...]
    generator_tests: int
    homotopy_failures: int
    ae_linearity_tests: int
    ae_linearity_failures: int
    maximum_homotopy_terms: int
    homotopy_type: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    formula: FormulaPanel
    homotopy: HomotopyPanel
    normalized: bool
    arbitrary_monomial_formula: bool
    bimodule_chain_maps: bool
    bimodule_linear_comparison_homotopy: bool
    completed_or_curved: bool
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

    dd_tests = dd_failures = 0
    for monomial in WINDOW:
        dd_tests += 1
        dx, dy = divided_difference(monomial)
        target = ae_add(
            ae_monomial((monomial[0], monomial[1], 0, 0)),
            ae_monomial((0, 0, monomial[0], monomial[1]), -1),
        )
        dd_failures += k1_boundary((dx, dy)) != target

    inclusion_tests = 3
    inclusion_failures = 0
    inclusion_failures += bool(bar_boundary(inclusion_one((ae_monomial(), {})))
                               != ae_bar(DX, ()))
    inclusion_failures += bool(bar_boundary(inclusion_one(({}, ae_monomial())))
                               != ae_bar(DY, ()))
    inclusion_failures += bool(bar_boundary(inclusion(2, ae_monomial()))
                               != inclusion_one(k2_boundary(ae_monomial())))

    projection_tests = projection_failures = 0
    for degree in (1, 2, 3):
        for bars in product(WINDOW[:5], repeat=degree):
            generator = {(ONE, tuple(bars), ONE): Fraction(1)}
            projection_tests += 1
            if degree == 1:
                projection_failures += bool(
                    k1_boundary(project_one(generator))
                    != project_zero(bar_boundary(generator))
                )
            elif degree == 2:
                projection_failures += bool(
                    k2_boundary(project_two(generator))
                    != project_one(bar_boundary(generator))
                )
            else:
                projection_failures += bool(project_two(bar_boundary(generator)))

    ex = ae_monomial()
    retract_tests = 4
    retract_failures = 0
    retract_failures += inclusion_projection(inclusion(0, ex)) != inclusion(0, ex)
    retract_failures += project_one(inclusion_one((ex, {}))) != (ex, {})
    retract_failures += project_one(inclusion_one(({}, ex))) != ({}, ex)
    retract_failures += project_two(inclusion(2, ex)) != ex

    homotopy_tests = homotopy_failures = maximum_terms = 0
    for degree, count in ((1, 5), (2, 4), (3, 3)):
        for bars in product(WINDOW[:count], repeat=degree):
            generator = {(ONE, tuple(bars), ONE): Fraction(1)}
            lhs = bar_add(bar_boundary(homotopy(generator)),
                          homotopy(bar_boundary(generator)))
            rhs = bar_add(generator,
                          bar_scale(inclusion_projection(generator), -1))
            homotopy_tests += 1
            homotopy_failures += lhs != rhs
            maximum_terms = max(maximum_terms, len(homotopy(generator)))

    linearity_tests = linearity_failures = 0
    actions = (((1, 0), (0, 1)), ((0, 2), (2, 0)))
    for bars in ((X,), (Y, X), (X, Y, X)):
        generator = {(ONE, bars, ONE): Fraction(1)}
        for left, right in actions:
            linearity_tests += 1
            linearity_failures += (
                homotopy(bar_action(left, right, generator))
                != bar_action(left, right, homotopy(generator))
            )

    formula = FormulaPanel(
        dd_tests, dd_failures, inclusion_tests, inclusion_failures,
        projection_tests, projection_failures, retract_tests, retract_failures,
        ("pi_2([x|y])=e_x wedge e_y", "pi_2([y|x])=0"),
    )
    homotopy_panel = HomotopyPanel(
        (1, 2, 3), homotopy_tests, homotopy_failures,
        linearity_tests, linearity_failures, maximum_terms,
        "A^e-linear extension of recursively lifted normalized generators",
    )
    checks = (
        pins, not dd_failures, not inclusion_failures, not projection_failures,
        not retract_failures, not homotopy_failures, not linearity_failures,
        project_two_generator(X, Y) == ((AE_ONE, Fraction(1)),),
        project_two_generator(Y, X) == (),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, formula, homotopy_panel, True, True,
        True, True, False, sum(not check for check in checks),
        "ordered-divided-differences-retract-the-antisymmetric-diagonal-koszul-complex-from-normalized-two-sided-bars-with-an-explicit-recursive-bimodule-comparison-homotopy",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.formula.divided_difference_failures == 0
        and report.formula.inclusion_chain_failures == 0
        and report.formula.projection_chain_failures == 0
        and report.formula.retract_failures == 0
        and report.homotopy.homotopy_failures == 0
        and report.homotopy.ae_linearity_failures == 0
        and report.normalized and report.arbitrary_monomial_formula
        and report.bimodule_chain_maps and report.bimodule_linear_comparison_homotopy
        and not report.completed_or_curved and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 432 E6 Koszul-bar comparison")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
