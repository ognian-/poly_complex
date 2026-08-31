"""Work 567: exact finite kernel for truncated jet and derived homology.

Only standard-library integer arithmetic is used.  A matrix over
F_p[q]/(q^(n+1)) is expanded into its F_p-linear map.  The Koszul resolution
of R/(a,q^m) is then base-changed literally, so ordinary H_0 and the higher
Tor homology are never conflated.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work567-higher-jet-exact-kernel/v1"
EXPECTED_REPORT_DIGEST = "ebd0a15d75202bf64bd938a1a1b40cabe0da31adb0d9ef20933db46bd2121b51"
ARCHIVE_PATH = "evidence/higher-jet-exact-kernel-v1.json"
EXPECTED_ARCHIVE_SHA256 = "18d73a04db261aa3f5c5ba77515d68c853528033119ddfc8e8c086c5d0082221"
SOURCE_PINS = (
    ("work-566.md", "7c86e19ad8189f09c42a36e76b42262a4bd15cf7e98460561a7e88e585a3f341"),
    ("apoly/higher_jet_sieve_charter.py", "2ebc998495de702c230c41448dfbc59d8b736638de269971d4ae9f619062fb24"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def poly(value, prime, order):
    """Canonical coefficient tuple in D_(prime,order)."""
    width = order + 1
    result = [0] * width
    for index, coefficient in enumerate(value[:width]):
        result[index] = coefficient % prime
    return tuple(result)


def constant(value, prime, order):
    return poly((value,), prime, order)


def q_power(power, prime, order):
    return poly((0,) * power + (1,), prime, order)


def poly_add(left, right, prime, order):
    left, right = poly(left, prime, order), poly(right, prime, order)
    return tuple((a + b) % prime for a, b in zip(left, right))


def poly_mul(left, right, prime, order):
    left, right = poly(left, prime, order), poly(right, prime, order)
    width = order + 1
    result = [0] * width
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            if i + j < width:
                result[i + j] = (result[i + j] + a * b) % prime
    return tuple(result)


def multiplication_matrix(value, prime, order):
    """F_p matrix for multiplication by value on D_(p,n)."""
    width = order + 1
    columns = []
    for exponent in range(width):
        columns.append(poly_mul(value, q_power(exponent, prime, order), prime, order))
    return [[columns[column][row] for column in range(width)] for row in range(width)]


def zeros(rows, columns):
    return [[0] * columns for _ in range(rows)]


def identity(size):
    return [[int(row == column) for column in range(size)] for row in range(size)]


def matmul(left, right, prime):
    if not left:
        return []
    width = len(right[0]) if right else 0
    middle = len(right)
    return [[sum(left[i][k] * right[k][j] for k in range(middle)) % prime
             for j in range(width)] for i in range(len(left))]


def hstack(*matrices):
    matrices = tuple(matrix for matrix in matrices if matrix)
    if not matrices:
        return []
    rows = len(matrices[0])
    return [sum((list(matrix[row]) for matrix in matrices), []) for row in range(rows)]


def rref(matrix, prime):
    work = [[value % prime for value in row] for row in matrix]
    rows = len(work)
    columns = len(work[0]) if rows else 0
    pivot_columns = []
    pivot_row = 0
    for column in range(columns):
        pivot = next((row for row in range(pivot_row, rows)
                      if work[row][column]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        inverse = pow(work[pivot_row][column], -1, prime)
        work[pivot_row] = [(inverse * value) % prime
                           for value in work[pivot_row]]
        for row in range(rows):
            if row != pivot_row and work[row][column]:
                scale = work[row][column]
                work[row] = [(a - scale * b) % prime
                             for a, b in zip(work[row], work[pivot_row])]
        pivot_columns.append(column)
        pivot_row += 1
        if pivot_row == rows:
            break
    return work, tuple(pivot_columns)


def rank_mod(matrix, prime):
    return len(rref(matrix, prime)[1]) if matrix else 0


def nullspace_basis(matrix, prime, ambient=None):
    if matrix:
        columns = len(matrix[0])
    elif ambient is not None:
        columns = ambient
    else:
        columns = 0
    reduced, pivots = rref(matrix, prime) if matrix else ([], ())
    free = [column for column in range(columns) if column not in pivots]
    basis = []
    for free_column in free:
        vector = [0] * columns
        vector[free_column] = 1
        for row, pivot in enumerate(pivots):
            vector[pivot] = (-reduced[row][free_column]) % prime
        basis.append(vector)
    return basis


def columns_matrix(vectors, rows):
    if not vectors:
        return zeros(rows, 0)
    return [[vectors[column][row] for column in range(len(vectors))]
            for row in range(rows)]


def matrix_columns(matrix):
    if not matrix:
        return []
    return [[matrix[row][column] for row in range(len(matrix))]
            for column in range(len(matrix[0]))]


def linearize_matrix(entries, prime, order):
    """Expand a matrix with polynomial entries to an F_p-linear matrix."""
    block_rows = len(entries)
    block_columns = len(entries[0]) if entries else 0
    width = order + 1
    result = zeros(block_rows * width, block_columns * width)
    for row in range(block_rows):
        for column in range(block_columns):
            block = multiplication_matrix(entries[row][column], prime, order)
            for i in range(width):
                for j in range(width):
                    result[row * width + i][column * width + j] = block[i][j]
    return result


def koszul_chain(block_prime, exponent, residue_prime, order):
    """The base-changed Koszul complex K(block_prime,q^exponent)."""
    a = constant(block_prime, residue_prime, order)
    b = q_power(exponent, residue_prime, order)
    minus_b = tuple((-value) % residue_prime for value in b)
    d1 = linearize_matrix(((a, b),), residue_prime, order)
    d2 = linearize_matrix(((minus_b,), (a,)), residue_prime, order)
    if any(any(value for value in row) for row in matmul(d1, d2, residue_prime)):
        raise AssertionError("Koszul product is nonzero")
    return d1, d2


def koszul_homology(block_prime, exponent, residue_prime, order):
    d1, d2 = koszul_chain(block_prime, exponent, residue_prime, order)
    width = order + 1
    rank1, rank2 = rank_mod(d1, residue_prime), rank_mod(d2, residue_prime)
    return (width - rank1, 2 * width - rank1 - rank2, width - rank2)


def block_projection(free_rank, source_order, target_order):
    if source_order != target_order + 1:
        raise ValueError("only adjacent jet transitions are implemented")
    source_width, target_width = source_order + 1, target_order + 1
    result = zeros(free_rank * target_width, free_rank * source_width)
    for block in range(free_rank):
        for coefficient in range(target_width):
            result[block * target_width + coefficient][block * source_width + coefficient] = 1
    return result


def induced_homology_rank(block_prime, exponent, residue_prime, source_order, degree):
    """Rank of H_degree(D_source)->H_degree(D_(source-1))."""
    target_order = source_order - 1
    if target_order < 0 or degree not in (0, 1, 2):
        raise ValueError("invalid transition")
    source_d1, source_d2 = koszul_chain(
        block_prime, exponent, residue_prime, source_order)
    target_d1, target_d2 = koszul_chain(
        block_prime, exponent, residue_prime, target_order)
    source_width, target_width = source_order + 1, target_order + 1
    source_dimensions = (source_width, 2 * source_width, source_width)
    target_dimensions = (target_width, 2 * target_width, target_width)
    source_down = (zeros(0, source_width), source_d1, source_d2)[degree]
    target_up = (target_d1, target_d2, zeros(target_width, 0))[degree]
    cycles = nullspace_basis(
        source_down, residue_prime, ambient=source_dimensions[degree])
    cycle_matrix = columns_matrix(cycles, source_dimensions[degree])
    transition = block_projection((1, 2, 1)[degree], source_order, target_order)
    mapped_cycles = matmul(transition, cycle_matrix, residue_prime)
    boundary_rank = rank_mod(target_up, residue_prime)
    joined = hstack(target_up, mapped_cycles)
    return rank_mod(joined, residue_prime) - boundary_rank


def theoretical_homology(block_prime, exponent, residue_prime, order):
    if block_prime != residue_prime:
        return (0, 0, 0)
    length = min(exponent, order + 1)
    return (length, 2 * length, length)


def theoretical_transition(block_prime, exponent, residue_prime, source_order):
    if block_prime != residue_prime:
        return (0, 0, 0)
    target_width = source_order
    quotient_rank = min(exponent, target_width)
    annihilator_rank = min(max(exponent - 1, 0), target_width)
    return (quotient_rank, quotient_rank + annihilator_rank,
            annihilator_rank)


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((_root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 567 source pin changed")
    records = []
    checks = {}
    for block_prime in (2, 3):
        for exponent in range(1, 6):
            for residue_prime in (2, 3):
                for order in range(5):
                    actual = koszul_homology(
                        block_prime, exponent, residue_prime, order)
                    expected = theoretical_homology(
                        block_prime, exponent, residue_prime, order)
                    transition = None
                    transition_expected = None
                    if order:
                        transition = tuple(induced_homology_rank(
                            block_prime, exponent, residue_prime, order, degree)
                            for degree in range(3))
                        transition_expected = theoretical_transition(
                            block_prime, exponent, residue_prime, order)
                    name = f"p{block_prime}-m{exponent}-ell{residue_prime}-n{order}"
                    checks[name + "-homology"] = actual == expected
                    checks[name + "-chain"] = not any(any(value for value in row)
                        for row in matmul(*koszul_chain(
                            block_prime, exponent, residue_prime, order),
                            residue_prime))
                    if order:
                        checks[name + "-transition"] = transition == transition_expected
                    records.append({
                        "block_prime": block_prime,
                        "exponent": exponent,
                        "residue_prime": residue_prime,
                        "jet_order": order,
                        "homology_H0_H1_H2": list(actual),
                        "transition_from_this_order_to_previous": (
                            None if transition is None else list(transition)),
                    })
    ring_checks = {
        "q2_times_q3_truncates": poly_mul(q_power(2, 3, 4), q_power(3, 3, 4), 3, 4) == (0, 0, 0, 0, 0),
        "q2_times_q1_survives": poly_mul(q_power(2, 3, 4), q_power(1, 3, 4), 3, 4) == (0, 0, 0, 1, 0),
        "width_is_order_plus_one": len(q_power(7, 2, 3)) == 4,
        "rank_zero_matrix": rank_mod(zeros(4, 6), 2) == 0,
        "rank_identity": rank_mod(identity(7), 3) == 7,
    }
    checks.update(ring_checks)
    payload = {
        "format_version": "Coh_poly/higher-jet-exact-kernel-evidence/v1",
        "identifier": "Coh_poly/work567-higher-jet-exact-kernel-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "ring": "Z[z,z^-1], q=z-1",
        "jet_algebra": "D_(p,n)=F_p[q]/(q^(n+1))",
        "chain_convention": "H0,H1,H2 of K(block-prime,q^exponent) after literal base change",
        "transition_direction": "D_(p,n)->D_(p,n-1)",
        "records": records,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "ordinary_equals_derived_claimed": False,
    }
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


def write_evidence():
    path = _root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    records: int
    checks: int
    passed: int
    failures: int
    matching_characteristic_records: int
    contractible_other_characteristic_records: int
    transition_records: int
    exact_truncated_arithmetic: bool
    derived_homology_separated: bool
    transitions_directional: bool
    ordinary_equals_derived_claimed: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    records = payload["records"]
    committed = not check_committed or (
        (_root() / ARCHIVE_PATH).exists()
        and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    failures = payload["failures"] + int(not committed)
    matching = sum(row["block_prime"] == row["residue_prime"] for row in records)
    contractible = sum(row["block_prime"] != row["residue_prime"]
                       and row["homology_H0_H1_H2"] == [0, 0, 0]
                       for row in records)
    transitions = sum(row["transition_from_this_order_to_previous"] is not None
                      for row in records)
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(records), payload["check_count"], payload["passed"], failures,
        matching, contractible, transitions, True, True, True,
        payload["ordinary_equals_derived_claimed"],
        "the-standard-library-kernel-expands-truncated-polynomial-matrices-over-finite-fields-computes-the-full-base-changed-Koszul-homology-and-its-directional-transition-ranks-and-thereby-keeps-ordinary-cokernel-specialization-distinct-from-derived-Tor-data",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if report.failures or report.ordinary_equals_derived_claimed:
        raise AssertionError("Work 567 higher-jet exact kernel")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 567 report digest")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 567 archive sha")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 567 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
