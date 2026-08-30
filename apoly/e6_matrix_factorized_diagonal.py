"""Work 422: an explicit matrix-factorized diagonal for E6.

The stabilized diagonal is a categorical identity-kernel candidate, unlike
the unary trace of one residue-field object.  Its literal diagonal restriction
is the Koszul sequence (3x^2,4y^3), whose quotient and residue port have rank
six.  A Morita chain map from End(K), and a chain map to normalized bars, are
kept separate.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from pathlib import Path
import hashlib
import json
import re


IDENTIFIER = "Coh_poly/work422-e6-matrix-factorized-diagonal/v1"
EXPECTED_REPORT_DIGEST = "20aecc6dbea793a0f3ea6dba43263479c4cacccd00a636e9ab5de67f49df15fb"
SOURCE_PINS = (
    ("apoly/e6_mf_boundary_bulk.py",
     "df9ee2e151112b2706b8d3f0e2a962258a432235ba95e8760a6238c385cff965",
     "Coh_poly/work409-e6-mf-boundary-bulk/v1",
     "696d7fa02c6b5e4a4c4174e3df2019f5a4c8edb508131de456d633b5cc28628b"),
    ("apoly/e6_mixed_bar_hpl.py",
     "7cb83b1be9812682fd7c4dcaea78af52f72eb4d0b72ddfd05a6314db1d8d2715",
     "Coh_poly/work421-e6-mixed-bar-hpl/v1",
     "3d862546906bb407dc96fe02038700bd7e22bcb03ebf740ee45163733c5c7cca"),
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


# Polynomial variables are (x,y,X,Y), with capitals the right copy.
Polynomial = dict[tuple[int, int, int, int], Fraction]
Matrix = tuple[tuple[Polynomial, ...], ...]
ZERO_POWER = (0, 0, 0, 0)


def p_clean(polynomial):
    return {powers: Fraction(value) for powers, value in polynomial.items()
            if value}


def p_add(*polynomials):
    answer = {}
    for polynomial in polynomials:
        for powers, value in polynomial.items():
            answer[powers] = answer.get(powers, Fraction(0)) + value
            if not answer[powers]:
                del answer[powers]
    return answer


def p_scale(polynomial, scalar):
    return p_clean({powers: Fraction(scalar) * value
                    for powers, value in polynomial.items()})


def p_mul(left, right):
    answer = {}
    for first, a in left.items():
        for second, b in right.items():
            powers = tuple(x + y for x, y in zip(first, second, strict=True))
            answer[powers] = answer.get(powers, Fraction(0)) + a * b
    return p_clean(answer)


def monomial(variable=None, power=1, coefficient=1):
    powers = [0, 0, 0, 0]
    if variable is not None:
        powers[variable] = power
    return {tuple(powers): Fraction(coefficient)} if coefficient else {}


def matrix_zero(size=4):
    return [[{} for _ in range(size)] for _ in range(size)]


def matrix_mul(left, right):
    answer = matrix_zero(len(left))
    for row in range(len(left)):
        for column in range(len(left)):
            answer[row][column] = p_add(*(
                p_mul(left[row][inner], right[inner][column])
                for inner in range(len(left))
            ))
    return tuple(tuple(entry for entry in row) for row in answer)


def scalar_matrix(polynomial, size=4):
    return tuple(tuple(dict(polynomial) if row == column else {}
                       for column in range(size)) for row in range(size))


def diagonal_data():
    differences = (
        p_add(monomial(0), p_scale(monomial(2), -1)),
        p_add(monomial(1), p_scale(monomial(3), -1)),
    )
    divided = (
        p_add(monomial(0, 2), p_mul(monomial(0), monomial(2)),
              monomial(2, 2)),
        p_add(monomial(1, 3), p_mul(monomial(1, 2), monomial(3)),
              p_mul(monomial(1), monomial(3, 2)), monomial(3, 3)),
    )
    return differences, divided


def diagonal_factorization():
    differences, divided = diagonal_data()
    matrix = matrix_zero()
    for source in range(4):
        for index in range(2):
            sign = -1 if (source & ((1 << index) - 1)).bit_count() % 2 else 1
            if not source & (1 << index):
                target = source | (1 << index)
                polynomial = differences[index]
            else:
                target = source ^ (1 << index)
                polynomial = divided[index]
            matrix[target][source] = p_add(
                matrix[target][source], p_scale(polynomial, sign),
            )
    return tuple(tuple(entry for entry in row) for row in matrix)


def difference_potential():
    return p_add(monomial(0, 3), monomial(1, 4),
                 p_scale(monomial(2, 3), -1),
                 p_scale(monomial(3, 4), -1))


def diagonal_specialize(polynomial):
    answer = {}
    for (x, y, right_x, right_y), coefficient in polynomial.items():
        powers = (x + right_x, y + right_y)
        answer[powers] = answer.get(powers, Fraction(0)) + coefficient
    return {powers: value for powers, value in answer.items() if value}


def specialize_matrix(matrix):
    return tuple(tuple(diagonal_specialize(entry) for entry in row)
                 for row in matrix)


def determinant(matrix):
    work = [[Fraction(value) for value in row] for row in matrix]
    answer = Fraction(1)
    for column in range(len(work)):
        pivot = next((row for row in range(column, len(work))
                      if work[row][column]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            answer = -answer
        value = work[column][column]
        answer *= value
        work[column] = [entry / value for entry in work[column]]
        for row in range(column + 1, len(work)):
            scalar = work[row][column]
            if scalar:
                work[row] = [a - scalar * b
                             for a, b in zip(work[row], work[column], strict=True)]
    return answer


BASIS = ((0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2))


def residue_matrix():
    return tuple(tuple(
        Fraction(1, 12) if left[0] + right[0] == 1
        and left[1] + right[1] == 2 else Fraction(0)
        for right in BASIS) for left in BASIS)


@dataclass(frozen=True, slots=True)
class DiagonalPanel:
    potential: str
    matrix_size: int
    nonzero_entries: int
    square_residual_entries: int
    diagonal_difference_entries: int
    diagonal_divided_differences: tuple[str, str]
    diagonal_specialization_nonzero_entries: int
    diagonal_specialization_square_entries: int
    exact_identity_kernel: bool


def diagonal_panel():
    delta = diagonal_factorization()
    square = matrix_mul(delta, delta)
    target = scalar_matrix(difference_potential())
    specialized = specialize_matrix(delta)
    specialized_square = tuple(tuple(
        # Specialization of the difference potential is zero.
        diagonal_specialize(entry) for entry in row
    ) for row in square)
    residuals = sum(square[row][column] != target[row][column]
                    for row in range(4) for column in range(4))
    square_entries = sum(bool(entry) for row in specialized_square for entry in row)
    return DiagonalPanel(
        "x^3+y^4-X^3-Y^4", 4,
        sum(bool(entry) for row in delta for entry in row), residuals, 2,
        ("x^2+xX+X^2", "y^3+y^2Y+yY^2+Y^3"),
        sum(bool(entry) for row in specialized for entry in row),
        square_entries, not residuals and not square_entries,
    )


@dataclass(frozen=True, slots=True)
class TracePort:
    diagonal_regular_sequence: tuple[str, str]
    quotient_basis: tuple[tuple[int, int], ...]
    quotient_dimension: int
    decorated_identity_modes: int
    residue_determinant: Fraction
    residue_rank: int
    unary_object_trace_rank: int
    positive_length_or_bimodule_data_required: bool
    exact: bool


def trace_port():
    residue = residue_matrix()
    det = determinant(residue)
    return TracePort(
        ("3*x^2", "4*y^3"), BASIS, len(BASIS), len(BASIS), det,
        len(BASIS), 1, True,
        len(BASIS) == 6 and det == Fraction(-1, 2985984),
    )


@dataclass(frozen=True, slots=True)
class MoritaBoundary:
    identity_bimodule_kernel_literal: bool
    six_trace_modes_literal: bool
    end_k_to_diagonal_chain_map_literal: bool
    diagonal_to_normalized_bar_chain_map_literal: bool
    categorical_hh_isomorphism_claimed: bool
    exact_boundary: bool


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
    diagonal: DiagonalPanel
    trace_port: TracePort
    morita_boundary: MoritaBoundary
    attacks: tuple[Attack, ...]
    literal_matrix_factorized_diagonals: int
    categorical_trace_port_rank: int
    unary_trace_rank: int
    literal_end_k_morita_maps: int
    literal_diagonal_bar_maps: int
    predecessor_builders_called: int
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
    diagonal = diagonal_panel()
    port = trace_port()
    boundary = MoritaBoundary(True, True, False, False, False, True)
    attacks = (
        Attack("unary-is-diagonal", "replace the identity kernel by one object trace",
               port.unary_object_trace_rank < port.quotient_dimension,
               "the ranks are one and six respectively"),
        Attack("difference-potential-by-name", "omit divided differences",
               diagonal.exact_identity_kernel,
               "the literal four-by-four square is f_left-f_right"),
        Attack("diagonal-is-zero", "discard the kernel after setting left=right",
               diagonal.diagonal_specialization_nonzero_entries > 0,
               "the differential retains the regular sequence 3x^2,4y^3"),
        Attack("six-labels-are-morita", "infer an End(K) chain map from the quotient basis",
               not boundary.end_k_to_diagonal_chain_map_literal,
               "the source bimodule comparison is still absent"),
        Attack("diagonal-is-bar", "identify the stabilized diagonal with commutative bars",
               not boundary.diagonal_to_normalized_bar_chain_map_literal,
               "an explicit trace/HKR chain arrow remains required"),
        Attack("kernel-proves-category", "promote the full categorical equivalence",
               not boundary.categorical_hh_isomorphism_claimed,
               "only the identity kernel and its six-dimensional trace port are literal"),
    )
    checks = (
        pins, diagonal.exact_identity_kernel, port.exact,
        boundary.exact_boundary, all(row.rejected for row in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, diagonal, port, boundary, attacks,
        int(diagonal.exact_identity_kernel), port.quotient_dimension,
        port.unary_object_trace_rank, 0, 0, 0,
        sum(not check for check in checks),
        "the-explicit-matrix-factorized-diagonal-is-a-rank-six-categorical-trace-port-that-strictly-enlarges-the-unary-socle-route-while-the-EndK-Morita-and-diagonal-to-bar-chain-arrows-remain-open",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.diagonal.exact_identity_kernel and report.trace_port.exact
        and report.morita_boundary.exact_boundary
        and report.literal_matrix_factorized_diagonals == 1
        and report.categorical_trace_port_rank == 6
        and report.unary_trace_rank == 1
        and report.literal_end_k_morita_maps == 0
        and report.literal_diagonal_bar_maps == 0
        and report.predecessor_builders_called == 0
        and len(report.attacks) == 6 and all(row.rejected for row in report.attacks)
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 422 E6 matrix-factorized diagonal")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
