"""Work 692: Gram, edge, factor, and rigidity-stress residual adapters."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import combinations
import hashlib
import json
from pathlib import Path

import distortion_cocycle as d688


IDENTIFIER = "Coh_poly/work692-gram-rigidity-residual/v1"
ARCHIVE_PATH = "evidence/gram-rigidity-residual-v1.json"
EXPECTED_REPORT_DIGEST = "a469b671644c874c13e7a8159b53e7965c62a244060138b0596c18a2bf144f0e"
SOURCE_PINS = (
    ("work-691.md", "f0f7770e6e4c4484cbb342e8fd2e145952cda9580708eaa24a991f887420b5d1"),
    ("apoly/cellular_distortion_transport.py", "43c59d66d611de505beffd77280857a9bdc3e4d3adfa7cc0e67fc1493178e941"),
    ("evidence/cellular-distortion-transport-v1.json", "0d4e4a40fd026fc70c8f0c1052062ef8bce0d264ef1fe31044ce0b2eb62cd6e9"),
    ("apoly/factorization_metric_fibres.py", "5c90b322189f3620ad299fa160827a0980053270d7c7dd644f752e7a61082400"),
    ("evidence/factorization-metric-fibres-v1.json", "4dbb7568afd6e1df3399e67cfd29813bb1899f1e686f2435cd940876537dc5c4"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def configuration(rows):
    return tuple(tuple(d688.F(value) for value in row) for row in rows)


def subtract(left, right):
    return tuple(x - y for x, y in zip(left, right))


def dot(left, right):
    return sum((x * y for x, y in zip(left, right)), d688.F(0))


def center(points):
    n = len(points)
    centroid = tuple(sum((point[j] for point in points), d688.F(0)) / n for j in range(len(points[0])))
    return tuple(subtract(point, centroid) for point in points)


def point_gram(points):
    return tuple(tuple(dot(left, right) for right in points) for left in points)


def squared_distance(left, right):
    delta = subtract(left, right)
    return dot(delta, delta)


def distance_matrix(points):
    return tuple(tuple(squared_distance(left, right) for right in points) for left in points)


def complete_edges(vertex_count):
    return tuple(combinations(range(vertex_count), 2))


def edge_lengths(points, edges):
    return tuple(squared_distance(points[i], points[j]) for i, j in edges)


def gram_edge_image(gram, edges):
    return tuple(gram[i][i] + gram[j][j] - 2 * gram[i][j] for i, j in edges)


def double_center(distances):
    n = len(distances)
    h = tuple(tuple(d688.F(i == j) - Fraction(1, n) for j in range(n)) for i in range(n))
    return d688.scalar(d688.mul(h, d688.mul(distances, h)), Fraction(-1, 2))


def rigidity_matrix(points, edges):
    n, dimension = len(points), len(points[0])
    rows = []
    for i, j in edges:
        delta = subtract(points[i], points[j])
        row = [d688.F(0)] * (n * dimension)
        for coordinate, value in enumerate(delta):
            row[i * dimension + coordinate] = value
            row[j * dimension + coordinate] = -value
        rows.append(tuple(row))
    return tuple(rows)


def rref(value):
    work = [list(row) for row in value]
    rows, columns = d688.shape(value)
    pivots = []
    pivot_row = 0
    for column in range(columns):
        pivot = next((row for row in range(pivot_row, rows) if work[row][column]), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        item = work[pivot_row][column]
        work[pivot_row] = [entry / item for entry in work[pivot_row]]
        for row in range(rows):
            if row != pivot_row and work[row][column]:
                ratio = work[row][column]
                work[row] = [x - ratio * y for x, y in zip(work[row], work[pivot_row])]
        pivots.append(column)
        pivot_row += 1
        if pivot_row == rows:
            break
    return tuple(tuple(row) for row in work), tuple(pivots)


def nullspace(value):
    reduced, pivots = rref(value)
    columns = len(value[0])
    free = tuple(column for column in range(columns) if column not in pivots)
    basis = []
    for free_column in free:
        vector = [d688.F(0)] * columns
        vector[free_column] = d688.F(1)
        for row, pivot in enumerate(pivots):
            vector[pivot] = -reduced[row][free_column]
        basis.append(tuple(vector))
    return tuple(basis)


def matvec(value, vector):
    return tuple(sum((x * y for x, y in zip(row, vector)), d688.F(0)) for row in value)


def stress_matrix(vertex_count, edges, stress):
    value = [[d688.F(0) for _ in range(vertex_count)] for _ in range(vertex_count)]
    for (i, j), weight in zip(edges, stress):
        value[i][j] -= weight
        value[j][i] -= weight
        value[i][i] += weight
        value[j][j] += weight
    return tuple(tuple(row) for row in value)


def block_diagonal(left, right):
    return tuple(tuple(row) + tuple(d688.F(0) for _ in range(len(right))) for row in left) + tuple(
        tuple(d688.F(0) for _ in range(len(left))) + tuple(row) for row in right
    )


def panels():
    triangle = configuration(((0, 0), (2, 0), (0, 3)))
    square = configuration(((0, 0), (1, 0), (1, 1), (0, 1)))
    rhombus = configuration(((0, 0), (1, 0), (Fraction(8, 5), Fraction(4, 5)), (Fraction(3, 5), Fraction(4, 5))))
    generic_k4 = configuration(((0, 0), (2, 0), (0, 3), (1, 1)))
    tri_edges = complete_edges(3)
    cycle_edges = ((0, 1), (1, 2), (2, 3), (3, 0))
    k4_edges = complete_edges(4)
    r_tri = rigidity_matrix(triangle, tri_edges)
    r_cycle = rigidity_matrix(square, cycle_edges)
    r_k4 = rigidity_matrix(generic_k4, k4_edges)
    stresses = nullspace(d688.transpose(r_k4))
    if len(stresses) != 1:
        raise AssertionError("expected one K4 stress")
    stress = stresses[0]
    omega = stress_matrix(4, k4_edges, stress)
    centered_k4 = center(generic_k4)
    coordinates = tuple(tuple(point[j] for point in centered_k4) for j in range(2))
    reachable_displacement = tuple(d688.F((3 * i + 1) % 5 - 2) for i in range(8))
    reachable_edge_derivative = tuple(2 * value for value in matvec(r_k4, reachable_displacement))
    unreachable = tuple(d688.F(i == next(q for q, value in enumerate(stress) if value)) for i in range(len(k4_edges)))
    return {
        "triangle_rank": d688.rank(r_tri),
        "triangle_expected_rank": 3,
        "triangle_stress_dimension": len(nullspace(d688.transpose(r_tri))),
        "cycle_rank": d688.rank(r_cycle),
        "cycle_flex_dimension_mod_rigid": len(nullspace(r_cycle)) - 3,
        "cycle_stress_dimension": len(nullspace(d688.transpose(r_cycle))),
        "square_rhombus_cycle_lengths_equal": edge_lengths(square, cycle_edges) == edge_lengths(rhombus, cycle_edges),
        "square_rhombus_complete_lengths_differ": edge_lengths(square, k4_edges) != edge_lengths(rhombus, k4_edges),
        "k4_rank": d688.rank(r_k4),
        "k4_expected_rank": 5,
        "k4_stress_dimension": len(stresses),
        "stress_left_kernel": matvec(d688.transpose(r_k4), stress) == tuple(d688.F(0) for _ in range(8)),
        "stress_matrix_kills_ones": matvec(omega, tuple(d688.F(1) for _ in range(4))) == tuple(d688.F(0) for _ in range(4)),
        "stress_matrix_kills_coordinates": all(matvec(omega, coordinate) == tuple(d688.F(0) for _ in range(4)) for coordinate in coordinates),
        "reachable_residual_annihilated": dot(stress, reachable_edge_derivative) == 0,
        "unreachable_residual_detected": dot(stress, unreachable) != 0,
        "centered_distance_reconstruction": all(double_center(distance_matrix(center(points))) == point_gram(center(points)) for points in (triangle, square, rhombus, generic_k4)),
        "rank_minor_constraint": d688.determinant(point_gram(center(generic_k4))) == 0 and d688.rank(point_gram(center(generic_k4))) == 2,
    }


def factor_panels():
    points = center(configuration(((0, 0), (2, 0), (0, 3), (1, 1))))
    q = ((d688.F(0), d688.F(-1)), (d688.F(1), d688.F(0)))
    rotated = tuple(tuple(sum((point[k] * q[k][j] for k in range(2)), d688.F(0)) for j in range(2)) for point in points)
    gram = point_gram(points)
    rotated_gram = point_gram(rotated)
    all_edges = complete_edges(len(points))
    perturbed = tuple(tuple(value + (d688.F(1) if i == 0 and j == 0 else d688.F(0)) for j, value in enumerate(point)) for i, point in enumerate(points))
    gram_delta = d688.sub(point_gram(perturbed), gram)
    edge_delta = tuple(x - y for x, y in zip(edge_lengths(perturbed, all_edges), edge_lengths(points, all_edges)))
    edge_from_gram_delta = gram_edge_image(gram_delta, all_edges)
    left = ((d688.F(2), d688.F(1)), (d688.F(1), d688.F(3)))
    right = ((d688.F(4),),)
    product = block_diagonal(left, right)
    cross = ((d688.F(2), d688.F(1), d688.F(1)), (d688.F(1), d688.F(3), d688.F(0)), (d688.F(1), d688.F(0), d688.F(4)))
    product_defect = d688.sub(cross, product)
    return {
        "orthogonal_factor_collision": points != rotated and gram == rotated_gram,
        "complete_edge_image_of_Gram_defect": edge_delta == edge_from_gram_delta,
        "complete_edges_reconstruct_centered_Gram": double_center(distance_matrix(points)) == gram,
        "product_metric_block_diagonal": product == block_diagonal(left, right),
        "cross_coupling_detected": product_defect != d688.zeros(3, 3),
        "cross_coupling_rank": d688.rank(product_defect),
    }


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
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True, separators=(",", ":")).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    rigidity: dict
    factors: dict
    full_distance_Gram_correspondence_exact: bool
    partial_edges_called_conservative: bool
    infinitesimal_stress_called_finite_infeasibility: bool
    Gram_called_integral_factor_classifier: bool
    metric_product_called_polynomial_factorization: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 692 source pin changed: {path}")
    rigidity = panels()
    factors = factor_panels()
    checks = (
        rigidity["triangle_rank"] == rigidity["triangle_expected_rank"],
        rigidity["triangle_stress_dimension"] == 0,
        rigidity["cycle_rank"] == 4,
        rigidity["cycle_flex_dimension_mod_rigid"] == 1,
        rigidity["cycle_stress_dimension"] == 0,
        rigidity["square_rhombus_cycle_lengths_equal"],
        rigidity["square_rhombus_complete_lengths_differ"],
        rigidity["k4_rank"] == rigidity["k4_expected_rank"],
        rigidity["k4_stress_dimension"] == 1,
        rigidity["stress_left_kernel"],
        rigidity["stress_matrix_kills_ones"],
        rigidity["stress_matrix_kills_coordinates"],
        rigidity["reachable_residual_annihilated"],
        rigidity["unreachable_residual_detected"],
        rigidity["centered_distance_reconstruction"],
        rigidity["rank_minor_constraint"],
        factors["orthogonal_factor_collision"],
        factors["complete_edge_image_of_Gram_defect"],
        factors["complete_edges_reconstruct_centered_Gram"],
        factors["product_metric_block_diagonal"],
        factors["cross_coupling_detected"],
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        rigidity=rigidity,
        factors=factors,
        full_distance_Gram_correspondence_exact=True,
        partial_edges_called_conservative=False,
        infinitesimal_stress_called_finite_infeasibility=False,
        Gram_called_integral_factor_classifier=False,
        metric_product_called_polynomial_factorization=False,
        failures=sum(not value for value in checks),
        conclusion=(
            "complete-edge-residuals-are-linear-images-of-Gram-residuals-"
            "while-partial-edge-loss-is-governed-locally-by-rigidity-and-"
            "dual-stress-classes-without-collapsing-realization-or-factor-notions"
        ),
        digest="",
    ))


def evidence_payload():
    report = build_report()
    r, f = report.rigidity, report.factors
    checks = {
        "triangle_rigid": r["triangle_rank"] == 3 and r["triangle_stress_dimension"] == 0,
        "cycle_has_one_flex": r["cycle_rank"] == 4 and r["cycle_flex_dimension_mod_rigid"] == 1,
        "partial_edge_collision": r["square_rhombus_cycle_lengths_equal"] and r["square_rhombus_complete_lengths_differ"],
        "K4_one_stress": r["k4_rank"] == 5 and r["k4_stress_dimension"] == 1,
        "stress_equilibrium": r["stress_left_kernel"] and r["stress_matrix_kills_ones"] and r["stress_matrix_kills_coordinates"],
        "stress_dual_checker": r["reachable_residual_annihilated"] and r["unreachable_residual_detected"],
        "distance_Gram_exact": r["centered_distance_reconstruction"] and report.full_distance_Gram_correspondence_exact,
        "rank_constraint_exact": r["rank_minor_constraint"],
        "factor_orbit_collision": f["orthogonal_factor_collision"],
        "Gram_defect_to_edges": f["complete_edge_image_of_Gram_defect"],
        "metric_product_cross_residual": f["product_metric_block_diagonal"] and f["cross_coupling_detected"],
        "partial_not_conservative": not report.partial_edges_called_conservative,
        "stress_scope_not_overclaimed": not report.infinitesimal_stress_called_finite_infeasibility,
        "Gram_not_integral_classifier": not report.Gram_called_integral_factor_classifier,
        "factor_notions_distinct": not report.metric_product_called_polynomial_factorization,
        "internal_checks": report.failures == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "report": canonical(report),
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), indent=2, sort_keys=True) + "\n").encode()


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


def self_check(freeze_digest=True, check_committed=True):
    report = build_report()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == evidence_bytes())
    if not (report.failures == 0 and report.digest == digest(replace(report, digest="")) and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST) and committed):
        raise AssertionError("Work 692 Gram rigidity residual")
    return report


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_evidence()
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2, sort_keys=True))
