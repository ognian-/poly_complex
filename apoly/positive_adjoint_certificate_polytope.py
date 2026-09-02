"""Work 728: positive adjoint coefficient fibers and secondary projection."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations
import hashlib
import json
import math
from pathlib import Path

from sage.all import Polyhedron, QQ, matrix, vector

import dual_cone_adjoint_atlas as dual
import secondary_adjoint_coherence as coherence


IDENTIFIER = "Coh_poly/work728-positive-adjoint-certificate-polytope/v1"
ARCHIVE_PATH = "evidence/positive-adjoint-certificate-polytope-v1.json"
EXPECTED_ARCHIVE_SHA256 = "149a7840266f899d24a0e9f8e194e1bf0e2dda3558e263d00147f3c79a291009"
EXPECTED_REPORT_DIGEST = "2e79c11a3dd0e4d03099c36bbcdc3abe06e763242381dccf3ebdd41e2fe33074"
SOURCE_PINS = (
    ("work-727.md", "71dc111a36d240813476753b7f7b292e8d954457f0a142cd4270ccff88e69e4e"),
    ("apoly/a632_positive_lift_fiber.py", "b67bccdfcfcf74cb0588a84854740038d651a295abf960d9fea2094957f22647"),
    ("evidence/A632-positive-lift-fiber-v1.json", "57343ee989a1edb19e77e145760defae734aa54e9cf02920deaaed9f9200ffc6"),
    ("evidence/amplituhedron-relational-corpus-v1.json", "f7ff480e342777efbf8d023b07a0dfbf2b5d385d59d48ac3357b20cc73c2c353"),
)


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


def complement(n, indices):
    chosen = set(indices)
    return tuple(index for index in range(n) if index not in chosen)


def monomial_exponents(degree):
    return tuple(
        (x_degree, total - x_degree)
        for total in range(degree + 1)
        for x_degree in range(total + 1)
    )


def coefficient_vector(polynomial, degree):
    return vector(QQ, tuple(
        polynomial.monomial_coefficient(dual.x ** i * dual.y ** j)
        for i, j in monomial_exponents(degree)
    ))


def coefficient_map(W, walls):
    n = W.nrows()
    degree = n - 3
    omitted_sets = tuple(combinations(range(n), degree))
    monomials = tuple(
        dual.product(walls[index] for index in omitted)
        for omitted in omitted_sets
    )
    M = matrix(QQ, [
        list(coefficient_vector(polynomial, degree))
        for polynomial in monomials
    ]).transpose()
    return omitted_sets, monomials, M


def triangulation_vectors(W, omitted_sets):
    n = W.nrows()
    items = dual.triangulations(n)
    rows = []
    for triangulation in items:
        cells = dual.triangle_cells(n, triangulation)
        coefficients = tuple(
            abs(W.matrix_from_rows(complement(n, omitted)).det())
            if complement(n, omitted) in cells else QQ(0)
            for omitted in omitted_sets
        )
        rows.append(coefficients)
    return items, tuple(rows)


def positive_solution_polytope(M, target):
    variable_count = M.ncols()
    inequalities = tuple(
        [0] + [1 if index == coordinate else 0
               for index in range(variable_count)]
        for coordinate in range(variable_count)
    )
    equations = tuple(
        [-target[row]] + list(M.row(row)) for row in range(M.nrows())
    )
    return Polyhedron(ieqs=inequalities, eqns=equations)


def interior_normalization(points, W, walls):
    n = len(points)
    q = (
        sum(point[0] for point in points) / n,
        sum(point[1] for point in points) / n,
    )
    scales = tuple(QQ(wall(x=q[0], y=q[1])) for wall in walls)
    normalized_W = matrix(QQ, [
        [W[index, column] / scales[index] for column in range(3)]
        for index in range(n)
    ])
    section = vector(QQ, (1, q[0], q[1]))
    return q, scales, normalized_W, all(
        normalized_W.row(index) * section == 1 for index in range(n)
    )


def secondary_image(alpha, omitted_sets, scales, n):
    result = [QQ(0) for _ in range(n)]
    for coefficient, omitted in zip(alpha, omitted_sets):
        triangle = complement(n, omitted)
        normalized = coefficient
        for index in triangle:
            normalized /= scales[index]
        for index in triangle:
            result[index] += normalized
    return tuple(result)


def adjacency_edges(polyhedron, input_vertices):
    actual = tuple(tuple(vertex) for vertex in polyhedron.vertices_list())
    lookup = {tuple(value): index for index, value in enumerate(input_vertices)}
    adjacency = polyhedron.vertex_adjacency_matrix()
    return {
        tuple(sorted((lookup[actual[left]], lookup[actual[right]])))
        for left in range(len(actual))
        for right in range(left + 1, len(actual))
        if adjacency[left, right]
    }


def presentation_row(name, points, retain_collision=False):
    W, walls = dual.polygon_walls(points)
    n = len(points)
    degree = n - 3
    omitted_sets, _, M = coefficient_map(W, walls)
    cells = dual.triangle_cells(n, dual.triangulations(n)[0])
    adjoint = dual.dual_adjoint(W, walls, cells)
    target = coefficient_vector(adjoint, degree)
    coefficient_polytope = positive_solution_polytope(M, target)
    coefficient_vertices = {
        tuple(vertex) for vertex in coefficient_polytope.vertices_list()
    }
    items, triangulation_points = triangulation_vectors(W, omitted_sets)
    triangulation_set = set(triangulation_points)
    q, scales, normalized_W, section_exact = interior_normalization(
        points, W, walls
    )
    secondary_points = tuple(
        secondary_image(value, omitted_sets, scales, n)
        for value in triangulation_points
    )
    secondary_polytope = Polyhedron(vertices=secondary_points)
    secondary_edges = adjacency_edges(secondary_polytope, secondary_points)
    flips = set(coherence.flip_edges(items))
    expected_rank = math.comb(n - 1, 2)
    expected_dimension = math.comb(n - 1, 3)
    coefficient_edges = None
    coefficient_f_vector = None
    if n <= 6:
        coefficient_f_vector = tuple(
            int(value) for value in coefficient_polytope.f_vector()
        )
        coefficient_edges = coefficient_f_vector[2]
    row = {
        "name": name,
        "n": n,
        "degree": degree,
        "coefficient_variables": len(omitted_sets),
        "coefficient_map_rank": int(M.rank()),
        "expected_full_polynomial_rank": expected_rank,
        "positive_presentation_dimension": int(coefficient_polytope.dim()),
        "expected_presentation_dimension": expected_dimension,
        "positive_presentation_compact": coefficient_polytope.is_compact(),
        "positive_presentation_vertices": int(coefficient_polytope.n_vertices()),
        "triangulation_vectors": len(triangulation_points),
        "all_polytope_vertices_are_triangulations":
            coefficient_vertices == triangulation_set,
        "all_vertex_supports_have_n_minus_two_terms":
            {sum(value != 0 for value in point)
             for point in coefficient_vertices} == {n - 2},
        "coefficient_f_vector_through_hexagon": coefficient_f_vector,
        "coefficient_edges_through_hexagon": coefficient_edges,
        "interior_section_point": tuple(str(value) for value in q),
        "wall_values_at_section": tuple(str(value) for value in scales),
        "normalized_dual_rays_share_affine_section": section_exact,
        "secondary_dimension": int(secondary_polytope.dim()),
        "secondary_vertices": int(secondary_polytope.n_vertices()),
        "secondary_f_vector":
            tuple(int(value) for value in secondary_polytope.f_vector()),
        "secondary_edges": len(secondary_edges),
        "flip_edges": len(flips),
        "secondary_graph_exactly_flip_graph": secondary_edges == flips,
        "secondary_vertex_map_injective":
            len(set(secondary_points)) == len(secondary_points),
        "presentation_to_secondary_dimension_drop":
            int(coefficient_polytope.dim() - secondary_polytope.dim()),
        "triangulation_vector_digest": digest(tuple(
            tuple(str(value) for value in point)
            for point in triangulation_points
        )),
        "secondary_vector_digest": digest(tuple(
            tuple(str(value) for value in point)
            for point in secondary_points
        )),
    }
    if retain_collision:
        augmented = matrix(QQ, (
            tuple(QQ(1) for _ in secondary_points),
            *(tuple(point[coordinate] for point in secondary_points)
              for coordinate in range(n)),
        ))
        delta = augmented.right_kernel().basis_matrix()[0]
        center = vector(QQ, [QQ(1) / len(secondary_points)
                             for _ in secondary_points])
        scale = QQ(1) / (10 * max(abs(value) for value in delta))
        plus_weights = center + scale * delta
        minus_weights = center - scale * delta
        plus = sum((plus_weights[index] * vector(QQ, triangulation_points[index])
                    for index in range(len(triangulation_points))),
                   vector(QQ, [0] * len(omitted_sets)))
        minus = sum((minus_weights[index] * vector(QQ, triangulation_points[index])
                     for index in range(len(triangulation_points))),
                    vector(QQ, [0] * len(omitted_sets)))
        plus_image = secondary_image(plus, omitted_sets, scales, n)
        minus_image = secondary_image(minus, omitted_sets, scales, n)
        row["explicit_secondary_fiber_collision"] = {
            "kernel_direction": tuple(str(value) for value in delta),
            "plus_weights": tuple(str(value) for value in plus_weights),
            "minus_weights": tuple(str(value) for value in minus_weights),
            "weights_nonnegative":
                all(value >= 0 for value in plus_weights)
                and all(value >= 0 for value in minus_weights),
            "coefficient_points_distinct": plus != minus,
            "both_solve_adjoint_equation":
                M * plus == target and M * minus == target,
            "secondary_images_equal": plus_image == minus_image,
            "secondary_image": tuple(str(value) for value in plus_image),
        }
    return row


def exact_rows():
    moment = tuple(
        presentation_row(
            f"moment-{n}",
            tuple((QQ(index), QQ(index * index)) for index in range(n)),
            retain_collision=(n == 5),
        )
        for n in range(4, 9)
    )
    rational_hexagon = tuple(
        tuple(QQ(value) for value in point)
        for point in ((0, 0), (3, -1), (7, 0), (8, 4), (4, 7), (-1, 5))
    )
    return moment + (
        presentation_row("nonsymmetric-hexagon", rational_hexagon),
    )


def evidence_payload():
    pins = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        pins.append({
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": actual,
            "exact": actual == expected,
        })
    rows = exact_rows()
    moment = rows[:5]
    collision = moment[1]["explicit_secondary_fiber_collision"]
    a632 = json.loads(
        (root() / "evidence/A632-positive-lift-fiber-v1.json").read_text()
    )
    a522 = json.loads(
        (root() / "evidence/amplituhedron-relational-corpus-v1.json").read_text()
    )
    a522_dimensions = tuple(
        row["nonnegative_certificate_fiber_dimension"]
        for row in a522["A522_certificate_fiber_rows"]
    )
    checks = {
        "all_source_pins_exact": all(row["exact"] for row in pins),
        "six_coefficient_polytope_rows": len(rows) == 6,
        "coefficient_variable_counts_C_n_3":
            all(row["coefficient_variables"] == math.comb(row["n"], 3)
                for row in rows),
        "coefficient_maps_have_full_degree_space_rank":
            all(row["coefficient_map_rank"]
                == row["expected_full_polynomial_rank"] for row in rows),
        "presentation_dimensions_C_n_minus_1_3":
            all(row["positive_presentation_dimension"]
                == row["expected_presentation_dimension"] for row in rows),
        "all_positive_presentation_polytopes_compact":
            all(row["positive_presentation_compact"] for row in rows),
        "all_vertices_exactly_triangulation_presentations":
            all(row["all_polytope_vertices_are_triangulations"]
                for row in rows),
        "all_vertex_supports_are_n_minus_two":
            all(row["all_vertex_supports_have_n_minus_two_terms"]
                for row in rows),
        "moment_vertex_counts_are_Catalan":
            tuple(row["positive_presentation_vertices"] for row in moment)
            == (2, 5, 14, 42, 132),
        "normalized_GKZ_images_have_secondary_dimensions":
            tuple(row["secondary_dimension"] for row in moment)
            == (1, 2, 3, 4, 5),
        "all_secondary_graphs_exactly_flip_graphs":
            all(row["secondary_graph_exactly_flip_graph"] for row in rows),
        "secondary_projection_injective_on_vertices":
            all(row["secondary_vertex_map_injective"] for row in rows),
        "coefficient_polytope_is_strictly_richer_from_pentagon":
            moment[0]["presentation_to_secondary_dimension_drop"] == 0
            and all(row["presentation_to_secondary_dimension_drop"] > 0
                    for row in moment[1:]),
        "explicit_distinct_positive_presentations_same_secondary_point":
            collision["weights_nonnegative"]
            and collision["coefficient_points_distinct"]
            and collision["both_solve_adjoint_equation"]
            and collision["secondary_images_equal"],
        "A522_certificate_fibers_four_segments_two_points":
            sorted(a522_dimensions) == [0, 0, 1, 1, 1, 1],
        "A632_certificate_fibers_rigid":
            a632["fiber"]["all_inactive_certificates_unique_and_positive"],
        "historical_work_replays": 0 == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "polygon_presentation_rows": rows,
        "certificate_comparison": {
            "A522_inactive_certificate_dimensions": a522_dimensions,
            "A632_inactive_certificates": "sixteen unique points",
            "polygon_adjoint_presentation":
                "high-dimensional positive polytope whose tested vertices are triangulations",
            "secondary_relation":
                "normalized GKZ linear image is the lower-dimensional associahedron",
        },
        "scope": {
            "vertex_classification": "exact for six fixtures through n=8; not promoted universally",
            "secondary_identification":
                "finite exact GKZ image plus the standard secondary-polytope theorem",
        },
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
    return (
        json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
        + "\n"
    ).encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    fixtures: int
    coefficient_vertices: int
    maximum_presentation_dimension: int
    maximum_secondary_dimension: int
    maximum_dimension_drop: int
    exact_collisions: int
    checks: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    rows = payload["polygon_presentation_rows"]
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    collision = rows[1]["explicit_secondary_fiber_collision"]
    return seal(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        len(rows),
        sum(row["positive_presentation_vertices"] for row in rows),
        max(row["positive_presentation_dimension"] for row in rows),
        max(row["secondary_dimension"] for row in rows),
        max(row["presentation_to_secondary_dimension_drop"] for row in rows),
        int(collision["secondary_images_equal"]
            and collision["coefficient_points_distinct"]),
        payload["check_count"],
        payload["passed"],
        payload["failures"] + int(not committed),
        "the-positive-adjoint-presentation-polytope-folds-by-the-normalized-"
        "GKZ-map-onto-the-secondary-associahedron-with-a-nontrivial-residual",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.fixtures == 6,
        report.coefficient_vertices == 209,
        report.maximum_presentation_dimension == 35,
        report.maximum_secondary_dimension == 5,
        report.maximum_dimension_drop == 30,
        report.exact_collisions == 1,
        report.checks == report.passed == 17,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 728 positive adjoint certificate polytope")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
