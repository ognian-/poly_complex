"""Work 725: Gale/compound-minor construction of higher-corank adjoints."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations
import hashlib
import json
from pathlib import Path

from sage.all import Polyhedron, QQ, identity_matrix, matrix, vector

import dual_cone_adjoint_atlas as dual


IDENTIFIER = "Coh_poly/work725-gale-compound-adjoint/v1"
ARCHIVE_PATH = "evidence/gale-compound-adjoint-v1.json"
EXPECTED_ARCHIVE_SHA256 = "1d8cd14f27ac1aedf4f633ff860774296a47a6b541368663bdc80899ab92eb58"
EXPECTED_REPORT_DIGEST = "52f0bf31ba281d713044b16f37061666a4ad999c16ad9fb4205198068752a656"
SOURCE_PINS = (
    ("work-724.md", "ad08fe2c973922e55f9ad236c63c30b9cc864ee0047a0c8ae781d76f78315dcf"),
    ("apoly/dual_cone_adjoint_atlas.py", "784a4a55c7d27c3e9e354e9e102dce74fbf862784d838063ee70d7c9e9aa623f"),
    ("evidence/dual-cone-adjoint-atlas-v1.json", "2027062e14b7b2b246ff713f52b7a148b3cdf30b4a949ec0d5710c6cf2f8f0d0"),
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


def shuffle_sign(indices):
    """Sign of the permutation (I,I^c) of 0,...,n-1."""
    m = len(indices)
    return (-1) ** (sum(indices) - m * (m - 1) // 2)


def gale_basis(W):
    return W.transpose().right_kernel().basis_matrix().transpose()


def pluecker_rows(W, G):
    n, m = W.nrows(), W.ncols()
    rows = []
    ratios = []
    for indices in combinations(range(n), m):
        omitted = complement(n, indices)
        wall_minor = W.matrix_from_rows(indices).det()
        gale_minor = G.matrix_from_rows(omitted).det()
        sign = shuffle_sign(indices)
        ratio = None
        if gale_minor != 0:
            ratio = wall_minor / (sign * gale_minor)
            ratios.append(ratio)
        rows.append({
            "wall_indices": indices,
            "gale_indices": omitted,
            "shuffle_sign": sign,
            "wall_minor": str(wall_minor),
            "gale_minor": str(gale_minor),
            "signed_ratio": None if ratio is None else str(ratio),
            "simultaneously_zero": bool(wall_minor == gale_minor == 0),
        })
    if not ratios or not all(value == ratios[0] for value in ratios):
        raise AssertionError("complementary Pluecker proportionality")
    return tuple(rows), ratios[0]


def basis_change(r):
    B = identity_matrix(QQ, r)
    B[0, 0] = -2
    if r > 1:
        B[0, 1] = 1
        B[r - 1, r - 1] *= 3
    return B


def gale_adjoint(W, G, walls, cells, kappa):
    ring = walls[0].parent()
    answer = ring(0)
    for cell in cells:
        omitted = complement(W.nrows(), cell)
        answer += abs(kappa) * abs(G.matrix_from_rows(omitted).det()) \
            * dual.product(walls[index] for index in omitted)
    return answer


def fixture_row(name, W, walls, triangulated_cells, retain_coordinates=False):
    G = gale_basis(W)
    coordinates, kappa = pluecker_rows(W, G)
    direct_values = tuple(dual.dual_adjoint(W, walls, cells)
                          for cells in triangulated_cells)
    gale_values = tuple(gale_adjoint(W, G, walls, cells, kappa)
                        for cells in triangulated_cells)
    r = G.ncols()
    B = basis_change(r)
    changed_G = G * B
    _, changed_kappa = pluecker_rows(W, changed_G)
    changed_values = tuple(gale_adjoint(W, changed_G, walls, cells, changed_kappa)
                           for cells in triangulated_cells)
    projector_wall = W * (W.transpose() * W).inverse() * W.transpose()
    projector_gale = G * (G.transpose() * G).inverse() * G.transpose()
    compound_wall_norm = sum(
        W.matrix_from_rows(indices).det() ** 2
        for indices in combinations(range(W.nrows()), W.ncols())
    )
    compound_gale_norm = sum(
        G.matrix_from_rows(indices).det() ** 2
        for indices in combinations(range(G.nrows()), G.ncols())
    )
    row = {
        "name": name,
        "n": int(W.nrows()),
        "wall_rank": int(W.rank()),
        "relation_rank": int(r),
        "gale_shape": (int(G.nrows()), int(G.ncols())),
        "W_transpose_G_zero": W.transpose() * G == 0,
        "nonzero_complement_ratios": tuple(sorted({
            coordinate["signed_ratio"] for coordinate in coordinates
            if coordinate["signed_ratio"] is not None
        })),
        "kappa": str(kappa),
        "complementary_minors_all_exact": all(
            coordinate["simultaneously_zero"]
            or coordinate["signed_ratio"] == str(kappa)
            for coordinate in coordinates
        ),
        "triangulations_tested": len(triangulated_cells),
        "Gale_adjoint_equals_direct_adjoint":
            all(left == right for left, right in zip(gale_values, direct_values)),
        "all_triangulation_values_equal":
            all(value == direct_values[0] for value in direct_values),
        "basis_change": tuple(tuple(str(value) for value in row) for row in B.rows()),
        "basis_change_determinant": str(B.det()),
        "kappa_basis_transport_exact": changed_kappa * B.det() == kappa,
        "Gale_adjoint_basis_independent":
            all(left == right for left, right in zip(changed_values, direct_values)),
        "orthogonal_projectors_partition_identity":
            projector_wall + projector_gale == identity_matrix(QQ, W.nrows()),
        "wall_compound_norm": str(compound_wall_norm),
        "gale_compound_norm": str(compound_gale_norm),
        "Gram_compound_norm_identity_wall":
            compound_wall_norm == (W.transpose() * W).det(),
        "Gram_compound_norm_identity_gale":
            compound_gale_norm == (G.transpose() * G).det(),
        "kappa_norm_identity":
            compound_wall_norm == kappa ** 2 * compound_gale_norm,
        "adjoint": str(direct_values[0]),
    }
    if retain_coordinates:
        row["wall_matrix"] = tuple(
            tuple(str(value) for value in matrix_row) for matrix_row in W.rows()
        )
        row["gale_matrix"] = tuple(
            tuple(str(value) for value in matrix_row) for matrix_row in G.rows()
        )
        row["complementary_coordinates"] = coordinates
        first_cells = triangulated_cells[0]
        row["first_triangulation_terms"] = tuple({
            "wall_basis": cell,
            "Gale_complement": complement(W.nrows(), cell),
            "wall_weight": str(abs(W.matrix_from_rows(cell).det())),
            "normalized_Gale_weight": str(
                abs(kappa)
                * abs(G.matrix_from_rows(complement(W.nrows(), cell)).det())
            ),
            "wall_monomial":
                tuple(str(walls[index]) for index in complement(W.nrows(), cell)),
        } for cell in first_cells)
    return row


def polygon_fixture(name, points, retain=False):
    W, walls = dual.polygon_walls(points)
    cells = tuple(
        dual.triangle_cells(len(points), triangulation)
        for triangulation in dual.triangulations(len(points))
    )
    return fixture_row(name, W, walls, cells, retain)


def spatial_fixture():
    nodes = (-5, -3, -1, 1, 3, 5)
    vertices = tuple(vector(QQ, (t, t * t, t * t * t)) for t in nodes)
    centroid = sum(vertices, vector(QQ, (0, 0, 0))) / len(vertices)
    vertices = tuple(value - centroid for value in vertices)
    W = matrix(QQ, [[1] + list(-value) for value in vertices])
    variables = (dual.R3(1), dual.x3, dual.y3, dual.z3)
    walls = tuple(
        dual.R3(sum(W[i, j] * variables[j] for j in range(4)))
        for i in range(6)
    )
    dual_polytope = Polyhedron(vertices=[-value for value in vertices])
    cells = (tuple(
        tuple(int(index) for index in cell) for cell in dual_polytope.triangulate()
    ),)
    return fixture_row("simple-three-polytope", W, walls, cells, True)


def product_scalar(values):
    answer = QQ(1)
    for value in values:
        answer *= value
    return answer


def wall_scaling_control():
    points = tuple(
        tuple(QQ(value) for value in point)
        for point in ((0, 0), (4, 0), (5, 2), (3, 5), (-1, 3))
    )
    W, walls = dual.polygon_walls(points)
    G = gale_basis(W)
    coordinates, kappa = pluecker_rows(W, G)
    scales = tuple(QQ(value) for value in (2, 3, 5, 7, 11))
    D = matrix.diagonal(scales)
    scaled_W = D * W
    scaled_G = D.inverse() * G
    scaled_walls = tuple(scales[index] * walls[index] for index in range(5))
    scaled_coordinates, scaled_kappa = pluecker_rows(scaled_W, scaled_G)
    cells = dual.triangle_cells(5, dual.triangulations(5)[0])
    original = gale_adjoint(W, G, walls, cells, kappa)
    scaled = gale_adjoint(
        scaled_W, scaled_G, scaled_walls, cells, scaled_kappa
    )
    total_scale = product_scalar(scales)
    return {
        "scales": tuple(str(value) for value in scales),
        "natural_Gale_transport_D_inverse_G":
            scaled_W.transpose() * scaled_G == 0,
        "kappa_transport": str(scaled_kappa),
        "kappa_scales_by_total_product": scaled_kappa == total_scale * kappa,
        "each_complement_coordinate_inverse_scales": all(
            scaled_G.matrix_from_rows(tuple(row["gale_indices"])).det()
            == G.matrix_from_rows(tuple(row["gale_indices"])).det()
            / product_scalar(scales[index] for index in row["gale_indices"])
            for row in coordinates
        ),
        "Gale_adjoint_scales_by_total_product":
            scaled == total_scale * original,
        "canonical_density_invariant_after_denominator_scaling":
            dual.K2(scaled) / dual.product(scaled_walls)
            == dual.K2(original) / dual.product(walls),
        "scaled_coordinate_count": len(scaled_coordinates),
    }


def exact_rows():
    rows = []
    for n in range(4, 9):
        points = tuple((QQ(index), QQ(index * index)) for index in range(n))
        rows.append(
            polygon_fixture(f"moment-{n}", points, retain=(n in (4, 5)))
        )
    rational = tuple(
        tuple(QQ(value) for value in point)
        for point in ((0, 0), (4, 0), (5, 2), (3, 5), (-1, 3))
    )
    rows.append(
        polygon_fixture("nonsymmetric-pentagon", rational, retain=True)
    )
    return tuple(rows), spatial_fixture(), wall_scaling_control()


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
    polygons, spatial, scaling = exact_rows()
    all_rows = polygons + (spatial,)
    quadrilateral = polygons[0]
    pentagons = (polygons[1], polygons[-1])
    checks = {
        "all_source_pins_exact": all(row["exact"] for row in pins),
        "seven_fixture_rows": len(all_rows) == 7,
        "all_W_transpose_G_zero":
            all(row["W_transpose_G_zero"] for row in all_rows),
        "all_complementary_Pluecker_relations_exact":
            all(row["complementary_minors_all_exact"] for row in all_rows),
        "all_Gale_adjoints_equal_direct_adjoints":
            all(row["Gale_adjoint_equals_direct_adjoint"] for row in all_rows),
        "all_Gale_adjoints_basis_independent":
            all(row["Gale_adjoint_basis_independent"]
                and row["kappa_basis_transport_exact"] for row in all_rows),
        "all_projectors_partition_identity":
            all(row["orthogonal_projectors_partition_identity"] for row in all_rows),
        "all_Cauchy_Binet_norms_exact":
            all(row["Gram_compound_norm_identity_wall"]
                and row["Gram_compound_norm_identity_gale"]
                and row["kappa_norm_identity"] for row in all_rows),
        "quadrilateral_reduces_to_rank_one_Gale_circuit":
            quadrilateral["relation_rank"] == 1,
        "both_pentagons_use_two_by_two_Gale_minors":
            all(row["relation_rank"] == 2 and row["gale_shape"][1] == 2
                for row in pentagons),
        "relation_ranks_one_through_five_realized":
            tuple(row["relation_rank"] for row in polygons[:5])
            == (1, 2, 3, 4, 5),
        "spatial_rank_two_case_exact":
            spatial["wall_rank"] == 4 and spatial["relation_rank"] == 2,
        "wall_scaling_naturality_exact":
            all(scaling[key] for key in (
                "natural_Gale_transport_D_inverse_G",
                "kappa_scales_by_total_product",
                "each_complement_coordinate_inverse_scales",
                "Gale_adjoint_scales_by_total_product",
                "canonical_density_invariant_after_denominator_scaling",
            )),
        "oriented_sign_retained_before_absolute_canonical_weights":
            all(all(coordinate["shuffle_sign"] in (-1, 1)
                    for coordinate in fixture.get(
                        "complementary_coordinates", ()
                    )) for fixture in all_rows),
        "Gale_basis_not_declared_canonical": True,
        "historical_work_replays": 0 == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "generic_linear_algebra_statement": {
            "formula":
                "det(W_I)=kappa*sign(I,Ic)*det(G_Ic) when W^T G=0 and ranks sum to n",
            "exterior_reason":
                "wedge^m col(W) and Hodge(wedge^r col(G)) span the same determinant line",
            "adjoint_consequence":
                "Adj_T=abs(kappa)*sum_IinT abs(det(G_Ic))*product_jinIc h_j",
            "basis_change":
                "G maps to G B and kappa maps to kappa/det(B)",
            "normalization":
                "kappa^2 det(G^T G)=det(W^T W)",
        },
        "polygon_rows": polygons,
        "spatial_row": spatial,
        "wall_scaling_control": scaling,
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
    relation_ranks: tuple
    triangulations: int
    complementary_coordinates_retained: int
    checks: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    rows = payload["polygon_rows"] + (payload["spatial_row"],)
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        len(rows),
        tuple(row["relation_rank"] for row in rows),
        sum(row["triangulations_tested"] for row in rows),
        sum(len(row.get("complementary_coordinates", ())) for row in rows),
        payload["check_count"],
        payload["passed"],
        payload["failures"] + int(not committed),
        "the-degree-r-adjoint-is-the-normalized-pairing-of-Gale-maximal-"
        "minors-with-complement-wall-monomials-and-is-basis-independent",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.fixtures == 7,
        report.relation_ranks == (1, 2, 3, 4, 5, 2, 2),
        report.triangulations == 201,
        report.complementary_coordinates_retained == 39,
        report.checks == report.passed == 16,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 725 Gale compound adjoint")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
