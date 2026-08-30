"""Work 436: a categorical source probe through affine connection traces.

The completed diagonal-to-bar arrow is now literal, but the compact-generator
Morita arrow is not.  This work probes the missing side without identifying
raw endomorphism words with Hochschild cycles.

For the stabilized residue-field factorization of x^3+y^4, the four closed
endomorphism representatives 1, theta_x, theta_y, theta_x theta_y are
constructed exactly.  The top-degree part of the affine connection-
supertrace formula is evaluated on all words of lengths zero, one, and two.
Positive lengths reach four Jacobi modes, while unary traces reach only the
socle.  Closure and the full tr_nabla chain equation remain explicit gates.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
from pathlib import Path
import hashlib
import json
import re
import sys


IDENTIFIER = "Coh_poly/work436-e6-categorical-source-probe/v1"
EXPECTED_REPORT_DIGEST = "a2d7cd490a099253412ae07ebbe0517e719e934aa2d1d7158e6028cbb3d23952"
SOURCE_PINS = (
    ("apoly/e6_completed_negative_cyclic_bridge.py",
     "b5459d5cd68f8ed8872f0488aff7eb35d45c590826ced0679ba14b5c8ce62a3c",
     "Coh_poly/work435-e6-completed-negative-cyclic-bridge/v1",
     "42eb8398ae9c71dec4aada564ff426bf877c55770354e3c20a77b534cf63a95e"),
    ("apoly/e6_mf_boundary_bulk.py",
     "df9ee2e151112b2706b8d3f0e2a962258a432235ba95e8760a6238c385cff965",
     "Coh_poly/work409-e6-mf-boundary-bulk/v1",
     "696d7fa02c6b5e4a4c4174e3df2019f5a4c8edb508131de456d633b5cc28628b"),
    ("apoly/e6_matrix_factorized_diagonal.py",
     "365b16c2eedbcc0a0fc8e529964003a3e009ab0f7b2a9786c9f1d4f2ee97b08f",
     "Coh_poly/work422-e6-matrix-factorized-diagonal/v1",
     "20aecc6dbea793a0f3ea6dba43263479c4cacccd00a636e9ab5de67f49df15fb"),
)
PRIMARY_REFERENCES = (
    ("Dyckerhoff compact generator", "https://arxiv.org/abs/0904.4713"),
    ("Polishchuk--Vaintrob boundary--bulk", "https://arxiv.org/abs/1002.2116"),
    ("Chung--Kim--Kim chain-level tr_nabla", "https://arxiv.org/abs/2109.14372"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _load(name, relative):
    spec = spec_from_file_location(name, _root() / relative)
    module = module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


negative = _load("_work435_negative_bridge", "apoly/e6_completed_negative_cyclic_bridge.py")
diagonal = _load("_work422_diagonal", "apoly/e6_matrix_factorized_diagonal.py")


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


Polynomial = dict[tuple[int, int], Fraction]
Matrix = tuple[tuple[Polynomial, ...], ...]
ZERO = (0, 0)
BASIS = (ZERO, (0, 1), (0, 2), (1, 0), (1, 1), (1, 2))


def p_add(*polynomials):
    answer = {}
    for polynomial in polynomials:
        for powers, coefficient in polynomial.items():
            answer[powers] = answer.get(powers, Fraction(0)) + coefficient
            if not answer[powers]:
                del answer[powers]
    return answer


def p_scale(polynomial, scalar):
    return {powers: Fraction(scalar) * coefficient
            for powers, coefficient in polynomial.items()
            if Fraction(scalar) * coefficient}


def p_mul(left, right):
    answer = {}
    for first, a in left.items():
        for second, b in right.items():
            powers = first[0] + second[0], first[1] + second[1]
            answer[powers] = answer.get(powers, Fraction(0)) + a * b
    return {powers: coefficient for powers, coefficient in answer.items()
            if coefficient}


def p_derivative(polynomial, variable):
    answer = {}
    for powers, coefficient in polynomial.items():
        exponent = powers[variable]
        if exponent:
            output = list(powers)
            output[variable] -= 1
            answer[tuple(output)] = coefficient * exponent
    return answer


def p_monomial(x=0, y=0, coefficient=1):
    return {(x, y): Fraction(coefficient)} if coefficient else {}


def matrix_zero(size=4):
    return [[{} for _ in range(size)] for _ in range(size)]


def matrix_add(*matrices):
    return tuple(tuple(p_add(*(matrix[row][column] for matrix in matrices))
                       for column in range(4)) for row in range(4))


def matrix_scale(matrix, scalar):
    return tuple(tuple(p_scale(entry, scalar) for entry in row) for row in matrix)


def matrix_mul(left, right):
    answer = matrix_zero()
    for row in range(4):
        for column in range(4):
            answer[row][column] = p_add(*(
                p_mul(left[row][inner], right[inner][column])
                for inner in range(4)
            ))
    return tuple(tuple(entry for entry in row) for row in answer)


def matrix_derivative(matrix, variable):
    return tuple(tuple(p_derivative(entry, variable) for entry in row)
                 for row in matrix)


def scalar_matrix(polynomial):
    return tuple(tuple(dict(polynomial) if row == column else {}
                       for column in range(4)) for row in range(4))


def operator(index, kind, polynomial=None):
    polynomial = polynomial or p_monomial()
    answer = matrix_zero()
    for source in range(4):
        sign = -1 if (source & ((1 << index) - 1)).bit_count() % 2 else 1
        if kind == "wedge" and not source & (1 << index):
            target = source | (1 << index)
        elif kind == "contraction" and source & (1 << index):
            target = source ^ (1 << index)
        else:
            continue
        answer[target][source] = p_scale(polynomial, sign)
    return tuple(tuple(entry for entry in row) for row in answer)


def supertrace(matrix):
    answer = {}
    for index, sign in enumerate((1, -1, -1, 1)):
        answer = p_add(answer, p_scale(matrix[index][index], sign))
    return answer


def residual_entries(matrix):
    return sum(bool(entry) for row in matrix for entry in row)


def endomorphism_differential(delta, matrix, parity):
    return matrix_add(matrix_mul(delta, matrix),
                      matrix_scale(matrix_mul(matrix, delta), -(-1) ** parity))


def residue_factorization():
    return matrix_add(
        operator(0, "wedge", p_monomial(x=1)),
        operator(0, "contraction", p_monomial(x=2)),
        operator(1, "wedge", p_monomial(y=1)),
        operator(1, "contraction", p_monomial(y=3)),
    )


def endomorphism_basis():
    identity = scalar_matrix(p_monomial())
    theta_x = matrix_add(
        operator(0, "wedge"),
        matrix_scale(operator(0, "contraction", p_monomial(x=1)), -1),
    )
    theta_y = matrix_add(
        operator(1, "wedge"),
        matrix_scale(operator(1, "contraction", p_monomial(y=2)), -1),
    )
    return {
        "1": (identity, 0),
        "theta_x": (theta_x, 1),
        "theta_y": (theta_y, 1),
        "theta_xy": (matrix_mul(theta_x, theta_y), 0),
    }


def wedge_matrix_forms(ax, ay, bx, by, second_matrix_parity):
    # (A_x dx+A_y dy)(B_x dx+B_y dy), including the tensor-product
    # sign from moving the first one-form past the second matrix.
    coefficient = matrix_add(matrix_mul(ax, by),
                             matrix_scale(matrix_mul(ay, bx), -1))
    return matrix_scale(coefficient, (-1) ** second_matrix_parity)


def connection_trace_top(word, entries):
    """Top form of the affine tr_nabla formula, oriented as Work 409."""
    matrices = [entries[name][0] for name in word]
    parities = [entries[name][1] for name in word]
    delta = residue_factorization()
    delta_x, delta_y = matrix_derivative(delta, 0), matrix_derivative(delta, 1)
    length = len(word) - 1
    if length == 0:
        r_squared = wedge_matrix_forms(delta_x, delta_y,
                                       delta_x, delta_y, 1)
        value = p_scale(supertrace(matrix_mul(matrices[0], r_squared)),
                        Fraction(1, 2))
    elif length == 1:
        alpha_x = matrix_derivative(matrices[1], 0)
        alpha_y = matrix_derivative(matrices[1], 1)
        r_alpha = matrix_scale(matrix_add(
            matrix_mul(delta_x, alpha_y),
            matrix_scale(matrix_mul(delta_y, alpha_x), -1),
        ), (-1) ** parities[1])
        alpha_r = matrix_scale(matrix_add(
            matrix_mul(alpha_x, delta_y),
            matrix_scale(matrix_mul(alpha_y, delta_x), -1),
        ), -1)
        value = p_scale(supertrace(matrix_mul(
            matrices[0], matrix_add(r_alpha, alpha_r),
        )), Fraction(-1, 2))
    elif length == 2:
        first_x = matrix_derivative(matrices[1], 0)
        first_y = matrix_derivative(matrices[1], 1)
        second_x = matrix_derivative(matrices[2], 0)
        second_y = matrix_derivative(matrices[2], 1)
        product_form = wedge_matrix_forms(first_x, first_y,
                                          second_x, second_y, parities[2])
        value = p_scale(supertrace(matrix_mul(matrices[0], product_form)),
                        Fraction(1, 2))
    else:
        value = {}
    # Match the x-then-y boundary--bulk orientation fixed in Work 409.
    return p_scale(value, -1)


def jacobi_reduce(polynomial):
    return {powers: coefficient for powers, coefficient in polynomial.items()
            if powers[0] < 2 and powers[1] < 3}


def jacobi_coordinates(polynomial):
    reduced = jacobi_reduce(polynomial)
    return tuple(reduced.get(powers, Fraction(0)) for powers in BASIS)


def rank(rows):
    work = [list(row) for row in rows if any(row)]
    row = 0
    for column in range(6):
        pivot = next((index for index in range(row, len(work))
                      if work[index][column]), None)
        if pivot is None:
            continue
        work[row], work[pivot] = work[pivot], work[row]
        scalar = work[row][column]
        work[row] = [entry / scalar for entry in work[row]]
        for index in range(len(work)):
            if index != row and work[index][column]:
                scalar = work[index][column]
                work[index] = [a - scalar * b
                               for a, b in zip(work[index], work[row], strict=True)]
        row += 1
    return row


def diagonal_unary_images():
    delta = diagonal.diagonal_factorization()

    def derivative(matrix, variable):
        def entry_derivative(polynomial):
            answer = {}
            for powers, coefficient in polynomial.items():
                exponent = powers[variable]
                if exponent:
                    output = list(powers)
                    output[variable] -= 1
                    answer[tuple(output)] = coefficient * exponent
            return answer
        return tuple(tuple(entry_derivative(entry) for entry in row)
                     for row in matrix)

    product_matrix = diagonal.scalar_matrix(diagonal.monomial())
    for variable in range(4):
        product_matrix = diagonal.matrix_mul(product_matrix,
                                             derivative(delta, variable))
    trace = {}
    for index, sign in enumerate((1, -1, -1, 1)):
        trace = diagonal.p_add(
            trace, diagonal.p_scale(product_matrix[index][index], sign),
        )
    rows = []
    for powers in BASIS:
        # Decorate by a left polynomial mode before diagonal restriction.
        decorated = diagonal.p_mul(trace, {
            (powers[0], powers[1], 0, 0): Fraction(1),
        })
        rows.append(jacobi_coordinates(diagonal.diagonal_specialize(decorated)))
    return tuple(rows), diagonal.diagonal_specialize(trace)


@dataclass(frozen=True, slots=True)
class EndomorphismPanel:
    factorization_square_failures: int
    closed_representatives: tuple[str, ...]
    closedness_failures: int
    theta_x_square_failures: int
    theta_y_square_failures: int
    cross_anticommutator_failures: int
    x_nullhomotopy_failures: int
    y_nullhomotopy_failures: int


@dataclass(frozen=True, slots=True)
class RawTraceImage:
    word_length: int
    word: tuple[str, ...]
    source_parity: int
    jacobi_coordinates: tuple[Fraction, ...]
    categorical_cycle_verified: bool


@dataclass(frozen=True, slots=True)
class ConnectionTracePanel:
    formula: str
    words_tested: int
    nonzero_raw_images: tuple[RawTraceImage, ...]
    unary_image_rank: int
    cumulative_rank_through_length_one: int
    cumulative_rank_through_length_two: int
    reached_modes: tuple[tuple[int, int], ...]
    missing_modes: tuple[tuple[int, int], ...]
    positive_length_cycle_corrections_constructed: int
    local_chain_map_verified: bool
    primary_reference: str


@dataclass(frozen=True, slots=True)
class SourceBoundary:
    diagonal_to_completed_bars_literal: bool
    diagonal_jacobi_modes: int
    diagonal_unary_trace_rank: int
    raw_endk_trace_rank: int
    completed_targets_attached: int
    endk_to_diagonal_chain_map_literal: bool
    categorical_chern_source_identified: bool
    decisive_missing_datum: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    primary_references: tuple[tuple[str, str], ...]
    endomorphisms: EndomorphismPanel
    connection_trace: ConnectionTracePanel
    source_boundary: SourceBoundary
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
    delta = residue_factorization()
    entries = endomorphism_basis()
    potential = p_add(p_monomial(x=3), p_monomial(y=4))
    factorization_failures = residual_entries(matrix_add(
        matrix_mul(delta, delta), matrix_scale(scalar_matrix(potential), -1),
    ))
    closedness = sum(residual_entries(endomorphism_differential(
        delta, matrix, parity,
    )) for matrix, parity in entries.values())
    theta_x, theta_y = entries["theta_x"][0], entries["theta_y"][0]
    identity = entries["1"][0]
    tx_square = residual_entries(matrix_add(
        matrix_mul(theta_x, theta_x), scalar_matrix(p_monomial(x=1)),
    ))
    ty_square = residual_entries(matrix_add(
        matrix_mul(theta_y, theta_y), scalar_matrix(p_monomial(y=2)),
    ))
    cross = residual_entries(matrix_add(matrix_mul(theta_x, theta_y),
                                        matrix_mul(theta_y, theta_x)))
    iota_x = operator(0, "contraction")
    iota_y = operator(1, "contraction")
    x_null = residual_entries(matrix_add(
        endomorphism_differential(delta, iota_x, 1),
        matrix_scale(scalar_matrix(p_monomial(x=1)), -1),
    ))
    y_null = residual_entries(matrix_add(
        endomorphism_differential(delta, iota_y, 1),
        matrix_scale(scalar_matrix(p_monomial(y=1)), -1),
    ))
    endomorphisms = EndomorphismPanel(
        factorization_failures, tuple(entries), closedness, tx_square,
        ty_square, cross, x_null, y_null,
    )

    raw = []
    all_rows_by_length = {0: [], 1: [], 2: []}
    total_words = 0
    for length in range(3):
        for word in product(entries, repeat=length + 1):
            total_words += 1
            coordinates = jacobi_coordinates(connection_trace_top(word, entries))
            all_rows_by_length[length].append(coordinates)
            if any(coordinates):
                parity = sum(entries[name][1] for name in word) % 2
                raw.append(RawTraceImage(
                    length, tuple(word), parity, coordinates, length == 0,
                ))
    unary_rank = rank(all_rows_by_length[0])
    length_one_rank = rank(all_rows_by_length[0] + all_rows_by_length[1])
    length_two_rank = rank(sum((all_rows_by_length[n] for n in range(3)), []))
    reached = tuple(BASIS[index] for index in range(6)
                    if any(row[index] for row in sum(all_rows_by_length.values(), [])))
    missing = tuple(powers for powers in BASIS if powers not in reached)
    trace_panel = ConnectionTracePanel(
        "sum_ji (-1)^J str(alpha0 R^j0 [nabla,alpha1] ... [nabla,alphan] R^jn)/(n+J)!; top degree",
        total_words, tuple(raw), unary_rank, length_one_rank, length_two_rank,
        reached, missing, 0, False, PRIMARY_REFERENCES[2][1],
    )

    diagonal_rows, diagonal_trace = diagonal_unary_images()
    diagonal_rank = rank(diagonal_rows)
    attached = sum(
        powers in reached
        and negative.standard_factorial_hkr(negative.leading_form(3, powers))
            == {(3, powers): Fraction(1)}
        for powers in BASIS
    )
    boundary = SourceBoundary(
        True, 6, diagonal_rank, length_two_rank, attached, False, False,
        "positive-length dg Hochschild cycles with their internal/multiplication/Connes corrections, equivalently an explicit compact-generator evaluation bimodule or full affine tr_nabla chain map",
    )
    checks = (
        pins, not factorization_failures, not closedness, not tx_square,
        not ty_square, not cross, not x_null, not y_null,
        unary_rank == 1, length_one_rank == 3, length_two_rank == 4,
        reached == ((0, 1), (0, 2), (1, 1), (1, 2)),
        missing == ((0, 0), (1, 0)), diagonal_rank == 1, attached == 4,
        bool(diagonal_trace), not trace_panel.local_chain_map_verified,
        not boundary.endk_to_diagonal_chain_map_literal,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins, PRIMARY_REFERENCES, endomorphisms,
        trace_panel, boundary, sum(not check for check in checks),
        "positive-length-affine-connection-supertraces-expand-the-raw-endomorphism-source-from-rank-one-to-four-jacobi-modes-but-the-two-missing-modes-and-unconstructed-dg-hochschild-corrections-prevent-promotion-to-the-EndK-Morita-or-categorical-Chern-source-map",
        "",
    ))


def verify(report, freeze_digest=True):
    source = report.source_boundary
    trace = report.connection_trace
    end = report.endomorphisms
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and end.factorization_square_failures == 0
        and end.closedness_failures == 0
        and end.theta_x_square_failures == 0
        and end.theta_y_square_failures == 0
        and end.cross_anticommutator_failures == 0
        and end.x_nullhomotopy_failures == 0 and end.y_nullhomotopy_failures == 0
        and trace.words_tested == 84 and trace.unary_image_rank == 1
        and trace.cumulative_rank_through_length_one == 3
        and trace.cumulative_rank_through_length_two == 4
        and trace.missing_modes == ((0, 0), (1, 0))
        and trace.positive_length_cycle_corrections_constructed == 0
        and not trace.local_chain_map_verified
        and source.diagonal_to_completed_bars_literal
        and source.diagonal_jacobi_modes == 6
        and source.diagonal_unary_trace_rank == 1
        and source.raw_endk_trace_rank == 4 and source.completed_targets_attached == 4
        and not source.endk_to_diagonal_chain_map_literal
        and not source.categorical_chern_source_identified
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 436 E6 categorical source probe")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
