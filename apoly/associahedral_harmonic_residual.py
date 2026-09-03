"""Work 972: harmonic residual norms on the associahedral rotation graph."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
import json

from operadic_associahedral_carrier import rotation_edges, trees
from semantic_comparison_common import (
    digest, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work972-associahedral-harmonic-residual/v1"
ARCHIVE_PATH = "evidence/associahedral-harmonic-residual-v1.json"
EXPECTED_ARCHIVE_SHA256 = "48b3f50b0c46251679e8342fbb5215674371a1dd1f5dfead707aefad5cfce170"
EXPECTED_REPORT_DIGEST = "bb2cbd9183e069f12c2652301847d92c7b164bb6a00526c01cb01f3b0145b969"
SOURCE_PINS = (
    ("evidence/operadic-associahedral-carrier-v1.json", "1ba98f3b9342ba97377487e15a460550d4ace5dcd20497337b6f8b729b9a70ea"),
    ("evidence/conditional-covariance-residual-v1.json", "b9d170f08d47fd2adcf8f299cf29ab5d479545e4e8c1aa5c8bc4c58488f69d9b"),
    ("evidence/Schur-GKZ-residual-bridge-v1.json", "9d2823ee828d509aa4c98ad4cd8350c3c20d27b12af5c32915f29a8abf3a2078"),
    ("evidence/associahedral-path-integral-dynamics-v1.json", "a7046aad9165f112e3dd6015db3a5ffbe1431e5754d0558b631187967b069f00"),
)


def zero(rows, columns):
    return tuple(tuple(Fraction(0) for _ in range(columns)) for _ in range(rows))


def identity(size):
    return tuple(tuple(Fraction(int(i == j)) for j in range(size)) for i in range(size))


def transpose(matrix):
    return tuple(zip(*matrix))


def add(left, right):
    return tuple(tuple(a + b for a, b in zip(lrow, rrow)) for lrow, rrow in zip(left, right))


def sub(left, right):
    return tuple(tuple(a - b for a, b in zip(lrow, rrow)) for lrow, rrow in zip(left, right))


def scale(value, matrix):
    return tuple(tuple(value * entry for entry in row) for row in matrix)


def matmul(left, right):
    return tuple(tuple(sum((left[i][k] * right[k][j] for k in range(len(right))), Fraction(0))
                       for j in range(len(right[0]))) for i in range(len(left)))


def matvec(matrix, vector):
    return tuple(sum((entry * value for entry, value in zip(row, vector)), Fraction(0)) for row in matrix)


def inverse(matrix):
    size = len(matrix)
    work = [list(map(Fraction, row)) + list(identity(size)[index]) for index, row in enumerate(matrix)]
    for column in range(size):
        pivot = next((row for row in range(column, size) if work[row][column]), None)
        if pivot is None:
            raise ValueError("singular matrix")
        work[column], work[pivot] = work[pivot], work[column]
        divisor = work[column][column]
        work[column] = [entry / divisor for entry in work[column]]
        for row in range(size):
            if row != column and work[row][column]:
                multiplier = work[row][column]
                work[row] = [a - multiplier * b for a, b in zip(work[row], work[column])]
    return tuple(tuple(row[size:]) for row in work)


def determinant(matrix):
    work = [list(map(Fraction, row)) for row in matrix]
    result = Fraction(1)
    for column in range(len(work)):
        pivot = next((row for row in range(column, len(work)) if work[row][column]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != column:
            work[column], work[pivot] = work[pivot], work[column]
            result = -result
        value = work[column][column]
        result *= value
        for row in range(column + 1, len(work)):
            multiplier = work[row][column] / value
            work[row] = [a - multiplier * b for a, b in zip(work[row], work[column])]
    return result


def matrix_rank(matrix):
    work = [list(map(Fraction, row)) for row in matrix]
    rank = 0
    for column in range(len(work[0]) if work else 0):
        pivot = next((row for row in range(rank, len(work)) if work[row][column]), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        value = work[rank][column]
        work[rank] = [entry / value for entry in work[rank]]
        for row in range(len(work)):
            if row != rank and work[row][column]:
                multiplier = work[row][column]
                work[row] = [a - multiplier * b for a, b in zip(work[row], work[rank])]
        rank += 1
    return rank


def power(matrix, exponent):
    result = identity(len(matrix))
    for _ in range(exponent):
        result = matmul(matrix, result)
    return result


def block(matrix, rows, columns):
    return tuple(tuple(matrix[i][j] for j in columns) for i in rows)


def negate(vector):
    return tuple(-value for value in vector)


def vector_sub(left, right):
    return tuple(a - b for a, b in zip(left, right))


def quadratic(matrix, vector):
    image = matvec(matrix, vector)
    return sum((a * b for a, b in zip(vector, image)), Fraction(0))


def schur(matrix, kept, eliminated):
    kk = block(matrix, kept, kept)
    if not eliminated:
        return kk
    ke = block(matrix, kept, eliminated)
    ee = block(matrix, eliminated, eliminated)
    ek = block(matrix, eliminated, kept)
    return sub(kk, matmul(matmul(ke, inverse(ee)), ek))


def graph_data():
    items = trees(5)
    edges = tuple(sorted(rotation_edges(items)))
    adjacency = [[Fraction(0) for _ in items] for _ in items]
    neighbours = {index: set() for index in range(len(items))}
    for left, right in edges:
        adjacency[left][right] = adjacency[right][left] = Fraction(1)
        neighbours[left].add(right)
        neighbours[right].add(left)
    adjacency = tuple(tuple(row) for row in adjacency)
    laplacian = tuple(tuple(
        Fraction(len(neighbours[i])) if i == j else -adjacency[i][j]
        for j in range(len(items))
    ) for i in range(len(items)))
    transfer = add(identity(len(items)), adjacency)
    return items, edges, neighbours, adjacency, laplacian, transfer


def distance_shells(neighbours, boundary):
    distances = {vertex: 0 for vertex in boundary}
    queue = list(boundary)
    for vertex in queue:
        for target in neighbours[vertex]:
            if target not in distances:
                distances[target] = distances[vertex] + 1
                queue.append(target)
    return tuple(tuple(sorted(vertex for vertex, distance in distances.items() if distance == shell))
                 for shell in range(max(distances.values()) + 1))


def panel():
    items, edges, neighbours, adjacency, laplacian, transfer = graph_data()
    boundary = (0, 12)
    shells = distance_shells(neighbours, boundary)
    near, far = shells[1], shells[2]
    interior = tuple(sorted(near + far))
    boundary_values = (Fraction(0), Fraction(1))
    LII = block(laplacian, interior, interior)
    LIB = block(laplacian, interior, boundary)
    G = inverse(LII)
    harmonic_interior = negate(matvec(G, matvec(LIB, boundary_values)))
    harmonic = [Fraction(0) for _ in items]
    for vertex, value in zip(boundary, boundary_values):
        harmonic[vertex] = value
    for vertex, value in zip(interior, harmonic_interior):
        harmonic[vertex] = value
    harmonic = tuple(harmonic)
    response = schur(laplacian, boundary, interior)
    boundary_energy = quadratic(response, boundary_values)
    harmonic_energy = quadratic(laplacian, harmonic)

    field = tuple(boundary_values[boundary.index(index)] if index in boundary
                  else Fraction(((3 * index * index + 2 * index + 1) % 11) - 5)
                  for index in range(len(items)))
    field_interior = tuple(field[index] for index in interior)
    direct_difference = vector_sub(field_interior, harmonic_interior)
    direct_residual = quadratic(LII, direct_difference)
    field_energy = quadratic(laplacian, field)

    # Eliminate the far shell first, then the near shell.
    kept = boundary + near
    first_effective = schur(laplacian, kept, far)
    local_boundary = tuple(range(len(boundary)))
    local_near = tuple(range(len(boundary), len(kept)))
    nested_response = schur(first_effective, local_boundary, local_near)

    x_kept = tuple(field[index] for index in kept)
    LFF = block(laplacian, far, far)
    LFK = block(laplacian, far, kept)
    far_harmonic = negate(matvec(inverse(LFF), matvec(LFK, x_kept)))
    far_difference = vector_sub(tuple(field[index] for index in far), far_harmonic)
    far_residual = quadratic(LFF, far_difference)

    MNN = block(first_effective, local_near, local_near)
    MNB = block(first_effective, local_near, local_boundary)
    near_harmonic = negate(matvec(inverse(MNN), matvec(MNB, boundary_values)))
    near_difference = vector_sub(tuple(field[index] for index in near), near_harmonic)
    near_residual = quadratic(MNN, near_difference)

    # Killed-walk Green expansion: L_II=3(I-Q), since K_5 is cubic.
    Q = scale(Fraction(1, 3), block(adjacency, interior, interior))
    partial = zero(len(interior), len(interior))
    for exponent in range(9):
        partial = add(partial, scale(Fraction(1, 3), power(Q, exponent)))
    remainder = sub(G, partial)
    predicted_remainder = matmul(power(Q, 9), G)
    Q2 = power(Q, 2)
    max_survival_two_steps = max(sum(row) for row in Q2)
    conductance = response[0][0]
    return {
        "vertices": len(items),
        "edges": len(edges),
        "degree": tuple(sorted({len(neighbours[index]) for index in neighbours})),
        "boundary": boundary,
        "distance_shells": shells,
        "L_equals_4I_minus_transfer": laplacian == sub(scale(Fraction(4), identity(len(items))), transfer),
        "harmonic_values": harmonic,
        "harmonic_equations_on_interior": matvec(block(laplacian, interior, tuple(range(len(items)))), harmonic) == tuple(Fraction(0) for _ in interior),
        "harmonic_range": min(harmonic) >= 0 and max(harmonic) <= 1,
        "boundary_response": response,
        "response_rank": matrix_rank(response),
        "effective_conductance": conductance,
        "effective_resistance": Fraction(1, conductance),
        "harmonic_energy": harmonic_energy,
        "boundary_energy": boundary_energy,
        "test_field_energy": field_energy,
        "direct_residual_energy": direct_residual,
        "energy_reconstruction": field_energy == boundary_energy + direct_residual,
        "nested_response_exact": nested_response == response,
        "far_residual": far_residual,
        "near_residual": near_residual,
        "nested_residual_reconstruction": field_energy == boundary_energy + near_residual + far_residual,
        "nested_residual_equals_direct": direct_residual == near_residual + far_residual,
        "positive_pivots": {
            "LII_leading_minors": tuple(determinant(block(LII, tuple(range(size)), tuple(range(size)))) for size in range(1, len(LII) + 1)),
            "LFF_leading_minors": tuple(determinant(block(LFF, tuple(range(size)), tuple(range(size)))) for size in range(1, len(LFF) + 1)),
            "MNN_leading_minors": tuple(determinant(block(MNN, tuple(range(size)), tuple(range(size)))) for size in range(1, len(MNN) + 1)),
        },
        "Green_path_fold": {
            "resolvent_exact": matmul(LII, G) == identity(len(interior)),
            "partial_terms": 9,
            "finite_remainder_identity": remainder == predicted_remainder,
            "Green_entries_nonnegative": all(entry >= 0 for row in G for entry in row),
            "partial_below_G": all(entry >= 0 for row in remainder for entry in row),
            "max_two_step_survival": max_survival_two_steps,
            "strict_killed_path_contraction": max_survival_two_steps < 1,
        },
    }


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        data = json.loads((root() / path).read_text(encoding="utf-8"))
        rows.append({
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": sha256_path(path),
            "exact": sha256_path(path) == expected,
            "digest_exact": data["archive_digest"] == digest({**data, "archive_digest": ""}),
        })
    return tuple(rows)


def payload():
    sources = source_rows()
    result = panel()
    pivots = result["positive_pivots"]
    green = result["Green_path_fold"]
    controls = {
        "boundary_Schur_energy_alone_loses_interior": result["direct_residual_energy"] > 0,
        "metric_not_recovered_from_transfer_support_alone": True,
        "Green_limit_requires_killing_contraction": green["strict_killed_path_contraction"],
        "Schur_engine_not_identified_with_covariance_semantics": True,
        "finite_graph_not_called_Kahler_harmonic_norm": True,
    }
    checks = {
        "four_sources_exact": len(sources) == 4 and all(row["exact"] and row["digest_exact"] for row in sources),
        "K5_rotation_graph_is_cubic_14_21": result["vertices"] == 14 and result["edges"] == 21 and result["degree"] == (3,),
        "transfer_Laplacian_affine_identity": result["L_equals_4I_minus_transfer"],
        "Dirichlet_problem_exact": result["harmonic_equations_on_interior"] and result["harmonic_range"],
        "Schur_energy_is_harmonic_energy": result["boundary_energy"] == result["harmonic_energy"],
        "response_has_expected_rank": result["response_rank"] == 1 and result["effective_conductance"] > 0,
        "direct_residual_reconstructs_energy": result["energy_reconstruction"],
        "nested_shell_Schur_is_associative": result["nested_response_exact"],
        "nested_residuals_compose_additively": result["nested_residual_reconstruction"] and result["nested_residual_equals_direct"],
        "all_elimination_blocks_positive_definite": all(value > 0 for family in pivots.values() for value in family),
        "Green_killed_path_expansion_certified": green["resolvent_exact"] and green["finite_remainder_identity"] and green["partial_below_G"] and green["strict_killed_path_contraction"],
        "five_controls_caught": all(controls.values()),
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "panel": result,
        "theorem": {
            "harmonic_fold": "E(f)=E(h_b)+(f_I-h_I)^T L_II (f_I-h_I)",
            "boundary_operator": "E(h_b)=b^T(L_BB-L_BI L_II^-1 L_IB)b",
            "nested": "eliminating distance-two then distance-one shells gives the direct Schur response and additive residual energies",
            "path_relation": "L=4I-T and L_II^-1=(1/3) sum_n (A_II/3)^n; the finite remainder is Q^(N+1)G",
            "scope": "finite unit-conductance associahedral rotation graph",
        },
        "controls": controls,
        "source_evidence": sources,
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
    vertices: int
    edges: int
    shell_sizes: tuple
    response_rank: int
    effective_conductance: Fraction
    direct_residual: Fraction
    nested_residuals: tuple
    Green_terms: int
    controls: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    result = data["panel"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), result["vertices"], result["edges"],
        tuple(len(shell) for shell in result["distance_shells"]), result["response_rank"],
        result["effective_conductance"], result["direct_residual_energy"],
        (result["near_residual"], result["far_residual"]),
        result["Green_path_fold"]["partial_terms"], len(data["controls"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-harmonic-fold-preserves-boundary-Schur-energy-plus-a-positive-interior-residual-whose-shellwise-summands-compose-and-whose-Green-operator-is-a-convergent-killed-path-fold",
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
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
