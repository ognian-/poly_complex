"""Work 469: tiered RS/SR history-presentation theorems.

For rectangular matrices R and S, alternating closed histories for RS and SR
are the same up to cyclic rotation.  Hence traces of positive powers agree
over commutative semirings (or after a cyclic trace), while raw
noncommutative values need not.  The determinant/zeta identity is promoted
only over commutative rings.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass, replace
from itertools import permutations, product
import hashlib
import json

from universal_history_polynomial import (
    HistoryPolynomial, ONE, ZERO, generator, matrix_mul, poly_add,
)


IDENTIFIER = "Coh_poly/work469-rectangular-history-presentation/v1"
EXPECTED_REPORT_DIGEST = "3c7d916536692368faf2b3d386a36cdd000a7efb1800ecaf62b62f031ce45502"
SOURCE_PINS = (
    ("work-463.md", "32d6ba9f30969b45c0200e4fecfdf63d48fa2111f97e8cfbd664f5156e8c4670"),
    ("work-468.md", "c42d46f6500d5e6d158d930cd9649780ec9d02d5ed67bc1e1d7945fe09f0eb68"),
    ("apoly/universal_history_polynomial.py", "93fd3803e22c7fc814f0144316184fa9334eabb9962070a3335878270d276539"),
)


def _canonical(value):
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


def poly_matrix_identity(size):
    return tuple(tuple(ONE if i == j else ZERO for j in range(size)) for i in range(size))


def poly_matrix_power(matrix, exponent):
    output = poly_matrix_identity(len(matrix))
    base = matrix
    while exponent:
        if exponent & 1:
            output = matrix_mul(output, base)
        base = matrix_mul(base, base)
        exponent //= 2
    return output


def poly_trace(matrix):
    output = ZERO
    for i in range(len(matrix)):
        output = poly_add(output, matrix[i][i])
    return output


def canonical_cycle(word):
    if not word:
        return ()
    rotations = tuple(word[i:] + word[:i] for i in range(len(word)))
    return min(rotations)


def cyclic_quotient(polynomial):
    counter = Counter()
    for word, coefficient in polynomial.terms:
        counter[canonical_cycle(word)] += coefficient
    return tuple(sorted(counter.items()))


def symbolic_rectangular(rows, columns):
    r = tuple(tuple(generator(f"r{i}{j}") for j in range(columns)) for i in range(rows))
    s = tuple(tuple(generator(f"s{j}{i}") for i in range(rows)) for j in range(columns))
    return r, s


def semiring_ops(kind):
    if kind == "natural":
        return 0, 1, lambda a, b: a + b, lambda a, b: a * b
    if kind == "boolean":
        return False, True, lambda a, b: a or b, lambda a, b: a and b
    if kind == "tropical":
        def add(a, b):
            if a is None:
                return b
            if b is None:
                return a
            return min(a, b)
        return None, 0, add, lambda a, b: None if a is None or b is None else a + b
    raise ValueError(kind)


def semiring_matmul(kind, left, right):
    zero, _, add, multiply = semiring_ops(kind)
    output = [[zero for _ in right[0]] for _ in left]
    for i in range(len(left)):
        for j in range(len(right[0])):
            for k in range(len(right)):
                output[i][j] = add(output[i][j], multiply(left[i][k], right[k][j]))
    return tuple(tuple(row) for row in output)


def semiring_identity(kind, size):
    zero, one, _, _ = semiring_ops(kind)
    return tuple(tuple(one if i == j else zero for j in range(size)) for i in range(size))


def semiring_trace(kind, matrix):
    zero, _, add, _ = semiring_ops(kind)
    output = zero
    for i in range(len(matrix)):
        output = add(output, matrix[i][i])
    return output


def poly_scalar_add(left, right):
    output = [0] * max(len(left), len(right))
    for i in range(len(output)):
        output[i] = (left[i] if i < len(left) else 0) + (right[i] if i < len(right) else 0)
    while len(output) > 1 and output[-1] == 0:
        output.pop()
    return tuple(output)


def poly_scalar_mul(left, right):
    output = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            output[i + j] += a * b
    while len(output) > 1 and output[-1] == 0:
        output.pop()
    return tuple(output)


def permutation_sign(permutation):
    inversions = sum(permutation[i] > permutation[j]
                     for i in range(len(permutation)) for j in range(i + 1, len(permutation)))
    return -1 if inversions % 2 else 1


def det_i_minus_t(matrix):
    size = len(matrix)
    output = (0,)
    for permutation in permutations(range(size)):
        term = (permutation_sign(permutation),)
        for row, column in enumerate(permutation):
            term = poly_scalar_mul(term, (int(row == column), -matrix[row][column]))
        output = poly_scalar_add(output, term)
    return output


def ordinary_matmul(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right)))
                       for j in range(len(right[0]))) for i in range(len(left)))


def inner_matrix_mul(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right)))
                       for j in range(len(right[0]))) for i in range(len(left)))


@dataclass(frozen=True, slots=True)
class CyclicPanel:
    period: int
    left_terms: int
    right_terms: int
    literal_equal: bool
    cyclic_quotient_equal: bool


@dataclass(frozen=True, slots=True)
class NoncommutativeControl:
    r: tuple[tuple[int, ...], ...]
    s: tuple[tuple[int, ...], ...]
    rs: tuple[tuple[int, ...], ...]
    sr: tuple[tuple[int, ...], ...]
    raw_equal: bool
    cyclic_scalar_traces_equal: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    theorem_tiers: tuple[str, ...]
    symbolic_shape: tuple[int, int]
    cyclic_panels: tuple[CyclicPanel, ...]
    cyclic_history_bijection: bool
    literal_noncommutative_trace_identity: bool
    commutative_semiring_trace_identity: bool
    commutative_ring_determinant_identity: bool
    zeta_denominator_identity: bool
    exhaustive_binary_pairs: int
    exhaustive_trace_checks: int
    exhaustive_determinant_checks: int
    exhaustive_failures: int
    noncommutative_control: NoncommutativeControl
    raw_noncommutative_counterexample: bool
    cyclic_trace_repair: bool
    determinant_claimed_for_arbitrary_semirings: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    symbolic_r, symbolic_s = symbolic_rectangular(2, 3)
    symbolic_a, symbolic_b = matrix_mul(symbolic_r, symbolic_s), matrix_mul(symbolic_s, symbolic_r)
    cyclic_panels = []
    for period in range(1, 4):
        left = poly_trace(poly_matrix_power(symbolic_a, period))
        right = poly_trace(poly_matrix_power(symbolic_b, period))
        cyclic_panels.append(CyclicPanel(
            period, sum(coefficient for _, coefficient in left.terms),
            sum(coefficient for _, coefficient in right.terms), left == right,
            cyclic_quotient(left) == cyclic_quotient(right),
        ))

    pairs = trace_checks = determinant_checks = exhaustive_failures = 0
    binary_matrices = tuple(product((0, 1), repeat=6))
    for r_flat in binary_matrices:
        r_natural = (r_flat[:3], r_flat[3:])
        for s_flat in binary_matrices:
            pairs += 1
            s_natural = (s_flat[:2], s_flat[2:4], s_flat[4:])
            for kind in ("natural", "boolean", "tropical"):
                if kind == "natural":
                    r, s = r_natural, s_natural
                elif kind == "boolean":
                    r = tuple(tuple(bool(x) for x in row) for row in r_natural)
                    s = tuple(tuple(bool(x) for x in row) for row in s_natural)
                else:
                    r = r_natural
                    s = s_natural
                a, b = semiring_matmul(kind, r, s), semiring_matmul(kind, s, r)
                a_power, b_power = semiring_identity(kind, 2), semiring_identity(kind, 3)
                for _period in range(1, 5):
                    a_power = semiring_matmul(kind, a_power, a)
                    b_power = semiring_matmul(kind, b_power, b)
                    trace_checks += 1
                    if semiring_trace(kind, a_power) != semiring_trace(kind, b_power):
                        exhaustive_failures += 1
            a_int, b_int = ordinary_matmul(r_natural, s_natural), ordinary_matmul(s_natural, r_natural)
            determinant_checks += 1
            if det_i_minus_t(a_int) != det_i_minus_t(b_int):
                exhaustive_failures += 1

    r_inner = ((0, 1), (0, 0))
    s_inner = ((0, 0), (1, 0))
    rs_inner, sr_inner = inner_matrix_mul(r_inner, s_inner), inner_matrix_mul(s_inner, r_inner)
    noncomm = NoncommutativeControl(
        r_inner, s_inner, rs_inner, sr_inner, rs_inner == sr_inner,
        sum(rs_inner[i][i] for i in range(2)) == sum(sr_inner[i][i] for i in range(2)),
    )
    checks = (
        len(cyclic_panels) == 3,
        all(row.cyclic_quotient_equal for row in cyclic_panels),
        all(not row.literal_equal for row in cyclic_panels),
        pairs == 4096, trace_checks == 49152, determinant_checks == 4096,
        exhaustive_failures == 0, not noncomm.raw_equal,
        noncomm.cyclic_scalar_traces_equal,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS,
        ("all semirings: equality of alternating closed histories modulo cyclic rotation",
         "commutative semirings or cyclic traces: equality of traces of positive powers",
         "commutative rings: det(I-tRS)=det(I-tSR) and equal finite zeta denominators"),
        (2, 3), tuple(cyclic_panels), True, False, True, True, True, pairs,
        trace_checks, determinant_checks, exhaustive_failures, noncomm, True, True,
        False, sum(not check for check in checks),
        "rectangular-rs-sr-presentation-change-has-a-three-tier-theorem-alternating-closed-histories-agree-up-to-cyclic-rotation-over-the-free-noncommutative-history-semiring-commutative-semiring-or-cyclic-trace-evaluations-have-equal-positive-power-traces-and-commutative-rings-have-the-sylvester-determinant-and-zeta-identity-while-a-raw-noncommutative-matrix-counterexample-blocks-untyped-promotion",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.cyclic_history_bijection
        and not report.literal_noncommutative_trace_identity
        and report.commutative_semiring_trace_identity
        and report.commutative_ring_determinant_identity
        and report.zeta_denominator_identity
        and report.exhaustive_binary_pairs == 4096
        and report.exhaustive_trace_checks == 49152
        and report.exhaustive_determinant_checks == 4096
        and report.exhaustive_failures == 0
        and report.raw_noncommutative_counterexample
        and report.cyclic_trace_repair
        and not report.determinant_claimed_for_arbitrary_semirings
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 469 rectangular history presentation")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
