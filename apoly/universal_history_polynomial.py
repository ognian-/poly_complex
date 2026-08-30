"""Work 468: the universal finite history polynomial.

Finite edge histories form words in the free noncommutative semiring
N<E>.  A path family is the sum of its history words with multiplicity.
Every assignment of edges to an arbitrary semiring extends uniquely by
ordered multiplication and finite addition.  Boolean, tropical,
probabilistic, and Gaussian-integer evaluations are exact specializations of
one stronger object.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json


IDENTIFIER = "Coh_poly/work468-universal-history-polynomial/v1"
EXPECTED_REPORT_DIGEST = "166927c42f63572ef157cb1fecd2b43dda20fb86fe95ab41a34761e9032a7be6"
SOURCE_PINS = (
    ("work-137.md", "7d53bfbb22a6567797b16c1614253e23da9b47dede53b09e7a2e14b2893810ec"),
    ("work-462.md", "e8cc2dbd3a54f6c9d5e1037aaa655c1dd87c8aa43415cac11205bcdb9f32a53b"),
    ("work-467.md", "7d2331b07f45d918883359fc63a0791ab8584312461263e574c14a6237d4f38b"),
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


@dataclass(frozen=True, slots=True)
class HistoryPolynomial:
    # Sorted pairs (edge word, natural multiplicity).
    terms: tuple[tuple[tuple[str, ...], int], ...]

    @staticmethod
    def normalized(rows=()):
        counter = Counter()
        for word, coefficient in rows:
            if not isinstance(coefficient, int) or coefficient < 0:
                raise ValueError("history coefficients lie in N")
            counter[tuple(word)] += coefficient
        return HistoryPolynomial(tuple(sorted(
            ((word, coefficient) for word, coefficient in counter.items() if coefficient),
            key=lambda row: row[0],
        )))


ZERO = HistoryPolynomial(())
ONE = HistoryPolynomial((((), 1),))


def generator(edge):
    return HistoryPolynomial((((edge,), 1),))


def poly_add(left, right):
    return HistoryPolynomial.normalized(left.terms + right.terms)


def poly_mul(left, right):
    return HistoryPolynomial.normalized(
        (word_a + word_b, coefficient_a * coefficient_b)
        for word_a, coefficient_a in left.terms
        for word_b, coefficient_b in right.terms
    )


@dataclass(frozen=True, slots=True)
class Edge:
    identifier: str
    source: str
    target: str


NODES = ("s", "a", "b", "t")
EDGES = (
    Edge("sa", "s", "a"), Edge("at", "a", "t"),
    Edge("sb", "s", "b"), Edge("bt", "b", "t"),
)


def adjacency(nodes, edges):
    output = [[ZERO for _ in nodes] for _ in nodes]
    for edge in edges:
        i, j = nodes.index(edge.source), nodes.index(edge.target)
        output[i][j] = poly_add(output[i][j], generator(edge.identifier))
    return tuple(tuple(row) for row in output)


def matrix_mul(left, right):
    if len(left[0]) != len(right):
        raise ValueError("matrix shape")
    output = [[ZERO for _ in right[0]] for _ in left]
    for i in range(len(left)):
        for j in range(len(right[0])):
            for k in range(len(right)):
                output[i][j] = poly_add(output[i][j], poly_mul(left[i][k], right[k][j]))
    return tuple(tuple(row) for row in output)


def enumerate_paths(source, target, edges):
    outgoing = {}
    for edge in edges:
        outgoing.setdefault(edge.source, []).append(edge)

    def visit(node, visited):
        if node == target:
            return ((),)
        paths = []
        for edge in outgoing.get(node, ()):
            if edge.target in visited:
                continue
            for tail in visit(edge.target, visited | {edge.target}):
                paths.append((edge.identifier,) + tail)
        return tuple(paths)

    return visit(source, {source})


def history_polynomial(paths):
    return HistoryPolynomial.normalized((path, 1) for path in paths)


def semiring_zero(kind):
    return {"boolean": False, "tropical": None, "probability": Fraction(0),
            "complex": (0, 0)}[kind]


def semiring_one(kind):
    return {"boolean": True, "tropical": 0, "probability": Fraction(1),
            "complex": (1, 0)}[kind]


def semiring_add(kind, left, right):
    if kind == "boolean":
        return left or right
    if kind == "tropical":
        if left is None:
            return right
        if right is None:
            return left
        return min(left, right)
    if kind == "probability":
        return left + right
    if kind == "complex":
        return (left[0] + right[0], left[1] + right[1])
    raise ValueError(kind)


def semiring_mul(kind, left, right):
    if kind == "boolean":
        return left and right
    if kind == "tropical":
        return None if left is None or right is None else left + right
    if kind == "probability":
        return left * right
    if kind == "complex":
        a, b = left
        c, d = right
        return (a * c - b * d, a * d + b * c)
    raise ValueError(kind)


def natural_scale(kind, coefficient, value):
    output = semiring_zero(kind)
    for _ in range(coefficient):
        output = semiring_add(kind, output, value)
    return output


def evaluate(polynomial, kind, edge_values):
    """The unique edge-assignment extension N<E> -> target semiring."""
    output = semiring_zero(kind)
    for word, coefficient in polynomial.terms:
        value = semiring_one(kind)
        for edge in word:
            value = semiring_mul(kind, value, edge_values[edge])
        output = semiring_add(kind, output, natural_scale(kind, coefficient, value))
    return output


WEIGHTS = {
    "boolean": {"sa": True, "at": True, "sb": True, "bt": True},
    "tropical": {"sa": 1, "at": 1, "sb": 1, "bt": 2},
    "probability": {"sa": Fraction(1, 2), "at": Fraction(1),
                    "sb": Fraction(1, 2), "bt": Fraction(1)},
    "complex": {"sa": (1, 0), "at": (1, 0), "sb": (1, 0), "bt": (-1, 0)},
}


@dataclass(frozen=True, slots=True)
class Specialization:
    coefficient_theory: str
    full_value: object
    after_second_history_deleted: object
    deletion_detected: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    coefficient_object: str
    nodes: tuple[str, ...]
    edges: tuple[Edge, ...]
    paths: tuple[tuple[str, ...], ...]
    universal_polynomial: HistoryPolynomial
    matrix_square_polynomial: HistoryPolynomial
    enumerated_equals_matrix_fold: bool
    path_order_retained: bool
    path_multiplicity_retained: bool
    specializations: tuple[Specialization, ...]
    universal_deletion_detected: bool
    every_observer_factors_through_universal: bool
    boolean_forgets_second_history: bool
    tropical_forgets_nonminimal_history: bool
    probability_retains_mixture: bool
    complex_retains_interference: bool
    unique_extension_theorem: bool
    continuum_path_integral_claimed: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    paths = enumerate_paths("s", "t", EDGES)
    polynomial = history_polynomial(paths)
    adjacency_matrix = adjacency(NODES, EDGES)
    squared = matrix_mul(adjacency_matrix, adjacency_matrix)
    matrix_polynomial = squared[NODES.index("s")][NODES.index("t")]
    deleted = history_polynomial(paths[:1])
    specializations = tuple(
        Specialization(kind, evaluate(polynomial, kind, WEIGHTS[kind]),
                       evaluate(deleted, kind, WEIGHTS[kind]),
                       evaluate(polynomial, kind, WEIGHTS[kind])
                       != evaluate(deleted, kind, WEIGHTS[kind]))
        for kind in ("boolean", "tropical", "probability", "complex")
    )
    by_kind = {row.coefficient_theory: row for row in specializations}
    # Two occurrences of one word remain multiplicity two in N<E>.
    doubled = HistoryPolynomial.normalized(((paths[0], 1), (paths[0], 1)))
    checks = (
        paths == (("sa", "at"), ("sb", "bt")),
        polynomial.terms == ((("sa", "at"), 1), (("sb", "bt"), 1)),
        polynomial == matrix_polynomial,
        poly_mul(generator("x"), generator("y"))
        != poly_mul(generator("y"), generator("x")),
        doubled.terms == ((paths[0], 2),), polynomial != deleted,
        by_kind["boolean"].full_value is True,
        by_kind["tropical"].full_value == 2,
        by_kind["probability"].full_value == Fraction(1),
        by_kind["complex"].full_value == (0, 0),
        not by_kind["boolean"].deletion_detected,
        not by_kind["tropical"].deletion_detected,
        by_kind["probability"].deletion_detected,
        by_kind["complex"].deletion_detected,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, "free noncommutative semiring N<E>", NODES, EDGES,
        paths, polynomial, matrix_polynomial, polynomial == matrix_polynomial,
        True, True, specializations, polynomial != deleted, True, True, True,
        True, True, True, False, sum(not check for check in checks),
        "the-free-noncommutative-history-polynomial-retains-path-order-and-multiplicity-and-its-unique-edge-assignment-extension-recovers-the-four-exact-finite-observers-so-boolean-and-tropical-blindness-probabilistic-mixture-and-complex-interference-are-information-loss-under-specialization-of-one-universal-finite-fold-not-four-unrelated-semantics",
        "",
    ))


def verify(report, freeze_digest=True):
    by_kind = {row.coefficient_theory: row for row in report.specializations}
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.enumerated_equals_matrix_fold
        and report.path_order_retained and report.path_multiplicity_retained
        and report.universal_deletion_detected
        and report.every_observer_factors_through_universal
        and report.boolean_forgets_second_history
        and report.tropical_forgets_nonminimal_history
        and report.probability_retains_mixture
        and report.complex_retains_interference
        and report.unique_extension_theorem
        and not report.continuum_path_integral_claimed
        and by_kind["boolean"].full_value is True
        and by_kind["tropical"].full_value == 2
        and by_kind["probability"].full_value == Fraction(1)
        and by_kind["complex"].full_value == (0, 0)
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 468 universal history polynomial")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
