"""Work 470: finite history refinement and cylindrical consistency.

A refinement sends each coarse edge generator to a finite polynomial of fine
histories and extends uniquely to a semiring homomorphism.  Exact refinement
means that this extension carries the coarse history polynomial to the fine
one.  Observer evaluations then commute automatically when coarse weights
are induced from fine weights.  Deterministic subdivision, branching, and
strict composition are charged; state/edge RS/SR splitting remains cyclic
rather than a based-path equality.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json

from universal_history_polynomial import (
    HistoryPolynomial, ONE, ZERO, WEIGHTS, evaluate, generator, poly_add,
    poly_mul,
)
from rectangular_history_presentation import (
    cyclic_quotient, matrix_mul, poly_trace, symbolic_rectangular,
)


IDENTIFIER = "Coh_poly/work470-history-refinement-consistency/v1"
EXPECTED_REPORT_DIGEST = "4645555049bcadbf637417fc2332af89416f63879d2a963cff14de5e5b57778b"
SOURCE_PINS = (
    ("work-468.md", "c42d46f6500d5e6d158d930cd9649780ec9d02d5ed67bc1e1d7945fe09f0eb68"),
    ("work-469.md", "6e8379c762584a4f2c6e71f3008bf1f09f122a4649589d44ae60152c815fa367"),
    ("apoly/universal_history_polynomial.py", "93fd3803e22c7fc814f0144316184fa9334eabb9962070a3335878270d276539"),
    ("apoly/rectangular_history_presentation.py", "60276beda483b44632729bac5cb2314911b650b671558166b5e8b044de69890a"),
)


def _canonical(value):
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items(), key=lambda row: str(row[0]))}
    return value


def _digest(value):
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def natural_poly_scale(coefficient, polynomial):
    output = ZERO
    for _ in range(coefficient):
        output = poly_add(output, polynomial)
    return output


def substitute(polynomial, edge_refinement):
    """Extend E_coarse -> N<E_fine> to N<E_coarse> -> N<E_fine>."""
    output = ZERO
    for word, coefficient in polynomial.terms:
        value = ONE
        for edge in word:
            value = poly_mul(value, edge_refinement[edge])
        output = poly_add(output, natural_poly_scale(coefficient, value))
    return output


def compose_refinements(first, second):
    return {edge: substitute(polynomial, second) for edge, polynomial in first.items()}


def word(*edges):
    output = ONE
    for edge in edges:
        output = poly_mul(output, generator(edge))
    return output


COARSE = HistoryPolynomial.normalized(((('sa', 'at'), 1), (('sb', 'bt'), 1)))
SUBDIVISION = {
    "sa": word("sx", "xa"), "at": generator("at"),
    "sb": generator("sb"), "bt": word("bu", "ut"),
}


def fine_weights(kind):
    one = {"boolean": True, "tropical": 0, "probability": Fraction(1),
           "complex": (1, 0)}[kind]
    return {
        "sx": WEIGHTS[kind]["sa"], "xa": one, "at": WEIGHTS[kind]["at"],
        "sb": WEIGHTS[kind]["sb"], "bu": WEIGHTS[kind]["bt"], "ut": one,
    }


def induced_coarse_weights(kind, refinement, weights):
    return {edge: evaluate(polynomial, kind, weights)
            for edge, polynomial in refinement.items()}


@dataclass(frozen=True, slots=True)
class ObserverSquare:
    coefficient_theory: str
    coarse_value: object
    refined_value: object
    induced_weights_equal_frozen_weights: bool
    commutes: bool


@dataclass(frozen=True, slots=True)
class BranchingPanel:
    refinement: HistoryPolynomial
    boolean_effective: object
    tropical_effective: object
    probability_effective: object
    complex_effective: object
    collision_pushforward: HistoryPolynomial
    multiplicity_preserved: bool


@dataclass(frozen=True, slots=True)
class StateSplitBoundary:
    vertex_trace: HistoryPolynomial
    edge_trace: HistoryPolynomial
    based_equal: bool
    cyclic_equal: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    coarse_polynomial: HistoryPolynomial
    subdivision_refinement: tuple[tuple[str, HistoryPolynomial], ...]
    fine_polynomial: HistoryPolynomial
    exact_refinement_equation: bool
    additive_homomorphism: bool
    multiplicative_homomorphism: bool
    observer_squares: tuple[ObserverSquare, ...]
    all_observer_squares_commute: bool
    two_stage_refinement_strict: bool
    direct_refinement: HistoryPolynomial
    sequential_refinement: HistoryPolynomial
    branching_panel: BranchingPanel
    state_split_boundary: StateSplitBoundary
    based_state_split_is_cylindrical_equality: bool
    cyclic_state_split_comparison: bool
    finite_cylindrical_consistency_proved: bool
    infinite_projective_limit_claimed: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    fine = substitute(COARSE, SUBDIVISION)
    expected_fine = HistoryPolynomial.normalized(
        ((('sx', 'xa', 'at'), 1), (('sb', 'bu', 'ut'), 1))
    )
    p = poly_add(generator("sa"), generator("sb"))
    q = poly_mul(generator("at"), generator("bt"))
    additive = substitute(poly_add(p, q), SUBDIVISION) == poly_add(
        substitute(p, SUBDIVISION), substitute(q, SUBDIVISION)
    )
    multiplicative = substitute(poly_mul(p, q), SUBDIVISION) == poly_mul(
        substitute(p, SUBDIVISION), substitute(q, SUBDIVISION)
    )
    observer_squares = []
    for kind in ("boolean", "tropical", "probability", "complex"):
        fine_assignment = fine_weights(kind)
        induced = induced_coarse_weights(kind, SUBDIVISION, fine_assignment)
        coarse_value = evaluate(COARSE, kind, induced)
        refined_value = evaluate(fine, kind, fine_assignment)
        observer_squares.append(ObserverSquare(
            kind, coarse_value, refined_value, induced == WEIGHTS[kind],
            coarse_value == refined_value,
        ))

    first = {"e": word("a", "b")}
    second = {"a": word("x", "y"), "b": generator("z")}
    sequential_map = compose_refinements(first, second)
    direct = word("x", "y", "z")
    sequential = sequential_map["e"]

    branch = poly_add(generator("f"), generator("g"))
    branch_weights = {
        "boolean": {"f": True, "g": True},
        "tropical": {"f": 2, "g": 3},
        "probability": {"f": Fraction(1, 3), "g": Fraction(2, 3)},
        "complex": {"f": (1, 0), "g": (-1, 0)},
    }
    collision = substitute(branch, {"f": generator("e"), "g": generator("e")})
    branching = BranchingPanel(
        branch,
        evaluate(branch, "boolean", branch_weights["boolean"]),
        evaluate(branch, "tropical", branch_weights["tropical"]),
        evaluate(branch, "probability", branch_weights["probability"]),
        evaluate(branch, "complex", branch_weights["complex"]),
        collision, collision.terms == ((("e",), 2),),
    )

    r, s = symbolic_rectangular(2, 3)
    vertex_trace = poly_trace(matrix_mul(r, s))
    edge_trace = poly_trace(matrix_mul(s, r))
    state_boundary = StateSplitBoundary(
        vertex_trace, edge_trace, vertex_trace == edge_trace,
        cyclic_quotient(vertex_trace) == cyclic_quotient(edge_trace),
    )
    checks = (
        fine == expected_fine, additive, multiplicative,
        all(row.induced_weights_equal_frozen_weights and row.commutes
            for row in observer_squares),
        sequential == direct,
        branching.boolean_effective is True,
        branching.tropical_effective == 2,
        branching.probability_effective == 1,
        branching.complex_effective == (0, 0),
        branching.multiplicity_preserved,
        not state_boundary.based_equal, state_boundary.cyclic_equal,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, COARSE, tuple(sorted(SUBDIVISION.items())), fine,
        fine == expected_fine, additive, multiplicative, tuple(observer_squares),
        all(row.commutes for row in observer_squares), sequential == direct,
        direct, sequential, branching, state_boundary, False, True, True, False,
        sum(not check for check in checks),
        "finite-history-refinement-is-a-free-semiring-substitution-that-carries-coarse-history-polynomials-to-fine-ones-and-makes-every-induced-observer-square-commute-with-strict-composition-while-branching-retains-multiplicity-and-rs-sr-state-splitting-is-only-a-cyclic-closed-history-comparison-not-a-based-cylindrical-equality",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.exact_refinement_equation
        and report.additive_homomorphism and report.multiplicative_homomorphism
        and report.all_observer_squares_commute
        and report.two_stage_refinement_strict
        and report.branching_panel.multiplicity_preserved
        and not report.state_split_boundary.based_equal
        and report.state_split_boundary.cyclic_equal
        and not report.based_state_split_is_cylindrical_equality
        and report.cyclic_state_split_comparison
        and report.finite_cylindrical_consistency_proved
        and not report.infinite_projective_limit_claimed
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 470 history refinement consistency")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
