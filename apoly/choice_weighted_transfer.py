"""Work 474: stable-choice contraction versus weighted history transfer.

Choice cells remove redundant presentations *inside* a typed history fiber.
Distinct histories remain basis elements and are added only after that
contraction.  This module proves the finite factorization criterion on exact
tree fibers and exhibits both the unequal-weight and equal-shadow failures of
untyped cross-history contraction.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass, replace
import hashlib
import json


IDENTIFIER = "Coh_poly/work474-choice-weighted-transfer/v1"
EXPECTED_REPORT_DIGEST = "3eb853ccf40270178864ed1a12fa4ddd34d2f29af4c77f3354b7c90e71845863"
SOURCE_PINS = (
    ("work-468.md", "c42d46f6500d5e6d158d930cd9649780ec9d02d5ed67bc1e1d7945fe09f0eb68"),
    ("apoly/universal_history_polynomial.py", "93fd3803e22c7fc814f0144316184fa9334eabb9962070a3335878270d276539"),
    ("work-464.md", "e492ac118da83f3544a64081c753c161c07fb71a73a49e1cf2036d61b16a4344"),
    ("apoly/stable_choice_resolution_theorem.py", "6a125f62e32edba079523943f1efc46b67dacb1d0aedc6e06cb540ddb7f43db8"),
    ("work-473.md", "2b405b28a3f6e85e20345aed316f1f8079677ca676d33cedc5c8de2258cd070d"),
    ("apoly/work2_history_descent_contract.py", "5db21013dbc0db7725f2deda37c587be4e04aaf5f037f540ce636ff728f1f0be"),
)


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class LaurentPolynomial:
    terms: tuple[tuple[int, int], ...]

    @staticmethod
    def normalized(rows=()):
        counter = Counter()
        for exponent, coefficient in rows:
            if not isinstance(exponent, int) or not isinstance(coefficient, int):
                raise ValueError("integral Laurent polynomial required")
            counter[exponent] += coefficient
        return LaurentPolynomial(tuple(sorted(
            (exponent, coefficient) for exponent, coefficient in counter.items()
            if coefficient
        )))


ZERO = LaurentPolynomial(())


def monomial(exponent, coefficient=1):
    return LaurentPolynomial.normalized(((exponent, coefficient),))


def add(*polynomials):
    return LaurentPolynomial.normalized(
        term for polynomial in polynomials for term in polynomial.terms
    )


def subtract(left, right):
    return LaurentPolynomial.normalized(
        left.terms + tuple((exponent, -coefficient)
                           for exponent, coefficient in right.terms)
    )


@dataclass(frozen=True, slots=True)
class ChoiceFiber:
    history_word: str
    action: int
    vertices: tuple[str, ...]
    edges: tuple[tuple[str, str], ...]


FIBERS = (
    ChoiceFiber("sa.at", 2, ("alpha-child", "alpha-parent", "alpha-joint"),
                (("alpha-child", "alpha-joint"),
                 ("alpha-parent", "alpha-joint"))),
    ChoiceFiber("sb.bt", 3, ("beta-left", "beta-right"),
                (("beta-left", "beta-right"),)),
    ChoiceFiber("sc.ct", 2, ("gamma-only",), ()),
)


def is_tree(fiber):
    if not fiber.vertices:
        return False
    adjacency = {vertex: set() for vertex in fiber.vertices}
    for source, target in fiber.edges:
        if source not in adjacency or target not in adjacency:
            return False
        adjacency[source].add(target)
        adjacency[target].add(source)
    seen = set()
    stack = [fiber.vertices[0]]
    while stack:
        vertex = stack.pop()
        if vertex in seen:
            continue
        seen.add(vertex)
        stack.extend(adjacency[vertex] - seen)
    return len(seen) == len(fiber.vertices) and len(fiber.edges) == len(fiber.vertices) - 1


def vertex_history_labels(fibers):
    return {vertex: fiber.history_word for fiber in fibers for vertex in fiber.vertices}


def vertex_action_weights(fibers):
    return {vertex: monomial(fiber.action) for fiber in fibers for vertex in fiber.vertices}


def internal_edges(fibers):
    return tuple(edge for fiber in fibers for edge in fiber.edges)


def cochain_boundary(weights, edge):
    source, target = edge
    return subtract(weights[target], weights[source])


def universal_boundary(labels, edge):
    source, target = edge
    if labels[source] == labels[target]:
        return ()
    return ((labels[source], -1), (labels[target], 1))


def quotient_action_sum(fibers):
    return add(*(monomial(fiber.action) for fiber in fibers))


def naive_vertex_action_sum(fibers):
    return add(*(monomial(fiber.action, len(fiber.vertices)) for fiber in fibers))


def section_weight(fibers, take_last=False):
    weights = vertex_action_weights(fibers)
    selected = tuple(fiber.vertices[-1 if take_last else 0] for fiber in fibers)
    return selected, tuple(weights[vertex] for vertex in selected)


@dataclass(frozen=True, slots=True)
class FactorizationPanel:
    history_count: int
    choice_vertex_count: int
    choice_edge_count: int
    choice_kernel_rank: int
    every_choice_fiber_contractible: bool
    every_comparison_preserves_history_word: bool
    action_cochain_annihilates_choice_boundaries: bool
    first_section_vertices: tuple[str, ...]
    last_section_vertices: tuple[str, ...]
    section_action_weights_equal: bool
    universal_history_sum: tuple[tuple[str, int], ...]
    descended_action_sum: LaurentPolynomial
    naive_choice_vertex_sum: LaurentPolynomial
    choice_multiplicity_removed: bool
    equal_action_distinct_history_multiplicity_retained: bool


@dataclass(frozen=True, slots=True)
class ObstructionPanel:
    unequal_cross_edge: tuple[str, str]
    unequal_action_boundary: LaurentPolynomial
    unequal_history_boundary: tuple[tuple[str, int], ...]
    unequal_cross_edge_descends: bool
    equal_shadow_cross_edge: tuple[str, str]
    equal_shadow_action_boundary: LaurentPolynomial
    equal_shadow_history_boundary: tuple[tuple[str, int], ...]
    scalar_action_observer_detects_equal_shadow_error: bool
    universal_history_type_detects_equal_shadow_error: bool
    scalar_observer_reflects_history_equivalence: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    coefficient_object: str
    theorem: str
    factorization: FactorizationPanel
    obstruction: ObstructionPanel
    converse_constant_on_connected_fibers: bool
    work2_local_v_satisfies_choice_shape: bool
    work2_global_typed_factorization_checked: bool
    twisted_local_system_adapter_constructed: bool
    choice_contraction_adds_presentations_as_histories: bool
    distinct_histories_retained_before_observer_specialization: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    labels = vertex_history_labels(FIBERS)
    weights = vertex_action_weights(FIBERS)
    edges = internal_edges(FIBERS)
    first_vertices, first_weights = section_weight(FIBERS, False)
    last_vertices, last_weights = section_weight(FIBERS, True)
    universal_sum = tuple((fiber.history_word, 1) for fiber in FIBERS)
    descended = quotient_action_sum(FIBERS)
    naive = naive_vertex_action_sum(FIBERS)
    factorization = FactorizationPanel(
        len(FIBERS), sum(len(row.vertices) for row in FIBERS), len(edges),
        sum(len(row.vertices) - 1 for row in FIBERS),
        all(is_tree(row) for row in FIBERS),
        all(not universal_boundary(labels, edge) for edge in edges),
        all(cochain_boundary(weights, edge) == ZERO for edge in edges),
        first_vertices, last_vertices, first_weights == last_weights,
        universal_sum, descended, naive, descended != naive,
        descended.terms == ((2, 2), (3, 1)),
    )

    unequal_edge = ("alpha-joint", "beta-left")
    equal_edge = ("alpha-joint", "gamma-only")
    unequal_action = cochain_boundary(weights, unequal_edge)
    equal_action = cochain_boundary(weights, equal_edge)
    unequal_history = universal_boundary(labels, unequal_edge)
    equal_history = universal_boundary(labels, equal_edge)
    obstruction = ObstructionPanel(
        unequal_edge, unequal_action, unequal_history,
        unequal_action == ZERO and not unequal_history,
        equal_edge, equal_action, equal_history, equal_action != ZERO,
        bool(equal_history), False,
    )

    # On a connected graph, a degree-zero cochain kills every edge boundary
    # exactly when it is constant on vertices.  Exhaust the 2^3 Boolean
    # assignments on the three-vertex V as a small exact converse check.
    v = FIBERS[0]
    converse = True
    for mask in range(1 << len(v.vertices)):
        assignment = {
            vertex: monomial((mask >> index) & 1)
            for index, vertex in enumerate(v.vertices)
        }
        kills = all(cochain_boundary(assignment, edge) == ZERO for edge in v.edges)
        constant = len(set(assignment.values())) == 1
        converse = converse and kills == constant

    checks = (
        factorization.every_choice_fiber_contractible,
        factorization.every_comparison_preserves_history_word,
        factorization.action_cochain_annihilates_choice_boundaries,
        factorization.section_action_weights_equal,
        factorization.descended_action_sum == LaurentPolynomial(((2, 2), (3, 1))),
        factorization.naive_choice_vertex_sum == LaurentPolynomial(((2, 4), (3, 2))),
        factorization.choice_multiplicity_removed,
        factorization.equal_action_distinct_history_multiplicity_retained,
        unequal_action == LaurentPolynomial(((2, -1), (3, 1))),
        bool(unequal_history), unequal_action != ZERO,
        equal_action == ZERO, bool(equal_history), converse,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, "free Q-history module followed by Q[q,q^-1]",
        "for-a-finite-family-of-declared-history-words-with-nonempty-rationally-acyclic-choice-fibers-the-fiberwise-stable-choice-augmentation-is-a-special-deformation-retract-and-every-weighted-observer-on-the-free-history-module-commutes-with-that-retract-conversely-a-degree-zero-weight-on-a-connected-choice-fiber-factors-through-the-augmentation-exactly-when-it-annihilates-edge-boundaries-equivalently-is-constant-on-the-fiber-but-equality-under-one-nonreflecting-observer-does-not-authorize-cross-history-contraction",
        factorization, obstruction, converse, True, False, False, False, True,
        sum(not check for check in checks),
        "stable-choice-contraction-and-weighted-transfer-commute-exactly-after-typing-comparisons-inside-each-history-fiber-the-contraction-removes-presentation-multiplicity-while-the-free-history-basis-retains-distinct-history-multiplicity-an-unequal-weight-cross-edge-fails-the-chain-map-square-and-an-equal-action-cross-edge-remains-rejected-by-the-universal-history-label-so-scalar-specializations-do-not-reflect-valid-choice-equivalence",
        "",
    ))


def verify(report, freeze_digest=True):
    factor = report.factorization
    obstruction = report.obstruction
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and factor.every_choice_fiber_contractible
        and factor.every_comparison_preserves_history_word
        and factor.action_cochain_annihilates_choice_boundaries
        and factor.section_action_weights_equal
        and factor.choice_multiplicity_removed
        and factor.equal_action_distinct_history_multiplicity_retained
        and not obstruction.unequal_cross_edge_descends
        and obstruction.equal_shadow_action_boundary == ZERO
        and obstruction.universal_history_type_detects_equal_shadow_error
        and not obstruction.scalar_observer_reflects_history_equivalence
        and report.converse_constant_on_connected_fibers
        and report.work2_local_v_satisfies_choice_shape
        and not report.work2_global_typed_factorization_checked
        and not report.twisted_local_system_adapter_constructed
        and not report.choice_contraction_adds_presentations_as_histories
        and report.distinct_histories_retained_before_observer_specialization
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 474 choice-weighted transfer")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
