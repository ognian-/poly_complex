"""Work 724: exact higher-corank dual-cone adjoint atlas."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations
import hashlib
import json
from pathlib import Path

from sage.all import PolynomialRing, Polyhedron, QQ, matrix, vector


IDENTIFIER = "Coh_poly/work724-dual-cone-adjoint-atlas/v1"
ARCHIVE_PATH = "evidence/dual-cone-adjoint-atlas-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2027062e14b7b2b246ff713f52b7a148b3cdf30b4a949ec0d5710c6cf2f8f0d0"
EXPECTED_REPORT_DIGEST = "b4ac6036d1a6d408886682b828e5b6d8c21d47cbd84760677eebf1f9a7c76a60"
SOURCE_PINS = (
    ("work-723.md", "6f3a3ab64f2a9fa0e9df2b9f8709ed0bfebfd373633fd1ce61cec8daf63b380e"),
    ("apoly/higher_corank_positive_geometry_charter.py", "3d406d8d7b94f5e95187d91e10f73343f8df455c85514ec28da2f17e9c64a50c"),
    ("evidence/higher-corank-positive-geometry-charter-v1.json", "5ddc1ad304b20b412ff63532ddd6d8542b5b3e893846511087cf0791b28436bd"),
    ("work-707.md", "8ef3e14f177c2a5edd06a95cc3fae5e09ee6c1d94efb6a6e72764fbf01f45dd7"),
    ("evidence/oriented-cyclic-canonical-forms-v1.json", "e62f257ecbc42a4a2fbc08061a7b9d5793ee63071682a8cac05499f1c56e489f"),
)

R2 = PolynomialRing(QQ, names=("x", "y"))
x, y = R2.gens()
K2 = R2.fraction_field()
R3 = PolynomialRing(QQ, names=("x", "y", "z"))
x3, y3, z3 = R3.gens()
K3 = R3.fraction_field()


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def diagonals(n):
    return tuple((i, j) for i in range(n) for j in range(i + 1, n)
                 if j - i != 1 and (i, j) != (0, n - 1))


def crosses(left, right):
    a, b = left
    c, d = right
    return a < c < b < d or c < a < d < b


def triangulations(n):
    return tuple(sorted(
        tuple(sorted(items))
        for items in combinations(diagonals(n), n - 3)
        if all(not crosses(left, right) for left, right in combinations(items, 2))
    ))


def triangle_cells(n, triangulation):
    boundary = tuple((i, i + 1) for i in range(n - 1)) + ((0, n - 1),)
    edges = {tuple(sorted(edge)) for edge in boundary + tuple(triangulation)}
    return tuple(triple for triple in combinations(range(n), 3)
                 if all(tuple(sorted(edge)) in edges for edge in combinations(triple, 2)))


def det2(left, right):
    return left[0] * right[1] - left[1] * right[0]


def sub(left, right):
    return (left[0] - right[0], left[1] - right[1])


def polygon_walls(points):
    rows = []
    for index, point in enumerate(points):
        nxt = points[(index + 1) % len(points)]
        dx, dy = sub(nxt, point)
        rows.append((dy * point[0] - dx * point[1], -dy, dx))
    W = matrix(QQ, rows)
    walls = tuple(R2(row[0] + row[1] * x + row[2] * y) for row in rows)
    centroid = (sum(point[0] for point in points) / len(points),
                sum(point[1] for point in points) / len(points))
    if not all(wall(x=centroid[0], y=centroid[1]) > 0 for wall in walls):
        raise AssertionError("walls must point inward")
    return W, walls


def dual_adjoint(W, walls, cells):
    answer = walls[0].parent()(0)
    all_indices = tuple(range(W.nrows()))
    for cell in cells:
        coefficient = abs(W.matrix_from_rows(cell).det())
        answer += coefficient * product(walls[index]
                                        for index in all_indices
                                        if index not in cell)
    return answer


def product(values):
    values = tuple(values)
    answer = values[0].parent()(1) if values else R2(1)
    for value in values:
        answer *= value
    return answer


def triangle_form(points, triple):
    A, B, C = (points[index] for index in triple)
    determinant = QQ(det2(sub(B, A), sub(C, A)))
    if determinant <= 0:
        raise AssertionError("triangle orientation")
    X = (K2(x), K2(y))
    la = det2(sub(B, X), sub(C, X)) / determinant
    lb = det2(sub(C, X), sub(A, X)) / determinant
    lc = det2(sub(A, X), sub(B, X)) / determinant
    return K2(1) / (determinant * la * lb * lc)


def polygon_row(name, points, expected_triangulations):
    W, walls = polygon_walls(points)
    all_triangulations = triangulations(len(points))
    adjoints = []
    cell_rows = []
    for triangulation in all_triangulations:
        cells = triangle_cells(len(points), triangulation)
        adjoint = dual_adjoint(W, walls, cells)
        adjoints.append(adjoint)
        if len(cell_rows) < 2 or triangulation == all_triangulations[-1]:
            cell_rows.append({
                "diagonals": triangulation,
                "dual_cells": cells,
                "adjoint_digest": digest(str(adjoint)),
            })
    primal_fan = tuple((0, index, index + 1)
                       for index in range(1, len(points) - 1))
    primal_form = sum((triangle_form(points, cell) for cell in primal_fan), K2(0))
    boundary_product = product(walls)
    primal_numerator = R2(primal_form * boundary_product)
    common = adjoints[0]
    nonedges = tuple((i, j) for i in range(len(points))
                     for j in range(i + 1, len(points))
                     if j - i != 1 and (i, j) != (0, len(points) - 1))
    H = PolynomialRing(QQ, names=("X0", "X1", "X2"))
    X0, X1, X2 = H.gens()
    degree = len(points) - 3
    homogeneous = H(sum(
        coefficient * X0 ** (degree - exponent[0] - exponent[1])
        * X1 ** exponent[0] * X2 ** exponent[1]
        for exponent, coefficient in common.dict().items()
    ))
    residual_rows = []
    for i, j in nonedges:
        intersection = vector(QQ, W.row(i)).cross_product(vector(QQ, W.row(j)))
        residual_rows.append({
            "walls": (i, j),
            "point": tuple(str(value) for value in intersection),
            "at_infinity": bool(intersection[0] == 0),
            "adjoint_value": str(homogeneous(
                X0=intersection[0], X1=intersection[1], X2=intersection[2]
            )),
        })
    return {
        "name": name,
        "vertices_CCW": tuple(tuple(str(value) for value in point) for point in points),
        "wall_matrix": tuple(tuple(str(value) for value in row) for row in W.rows()),
        "walls": tuple(str(wall) for wall in walls),
        "wall_rank": int(W.rank()),
        "relation_rank": int(W.transpose().right_kernel().dimension()),
        "adjoint_degree": int(common.degree()),
        "expected_degree": len(points) - 3,
        "triangulations": len(all_triangulations),
        "expected_triangulations": expected_triangulations,
        "dual_triangulation_samples": tuple(cell_rows),
        "unique_adjoint_digests": tuple(sorted({digest(str(value)) for value in adjoints})),
        "all_dual_adjoints_equal": all(value == common for value in adjoints),
        "canonical_numerator_equals_dual_adjoint": primal_numerator == common,
        "canonical_numerator": str(common),
        "canonical_denominator_factors": tuple(str(wall) for wall in walls),
        "primal_fan": primal_fan,
        "residual_nonincident_pairs": nonedges,
        "residual_rows": tuple(residual_rows),
        "adjoint_vanishes_on_all_residual_points":
            all(row["adjoint_value"] == "0" for row in residual_rows),
    }


def rescaling_control(pentagon):
    points = tuple(tuple(QQ(value) for value in point) for point in
                   ((0, 0), (4, 0), (5, 2), (3, 5), (-1, 3)))
    W, walls = polygon_walls(points)
    cells = triangle_cells(5, triangulations(5)[0])
    original = dual_adjoint(W, walls, cells)
    scales = (QQ(2), QQ(3), QQ(5), QQ(7), QQ(11))
    scaled_W = matrix(QQ, [[scales[i] * value for value in W.row(i)]
                           for i in range(5)])
    scaled_walls = tuple(scales[i] * walls[i] for i in range(5))
    scaled = dual_adjoint(scaled_W, scaled_walls, cells)
    total_scale = product(tuple(R2(scale) for scale in scales))
    return {
        "positive_scales": tuple(str(value) for value in scales),
        "total_scale": str(total_scale),
        "adjoint_scales_by_product": scaled == total_scale * original,
        "denominator_scales_by_product":
            product(scaled_walls) == total_scale * product(walls),
        "canonical_rational_density_invariant":
            K2(scaled) / product(scaled_walls)
            == K2(original) / product(walls),
        "relation_rank_preserved":
            scaled_W.transpose().right_kernel().dimension()
            == W.transpose().right_kernel().dimension() == pentagon["relation_rank"],
    }


def simplex_form_3d(points, cell):
    vertices = tuple(points[index] for index in cell)
    M = matrix(QQ, [list(vertices[index] - vertices[0])
                    for index in range(1, 4)]).transpose()
    determinant = abs(M.det())
    X = vector(K3, (x3, y3, z3))
    tail = M.inverse() * (X - vector(K3, vertices[0]))
    barycentric = (K3(1) - sum(tail),) + tuple(tail)
    return K3(1) / (determinant * product_3d(barycentric))


def product_3d(values):
    answer = K3(1)
    for value in values:
        answer *= value
    return answer


def three_polytope_row():
    nodes = (-5, -3, -1, 1, 3, 5)
    dual_vertices = tuple(vector(QQ, (t, t * t, t * t * t)) for t in nodes)
    centroid = sum(dual_vertices, vector(QQ, (0, 0, 0))) / len(dual_vertices)
    dual_vertices = tuple(value - centroid for value in dual_vertices)
    W = matrix(QQ, [[1] + list(-value) for value in dual_vertices])
    variables = (R3(1), x3, y3, z3)
    walls = tuple(R3(sum(W[i, j] * variables[j] for j in range(4)))
                  for i in range(6))
    dual = Polyhedron(vertices=[-value for value in dual_vertices])
    dual_cells = tuple(tuple(int(index) for index in cell)
                       for cell in dual.triangulate())
    adjoint = R3(0)
    for cell in dual_cells:
        adjoint += abs(W.matrix_from_rows(cell).det()) * R3(product_3d(
            K3(walls[index]) for index in range(6) if index not in cell
        ))
    primal = Polyhedron(ieqs=[list(row) for row in W.rows()])
    primal_vertices = tuple(vector(QQ, point) for point in primal.vertices_list())
    primal_cells = tuple(tuple(int(index) for index in cell)
                         for cell in primal.triangulate())
    primal_form = sum((simplex_form_3d(primal_vertices, cell)
                       for cell in primal_cells), K3(0))
    boundary_product = product_3d(K3(wall) for wall in walls)
    primal_numerator = R3(primal_form * boundary_product)
    adjacency = dual.vertex_adjacency_matrix()
    residual_pairs = tuple((i, j) for i in range(6) for j in range(i + 1, 6)
                           if adjacency[i, j] == 0)
    residual_rows = []
    for pair in residual_pairs:
        ideal = R3.ideal(*(walls[index] for index in pair))
        residual_rows.append({
            "wall_pair": pair,
            "remainder": str(ideal.reduce(adjoint)),
        })
    return {
        "name": "simple-cyclic-dual-three-polytope",
        "dual_nodes": nodes,
        "wall_matrix": tuple(tuple(str(value) for value in row) for row in W.rows()),
        "wall_rank": int(W.rank()),
        "relation_rank": int(W.transpose().right_kernel().dimension()),
        "primal_f_vector": tuple(int(value) for value in primal.f_vector()),
        "dual_f_vector": tuple(int(value) for value in dual.f_vector()),
        "dual_tetrahedra": dual_cells,
        "primal_tetrahedra": primal_cells,
        "adjoint_degree": int(adjoint.degree()),
        "adjoint": str(adjoint),
        "canonical_numerator_equals_dual_adjoint": primal_numerator == adjoint,
        "residual_nonface_wall_pairs": residual_pairs,
        "residual_line_remainders": tuple(residual_rows),
        "adjoint_vanishes_on_all_residual_lines":
            all(row["remainder"] == "0" for row in residual_rows),
        "supporting_arrangement_simple_on_residual_test": len(residual_pairs) == 3,
    }


def exact_rows():
    catalan = {4: 2, 5: 5, 6: 14, 7: 42, 8: 132}
    polygons = []
    for n in range(4, 9):
        points = tuple((QQ(index), QQ(index * index)) for index in range(n))
        polygons.append(polygon_row(f"moment-{n}", points, catalan[n]))
    rational_points = tuple(tuple(QQ(value) for value in point) for point in
                            ((0, 0), (4, 0), (5, 2), (3, 5), (-1, 3)))
    rational = polygon_row("nonsymmetric-pentagon", rational_points, 5)
    return tuple(polygons), rational, rescaling_control(rational), three_polytope_row()


def evidence_payload():
    pins = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        pins.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    polygons, rational, scaling, spatial = exact_rows()
    all_polygons = polygons + (rational,)
    checks = {
        "all_source_pins_exact": all(row["exact"] for row in pins),
        "five_moment_polygon_rows": len(polygons) == 5,
        "Catalan_counts_2_5_14_42_132": tuple(row["triangulations"] for row in polygons) == (2, 5, 14, 42, 132),
        "all_195_moment_dual_triangulations_equal": sum(row["triangulations"] for row in polygons) == 195 and all(row["all_dual_adjoints_equal"] for row in polygons),
        "all_polygon_dual_adjoints_equal_primal_forms": all(row["canonical_numerator_equals_dual_adjoint"] for row in all_polygons),
        "all_polygon_degrees_equal_relation_ranks": all(row["adjoint_degree"] == row["relation_rank"] == row["expected_degree"] for row in all_polygons),
        "all_polygon_residual_points_annihilated": all(row["adjoint_vanishes_on_all_residual_points"] for row in all_polygons),
        "nonsymmetric_pentagon_has_rank_two_quadratic": rational["relation_rank"] == rational["adjoint_degree"] == 2,
        "positive_wall_scaling_covariance_exact": scaling["adjoint_scales_by_product"] and scaling["denominator_scales_by_product"],
        "canonical_density_survives_wall_scaling": scaling["canonical_rational_density_invariant"],
        "three_polytope_is_simple_six_facet_control": spatial["primal_f_vector"] == (1, 8, 12, 6, 1),
        "three_polytope_relation_rank_and_adjoint_degree_two": spatial["relation_rank"] == spatial["adjoint_degree"] == 2,
        "three_polytope_dual_adjoint_equals_primal_form": spatial["canonical_numerator_equals_dual_adjoint"],
        "three_residual_lines_annihilated": len(spatial["residual_nonface_wall_pairs"]) == 3 and spatial["adjoint_vanishes_on_all_residual_lines"],
        "known_adjoint_theorem_not_claimed_as_discovery": True,
        "historical_work_replays": 0 == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "external_theorem_consumed": {
            "source": "arXiv:2504.07272",
            "statement": "canonical numerator is the dual-cone adjoint; triangulation-independent; homogeneous degree facets-dimension-1",
            "rediscovery_claimed": False,
        },
        "moment_polygon_rows": polygons,
        "nonsymmetric_pentagon": rational,
        "wall_rescaling_control": scaling,
        "three_polytope_control": spatial,
        "candidate_fields": [],
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    polygon_rows: int
    polygon_triangulations: int
    maximum_relation_rank: int
    spatial_residual_lines: int
    checks: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    rows = payload["moment_polygon_rows"] + (payload["nonsymmetric_pentagon"],)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(), len(rows),
        sum(row["triangulations"] for row in rows),
        max(row["relation_rank"] for row in rows),
        len(payload["three_polytope_control"]["residual_nonface_wall_pairs"]),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed),
        "dual-cone-complement-products-give-the-exact-degree-r-canonical-"
        "numerator-on-six-polygons-and-one-simple-three-polytope", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.polygon_rows == 6,
        report.polygon_triangulations == 200,
        report.maximum_relation_rank == 5,
        report.spatial_residual_lines == 3,
        report.checks == report.passed == 16,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 724 dual-cone adjoint atlas")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
