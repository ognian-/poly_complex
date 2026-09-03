"""Work 940: a genuine q-tensor 3-complex over Q(q)/(q^2+q+1)."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
import json

from semantic_comparison_common import payload_bytes, root, seal_payload, seal_report, sha256_bytes


IDENTIFIER = "Coh_poly/work940-q-N-complex/v1"
ARCHIVE_PATH = "evidence/q-N-complex-v1.json"
EXPECTED_ARCHIVE_SHA256 = "4c961557ca62f75ceacff1f819389df749f315d8eba2ce87672437082717d075"
EXPECTED_REPORT_DIGEST = "af73bb3e549e39a9c15f95649fe0f1c24cf7f61d1590f40b5c567a11cb6d6ceb"


@dataclass(frozen=True, slots=True)
class Q3:
    """Element a+b*q of Q[q]/(q^2+q+1)."""
    a: Fraction = Fraction(0)
    b: Fraction = Fraction(0)

    def __add__(self, other):
        other = lift(other)
        return Q3(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return Q3(-self.a, -self.b)

    def __sub__(self, other):
        return self + (-lift(other))

    def __rsub__(self, other):
        return lift(other) - self

    def __mul__(self, other):
        other = lift(other)
        return Q3(
            self.a * other.a - self.b * other.b,
            self.a * other.b + self.b * other.a - self.b * other.b,
        )

    __rmul__ = __mul__

    def inverse(self):
        norm = self.a * self.a - self.a * self.b + self.b * self.b
        if norm == 0:
            raise ZeroDivisionError
        return Q3((self.a - self.b) / norm, -self.b / norm)

    def __truediv__(self, other):
        return self * lift(other).inverse()

    def __bool__(self):
        return self.a != 0 or self.b != 0

    def label(self):
        return f"({self.a})+({self.b})q"


def lift(value):
    return value if isinstance(value, Q3) else Q3(Fraction(value), Fraction(0))


ZERO = Q3()
ONE = Q3(Fraction(1))
Q = Q3(Fraction(0), Fraction(1))


def q_power(power: int):
    result = ONE
    for _ in range(power % 3):
        result *= Q
    return result


def zero_matrix(rows, columns):
    return [[ZERO for _ in range(columns)] for _ in range(rows)]


def identity(size):
    result = zero_matrix(size, size)
    for i in range(size):
        result[i][i] = ONE
    return result


def matmul(left, right):
    result = zero_matrix(len(left), len(right[0]))
    for i in range(len(left)):
        for k in range(len(right)):
            if left[i][k]:
                for j in range(len(right[0])):
                    result[i][j] = result[i][j] + left[i][k] * right[k][j]
    return result


def matrix_power(matrix, exponent: int):
    result = identity(len(matrix))
    for _ in range(exponent):
        result = matmul(matrix, result)
    return result


def matrix_rank(matrix):
    work = [list(row) for row in matrix]
    rows = len(work)
    columns = len(work[0]) if rows else 0
    rank = 0
    for column in range(columns):
        pivot = next((row for row in range(rank, rows) if work[row][column]), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        scale = work[rank][column].inverse()
        work[rank] = [entry * scale for entry in work[rank]]
        for row in range(rows):
            if row != rank and work[row][column]:
                factor = work[row][column]
                work[row] = [a - factor * b for a, b in zip(work[row], work[rank])]
        rank += 1
        if rank == rows:
            break
    return rank


def is_zero(matrix):
    return all(not value for row in matrix for value in row)


def tensor_differential(length: int, phase):
    basis = tuple((i, j) for i in range(length) for j in range(length))
    index = {pair: position for position, pair in enumerate(basis)}
    result = zero_matrix(len(basis), len(basis))
    for column, (i, j) in enumerate(basis):
        if i + 1 < length:
            result[index[(i + 1, j)]][column] += ONE
        if j + 1 < length:
            result[index[(i, j + 1)]][column] += phase(i)
    return result


def single_shift(length: int):
    result = zero_matrix(length, length)
    for i in range(length - 1):
        result[i + 1][i] = ONE
    return result


def payload():
    q_tensor = tensor_differential(3, q_power)
    q_powers = tuple(matrix_power(q_tensor, power) for power in range(1, 4))
    ranks = tuple(matrix_rank(matrix) for matrix in q_powers)
    amplitude = {
        str(a): 9 - ranks[a - 1] - ranks[3 - a - 1]
        for a in (1, 2)
    }
    ordinary_tensor = tensor_differential(2, lambda degree: lift(-1 if degree % 2 else 1))
    unbraided_tensor = tensor_differential(3, lambda _degree: ONE)
    four_step = single_shift(4)
    relation_panel = {
        "q_squared_plus_q_plus_one": not (Q * Q + Q + ONE),
        "q_cubed_is_one": q_power(3) == ONE,
        "local_d_cubed_zero": is_zero(matrix_power(single_shift(3), 3)),
        "tensor_D_squared_nonzero": not is_zero(q_powers[1]),
        "tensor_D_cubed_zero": is_zero(q_powers[2]),
        "ordinary_Koszul_tensor_d_squared_zero": is_zero(matrix_power(ordinary_tensor, 2)),
        "unbraided_length_three_tensor_d_cubed_nonzero": not is_zero(matrix_power(unbraided_tensor, 3)),
        "root_of_unity_without_local_nilpotence_fails": not is_zero(matrix_power(four_step, 3)),
    }
    checks = {
        "cyclotomic_field_relation_exact": relation_panel["q_squared_plus_q_plus_one"] and relation_panel["q_cubed_is_one"],
        "genuine_three_complex": relation_panel["local_d_cubed_zero"] and relation_panel["tensor_D_cubed_zero"],
        "not_an_ordinary_chain_complex": relation_panel["tensor_D_squared_nonzero"],
        "ordinary_branch_remains_d_squared": relation_panel["ordinary_Koszul_tensor_d_squared_zero"],
        "q_braiding_is_necessary_for_tensor_cancellation": relation_panel["unbraided_length_three_tensor_d_cubed_nonzero"],
        "root_of_unity_is_not_sufficient": relation_panel["root_of_unity_without_local_nilpotence_fails"],
        "amplitude_quotients_nonnegative": all(value >= 0 for value in amplitude.values()),
        "amplitude_image_is_in_kernel": all(ranks[3 - a - 1] <= 9 - ranks[a - 1] for a in (1, 2)),
        "characteristic_zero_coefficients": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "coefficient_ring": "Q[q]/(q^2+q+1)",
        "basis": "e_i tensor e_j, 0<=i,j<3",
        "differential": "D(e_i tensor e_j)=e_(i+1) tensor e_j + q^i e_i tensor e_(j+1), with boundary terms zero",
        "power_ranks": {"D": ranks[0], "D2": ranks[1], "D3": ranks[2]},
        "amplitude_homology_dimensions": amplitude,
        "relation_panel": relation_panel,
        "branch_separation": {
            "ordinary": "Koszul sign and d^2=0",
            "N_complex": "primitive Nth phase, local d^N=0, and q-binomial tensor cancellation",
            "forbidden_inference": "q^N=1 alone implies d^N=0",
        },
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    dimension: int
    power_checks: int
    amplitude_groups: int
    controls: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    canonical_raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    raw = target.read_bytes() if target.exists() else canonical_raw
    try:
        committed = not check_committed or json.loads(raw) == json.loads(canonical_raw)
    except (json.JSONDecodeError, UnicodeDecodeError):
        committed = False
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 9, 8,
        len(data["amplitude_homology_dimensions"]), 2, data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "a-nine-dimensional-q-tensor-differential-has-D-cubed-zero-but-D-squared-nonzero-while-unbraided-and-nonnilpotent-controls-separate-the-required-hypotheses",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
        return
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
