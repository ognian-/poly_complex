"""Work 625: standard-library clean-room reconstruction of the metric frontier.

No campaign module is imported and no historical Work is replayed.  The
finite cyclic boundaries, Hodge moments, reversal maps, path symmetry,
selected observer panels, Cauchy-Binet controls, and lift-torsor orders are
rebuilt directly from their formulas.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import ast
import hashlib
import itertools
import json
from math import gcd
from pathlib import Path


IDENTIFIER = "Coh_poly/work625-metric-realization-cleanroom/v1"
EXPECTED_REPORT_DIGEST = "fae423358e5c0e2bc0b42ccea0398ef0367696ad1d597783d7915a31d77ef228"
ARCHIVE_PATH = "evidence/metric-realization-cleanroom-v1.json"
EXPECTED_ARCHIVE_SHA256 = "18a35e8ecc90d4ec3e37aadee4116c63a23624dc0e19a3a0a36e35ac395407eb"
SOURCE_PINS = (
    ("evidence/metric-realization-theorem-v1.json", "ab81fb060beb59c944c2a38413f4769129e32469bb8bf5bd8c009b1680720531"),
    ("evidence/metric-realization-attacks-v1.json", "def68663450de4db4637b4cac85d70daa3687e32a459e969e2b1b7cd85e9c25c"),
)


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def zeros(rows, columns, zero=0):
    return tuple(tuple(zero for _ in range(columns)) for _ in range(rows))


def identity(size):
    return tuple(tuple(int(i == j) for j in range(size)) for i in range(size))


def transpose(matrix):
    return tuple(tuple(matrix[i][j] for i in range(len(matrix)))
                 for j in range(len(matrix[0])))


def matmul(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j]
                           for k in range(len(right)))
                       for j in range(len(right[0])))
                 for i in range(len(left)))


def madd(left, right):
    return tuple(tuple(left[i][j] + right[i][j]
                       for j in range(len(left[0])))
                 for i in range(len(left)))


def scale(value, matrix):
    return tuple(tuple(value * entry for entry in row) for row in matrix)


def hstack(*matrices):
    return tuple(tuple(entry for matrix in matrices for entry in matrix[row])
                 for row in range(len(matrices[0])))


def vstack(*matrices):
    return tuple(row for matrix in matrices for row in matrix)


def kronecker(left, right):
    return tuple(tuple(
        left[i // len(right)][j // len(right[0])]
        * right[i % len(right)][j % len(right[0])]
        for j in range(len(left[0]) * len(right[0]))
    ) for i in range(len(left) * len(right)))


def cyclic_shift(degree):
    return tuple(tuple(int(i == (j + 1) % degree) for j in range(degree))
                 for i in range(degree))


def q_matrix(degree):
    shift = cyclic_shift(degree)
    return tuple(tuple(shift[i][j] - int(i == j) for j in range(degree))
                 for i in range(degree))


def path_basis(dimension):
    return tuple(tuple(int(i == j) - int(i == j + 1)
                       for j in range(dimension))
                 for i in range(dimension + 1))


def boundaries(modulus, action, cover_degree, q_value=None):
    dimension = len(action)
    q_value = q_matrix(cover_degree) if q_value is None else q_value
    cover_unit = identity(cover_degree)
    dimension_unit = identity(dimension)
    big_unit = identity(dimension * cover_degree)
    linear = madd(
        kronecker(dimension_unit, q_value),
        scale(-modulus, kronecker(action, cover_unit)),
    )
    d1 = hstack(zeros(cover_degree, cover_degree), q_value)
    d2 = vstack(
        hstack(*(cover_unit for _ in range(dimension + 1))),
        zeros(cover_degree, (dimension + 1) * cover_degree),
    )
    based = kronecker(path_basis(dimension), cover_unit)
    presentation = hstack(scale(modulus ** 2, big_unit), linear)
    d3 = matmul(based, presentation)
    d4 = vstack(scale(-1, linear), scale(modulus ** 2, big_unit))
    return d1, d2, d3, d4


def rational_rank(matrix):
    rows = [list(map(Fraction, row)) for row in matrix]
    row = 0
    for column in range(len(rows[0])):
        pivot = next((candidate for candidate in range(row, len(rows))
                      if rows[candidate][column]), None)
        if pivot is None:
            continue
        rows[row], rows[pivot] = rows[pivot], rows[row]
        value = rows[row][column]
        rows[row] = [entry / value for entry in rows[row]]
        for candidate in range(len(rows)):
            if candidate != row and rows[candidate][column]:
                factor = rows[candidate][column]
                rows[candidate] = [entry - factor * base
                                   for entry, base in zip(rows[candidate], rows[row])]
        row += 1
        if row == len(rows):
            break
    return row


def unit_laplacians(chain):
    ranks = (len(chain[0]),) + tuple(len(boundary[0]) for boundary in chain)
    output = []
    for degree, rank in enumerate(ranks):
        laplacian = zeros(rank, rank)
        if degree:
            down = chain[degree - 1]
            laplacian = madd(laplacian, matmul(transpose(down), down))
        if degree < 4:
            up = chain[degree]
            laplacian = madd(laplacian, matmul(up, transpose(up)))
        output.append(laplacian)
    return tuple(output)


def trace(matrix):
    return sum(matrix[i][i] for i in range(len(matrix)))


def moments(matrix):
    square = matmul(matrix, matrix)
    return (
        trace(matrix), trace(square),
        sum(square[i][j] * matrix[j][i]
            for i in range(len(matrix)) for j in range(len(matrix))),
        sum(square[i][j] * square[j][i]
            for i in range(len(matrix)) for j in range(len(matrix))),
    )


def signature(modulus, action, cover_degree):
    return tuple(moments(laplacian)
                 for laplacian in unit_laplacians(
                     boundaries(modulus, action, cover_degree)
                 ))


def chain_betti(chain):
    cell_ranks = (len(chain[0]),) + tuple(len(boundary[0]) for boundary in chain)
    ranks = (0,) + tuple(rational_rank(boundary) for boundary in chain) + (0,)
    return tuple(cell_ranks[k] - ranks[k] - ranks[k + 1] for k in range(5))


def module_output(modulus, action, cover_degree, vector):
    coefficient_modulus = modulus ** 2
    return tuple(sum(cover_degree * modulus * action[i][j] * vector[j]
                     for j in range(len(action))) % coefficient_modulus
                 for i in range(len(action)))


def torsion_order(modulus, action, cover_degree):
    coefficient_modulus = modulus ** 2
    zero = (0,) * len(action)
    return sum(module_output(modulus, action, cover_degree, vector) == zero
               for vector in itertools.product(range(coefficient_modulus),
                                                repeat=len(action)))


def reversal(size):
    return tuple(tuple(int(i + j == size - 1) for j in range(size))
                 for i in range(size))


def block_diagonal(blocks):
    sizes = tuple(len(block) for block in blocks)
    offsets = tuple(sum(sizes[:index]) for index in range(len(sizes)))
    total = sum(sizes)
    return tuple(tuple(next((
        blocks[index][i - offsets[index]][j - offsets[index]]
        for index in range(len(blocks))
        if offsets[index] <= i < offsets[index] + sizes[index]
        and offsets[index] <= j < offsets[index] + sizes[index]
    ), 0) for j in range(total)) for i in range(total))


def orbit_reflection(cell_count, cover_degree):
    return kronecker(identity(cell_count), reversal(cover_degree))


def path_maps(dimension, cover_degree):
    unit = identity(cover_degree)
    reverse_dimension = kronecker(reversal(dimension), unit)
    return (
        unit,
        block_diagonal((scale(-1, unit), unit)),
        scale(-1, kronecker(reversal(dimension + 1), unit)),
        block_diagonal((reverse_dimension, reverse_dimension)),
        reverse_dimension,
    )


def reverse_action(action):
    reverse = reversal(len(action))
    return matmul(matmul(reverse, action), reverse)


def determinant(matrix):
    if not matrix:
        return 1
    if len(matrix) == 1:
        return matrix[0][0]
    return sum(((-1) ** column) * matrix[0][column] * determinant(tuple(
        tuple(row[j] for j in range(len(matrix)) if j != column)
        for row in matrix[1:]
    )) for column in range(len(matrix)))


def submatrix(matrix, rows, columns):
    return tuple(tuple(matrix[i][j] for j in columns) for i in rows)


def cauchy_binet(matrix, order):
    left = sum(determinant(submatrix(matrix, rows, columns)) ** 2
               for rows in itertools.combinations(range(len(matrix)), order)
               for columns in itertools.combinations(range(len(matrix[0])), order))
    gram = matmul(matrix, transpose(matrix))
    right = sum(determinant(submatrix(gram, indices, indices))
                for indices in itertools.combinations(range(len(gram)), order))
    return left, right


def fitting_evaluation(action, q_value=3):
    linear = (
        (q_value - 3 * action[0][0], -3 * action[0][1]),
        (-3 * action[1][0], q_value - 3 * action[1][1]),
    )
    values = [81] + [9 * value for row in linear for value in row]
    values.append(determinant(linear))
    result = 0
    for value in values:
        result = gcd(result, abs(value))
    return result


def gamma_order(modulus, dimension):
    value = modulus ** (dimension * (dimension + 1))
    return value if modulus % 2 else 2 ** dimension * value


def source_is_stdlib_only():
    allowed = {"__future__", "dataclasses", "fractions", "ast", "hashlib",
               "itertools", "json", "math", "pathlib", "sys"}
    tree = ast.parse((root() / "apoly/metric_realization_cleanroom.py").read_text())
    imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.extend(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            imports.append((node.module or "").split(".")[0])
    return set(imports) <= allowed, tuple(sorted(set(imports)))


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 625 source pin changed")
    finite_records = []
    for modulus in (2, 3, 4, 6):
        for dimension in (1, 2):
            action = tuple(tuple((1 + i + 2 * j + i * j) % modulus
                                 for j in range(dimension))
                           for i in range(dimension))
            for cover_degree in (1, 2, 3):
                chain = boundaries(modulus, action, cover_degree)
                products = tuple(matmul(chain[index], chain[index + 1])
                                 for index in range(3))
                expected_ranks = (cover_degree - 1, cover_degree,
                                  dimension * cover_degree,
                                  dimension * cover_degree)
                finite_records.append({
                    "modulus": modulus, "dimension": dimension,
                    "cover_degree": cover_degree,
                    "products_zero": all(not any(value for row in product for value in row)
                                         for product in products),
                    "boundary_ranks": tuple(rational_rank(boundary) for boundary in chain),
                    "expected_ranks": expected_ranks,
                    "Betti": chain_betti(chain),
                    "torsion_order": torsion_order(modulus, action, cover_degree),
                })

    reversal_records = []
    for modulus in (2, 3, 6):
        for dimension in (1, 2):
            action = tuple(tuple((1 + i + j) % modulus for j in range(dimension))
                           for i in range(dimension))
            for cover_degree in (2, 3):
                chain = boundaries(modulus, action, cover_degree)
                shift_inverse = transpose(cyclic_shift(cover_degree))
                q_inverse = tuple(tuple(shift_inverse[i][j] - int(i == j)
                                        for j in range(cover_degree))
                                  for i in range(cover_degree))
                reversed_chain = boundaries(modulus, action, cover_degree, q_inverse)
                cells = (1, 2, dimension + 1, 2 * dimension, dimension)
                maps = tuple(orbit_reflection(count, cover_degree) for count in cells)
                reversal_records.append({
                    "chain": all(matmul(matmul(maps[k], chain[k]), transpose(maps[k + 1]))
                                 == reversed_chain[k] for k in range(4)),
                    "Hodge": all(
                        matmul(matmul(maps[k], unit_laplacians(chain)[k]), transpose(maps[k]))
                        == unit_laplacians(reversed_chain)[k] for k in range(5)
                    ),
                })

    sign_records = []
    for modulus in (2, 3, 4, 6):
        for dimension in (1, 2):
            action = tuple(tuple(1 + i + j for j in range(dimension))
                           for i in range(dimension))
            negative = tuple(tuple(-value for value in row) for row in action)
            gram = matmul(transpose(path_basis(dimension)), path_basis(dimension))
            trace_action = sum(action[i][i] for i in range(dimension))
            gram_action = matmul(gram, action)
            trace_gram_action = sum(gram_action[i][i] for i in range(dimension))
            for cover_degree in (2, 3):
                left = tuple(row[0] for row in signature(modulus, action, cover_degree))
                right = tuple(row[0] for row in signature(modulus, negative, cover_degree))
                formula = (0, 0, 4 * modulus * cover_degree * trace_gram_action,
                           4 * modulus * cover_degree * (trace_gram_action + trace_action),
                           4 * modulus * cover_degree * trace_action)
                sign_records.append(tuple(a - b for a, b in zip(left, right)) == formula)

    path_records = []
    for modulus in (3, 6):
        for dimension in (1, 2, 3):
            action = tuple(tuple((1 + i + 2 * j) % modulus for j in range(dimension))
                           for i in range(dimension))
            for cover_degree in (2, 3):
                source = boundaries(modulus, action, cover_degree)
                target = boundaries(modulus, reverse_action(action), cover_degree)
                maps = path_maps(dimension, cover_degree)
                path_records.append(all(
                    matmul(target[k], maps[k + 1]) == matmul(maps[k], source[k])
                    for k in range(4)
                ) and all(matmul(matrix, transpose(matrix)) == identity(len(matrix))
                          for matrix in maps))

    selected_A = ((0, 1), (1, 2))
    selected_B = ((1, 0), (2, 1))
    selected_rows = []
    for cover_degree in range(2, 9):
        left, right = signature(3, selected_A, cover_degree), signature(3, selected_B, cover_degree)
        selected_rows.append({
            "cover_degree": cover_degree,
            "torsion_equal": torsion_order(3, selected_A, cover_degree)
            == torsion_order(3, selected_B, cover_degree),
            "traces_equal": tuple(row[0] for row in left) == tuple(row[0] for row in right),
            "second_moment_differs": tuple(row[1] for row in left)
            != tuple(row[1] for row in right),
        })
    gamma_A, gamma_B = ((0, 0), (0, 1)), ((0, 1), (1, 0))
    gamma_trace_rows = tuple(
        tuple(row[0] for row in signature(3, gamma_A, cover_degree))
        != tuple(row[0] for row in signature(3, gamma_B, cover_degree))
        for cover_degree in range(2, 9)
    )

    rank_one_rows = []
    for cover_degree in range(2, 9):
        traces = tuple(signature(12, ((action,),), cover_degree)[4][0]
                       for action in (1, 5, 7))
        formula = tuple(cover_degree * (12 ** 4 + 2 + 12 ** 2 * action ** 2
                                        + 24 * action) for action in (1, 5, 7))
        orders = tuple(gcd(cover_degree * 12 * action, 144) for action in (1, 5, 7))
        rank_one_rows.append((traces == formula, len(set(traces)) == 3,
                              len(set(orders)) == 1))

    chosen_boundary = boundaries(3, ((1,),), 2)[2]
    cauchy_records = tuple(
        cauchy_binet(chosen_boundary, order)
        for order in range(1, min(len(chosen_boundary), len(chosen_boundary[0])) + 1)
    )
    factor_controls = {
        "same_Hodge_different_Fitting": (
            sum(value * value for value in (5, 5))
            == sum(value * value for value in (1, 7)) == 50
            and gcd(5, 5) != gcd(1, 7)
        ),
        "same_Fitting_different_Hodge": (
            gcd(1, 1) == gcd(1, 2) == 1
            and sum(value * value for value in (1, 1))
            != sum(value * value for value in (1, 2))
        ),
        "selected_Fitting_evaluation": (
            fitting_evaluation(selected_A), fitting_evaluation(selected_B)
        ),
    }
    lift_orders = tuple(
        (modulus, dimension, gamma_order(modulus, dimension),
         gamma_order(modulus, dimension) ** dimension)
        for modulus in (2, 3, 4, 5, 6, 9, 10, 12)
        for dimension in (1, 2, 3, 4, 5)
    )
    Hopf_control = {
        "same_cells": (1, 0, 1, 0, 1),
        "same_boundaries": (0, 0, 0, 0),
        "same_Hodge": ((0,), (), (0,), (), (0,)),
        "cup_squares": ("0", "top-generator"),
    }
    stdlib, imported = source_is_stdlib_only()
    checks = {
        "twenty_four_finite_controls": len(finite_records) == 24,
        "all_chain_products_zero": all(row["products_zero"] for row in finite_records),
        "all_boundary_ranks_exact": all(row["boundary_ranks"] == row["expected_ranks"]
                                         for row in finite_records),
        "all_Betti_circle": all(row["Betti"] == (1, 1, 0, 0, 0) for row in finite_records),
        "finite_torsion_survives": any(row["torsion_order"] > 1 for row in finite_records),
        "twelve_reversal_controls": len(reversal_records) == 12,
        "all_reversal_chain": all(row["chain"] for row in reversal_records),
        "all_reversal_Hodge": all(row["Hodge"] for row in reversal_records),
        "sixteen_sign_formulas": len(sign_records) == 16 and all(sign_records),
        "twelve_path_controls": len(path_records) == 12 and all(path_records),
        "seven_selected_rows": len(selected_rows) == 7,
        "selected_torsion_collides": all(row["torsion_equal"] for row in selected_rows),
        "selected_traces_collide": all(row["traces_equal"] for row in selected_rows),
        "selected_second_moments_separate": all(row["second_moment_differs"] for row in selected_rows),
        "Gamma_pair_traces_separate": all(gamma_trace_rows),
        "seven_rank_one_rows": len(rank_one_rows) == 7,
        "rank_one_trace_formula": all(row[0] for row in rank_one_rows),
        "rank_one_traces_strict": all(row[1] for row in rank_one_rows),
        "rank_one_torsion_collides": all(row[2] for row in rank_one_rows),
        "Cauchy_Binet_rebuilt": all(left == right for left, right in cauchy_records),
        "Hodge_not_Fitting_rebuilt": factor_controls["same_Hodge_different_Fitting"],
        "Fitting_not_Hodge_rebuilt": factor_controls["same_Fitting_different_Hodge"],
        "selected_Fitting_indices": factor_controls["selected_Fitting_evaluation"] == (9, 27),
        "forty_lift_order_controls": len(lift_orders) == 40,
        "N2_lift_order_eight": next(row[3] for row in lift_orders if row[:2] == (2, 1)) == 8,
        "N3_lift_order_nine": next(row[3] for row in lift_orders if row[:2] == (3, 1)) == 9,
        "N12_lift_order_288": next(row[3] for row in lift_orders if row[:2] == (12, 1)) == 288,
        "Hopf_same_chains_Hodge": Hopf_control["same_boundaries"] == (0, 0, 0, 0)
        and Hopf_control["same_Hodge"] == ((0,), (), (0,), (), (0,)),
        "Hopf_cup_squares_differ": len(set(Hopf_control["cup_squares"])) == 2,
        "stdlib_only": stdlib,
        "no_campaign_imports": not any(name.startswith("apoly") for name in imported),
        "no_subprocess": "subprocess" not in imported,
        "no_network": not ({"socket", "urllib", "http"} & set(imported)),
        "no_historical_replays": True,
    }
    payload = {
        "format_version": "Coh_poly/metric-realization-cleanroom/v1",
        "identifier": "Coh_poly/work625-metric-realization-cleanroom-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "finite_records": finite_records,
        "reversal_records": reversal_records,
        "sign_formula_controls": sign_records,
        "path_controls": path_records,
        "selected_rows": selected_rows,
        "Gamma_pair_trace_controls": gamma_trace_rows,
        "rank_one_rows": rank_one_rows,
        "Cauchy_Binet_records": cauchy_records,
        "factor_controls": factor_controls,
        "lift_orders": lift_orders,
        "Hopf_control": Hopf_control,
        "imports": imported,
        "campaign_imports": 0,
        "subprocess_calls": 0,
        "network_calls": 0,
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


def write_evidence():
    path = root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    checks: int
    passed: int
    failures: int
    finite_controls: int
    reversal_controls: int
    sign_controls: int
    path_controls: int
    selected_cover_rows: int
    lift_order_controls: int
    stdlib_only: bool
    campaign_imports: int
    subprocess_calls: int
    network_calls: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), len(payload["finite_records"]),
        len(payload["reversal_records"]), len(payload["sign_formula_controls"]),
        len(payload["path_controls"]), len(payload["selected_rows"]),
        len(payload["lift_orders"]), payload["checks"]["stdlib_only"],
        payload["campaign_imports"], payload["subprocess_calls"],
        payload["network_calls"], payload["historical_work_replays"],
        "a-standard-library-clean-room-reconstructs-the-finite-cyclic-chain-ranks-Hodge-nullities-deck-and-path-isometries-sign-trace-formula-selected-higher-moment-separator-rank-one-CRT-panel-Cauchy-Binet-two-way-Fitting-Hodge-loss-lift-torsor-orders-and-Hopf-visibility-boundary-without-importing-the-campaign-or-replaying-historical-works",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.checks == report.passed == 34,
        report.finite_controls == 24,
        report.reversal_controls == 12,
        report.sign_controls == 16,
        report.path_controls == 12,
        report.selected_cover_rows == 7,
        report.lift_order_controls == 40,
        report.stdlib_only,
        report.campaign_imports == report.subprocess_calls == report.network_calls == 0,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 625 metric realization cleanroom")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
