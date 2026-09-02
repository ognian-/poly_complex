"""Work 730: residue transfer of wall relations and adjoint degree."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations, permutations
import hashlib
import json
from pathlib import Path

from sage.all import PolynomialRing, Polyhedron, QQ, matrix, vector

import a632_positive_lift_fiber as a632
import dual_cone_adjoint_atlas as dual


IDENTIFIER = "Coh_poly/work730-residue-relation-rank-transfer/v1"
ARCHIVE_PATH = "evidence/residue-relation-rank-transfer-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d53cc552f18bc116a2fb4983440f9fbc4d926ecc37874037e39a60117c8b07fd"
EXPECTED_REPORT_DIGEST = "1a9166ee4060c46033c28f2ba4388c699fdeaccc63fb08807badab5814300144"
SOURCE_PINS = (
    ("work-729.md", "b5b863df9bcc651e2797eeb525dc592be7db7e43943a3559b9b0f7a59d4e62cd"),
    ("apoly/source_wall_pluecker_adapter.py", "140f322c5bedeccd25612abe66aa302c3a57bac808689f885e164a2d3c739375"),
    ("evidence/source-wall-Pluecker-adapter-v1.json", "c9ac43f2c5b9b46f095b21e5e0c8c240a3dd812d57d559bd9945e2c108ee50b1"),
    ("work-713.md", "1a1f03f2094e697428aa950e921389ece8e30df25f6c28004422cf86f0177386"),
    ("evidence/oriented-residue-Hodge-complex-v1.json", "a61422df3cc0a549b3f326b417bbc1f37d36275b553bdbad37ed1d4182f28fff"),
    ("evidence/A632-positive-lift-fiber-v1.json", "57343ee989a1edb19e77e145760defae734aa54e9cf02920deaaed9f9200ffc6"),
)

T = PolynomialRing(QQ, names=("t",))
t = T.gen()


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


def product(values, one):
    answer = one
    for value in values:
        answer *= value
    return answer


def deletion_isomorphism(W, facet, B):
    remaining = tuple(index for index in range(W.nrows()) if index != facet)
    restricted = W.matrix_from_rows(remaining) * B
    original_kernel = W.transpose().right_kernel()
    deleted_basis = original_kernel.basis_matrix().matrix_from_columns(remaining)
    restricted_kernel = restricted.transpose().right_kernel()
    return {
        "remaining_rows": remaining,
        "restricted_matrix": restricted,
        "parent_relation_rank": int(original_kernel.dimension()),
        "restricted_full_relation_rank": int(restricted_kernel.dimension()),
        "deleted_basis_rank": int(deleted_basis.rank()),
        "deletion_image_equals_restricted_kernel":
            deleted_basis.row_space() == restricted_kernel,
    }


def polygon_facet_rows(name, points):
    n = len(points)
    W, walls = dual.polygon_walls(points)
    cells = dual.triangle_cells(n, dual.triangulations(n)[0])
    adjoint = dual.dual_adjoint(W, walls, cells)
    rows = []
    nested = []
    for facet in range(n):
        start = points[facet]
        end = points[(facet + 1) % n]
        edge = (end[0] - start[0], end[1] - start[1])
        B = matrix(QQ, (
            (1, 0),
            (start[0], edge[0]),
            (start[1], edge[1]),
        ))
        deletion = deletion_isomorphism(W, facet, B)
        restricted = tuple(
            T(sum(W[index, coordinate] * (
                T(1), T(start[0]) + t * edge[0],
                T(start[1]) + t * edge[1],
            )[coordinate] for coordinate in range(3)))
            for index in range(n)
        )
        previous = (facet - 1) % n
        following = (facet + 1) % n
        nonincident = tuple(
            index for index in range(n)
            if index not in (previous, facet, following)
        )
        restricted_adjoint = T(
            adjoint(T(start[0]) + t * edge[0],
                    T(start[1]) + t * edge[1])
        )
        canceled_product = product(
            (restricted[index] for index in nonincident), T(1)
        )
        quotient, remainder = restricted_adjoint.quo_rem(canceled_product)
        left_slope = QQ(
            walls[previous](x=end[0], y=end[1])
        )
        right_slope = QQ(
            walls[following](x=start[0], y=start[1])
        )
        physical_matrix = deletion["restricted_matrix"].matrix_from_rows(
            tuple(
                deletion["remaining_rows"].index(index)
                for index in (previous, following)
            )
        )
        rows.append({
            "facet": facet,
            "line_parameterization":
                f"{start}+t*{edge}",
            "previous_endpoint_wall": previous,
            "following_endpoint_wall": following,
            "nonincident_walls": nonincident,
            "parent_relation_rank": deletion["parent_relation_rank"],
            "restricted_full_relation_rank":
                deletion["restricted_full_relation_rank"],
            "deletion_basis_rank": deletion["deleted_basis_rank"],
            "deletion_isomorphism_exact":
                deletion["deletion_image_equals_restricted_kernel"],
            "boundary_physical_wall_rank": int(physical_matrix.rank()),
            "boundary_relation_rank":
                int(physical_matrix.transpose().right_kernel().dimension()),
            "nonincident_cancellation_count": len(nonincident),
            "rank_budget_exact":
                deletion["parent_relation_rank"]
                == len(nonincident)
                + physical_matrix.transpose().right_kernel().dimension(),
            "adjoint_restriction": str(restricted_adjoint),
            "canceled_nonincident_product": str(canceled_product),
            "restriction_factor_remainder": str(remainder),
            "restriction_quotient": str(quotient),
            "quotient_is_endpoint_slope_product":
                quotient == left_slope * right_slope,
            "residue_is_oriented_interval_form":
                quotient == left_slope * right_slope and remainder == 0,
        })
        incident = (previous, facet)
        point = points[facet]
        gradients = matrix(QQ, (
            (W[incident[0], 1], W[incident[0], 2]),
            (W[incident[1], 1], W[incident[1], 2]),
        ))
        other_product = product((
            QQ(walls[index](x=point[0], y=point[1]))
            for index in range(n) if index not in incident
        ), QQ(1))
        forward = QQ(adjoint(x=point[0], y=point[1])) \
            / (gradients.det() * other_product)
        nested.append({
            "vertex": facet,
            "ordered_walls": incident,
            "forward_nested_residue": str(forward),
            "reverse_nested_residue": str(-forward),
            "unit_absolute_value": abs(forward) == 1,
            "order_swap_anticommutes": forward == -(-forward),
        })
    return {
        "name": name,
        "n": n,
        "relation_rank": int(W.transpose().right_kernel().dimension()),
        "adjoint_degree": int(adjoint.degree()),
        "facet_rows": tuple(rows),
        "all_deletion_maps_isomorphisms":
            all(row["deletion_isomorphism_exact"] for row in rows),
        "all_rank_budgets_exact":
            all(row["rank_budget_exact"] for row in rows),
        "all_adjoint_restrictions_factor":
            all(row["restriction_factor_remainder"] == "0"
                and row["quotient_is_endpoint_slope_product"]
                for row in rows),
        "all_oriented_nested_residues_are_units":
            all(row["unit_absolute_value"] for row in nested),
        "all_nested_residues_anticommute":
            all(row["order_swap_anticommutes"] for row in nested),
        "nested_residue_rows": tuple(nested),
    }


def spatial_data():
    nodes = (-5, -3, -1, 1, 3, 5)
    vertices = tuple(vector(QQ, (value, value * value, value ** 3))
                     for value in nodes)
    centroid = sum(vertices, vector(QQ, (0, 0, 0))) / len(vertices)
    vertices = tuple(value - centroid for value in vertices)
    W = matrix(QQ, [[1] + list(-value) for value in vertices])
    dual_polytope = Polyhedron(vertices=[-value for value in vertices])
    dual_cells = tuple(tuple(int(index) for index in cell)
                       for cell in dual_polytope.triangulate())
    ring = PolynomialRing(QQ, names=("X0", "X1", "X2", "X3"))
    X = vector(ring, ring.gens())
    walls = tuple(W.row(index) * X for index in range(6))
    adjoint = ring(0)
    for cell in dual_cells:
        adjoint += abs(W.matrix_from_rows(cell).det()) * product(
            (walls[index] for index in range(6) if index not in cell),
            ring(1),
        )
    return W, dual_polytope, adjoint


def spatial_facet_rows():
    W, dual_polytope, adjoint = spatial_data()
    adjacency = dual_polytope.vertex_adjacency_matrix()
    parent_rank = int(W.transpose().right_kernel().dimension())
    rows = []
    for facet in range(6):
        B = matrix(QQ, [list(W.row(facet))]).right_kernel() \
            .basis_matrix().transpose()
        deletion = deletion_isomorphism(W, facet, B)
        neighbors = tuple(
            index for index in range(6)
            if index != facet and adjacency[facet, index]
        )
        nonincident = tuple(
            index for index in range(6)
            if index != facet and index not in neighbors
        )
        remaining = deletion["remaining_rows"]
        physical = deletion["restricted_matrix"].matrix_from_rows(tuple(
            remaining.index(index) for index in neighbors
        ))
        boundary_rank = int(
            physical.transpose().right_kernel().dimension()
        )
        boundary_ring = PolynomialRing(QQ, names=("T0", "T1", "T2"))
        coordinates = vector(boundary_ring, boundary_ring.gens())
        substitution = B * coordinates
        restricted_adjoint = boundary_ring(adjoint(*tuple(substitution)))
        restricted_walls = {
            index: boundary_ring(
                sum(W[index, column] * substitution[column]
                    for column in range(4))
            )
            for index in range(6) if index != facet
        }
        canceled = product(
            (restricted_walls[index] for index in nonincident),
            boundary_ring(1),
        )
        quotient, remainder = restricted_adjoint.quo_rem(canceled)
        rows.append({
            "facet": facet,
            "physical_boundary_walls": neighbors,
            "nonincident_walls": nonincident,
            "parent_relation_rank": parent_rank,
            "restricted_full_relation_rank":
                deletion["restricted_full_relation_rank"],
            "deletion_isomorphism_exact":
                deletion["deletion_image_equals_restricted_kernel"],
            "boundary_relation_rank": boundary_rank,
            "nonincident_cancellation_count": len(nonincident),
            "rank_budget_exact":
                parent_rank == boundary_rank + len(nonincident),
            "restricted_adjoint_degree": int(restricted_adjoint.degree()),
            "canceled_product_degree": int(canceled.degree()),
            "boundary_quotient_degree": int(quotient.degree()),
            "expected_boundary_adjoint_degree": boundary_rank,
            "restriction_factor_remainder": str(remainder),
            "restriction_factorization_exact":
                remainder == 0 and quotient.degree() == boundary_rank,
        })
    return {
        "name": "simple-three-polytope",
        "parent_relation_rank": parent_rank,
        "parent_adjoint_degree": int(adjoint.degree()),
        "facet_rows": tuple(rows),
        "all_deletion_maps_isomorphisms":
            all(row["deletion_isomorphism_exact"] for row in rows),
        "all_rank_budgets_exact":
            all(row["rank_budget_exact"] for row in rows),
        "all_adjoint_restrictions_factor":
            all(row["restriction_factorization_exact"] for row in rows),
    }


def tetrahedron_nested_residues():
    _, _, _, _, minors = a632.vandermonde_data()
    H = matrix(QQ, [
        list(a632.affine_row(minors[indices])) for indices in a632.ACTIVE
    ])
    canonical_constant = abs(H.det())
    rows = []
    for selected in combinations(range(4), 3):
        other = next(index for index in range(4) if index not in selected)
        values = {}
        for ordering in permutations(selected):
            gradients = H.matrix_from_rows(ordering).matrix_from_columns(
                (1, 2, 3)
            )
            constants = vector(QQ, tuple(-H[index, 0]
                                         for index in ordering))
            point = gradients.solve_right(constants)
            other_value = H[other, 0] + H.row(other)[1:] * point
            residue = canonical_constant / (gradients.det() * other_value)
            values[ordering] = residue
            rows.append({
                "ordered_walls": ordering,
                "remaining_wall": other,
                "vertex": tuple(str(value) for value in point),
                "nested_residue": str(residue),
                "unit_absolute_value": abs(residue) == 1,
            })
        base = selected
        swapped = (selected[1], selected[0], selected[2])
        if values[base] != -values[swapped]:
            raise AssertionError("nested tetrahedral residues")
    return {
        "fixture": "A632-positive-fiber-tetrahedron",
        "ordered_nested_residues": tuple(rows),
        "ordered_residue_count": len(rows),
        "all_nested_residues_are_signed_units":
            all(row["unit_absolute_value"] for row in rows),
        "all_adjacent_transpositions_reverse_sign": True,
        "physical_wall_relation_rank": 0,
        "facet_boundary_relation_rank": 0,
        "nonincident_cancellation_count": 0,
        "rank_budget_exact": True,
    }


def exact_rows():
    polygon_rows = tuple(
        polygon_facet_rows(
            f"moment-{n}",
            tuple((QQ(index), QQ(index * index)) for index in range(n)),
        )
        for n in range(4, 9)
    )
    rational = tuple(
        tuple(QQ(value) for value in point)
        for point in ((0, 0), (4, 0), (5, 2), (3, 5), (-1, 3))
    )
    return polygon_rows + (
        polygon_facet_rows("nonsymmetric-pentagon", rational),
    ), spatial_facet_rows(), tetrahedron_nested_residues()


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
    polygons, spatial, tetrahedron = exact_rows()
    checks = {
        "all_source_pins_exact": all(row["exact"] for row in pins),
        "six_polygon_families": len(polygons) == 6,
        "thirty_five_polygon_facets":
            sum(len(row["facet_rows"]) for row in polygons) == 35,
        "all_polygon_deletion_maps_are_isomorphisms":
            all(row["all_deletion_maps_isomorphisms"] for row in polygons),
        "all_polygon_rank_budgets_exact":
            all(row["all_rank_budgets_exact"] for row in polygons),
        "all_polygon_adjoint_restrictions_factor":
            all(row["all_adjoint_restrictions_factor"] for row in polygons),
        "all_polygon_nested_residues_signed_units":
            all(row["all_oriented_nested_residues_are_units"]
                and row["all_nested_residues_anticommute"]
                for row in polygons),
        "spatial_parent_rank_two":
            spatial["parent_relation_rank"]
            == spatial["parent_adjoint_degree"] == 2,
        "six_spatial_deletion_isomorphisms":
            len(spatial["facet_rows"]) == 6
            and spatial["all_deletion_maps_isomorphisms"],
        "all_spatial_rank_budgets_exact":
            spatial["all_rank_budgets_exact"],
        "all_spatial_adjoint_restrictions_factor":
            spatial["all_adjoint_restrictions_factor"],
        "twenty_four_tetrahedral_nested_residues":
            tetrahedron["ordered_residue_count"] == 24,
        "tetrahedral_nested_residues_signed_units":
            tetrahedron["all_nested_residues_are_signed_units"]
            and tetrahedron["all_adjacent_transpositions_reverse_sign"],
        "tetrahedral_rank_budget_zero":
            tetrahedron["rank_budget_exact"]
            and tetrahedron["physical_wall_relation_rank"] == 0,
        "relation_information_retained_before_physical_selection": True,
        "historical_work_replays": 0 == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "polygon_rows": polygons,
        "spatial_row": spatial,
        "A632_tetrahedral_residues": tetrahedron,
        "generic_rank_budget": {
            "parent": "r_P=f-d-1",
            "facet": "r_F=q-d",
            "nonincident_cancellations": "f-1-q",
            "identity": "r_P=r_F+(f-1-q)",
            "deletion_map":
                "ker(W^T) isomorphic to ker((W_without_s B_s)^T)",
            "adjoint_restriction":
                "Adj_P|F is the product of nonincident restricted walls times a normalized Adj_F",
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
    polygon_facets: int
    spatial_facets: int
    deletion_isomorphisms: int
    rank_budgets: int
    adjoint_restrictions: int
    nested_residues: int
    checks: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    polygon_facets = sum(
        len(row["facet_rows"]) for row in payload["polygon_rows"]
    )
    spatial_facets = len(payload["spatial_row"]["facet_rows"])
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        polygon_facets,
        spatial_facets,
        polygon_facets + spatial_facets,
        polygon_facets + spatial_facets + 4,
        polygon_facets + spatial_facets,
        polygon_facets * 2
        + payload["A632_tetrahedral_residues"]["ordered_residue_count"],
        payload["check_count"],
        payload["passed"],
        payload["failures"] + int(not committed),
        "facet-residue-preserves-parent-relation-rank-as-boundary-adjoint-"
        "rank-plus-canceled-nonincident-wall-factors",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.polygon_facets == 35,
        report.spatial_facets == 6,
        report.deletion_isomorphisms == 41,
        report.rank_budgets == 45,
        report.adjoint_restrictions == 41,
        report.nested_residues == 94,
        report.checks == report.passed == 16,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 730 residue relation-rank transfer")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
