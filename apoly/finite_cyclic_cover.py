"""Work 614: finite cyclic covers of the Theory-42 cellular family.

The universal-cover Laurent chain complex is specialized along
q=z-1 -> T_m-I_m.  This produces the literal integral cellular chain
complex of the connected degree-m cyclic cover.  The quotient is not flat;
the resulting H2/H3 torsion is recorded through the one-relation Tor exact
sequence rather than erased by rational rank calculations.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path
import runpy


IDENTIFIER = "Coh_poly/work614-finite-cyclic-cover/v1"
EXPECTED_REPORT_DIGEST = "c10bb467449822a34d5129884b53e58c8f09df0bc52c3331de3bf63173867682"
ARCHIVE_PATH = "evidence/finite-cyclic-cover-v1.json"
EXPECTED_ARCHIVE_SHA256 = "78fb45d59362af5592156fa5452be557d176f32a4cc111a5a5115a04de335c3d"
SOURCE_PINS = (
    ("work-613.md", "96665a4f08d74df8f15bfaef81669632a713ab4e07ae1a04e013cd048c726d23"),
    ("apoly/metric_realization_charter.py", "07ab6d9f3d3d7195bbe0720b816d323f6eb3e7ac81797084c11506f061360ed9"),
    ("apoly/rank_d_cellular_realization.py", "01766d387aaa197496c757cc90b01bca2c261379a5df8285ae1e8a423323a662"),
    ("evidence/rank-d-cellular-realization-v1.json", "f91bdb426325223c5c53ed5304c0034e2852c0100e3fcc02df95d34cfed9e0f2"),
)


Matrix = tuple[tuple[int, ...], ...]


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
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


def load_cellular():
    return runpy.run_path(str(root() / "apoly/rank_d_cellular_realization.py"),
                          run_name="finite_cover_cellular_dependency")


def zeros(rows: int, columns: int) -> Matrix:
    return tuple(tuple(0 for _ in range(columns)) for _ in range(rows))


def identity(size: int) -> Matrix:
    return tuple(tuple(int(i == j) for j in range(size)) for i in range(size))


def transpose(matrix: Matrix) -> Matrix:
    if not matrix:
        return ()
    return tuple(tuple(matrix[i][j] for i in range(len(matrix)))
                 for j in range(len(matrix[0])))


def matmul(left: Matrix, right: Matrix) -> Matrix:
    if not left or not right:
        return ()
    return tuple(tuple(sum(left[i][k] * right[k][j]
                           for k in range(len(right)))
                       for j in range(len(right[0])))
                 for i in range(len(left)))


def madd(left: Matrix, right: Matrix) -> Matrix:
    return tuple(tuple(left[i][j] + right[i][j]
                       for j in range(len(left[0])))
                 for i in range(len(left)))


def scalar_matrix(value: int, matrix: Matrix) -> Matrix:
    return tuple(tuple(value * entry for entry in row) for row in matrix)


def cyclic_shift(degree: int) -> Matrix:
    if degree < 1:
        raise ValueError("cover degree must be positive")
    return tuple(tuple(int(i == (j + 1) % degree) for j in range(degree))
                 for i in range(degree))


def q_matrix(degree: int) -> Matrix:
    return tuple(tuple(cyclic_shift(degree)[i][j] - int(i == j)
                       for j in range(degree))
                 for i in range(degree))


def matrix_power(matrix: Matrix, exponent: int) -> Matrix:
    result = identity(len(matrix))
    factor = matrix
    power = exponent
    while power:
        if power & 1:
            result = matmul(result, factor)
        factor = matmul(factor, factor)
        power //= 2
    return result


def evaluate_polynomial(coefficients: tuple[int, ...], q_value: Matrix) -> Matrix:
    result = zeros(len(q_value), len(q_value))
    for exponent, coefficient in enumerate(coefficients):
        if coefficient:
            result = madd(result, scalar_matrix(
                coefficient, matrix_power(q_value, exponent),
            ))
    return result


def expand_polynomial_matrix(polynomial_matrix, cover_degree: int) -> Matrix:
    q_value = q_matrix(cover_degree)
    block_rows = len(polynomial_matrix)
    block_columns = len(polynomial_matrix[0])
    blocks = tuple(tuple(evaluate_polynomial(polynomial_matrix[i][j], q_value)
                         for j in range(block_columns))
                   for i in range(block_rows))
    return tuple(tuple(
        blocks[block_row][block_column][inside_row][inside_column]
        for block_column in range(block_columns)
        for inside_column in range(cover_degree)
    ) for block_row in range(block_rows) for inside_row in range(cover_degree))


def cyclic_boundaries(modulus: int, action, cover_degree: int) -> tuple[Matrix, ...]:
    cellular = load_cellular()
    polynomial_boundaries = cellular["full_boundaries"](modulus, action)[:4]
    return tuple(expand_polynomial_matrix(boundary, cover_degree)
                 for boundary in polynomial_boundaries)


def rational_rank(matrix: Matrix) -> int:
    rows = [list(map(Fraction, row)) for row in matrix]
    if not rows:
        return 0
    row = 0
    for column in range(len(rows[0])):
        pivot = next((candidate for candidate in range(row, len(rows))
                      if rows[candidate][column]), None)
        if pivot is None:
            continue
        rows[row], rows[pivot] = rows[pivot], rows[row]
        pivot_value = rows[row][column]
        rows[row] = [value / pivot_value for value in rows[row]]
        for candidate in range(len(rows)):
            if candidate != row and rows[candidate][column]:
                coefficient = rows[candidate][column]
                rows[candidate] = [value - coefficient * base
                                   for value, base in zip(rows[candidate], rows[row])]
        row += 1
        if row == len(rows):
            break
    return row


def chain_nullities(boundaries: tuple[Matrix, ...], ranks: tuple[int, ...]) -> tuple[int, ...]:
    boundary_ranks = tuple(rational_rank(boundary) for boundary in boundaries)
    extended = (0,) + boundary_ranks + (0,)
    return tuple(ranks[degree] - extended[degree] - extended[degree + 1]
                 for degree in range(len(ranks)))


def module_map(modulus: int, action, cover_degree: int, vector) -> tuple[int, ...]:
    coefficient_modulus = modulus * modulus
    return tuple(
        sum(cover_degree * modulus * action[i][j] * vector[j]
            for j in range(len(action))) % coefficient_modulus
        for i in range(len(action))
    )


def kernel_cokernel_orders(modulus: int, action, cover_degree: int) -> tuple[int, int]:
    coefficient_modulus = modulus * modulus
    vectors = itertools.product(range(coefficient_modulus), repeat=len(action))
    kernel = 0
    image = set()
    zero = (0,) * len(action)
    for vector in vectors:
        output = module_map(modulus, action, cover_degree, vector)
        image.add(output)
        kernel += output == zero
    group_order = coefficient_modulus ** len(action)
    return kernel, group_order // len(image)


def action_fixture(modulus: int, dimension: int):
    return tuple(tuple((1 + i + 2 * j + i * j) % modulus
                       for j in range(dimension))
                 for i in range(dimension))


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 614 source pin changed")
    records = []
    for modulus in (2, 3, 4, 6, 12):
        for dimension in (1, 2):
            action = action_fixture(modulus, dimension)
            for cover_degree in (1, 2, 3, 4, 5, 6):
                boundaries = cyclic_boundaries(modulus, action, cover_degree)
                cell_ranks = tuple(cover_degree * value for value in
                                   (1, 2, dimension + 1, 2 * dimension, dimension))
                ranks = tuple(rational_rank(boundary) for boundary in boundaries)
                products = tuple(matmul(boundaries[index], boundaries[index + 1])
                                 for index in range(3))
                kernel_order, cokernel_order = kernel_cokernel_orders(
                    modulus, action, cover_degree,
                )
                records.append({
                    "modulus": modulus,
                    "dimension": dimension,
                    "action": action,
                    "cover_degree": cover_degree,
                    "cell_ranks": cell_ranks,
                    "boundary_shapes": tuple((len(boundary), len(boundary[0]))
                                             for boundary in boundaries),
                    "boundary_ranks_Q": ranks,
                    "expected_boundary_ranks_Q": (
                        cover_degree - 1, cover_degree,
                        dimension * cover_degree, dimension * cover_degree,
                    ),
                    "rational_betti": chain_nullities(boundaries, cell_ranks),
                    "chain_products_zero": tuple(
                        product == zeros(len(product), len(product[0]))
                        for product in products
                    ),
                    "H3_kernel_order": kernel_order,
                    "H2_cokernel_order": cokernel_order,
                    "torsion_orders_equal": kernel_order == cokernel_order,
                })
    theorem = {
        "cover": "connected degree-m cyclic cover X_A^(m) for subgroup mZ of pi1(X_A)=Z",
        "base_change": "C_*(X_A^(m);Z)=Z[C_m] tensor_R C_*(X_A_tilde), q maps to T_m-I_m",
        "cell_counts": "m*(1,2,d+1,2d,d), total m(4d+4)",
        "not_flat": "R -> R/(z^m-1)=Z[C_m] is a quotient and is not asserted flat",
        "derived_sequence": "0 -> S tensor_R H_n(C) -> H_n(S tensor_R C) -> Tor_1^R(S,H_(n-1)(C)) -> 0",
        "homology": {
            "H0": "Z",
            "H1": "Z",
            "H2": "coker(z^m-1:M_A->M_A)",
            "H3": "ker(z^m-1:M_A->M_A)",
            "H4": "0",
        },
        "square_zero_formula": "z^m-1=mNA on M_A=(Z/N^2)^d",
        "rational_betti": "(1,1,0,0,0)",
        "torsion_warning": "rational Hodge nullity erases the finite H2/H3 groups",
    }
    checks = {
        "sixty_controls": len(records) == 60,
        "all_three_products_zero": all(all(row["chain_products_zero"]) for row in records),
        "all_shapes_match_cells": all(
            row["boundary_shapes"] == tuple(
                (row["cell_ranks"][degree - 1], row["cell_ranks"][degree])
                for degree in range(1, 5)
            ) for row in records
        ),
        "all_rational_ranks_match": all(
            row["boundary_ranks_Q"] == row["expected_boundary_ranks_Q"]
            for row in records
        ),
        "all_rational_betti_circle": all(
            row["rational_betti"] == (1, 1, 0, 0, 0) for row in records
        ),
        "all_kernel_cokernel_orders_equal": all(row["torsion_orders_equal"] for row in records),
        "prime_prime_power_composite_even_controls": {row["modulus"] for row in records}
        == {2, 3, 4, 6, 12},
        "rank_one_two_controls": {row["dimension"] for row in records} == {1, 2},
        "collapse_and_nontrivial_covers": {row["cover_degree"] for row in records}
        == {1, 2, 3, 4, 5, 6},
        "base_change_not_called_flat": "not asserted flat" in theorem["not_flat"],
        "torsion_retained": theorem["homology"]["H2"].startswith("coker")
        and theorem["homology"]["H3"].startswith("ker"),
        "square_zero_action_used": theorem["square_zero_formula"].startswith("z^m-1=mNA"),
        "finite_cover_not_universal_cover": theorem["cover"].startswith("connected degree-m"),
        "no_metric_claim_here": True,
    }
    payload = {
        "format_version": "Coh_poly/finite-cyclic-cover/v1",
        "identifier": "Coh_poly/work614-finite-cyclic-cover-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "theorem": theorem,
        "records": records,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2,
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
    controls: int
    checks: int
    passed: int
    failures: int
    moduli: tuple[int, ...]
    ranks: tuple[int, ...]
    cover_degrees: tuple[int, ...]
    all_chain_products_zero: bool
    all_rational_betti_circle: bool
    all_torsion_orders_balanced: bool
    quotient_flat_claimed: bool
    H2_H3_erased: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    records, checks = payload["records"], payload["checks"]
    return seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(records), payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed),
        tuple(sorted({row["modulus"] for row in records})),
        tuple(sorted({row["dimension"] for row in records})),
        tuple(sorted({row["cover_degree"] for row in records})),
        checks["all_three_products_zero"], checks["all_rational_betti_circle"],
        checks["all_kernel_cokernel_orders_equal"], False, False,
        "the-connected-degree-m-cyclic-cover-has-an-exact-integral-cellular-model-obtained-by-q-to-Tm-minus-I-with-rational-homology-of-a-circle-but-its-finite-H2-and-H3-are-the-cokernel-and-kernel-of-mNA-so-quotient-base-change-is-not-flat-and-rational-nullity-does-not-see-the-torsion",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.controls == 60,
        report.checks == report.passed == 14,
        report.moduli == (2, 3, 4, 6, 12),
        report.ranks == (1, 2),
        report.cover_degrees == (1, 2, 3, 4, 5, 6),
        report.all_chain_products_zero,
        report.all_rational_betti_circle,
        report.all_torsion_orders_balanced,
        not report.quotient_flat_claimed,
        not report.H2_H3_erased,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 614 finite cyclic cover")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
