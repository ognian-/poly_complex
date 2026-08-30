"""Work 471: finite formal-action sums, time slicing, and gauge shifts.

An integer edge action sends a history word to q^(sum action).  The resulting
N[q,q^-1]-valued kernel obeys exact finite time slicing.  Coboundary changes
of the action multiply open kernels by an endpoint factor and leave closed
histories invariant.  Branch elimination generally produces a polynomial
weight rather than one action monomial, exposing the exact point where
log-sum-exp or a richer macro weight would be required.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json


IDENTIFIER = "Coh_poly/work471-formal-action-time-slicing/v1"
EXPECTED_REPORT_DIGEST = "2ae7b01569df36d77b3dc352c385e99551340c810309d6ddc08ba882bd33c60c"
SOURCE_PINS = (
    ("work-468.md", "c42d46f6500d5e6d158d930cd9649780ec9d02d5ed67bc1e1d7945fe09f0eb68"),
    ("work-470.md", "6349cdcaa564bea43d905b8df8c3309b70c2e23373859b7cd9b0061e5fc9650c"),
    ("apoly/history_refinement_consistency.py", "677cc43e4b02c9a1a9608eafe5437546616f05a61cd937f74ee645ce69b7b78b"),
)


def _canonical(value):
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list, set, frozenset)):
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
    # Sorted (integer exponent, natural multiplicity).
    terms: tuple[tuple[int, int], ...]

    @staticmethod
    def normalized(rows=()):
        counter = {}
        for exponent, coefficient in rows:
            if not isinstance(exponent, int):
                raise ValueError("integer action exponent required")
            if not isinstance(coefficient, int) or coefficient < 0:
                raise ValueError("natural history multiplicity required")
            counter[exponent] = counter.get(exponent, 0) + coefficient
        return LaurentPolynomial(tuple(sorted(
            (exponent, coefficient) for exponent, coefficient in counter.items()
            if coefficient
        )))


ZERO = LaurentPolynomial(())
ONE = LaurentPolynomial(((0, 1),))


def monomial(exponent, coefficient=1):
    return LaurentPolynomial.normalized(((exponent, coefficient),))


def add(left, right):
    return LaurentPolynomial.normalized(left.terms + right.terms)


def multiply(left, right):
    return LaurentPolynomial.normalized(
        (a + b, coefficient_a * coefficient_b)
        for a, coefficient_a in left.terms
        for b, coefficient_b in right.terms
    )


def shift(polynomial, exponent):
    return multiply(monomial(exponent), polynomial)


def evaluate(polynomial, q_value):
    return sum((coefficient * (q_value ** exponent)
                for exponent, coefficient in polynomial.terms), 0)


def tropical_valuation(polynomial):
    return min((exponent for exponent, coefficient in polynomial.terms if coefficient), default=None)


def matrix_multiply(left, right):
    output = [[ZERO for _ in right[0]] for _ in left]
    for i in range(len(left)):
        for j in range(len(right[0])):
            for k in range(len(right)):
                output[i][j] = add(output[i][j], multiply(left[i][k], right[k][j]))
    return tuple(tuple(row) for row in output)


def matrix_identity(size):
    return tuple(tuple(ONE if i == j else ZERO for j in range(size)) for i in range(size))


def matrix_power(matrix, exponent):
    output = matrix_identity(len(matrix))
    base = matrix
    while exponent:
        if exponent & 1:
            output = matrix_multiply(output, base)
        base = matrix_multiply(base, base)
        exponent //= 2
    return output


@dataclass(frozen=True, slots=True)
class ActionEdge:
    identifier: str
    source: str
    target: str
    action: int


NODES = ("s", "a", "b", "t")
EDGES = (
    ActionEdge("sa", "s", "a", 1), ActionEdge("at", "a", "t", 1),
    ActionEdge("sb", "s", "b", 1), ActionEdge("bt", "b", "t", 2),
)


def action_adjacency(nodes, edges):
    output = [[ZERO for _ in nodes] for _ in nodes]
    for edge in edges:
        i, j = nodes.index(edge.source), nodes.index(edge.target)
        output[i][j] = add(output[i][j], monomial(edge.action))
    return tuple(tuple(row) for row in output)


def gauge_transform(edges, potential):
    return tuple(ActionEdge(
        edge.identifier, edge.source, edge.target,
        edge.action + potential[edge.target] - potential[edge.source],
    ) for edge in edges)


@dataclass(frozen=True, slots=True)
class TimeSlicePanel:
    split_left: int
    split_right: int
    matrix_equal: bool


@dataclass(frozen=True, slots=True)
class GaugePanel:
    potential: tuple[tuple[str, int], ...]
    endpoint_shift: int
    original_open_kernel: LaurentPolynomial
    shifted_open_kernel: LaurentPolynomial
    endpoint_factor_law: bool
    original_closed_action: int
    shifted_closed_action: int
    closed_action_invariant: bool


@dataclass(frozen=True, slots=True)
class EffectiveActionPanel:
    branch_actions: tuple[int, int]
    effective_weight: LaurentPolynomial
    remains_single_action_monomial: bool
    tropical_effective_action: int
    rational_half_evaluation: Fraction
    complex_minus_one_evaluation: int
    log_sum_exp_interpretation_required_for_scalar_action: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    coefficient_object: str
    action_edges: tuple[ActionEdge, ...]
    two_slice_kernel: LaurentPolynomial
    expected_kernel: LaurentPolynomial
    time_slice_panels: tuple[TimeSlicePanel, ...]
    all_finite_time_slices_associative: bool
    boolean_support: bool
    tropical_minimum_action: int
    rational_half_weight: Fraction
    complex_minus_one_amplitude: int
    deterministic_action_subdivision_preserved: bool
    gauge_panel: GaugePanel
    effective_action_panel: EffectiveActionPanel
    local_scalar_actions_closed_under_branch_elimination: bool
    eml_log_exp_adapter_constructed: bool
    finite_formal_path_sum_proved: bool
    continuum_path_integral_claimed: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    adjacency = action_adjacency(NODES, EDGES)
    kernel = matrix_power(adjacency, 2)[NODES.index("s")][NODES.index("t")]
    expected = LaurentPolynomial(((2, 1), (3, 1)))
    time_slices = tuple(
        TimeSlicePanel(left, right,
                       matrix_power(adjacency, left + right)
                       == matrix_multiply(matrix_power(adjacency, left),
                                          matrix_power(adjacency, right)))
        for left in range(5) for right in range(5)
    )

    refined_edges = (
        ActionEdge("sx", "s", "x", 1), ActionEdge("xa", "x", "a", 0),
        ActionEdge("at", "a", "t", 1), ActionEdge("sb", "s", "b", 1),
        ActionEdge("bt", "b", "t", 2),
    )
    refined_nodes = ("s", "x", "a", "b", "t")
    refined_kernel = matrix_power(action_adjacency(refined_nodes, refined_edges), 3)[0][4]
    # The second route has length two, so compare all paths rather than fixed length:
    refined_all = add(refined_kernel,
                      matrix_power(action_adjacency(refined_nodes, refined_edges), 2)[0][4])

    potential = {"s": 1, "a": 2, "b": 0, "t": 3}
    gauged = gauge_transform(EDGES, potential)
    gauged_kernel = matrix_power(action_adjacency(NODES, gauged), 2)[0][3]
    endpoint_shift = potential["t"] - potential["s"]
    cycle = (ActionEdge("uv", "u", "v", 2), ActionEdge("vu", "v", "u", 3))
    cycle_potential = {"u": 1, "v": 4}
    gauged_cycle = gauge_transform(cycle, cycle_potential)
    gauge_panel = GaugePanel(
        tuple(sorted(potential.items())), endpoint_shift, kernel, gauged_kernel,
        gauged_kernel == shift(kernel, endpoint_shift),
        sum(edge.action for edge in cycle), sum(edge.action for edge in gauged_cycle),
        sum(edge.action for edge in cycle) == sum(edge.action for edge in gauged_cycle),
    )

    effective = add(monomial(2), monomial(3))
    effective_panel = EffectiveActionPanel(
        (2, 3), effective, len(effective.terms) == 1,
        tropical_valuation(effective), evaluate(effective, Fraction(1, 2)),
        evaluate(effective, -1), True,
    )
    checks = (
        kernel == expected,
        all(row.matrix_equal for row in time_slices),
        bool(kernel.terms), tropical_valuation(kernel) == 2,
        evaluate(kernel, Fraction(1, 2)) == Fraction(3, 8),
        evaluate(kernel, -1) == 0,
        refined_all == kernel,
        gauge_panel.endpoint_factor_law, gauge_panel.closed_action_invariant,
        not effective_panel.remains_single_action_monomial,
        effective_panel.tropical_effective_action == 2,
        effective_panel.rational_half_evaluation == Fraction(3, 8),
        effective_panel.complex_minus_one_evaluation == 0,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, "N[q,q^-1] formal action weights", EDGES,
        kernel, expected, time_slices, all(row.matrix_equal for row in time_slices),
        bool(kernel.terms), tropical_valuation(kernel), evaluate(kernel, Fraction(1, 2)),
        evaluate(kernel, -1), refined_all == kernel, gauge_panel, effective_panel,
        False, False, True, False, sum(not check for check in checks),
        "integer-edge-actions-specialize-the-universal-history-fold-to-an-exact-laurent-polynomial-kernel-with-finite-time-slicing-deterministic-refinement-and-a-coboundary-gauge-law-while-branch-elimination-produces-a-multi-term-effective-weight-so-single-local-actions-are-not-closed-and-log-sum-exp-or-a-richer-macro-weight-would-be-an-additional-adapter-not-a-constructed-continuum-integral",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.two_slice_kernel == report.expected_kernel
        and report.all_finite_time_slices_associative
        and report.boolean_support and report.tropical_minimum_action == 2
        and report.rational_half_weight == Fraction(3, 8)
        and report.complex_minus_one_amplitude == 0
        and report.deterministic_action_subdivision_preserved
        and report.gauge_panel.endpoint_factor_law
        and report.gauge_panel.closed_action_invariant
        and not report.effective_action_panel.remains_single_action_monomial
        and not report.local_scalar_actions_closed_under_branch_elimination
        and not report.eml_log_exp_adapter_constructed
        and report.finite_formal_path_sum_proved
        and not report.continuum_path_integral_claimed
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 471 formal action time slicing")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
