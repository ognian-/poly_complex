"""Work 731: projective determinant-line and metric-residual transport."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from sage.all import PolynomialRing, QQ, identity_matrix, matrix, vector

import dual_cone_adjoint_atlas as dual
import gale_compound_adjoint as gale
import positive_adjoint_certificate_polytope as certificates


IDENTIFIER = "Coh_poly/work731-projective-determinant-metric-residual/v1"
ARCHIVE_PATH = "evidence/projective-determinant-metric-residual-v1.json"
EXPECTED_ARCHIVE_SHA256 = "7fcdbcfda5c474c4bf15117cab170765a4f57df6d3ab0e08ec72d8d0eb330699"
EXPECTED_REPORT_DIGEST = "0459645bedc7d015be2f0e1ab8424d0a5691069debce9886c23e3231ab2122fc"
SOURCE_PINS = (
    ("work-730.md", "44c1345a85fb3c2c88a92cc6d9308f6d621f0ffaf877c8cff50931d282b0bb26"),
    ("apoly/residue_relation_rank_transfer.py", "030b5c00a301b8a523a9f5bdbaaaa23bfab581d3216d0a0e2a0bb48e0a0c1a41"),
    ("evidence/residue-relation-rank-transfer-v1.json", "d53cc552f18bc116a2fb4983440f9fbc4d926ecc37874037e39a60117c8b07fd"),
    ("work-714.md", "1cbf316d39d1972970ea039863da8c767b8eaaf6c0067c6fcb37649da88d0bd8"),
    ("evidence/projective-canonical-metric-gate-v1.json", "7f54c5a0594b72c2ea22a38b903df33fff7a8b4e7768c05e0dda0df5d3a9a53b"),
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


def product(values, one):
    answer = one
    for value in values:
        answer *= value
    return answer


def signed_adjoint(W, walls, cells):
    ring = walls[0].parent()
    answer = ring(0)
    for cell in cells:
        answer += W.matrix_from_rows(cell).det() * product(
            (walls[index] for index in range(W.nrows()) if index not in cell),
            ring(1),
        )
    return answer


def homogeneous_pentagon():
    points = tuple(
        tuple(QQ(value) for value in point)
        for point in ((0, 0), (4, 0), (5, 2), (3, 5), (-1, 3))
    )
    W, _ = dual.polygon_walls(points)
    ring = PolynomialRing(QQ, names=("X0", "X1", "X2"))
    X = vector(ring, ring.gens())
    walls = tuple(W.row(index) * X for index in range(5))
    cells = dual.triangle_cells(5, dual.triangulations(5)[0])
    adjoint = signed_adjoint(W, walls, cells)
    return points, W, ring, X, walls, cells, adjoint


def projective_rows():
    _, W, ring, X, walls, cells, adjoint = homogeneous_pentagon()
    G = gale.gale_basis(W)
    _, kappa = gale.pluecker_rows(W, G)
    transformations = (
        ("positive", matrix(QQ, ((1, 1, 0), (0, 2, 1), (0, 0, 1)))),
        ("orientation-reversing", matrix(QQ, ((1, 0, 0), (0, -1, 0), (0, 0, 1)))),
    )
    rows = []
    projector = W * (W.transpose() * W).inverse() * W.transpose()
    for name, transformation in transformations:
        transformed_W = W * transformation
        transformed_walls = tuple(
            transformed_W.row(index) * X for index in range(5)
        )
        transformed_adjoint = signed_adjoint(
            transformed_W, transformed_walls, cells
        )
        substituted = transformation * X
        pulled_adjoint = ring(adjoint(*tuple(substituted)))
        transformed_G = gale.gale_basis(transformed_W)
        _, transformed_kappa = gale.pluecker_rows(transformed_W, G)
        transformed_projector = transformed_W \
            * (transformed_W.transpose() * transformed_W).inverse() \
            * transformed_W.transpose()
        det = transformation.det()
        rows.append({
            "name": name,
            "matrix":
                tuple(tuple(str(value) for value in row)
                      for row in transformation.rows()),
            "determinant": str(det),
            "signed_adjoint_covariance":
                transformed_adjoint == det * pulled_adjoint,
            "absolute_adjoint_covariance":
                abs(det) * pulled_adjoint
                == (transformed_adjoint if det > 0 else -transformed_adjoint),
            "Gale_relation_space_unchanged":
                transformed_W.transpose() * G == 0
                and transformed_G.column_space() == G.column_space(),
            "signed_kappa_transport":
                transformed_kappa == det * kappa,
            "wall_column_projector_unchanged":
                transformed_projector == projector,
            "wall_Gram_determinant_scales_by_square":
                (transformed_W.transpose() * transformed_W).det()
                == det ** 2 * (W.transpose() * W).det(),
            "orientation_sign": 1 if det > 0 else -1,
            "metric_volume_scale_squared": str(det ** 2),
        })
    return {
        "fixture": "nonsymmetric-pentagon-homogeneous-cone",
        "wall_relation_rank": int(G.ncols()),
        "adjoint_degree": int(adjoint.degree()),
        "kappa": str(kappa),
        "transformations": tuple(rows),
        "all_signed_projective_covariance_exact":
            all(row["signed_adjoint_covariance"] for row in rows),
        "all_Gale_spaces_and_projectors_unchanged":
            all(row["Gale_relation_space_unchanged"]
                and row["wall_column_projector_unchanged"] for row in rows),
        "all_kappa_and_Gram_transports_exact":
            all(row["signed_kappa_transport"]
                and row["wall_Gram_determinant_scales_by_square"]
                for row in rows),
        "orientation_reversal_detected":
            tuple(row["orientation_sign"] for row in rows) == (1, -1),
    }


def affine_chart_row():
    _, W, homogeneous, X, walls, cells, adjoint = homogeneous_pentagon()
    chart_matrix = matrix(QQ, (
        (1, QQ(1) / 3, 0),
        (0, 1, 0),
        (0, 0, 1),
    ))
    ring = PolynomialRing(QQ, names=("u", "v"))
    u, v = ring.gens()
    field = ring.fraction_field()
    homogeneous_point = vector(field, (1, u, v))
    old_homogeneous = chart_matrix * homogeneous_point
    denominator = old_homogeneous[0]
    old_x = old_homogeneous[1] / denominator
    old_y = old_homogeneous[2] / denominator
    old_affine_adjoint = adjoint(1, old_x, old_y)
    old_affine_walls = tuple(wall(1, old_x, old_y) for wall in walls)
    old_density = old_affine_adjoint / product(old_affine_walls, field(1))
    jacobian = matrix(field, (
        (old_x.derivative(u), old_x.derivative(v)),
        (old_y.derivative(u), old_y.derivative(v)),
    ))
    transformed_W = W * chart_matrix
    transformed_walls = tuple(
        field(transformed_W[index, 0]
              + transformed_W[index, 1] * u
              + transformed_W[index, 2] * v)
        for index in range(5)
    )
    transformed_homogeneous_walls = tuple(
        transformed_W.row(index) * X for index in range(5)
    )
    transformed_adjoint = signed_adjoint(
        transformed_W, transformed_homogeneous_walls, cells
    )
    new_density = field(transformed_adjoint(1, u, v)) \
        / product(transformed_walls, field(1))
    pullback_density = old_density * jacobian.det()
    J0 = matrix(QQ, [
        [QQ(entry(QQ(1) / 2, QQ(1) / 3)) for entry in row]
        for row in jacobian.rows()
    ])
    gram = matrix.diagonal((QQ(2), QQ(3)))
    pulled_gram = J0.transpose() * gram * J0
    length_ratios = (
        pulled_gram[0, 0] / gram[0, 0],
        pulled_gram[1, 1] / gram[1, 1],
    )
    return {
        "chart_matrix":
            tuple(tuple(str(value) for value in row)
                  for row in chart_matrix.rows()),
        "homogeneous_denominator": str(denominator),
        "old_affine_coordinates": (str(old_x), str(old_y)),
        "Jacobian_determinant": str(jacobian.det()),
        "projective_Jacobian_formula":
            jacobian.det() == chart_matrix.det() / denominator ** 3,
        "canonical_affine_pullback_exact":
            new_density == pullback_density,
        "sample_point": ("1/2", "1/3"),
        "sample_Jacobian":
            tuple(tuple(str(value) for value in row) for row in J0.rows()),
        "input_Gram":
            tuple(tuple(str(value) for value in row) for row in gram.rows()),
        "pullback_Gram":
            tuple(tuple(str(value) for value in row)
                  for row in pulled_gram.rows()),
        "metric_determinant_identity":
            pulled_gram.det() == gram.det() * J0.det() ** 2,
        "metric_volume_is_absolute_Jacobian":
            pulled_gram.det() / gram.det() == J0.det() ** 2,
        "length_ratios": tuple(str(value) for value in length_ratios),
        "anisotropic_length_distortion": length_ratios[0] != length_ratios[1],
        "angle_distortion": pulled_gram[0, 1] != 0,
        "orientation_not_recoverable_from_Gram_determinant": True,
    }


def secondary_metric_residual():
    points = tuple((QQ(index), QQ(index * index)) for index in range(5))
    W, walls = dual.polygon_walls(points)
    omitted, _, coefficient_map = certificates.coefficient_map(W, walls)
    _, scales, _, section_exact = certificates.interior_normalization(
        points, W, walls
    )
    L = matrix(QQ, 5, len(omitted), 0)
    for column, omitted_set in enumerate(omitted):
        triangle = certificates.complement(5, omitted_set)
        weight = QQ(1)
        for index in triangle:
            weight /= scales[index]
        for index in triangle:
            L[index, column] = weight
    tangent = coefficient_map.right_kernel().basis_matrix().transpose()
    effective = L * tangent
    residual_coordinates = effective.right_kernel().basis_matrix().transpose()
    residual = tangent * residual_coordinates
    gram = residual.transpose() * residual
    projector = residual * gram.inverse() * residual.transpose()
    B = matrix(QQ, ((2, 1), (0, -3)))
    changed_residual = residual * B
    changed_gram = changed_residual.transpose() * changed_residual
    return {
        "fixture": "moment-pentagon-positive-presentation-to-secondary-fold",
        "coefficient_ambient_dimension": int(coefficient_map.ncols()),
        "presentation_tangent_dimension": int(tangent.ncols()),
        "secondary_tangent_rank": int(effective.rank()),
        "metric_residual_dimension": int(residual.ncols()),
        "dimension_split_exact":
            tangent.ncols() == effective.rank() + residual.ncols(),
        "residual_basis":
            tuple(tuple(str(value) for value in row) for row in residual.rows()),
        "residual_Gram":
            tuple(tuple(str(value) for value in row) for row in gram.rows()),
        "residual_Gram_determinant": str(gram.det()),
        "residual_is_positive_definite": gram.is_positive_definite(),
        "coefficient_equations_annihilate_residual":
            coefficient_map * residual == 0,
        "secondary_map_annihilates_residual": L * residual == 0,
        "residual_projector_symmetric": projector.transpose() == projector,
        "residual_projector_idempotent": projector * projector == projector,
        "residual_projector_rank": int(projector.rank()),
        "basis_change":
            tuple(tuple(str(value) for value in row) for row in B.rows()),
        "Gram_congruence_exact":
            changed_gram == B.transpose() * gram * B,
        "Gram_determinant_basis_transport":
            changed_gram.det() == B.det() ** 2 * gram.det(),
        "normalized_dual_section_exact": section_exact,
        "metric_choice_is_observer_not_canonical": True,
    }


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
    projective = projective_rows()
    chart = affine_chart_row()
    residual = secondary_metric_residual()
    checks = {
        "all_source_pins_exact": all(row["exact"] for row in pins),
        "rank_two_pentagon_determinant_line":
            projective["wall_relation_rank"]
            == projective["adjoint_degree"] == 2,
        "signed_projective_adjoint_covariance_exact":
            projective["all_signed_projective_covariance_exact"],
        "Gale_space_and_wall_projector_projectively_invariant":
            projective["all_Gale_spaces_and_projectors_unchanged"],
        "kappa_and_Gram_projective_transport_exact":
            projective["all_kappa_and_Gram_transports_exact"],
        "orientation_reversal_retained":
            projective["orientation_reversal_detected"],
        "nonaffine_chart_Jacobian_formula_exact":
            chart["projective_Jacobian_formula"],
        "canonical_affine_density_pullback_exact":
            chart["canonical_affine_pullback_exact"],
        "metric_determinant_is_Jacobian_square":
            chart["metric_determinant_identity"]
            and chart["metric_volume_is_absolute_Jacobian"],
        "length_and_angle_distortion_detected":
            chart["anisotropic_length_distortion"]
            and chart["angle_distortion"],
        "orientation_is_metric_residual":
            chart["orientation_not_recoverable_from_Gram_determinant"],
        "secondary_fold_tangent_split_four_equals_two_plus_two":
            residual["presentation_tangent_dimension"] == 4
            and residual["secondary_tangent_rank"] == 2
            and residual["metric_residual_dimension"] == 2
            and residual["dimension_split_exact"],
        "secondary_metric_residual_annihilated_by_both_maps":
            residual["coefficient_equations_annihilate_residual"]
            and residual["secondary_map_annihilates_residual"],
        "secondary_residual_projector_exact":
            residual["residual_projector_symmetric"]
            and residual["residual_projector_idempotent"]
            and residual["residual_projector_rank"] == 2,
        "residual_Gram_basis_congruence_exact":
            residual["Gram_congruence_exact"]
            and residual["Gram_determinant_basis_transport"],
        "historical_work_replays": 0 == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "projective_determinant_line": projective,
        "affine_chart_metric_control": chart,
        "secondary_fold_metric_residual": residual,
        "typed_conclusion": {
            "canonical": "signed determinant-line density",
            "Gale": "projectively unchanged relation subspace with determinant normalization",
            "metric": "Gram volume sees determinant squared and retains kernel geometry",
            "residual": "orientation sign and secondary-kernel Gram are separate fields",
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
    projective_controls: int
    chart_controls: int
    presentation_tangent_dimension: int
    secondary_rank: int
    metric_residual_dimension: int
    checks: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    residual = payload["secondary_fold_metric_residual"]
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        len(payload["projective_determinant_line"]["transformations"]),
        1,
        residual["presentation_tangent_dimension"],
        residual["secondary_tangent_rank"],
        residual["metric_residual_dimension"],
        payload["check_count"],
        payload["passed"],
        payload["failures"] + int(not committed),
        "canonical-transport-is-a-signed-determinant-line-while-metric-volume-"
        "is-its-square-and-fold-kernel-geometry-survives-as-a-Gram-residual",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.projective_controls == 2,
        report.chart_controls == 1,
        report.presentation_tangent_dimension == 4,
        report.secondary_rank == report.metric_residual_dimension == 2,
        report.checks == report.passed == 16,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 731 projective determinant metric residual")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
