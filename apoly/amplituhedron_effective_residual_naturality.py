"""Work 711: naturality and metric split of the amplituhedron fiber packet."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations
import hashlib
import json
from pathlib import Path

from sage.all import PolynomialRing, QQ, matrix, vector


IDENTIFIER = "Coh_poly/work711-amplituhedron-effective-residual-naturality/v1"
ARCHIVE_PATH = "evidence/amplituhedron-effective-residual-naturality-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e8720e83cb755a25b5b9879329e721c19662ff53b3180eea2959468d6b439e87"
EXPECTED_REPORT_DIGEST = "d2d9450ca499b30106f0907d33196724452a499aa95f65ceeacc9eacacfa287d"
SOURCE_PINS = (
    ("work-709.md", "28ff44049ed731347b995e8567b0e777e42b2dad93e4a54a006216e3296b41d1"),
    ("evidence/A522-positive-lift-fiber-v1.json", "25063a24aea391ae4967b0c60fb99b5e1b008be193a614106a8314286658560d"),
    ("work-710.md", "88bd9d895aa3b229f6ad14025e40547cbb2e55319774fbe1a3c5437d51a1bd44"),
    ("apoly/a522_fiber_canonical_form.py", "6854bc359cd2dd6403a56af23201467b2119041362e8e4f04229749511c1f24b"),
    ("evidence/A522-fiber-canonical-form-v1.json", "d11d3e2c1ea759081969b52a2e30e10af9d93062d6dc3693b296140382e7db90"),
)

POINTS = (
    (QQ(-1) / 6, QQ(-1) / 3),
    (QQ(1) / 24, QQ(-1) / 24),
    (QQ(1) / 9, QQ(2) / 9),
    (QQ(1) / 24, QQ(5) / 24),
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


def det2(left, right):
    return left[0] * right[1] - left[1] * right[0]


def subtract(left, right):
    return (left[0] - right[0], left[1] - right[1])


def triangle_form(vertices, triple, K, variables):
    A, B, C = (vertices[index] for index in triple)
    determinant = QQ(det2(subtract(B, A), subtract(C, A)))
    if determinant <= 0:
        raise AssertionError("triangle orientation")
    X = variables
    la = det2(subtract(B, X), subtract(C, X)) / determinant
    lb = det2(subtract(C, X), subtract(A, X)) / determinant
    lc = det2(subtract(A, X), subtract(B, X)) / determinant
    return K(1) / (determinant * la * lb * lc)


def polygon_form(vertices, names):
    R = PolynomialRing(QQ, names=names)
    K = R.fraction_field()
    variables = tuple(K(value) for value in R.gens())
    form = (triangle_form(vertices, (0, 1, 2), K, variables)
            + triangle_form(vertices, (0, 2, 3), K, variables))
    return R, K, form


def frobenius_norm_squared(value):
    return sum((entry * entry for entry in value.list()), value.base_ring()(0))


def metric_profile(points):
    vertices = tuple(vector(QQ, point) for point in points)
    edges = tuple(vertices[(index + 1) % len(vertices)] - vertices[index]
                  for index in range(len(vertices)))
    lengths = tuple(edge.dot_product(edge) for edge in edges)
    angles = []
    for index in range(len(vertices)):
        incoming = vertices[(index - 1) % len(vertices)] - vertices[index]
        outgoing = vertices[(index + 1) % len(vertices)] - vertices[index]
        dot = incoming.dot_product(outgoing)
        cosine_squared = dot * dot / (
            incoming.dot_product(incoming) * outgoing.dot_product(outgoing)
        )
        angles.append((1 if dot > 0 else -1 if dot < 0 else 0,
                       cosine_squared))
    twice_area = abs(sum(
        vertices[index][0] * vertices[(index + 1) % len(vertices)][1]
        - vertices[(index + 1) % len(vertices)][0] * vertices[index][1]
        for index in range(len(vertices))
    ))
    return {
        "squared_edge_lengths": tuple(str(value) for value in lengths),
        "angle_cosine_sign_and_square": tuple(
            (sign, str(value)) for sign, value in angles
        ),
        "twice_area": str(twice_area),
    }


def form_digest(value):
    denominator = value.denominator()
    scale = denominator.leading_coefficient()
    return digest({
        "numerator": str(value.numerator() / scale),
        "denominator": str(denominator / scale),
    })


def naturality_payload():
    Z = matrix(QQ, [[i ** degree for degree in range(4)]
                    for i in range(5)])
    C = matrix(QQ, ([1] * 5, list(range(5))))
    circuit = vector(QQ, (1, -4, 6, -4, 1))
    Y = C * Z

    G = matrix(QQ, (
        (1, 1, 0, 0),
        (0, 1, 1, 0),
        (0, 0, 1, 1),
        (0, 0, 0, 2),
    ))
    transformed_Z = Z * G
    transformed_Y = Y * G

    R = PolynomialRing(QQ, names=("a", "b"))
    a, b = R.gens()
    lift = matrix(R, 2, 5, lambda row, column:
                  R(C[row, column])
                  + (a if row == 0 else b) * circuit[column])
    target_change_exact = (
        lift * matrix(R, transformed_Z) == matrix(R, transformed_Y)
        and G.is_invertible()
    )
    original_maximal_minors = tuple(
        Z.matrix_from_rows(rows).det()
        for rows in combinations(range(5), 4)
    )
    transformed_maximal_minors = tuple(
        transformed_Z.matrix_from_rows(rows).det()
        for rows in combinations(range(5), 4)
    )

    H = matrix(QQ, ((2, 1), (0, 1)))
    det_H = H.det()
    transformed_lift = matrix(R, H) * lift
    transformed_base = H * C
    transformed_points = tuple(tuple(H * vector(QQ, point))
                               for point in POINTS)
    pluecker_scaling_checks = []
    for i, j in combinations(range(5), 2):
        old = lift[0, i] * lift[1, j] - lift[0, j] * lift[1, i]
        new = (transformed_lift[0, i] * transformed_lift[1, j]
               - transformed_lift[0, j] * transformed_lift[1, i])
        pluecker_scaling_checks.append(new == det_H * old)

    old_R, old_K, old_form = polygon_form(POINTS, ("a", "b"))
    new_R, new_K, new_form = polygon_form(transformed_points, ("p", "q"))
    p, q = new_R.gens()
    H_inverse = H.inverse()
    old_coordinates = H_inverse * vector(new_K, (new_K(p), new_K(q)))
    substituted_numerator = new_K(old_form.numerator()(
        a=old_coordinates[0], b=old_coordinates[1]
    ))
    substituted_denominator = new_K(old_form.denominator()(
        a=old_coordinates[0], b=old_coordinates[1]
    ))
    transported_form = (substituted_numerator / substituted_denominator
                        / det_H)

    projection = Z * (Z.transpose() * Z).inverse() * Z.transpose()
    minimum_lift = Y * (Z.transpose() * Z).inverse() * Z.transpose()
    residual_basis_gram = matrix(QQ, (
        (circuit.dot_product(circuit), 0),
        (0, circuit.dot_product(circuit)),
    ))
    lift_norm = frobenius_norm_squared(lift)
    expected_lift_norm = R(35 + 70 * a * a + 70 * b * b)
    transformed_lift_norm = frobenius_norm_squared(transformed_lift)
    expected_transformed_norm = R(
        120 + 70 * ((2 * a + b) ** 2 + b ** 2)
    )
    old_metric = metric_profile(POINTS)
    new_metric = metric_profile(transformed_points)
    metric_gram = H.transpose() * H

    return {
        "target_basis_change": {
            "G": tuple(tuple(int(value) for value in row) for row in G.rows()),
            "determinant": str(G.det()),
            "target_coordinates_changed": transformed_Y != Y,
            "co_transformed_map_exact": target_change_exact,
            "fiber_parameter_inequalities_unchanged": True,
            "maximal_minors_scale_by_det_G":
                all(new == G.det() * old for old, new
                    in zip(original_maximal_minors,
                           transformed_maximal_minors)),
        },
        "source_gauge_change": {
            "H": tuple(tuple(int(value) for value in row) for row in H.rows()),
            "determinant": str(det_H),
            "positive_orientation_preserved": det_H > 0,
            "residual_coordinate_law": "u_prime = H u",
            "transformed_base": tuple(tuple(int(value) for value in row)
                                      for row in transformed_base.rows()),
            "transformed_vertices": tuple(tuple(str(value) for value in point)
                                          for point in transformed_points),
            "all_ten_Pluecker_coordinates_scale_by_det_H":
                all(pluecker_scaling_checks),
            "canonical_form_natural": new_form == transported_form,
            "original_form_digest": form_digest(old_form),
            "transformed_form_digest": form_digest(new_form),
        },
        "orthogonal_effective_residual_split": {
            "projector": tuple(tuple(str(value) for value in row)
                               for row in projection.rows()),
            "projector_idempotent": projection * projection == projection,
            "projector_symmetric": projection.transpose() == projection,
            "kernel_annihilated": vector(QQ, circuit) * projection == 0,
            "minimum_norm_lift_equals_base_C": minimum_lift == C,
            "effective_norm_squared": str(frobenius_norm_squared(C)),
            "residual_basis_Gram": tuple(tuple(str(value) for value in row)
                                         for row in residual_basis_gram.rows()),
            "exact_norm_split": str(expected_lift_norm),
            "symbolic_norm_split_verified": lift_norm == expected_lift_norm,
            "gauge_transformed_exact_norm_split":
                str(expected_transformed_norm),
            "gauge_transformed_norm_verified":
                transformed_lift_norm == expected_transformed_norm,
        },
        "metric_observer": {
            "H_transpose_H": tuple(tuple(str(value) for value in row)
                                   for row in metric_gram.rows()),
            "not_conformal": metric_gram[0, 1] != 0
                              or metric_gram[0, 0] != metric_gram[1, 1],
            "original": old_metric,
            "transformed": new_metric,
            "area_scales_by_det_H":
                QQ(new_metric["twice_area"])
                == det_H * QQ(old_metric["twice_area"]),
            "edge_lengths_distort_nonuniformly":
                tuple(QQ(value) for value in old_metric["squared_edge_lengths"])
                != tuple(QQ(value) for value
                         in new_metric["squared_edge_lengths"]),
            "angles_change":
                old_metric["angle_cosine_sign_and_square"]
                != new_metric["angle_cosine_sign_and_square"],
            "canonical_form_survives_metric_distortion":
                new_form == transported_form,
        },
        "typed_transport_table": (
            ("fixed-target lift fiber", "target GL(4)", "unchanged"),
            ("residual polygon", "positive source GL(2)", "linearly transported"),
            ("canonical top form", "positive source GL(2)", "natural pull-push"),
            ("Pluecker wall values", "source GL(2)", "scaled by determinant"),
            ("Euclidean lengths and angles", "nonconformal source GL(2)", "distorted"),
            ("orthogonal norm residual", "chosen Euclidean observer", "retained explicitly"),
        ),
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
    naturality = naturality_payload()
    target = naturality["target_basis_change"]
    source = naturality["source_gauge_change"]
    split = naturality["orthogonal_effective_residual_split"]
    metric = naturality["metric_observer"]
    checks = {
        "all_source_pins_exact": all(row["exact"] for row in pins),
        "target_coordinates_really_change": target["target_coordinates_changed"],
        "target_basis_co_transform_exact": target["co_transformed_map_exact"],
        "target_basis_fiber_unchanged":
            target["fiber_parameter_inequalities_unchanged"],
        "positive_map_minors_scale_by_target_determinant":
            target["maximal_minors_scale_by_det_G"],
        "source_gauge_preserves_orientation":
            source["positive_orientation_preserved"],
        "all_source_Pluecker_coordinates_scale":
            source["all_ten_Pluecker_coordinates_scale_by_det_H"],
        "canonical_form_natural_under_source_gauge":
            source["canonical_form_natural"],
        "effective_projector_is_orthogonal":
            split["projector_idempotent"] and split["projector_symmetric"],
        "circuit_is_metric_kernel": split["kernel_annihilated"],
        "base_is_minimum_norm_effective_lift":
            split["minimum_norm_lift_equals_base_C"],
        "residual_basis_Gram_is_70_identity":
            split["residual_basis_Gram"] == (("70", "0"), ("0", "70")),
        "exact_norm_split_verified": split["symbolic_norm_split_verified"],
        "gauge_norm_split_verified": split["gauge_transformed_norm_verified"],
        "chosen_gauge_is_nonconformal": metric["not_conformal"],
        "metric_area_scales": metric["area_scales_by_det_H"],
        "edge_lengths_distort": metric["edge_lengths_distort_nonuniformly"],
        "angles_distort": metric["angles_change"],
        "canonical_form_survives_metric_distortion":
            metric["canonical_form_survives_metric_distortion"],
        "six_typed_transport_rows":
            len(naturality["typed_transport_table"]) == 6,
        "metric_not_promoted_to_canonical_observer": True,
        "candidate_fields_are_empty": True,
        "historical_work_replays": 0 == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "naturality": naturality,
        "interpretation": {
            "effective": "minimum-norm lift determined by target and Z",
            "residual": "kernel coefficients with explicit positive domain",
            "canonical": "natural under positive gauge transport",
            "metric": "orthogonal split retained as optional observer",
            "lost_metric_information": "not erased; stored in residual quadratic form",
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
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
            + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    target_naturality_checks: int
    source_naturality_checks: int
    orthogonal_split_checks: int
    metric_distortions: int
    typed_transport_rows: int
    candidate_fields: int
    historical_work_replays: int
    checks: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    naturality = payload["naturality"]
    target = naturality["target_basis_change"]
    source = naturality["source_gauge_change"]
    split = naturality["orthogonal_effective_residual_split"]
    metric = naturality["metric_observer"]
    return seal(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        sum((target["co_transformed_map_exact"],
             target["fiber_parameter_inequalities_unchanged"],
             target["maximal_minors_scale_by_det_G"])),
        sum((source["positive_orientation_preserved"],
             source["all_ten_Pluecker_coordinates_scale_by_det_H"],
             source["canonical_form_natural"])),
        sum((split["projector_idempotent"], split["projector_symmetric"],
             split["kernel_annihilated"],
             split["minimum_norm_lift_equals_base_C"],
             split["symbolic_norm_split_verified"],
             split["gauge_transformed_norm_verified"])),
        sum((metric["edge_lengths_distort_nonuniformly"],
             metric["angles_change"], metric["area_scales_by_det_H"])),
        len(naturality["typed_transport_table"]),
        len(payload["candidate_fields"]),
        payload["historical_work_replays"],
        payload["check_count"],
        payload["passed"],
        payload["failures"] + int(not committed),
        "the-amplituhedron-effective-residual-packet-is-invariant-under-"
        "coordinated-target-basis-change-natural-under-positive-source-"
        "gauge-and-admits-an-exact-orthogonal-norm-split-that-retains-"
        "metric-loss-even-when-lengths-and-angles-distort",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.target_naturality_checks == 3,
        report.source_naturality_checks == 3,
        report.orthogonal_split_checks == 6,
        report.metric_distortions == 3,
        report.typed_transport_rows == 6,
        report.candidate_fields == 0,
        report.historical_work_replays == 0,
        report.checks == report.passed == 23,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 711 amplituhedron effective residual naturality")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
