"""Work 463: a bounded Lorenz-adjacent symbolic transfer/zeta control.

This module studies a two-symbol finite-type shift with the word RR forbidden
and its edge (two-block) presentation.  It proves the presentation comparison
by the rectangular factorization A=RS, B=SR.  It does not construct a Lorenz
map, Lorenz flow, geometric attractor, or infinite-dimensional transfer
operator.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import permutations
import hashlib
import json


IDENTIFIER = "Coh_poly/work463-lorenz-symbolic-transfer-control/v1"
EXPECTED_REPORT_DIGEST = "434ad15c4796cd7f46d9f15591eb227382dff9d9e92b9b8097403b9f5cb03091"
PRIMARY_REFERENCES = (
    ("Milnor--Thurston, On iterated maps of the interval", "https://public.websites.umich.edu/~kochsc/MilnorThurston.pdf"),
    ("Bowen--Lanford, Zeta functions of restrictions of the shift transformation", "https://doi.org/10.1090/pspum/014/9985"),
    ("Parry--Williams, Block coding and a zeta function for finite Markov chains", "https://doi.org/10.1112/plms/s3-35.3.483"),
    ("Williams, The structure of Lorenz attractors", "https://doi.org/10.1007/BF02684770"),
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


def matmul(left, right):
    if len(left[0]) != len(right):
        raise ValueError("matrix shape")
    return tuple(tuple(
        sum((left[i][k] * right[k][j] for k in range(len(right))), Fraction(0))
        for j in range(len(right[0]))) for i in range(len(left)))


def identity(size):
    return tuple(tuple(Fraction(i == j) for j in range(size)) for i in range(size))


def power(matrix, exponent):
    result = identity(len(matrix))
    base = matrix
    while exponent:
        if exponent & 1:
            result = matmul(result, base)
        base = matmul(base, base)
        exponent //= 2
    return result


def trace(matrix):
    return sum((matrix[i][i] for i in range(len(matrix))), Fraction(0))


def poly_add(left, right):
    n = max(len(left), len(right))
    out = [Fraction(0) for _ in range(n)]
    for i in range(n):
        out[i] = (left[i] if i < len(left) else 0) + (right[i] if i < len(right) else 0)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return tuple(out)


def poly_neg(poly):
    return tuple(-coefficient for coefficient in poly)


def poly_mul(left, right):
    out = [Fraction(0) for _ in range(len(left) + len(right) - 1)]
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return tuple(out)


def permutation_sign(permutation):
    inversions = sum(
        permutation[i] > permutation[j]
        for i in range(len(permutation)) for j in range(i + 1, len(permutation))
    )
    return -1 if inversions % 2 else 1


def det_i_minus_t(matrix):
    n = len(matrix)
    polynomial_matrix = tuple(tuple(
        (Fraction(i == j), -matrix[i][j])
        for j in range(n)) for i in range(n))
    result = (Fraction(0),)
    for permutation in permutations(range(n)):
        term = (Fraction(permutation_sign(permutation)),)
        for i, j in enumerate(permutation):
            term = poly_mul(term, polynomial_matrix[i][j])
        result = poly_add(result, term)
    return result


def mobius(n):
    prime_count = 0
    divisor = 2
    remaining = n
    while divisor * divisor <= remaining:
        if remaining % divisor == 0:
            remaining //= divisor
            prime_count += 1
            if remaining % divisor == 0:
                return 0
            while remaining % divisor == 0:
                remaining //= divisor
        divisor += 1
    if remaining > 1:
        prime_count += 1
    return -1 if prime_count % 2 else 1


def divisors(n):
    return tuple(d for d in range(1, n + 1) if n % d == 0)


def primitive_orbit_count(fixed_counts, n):
    numerator = sum(mobius(d) * fixed_counts[n // d - 1] for d in divisors(n))
    if numerator % n:
        raise AssertionError("periodic orbit count did not divide")
    return numerator // n


def strongly_connected(matrix):
    n = len(matrix)
    reach = [[matrix[i][j] != 0 or i == j for j in range(n)] for i in range(n)]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                reach[i][j] = reach[i][j] or (reach[i][k] and reach[k][j])
    return all(reach[i][j] for i in range(n) for j in range(n))


@dataclass(frozen=True, slots=True)
class Presentation:
    name: str
    state_count: int
    transition_count: int
    strongly_connected: bool
    terminal_scc_count: int
    zeta_denominator: tuple[Fraction, ...]
    fixed_point_counts_1_to_8: tuple[int, ...]


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    primary_references: tuple[tuple[str, str], ...]
    symbolic_scope: str
    forbidden_word: str
    vertex_matrix: tuple[tuple[Fraction, ...], ...]
    edge_matrix: tuple[tuple[Fraction, ...], ...]
    source_incidence: tuple[tuple[Fraction, ...], ...]
    target_incidence: tuple[tuple[Fraction, ...], ...]
    vertex_equals_rs: bool
    edge_equals_sr: bool
    vertex_presentation: Presentation
    edge_presentation: Presentation
    full_two_shift_zeta_denominator: tuple[Fraction, ...]
    forbidden_word_changes_zeta: bool
    primitive_orbits_1_to_8: tuple[int, ...]
    weighted_branch_values: tuple[Fraction, Fraction]
    weighted_vertex_matrix: tuple[tuple[Fraction, ...], ...]
    weighted_edge_matrix: tuple[tuple[Fraction, ...], ...]
    weighted_zeta_denominator: tuple[Fraction, ...]
    weighted_factorization_holds: bool
    block_refinement_preserves_periodic_counts: bool
    block_refinement_preserves_zeta: bool
    raw_state_count_preserved: bool
    nonzero_spectral_data_preserved_by_factorization: bool
    geometric_lorenz_map_constructed: bool
    lorenz_flow_or_attractor_theorem: bool
    infinite_dimensional_transfer_operator_constructed: bool
    finite_symbolic_control_only: bool
    failures: int
    conclusion: str
    digest: str


def presentation(name, matrix):
    fixed = tuple(int(trace(power(matrix, n))) for n in range(1, 9))
    return Presentation(
        name, len(matrix), sum(entry != 0 for row in matrix for entry in row),
        strongly_connected(matrix), 1 if strongly_connected(matrix) else 0,
        det_i_minus_t(matrix), fixed,
    )


def build_report():
    # L may follow L or R; R may only follow L.  Equivalently RR is forbidden.
    a = ((Fraction(1), Fraction(1)), (Fraction(1), Fraction(0)))
    # Rows are source vertices; columns are edges LL, LR, RL.
    r = ((Fraction(1), Fraction(1), Fraction(0)),
         (Fraction(0), Fraction(0), Fraction(1)))
    # Rows are those edges; columns are their target vertices.
    s = ((Fraction(1), Fraction(0)),
         (Fraction(0), Fraction(1)),
         (Fraction(1), Fraction(0)))
    b = matmul(s, r)
    vertex = presentation("vertex presentation", a)
    edge = presentation("edge/two-block presentation", b)
    full_shift = ((Fraction(1), Fraction(1)), (Fraction(1), Fraction(1)))
    fixed = vertex.fixed_point_counts_1_to_8
    primitive = tuple(primitive_orbit_count(fixed, n) for n in range(1, 9))

    # A finite transfer-matrix control: branch-arrival weights u=1/2, v=1/3.
    u, v = Fraction(1, 2), Fraction(1, 3)
    weighted_s = ((u, Fraction(0)), (Fraction(0), v), (u, Fraction(0)))
    weighted_a = matmul(r, weighted_s)
    weighted_b = matmul(weighted_s, r)
    checks = (
        a == matmul(r, s), b == matmul(s, r),
        vertex.zeta_denominator == (1, -1, -1),
        edge.zeta_denominator == (1, -1, -1),
        vertex.fixed_point_counts_1_to_8 == (1, 3, 4, 7, 11, 18, 29, 47),
        primitive == (1, 1, 1, 1, 2, 2, 4, 5),
        det_i_minus_t(full_shift) == (1, -2),
        weighted_a == ((u, v), (u, 0)),
        det_i_minus_t(weighted_a) == (1, -u, -u * v),
        det_i_minus_t(weighted_a) == det_i_minus_t(weighted_b),
        all(trace(power(a, n)) == trace(power(b, n)) for n in range(1, 9)),
        all(trace(power(weighted_a, n)) == trace(power(weighted_b, n)) for n in range(1, 9)),
    )
    return _seal(Report(
        IDENTIFIER, PRIMARY_REFERENCES,
        "two-symbol finite-type shift used as a Lorenz-adjacent control",
        "RR", a, b, r, s, a == matmul(r, s), b == matmul(s, r), vertex, edge,
        det_i_minus_t(full_shift), True, primitive, (u, v), weighted_a, weighted_b,
        det_i_minus_t(weighted_a),
        det_i_minus_t(weighted_a) == det_i_minus_t(weighted_b),
        vertex.fixed_point_counts_1_to_8 == edge.fixed_point_counts_1_to_8,
        vertex.zeta_denominator == edge.zeta_denominator,
        vertex.state_count == edge.state_count, True, False, False, False, True,
        sum(not check for check in checks),
        "the-rr-forbidden-two-symbol-control-and-its-edge-presentation-have-different-raw-state-complexes-but-the-rectangular-nested-factorization-a-equals-rs-b-equals-sr-preserves-all-tested-periodic-counts-the-bowen-lanford-zeta-denominator-and-a-weighted-transfer-determinant-while-changing-the-kneading-style-forbidden-word-changes-zeta-so-symbolic-presentation-invariance-is-earned-but-no-lorenz-map-flow-attractor-or-functional-transfer-theorem-is",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.forbidden_word == "RR"
        and report.vertex_equals_rs and report.edge_equals_sr
        and report.vertex_presentation.zeta_denominator == (1, -1, -1)
        and report.edge_presentation.zeta_denominator == (1, -1, -1)
        and report.primitive_orbits_1_to_8 == (1, 1, 1, 1, 2, 2, 4, 5)
        and report.weighted_zeta_denominator == (1, Fraction(-1, 2), Fraction(-1, 6))
        and report.weighted_factorization_holds
        and report.block_refinement_preserves_periodic_counts
        and report.block_refinement_preserves_zeta
        and not report.raw_state_count_preserved
        and report.nonzero_spectral_data_preserved_by_factorization
        and report.forbidden_word_changes_zeta
        and not report.geometric_lorenz_map_constructed
        and not report.lorenz_flow_or_attractor_theorem
        and not report.infinite_dimensional_transfer_operator_constructed
        and report.finite_symbolic_control_only
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 463 Lorenz symbolic transfer control")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
