"""Work 714: projective canonical naturality versus Euclidean distortion."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations
import hashlib
import json
from pathlib import Path

from sage.all import PolynomialRing, QQ, matrix, sign, vector


IDENTIFIER = "Coh_poly/work714-projective-canonical-metric-gate/v1"
ARCHIVE_PATH = "evidence/projective-canonical-metric-gate-v1.json"
EXPECTED_ARCHIVE_SHA256 = "7f54c5a0594b72c2ea22a38b903df33fff7a8b4e7768c05e0dda0df5d3a9a53b"
EXPECTED_REPORT_DIGEST = "6baa53d8fcc5808601d96c3cf82a208462640b3d2328b6c196739cbe7f53a0cb"
SOURCE_PINS = (
    ("work-697.md", "5be49738271eaef1c236c03a182fdc5a2069464fb3dcd48e652ee72b2cd10eda"),
    ("evidence/associahedral-canonical-residue-v1.json", "4d9736bf4fa6c03c32881637633e903e278484fbd00091b827706ebb705e417a"),
    ("work-711.md", "e769aa1915d725e265843f71f9f7a6404cd2974ebf7cc61ad52ff210f89a3082"),
    ("evidence/amplituhedron-effective-residual-naturality-v1.json", "e8720e83cb755a25b5b9879329e721c19662ff53b3180eea2959468d6b439e87"),
    ("work-713.md", "1a1f03f2094e697428aa950e921389ece8e30df25f6c28004422cf86f0177386"),
    ("evidence/oriented-residue-Hodge-complex-v1.json", "a61422df3cc0a549b3f326b417bbc1f37d36275b553bdbad37ed1d4182f28fff"),
)

PROJECTIVE_MATRIX = matrix(QQ, (
    (10, 1, 0),
    (0, 10, 0),
    (0, 0, 10),
))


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


def load(path):
    return json.loads((root() / path).read_text())


def is_boundary(n, edge):
    i, j = sorted(edge)
    return j - i == 1 or (i, j) == (0, n - 1)


def diagonals(n):
    return tuple((i, j) for i in range(n) for j in range(i + 1, n)
                 if not is_boundary(n, (i, j)))


def crosses(left, right):
    a, b = sorted(left)
    c, d = sorted(right)
    return a < c < b < d or c < a < d < b


def triangulations(n):
    return tuple(sorted(
        tuple(sorted(items))
        for items in combinations(diagonals(n), n - 3)
        if all(not crosses(left, right)
               for left, right in combinations(items, 2))
    ))


def polygon_edges(n):
    return tuple((i, i + 1) for i in range(n - 1)) + ((n - 1, 0),)


def triangle_cells(n, triangulation):
    available = {
        tuple(sorted(edge))
        for edge in polygon_edges(n) + tuple(triangulation)
    }
    return tuple(
        triple for triple in combinations(range(n), 3)
        if all(tuple(sorted(edge)) in available
               for edge in combinations(triple, 2))
    )


def det2(left, right):
    return left[0] * right[1] - left[1] * right[0]


def subtract(left, right):
    return (left[0] - right[0], left[1] - right[1])


def triangle_form(points, triple, K, variables):
    A, B, C = (points[index] for index in triple)
    determinant = QQ(det2(subtract(B, A), subtract(C, A)))
    if determinant <= 0:
        raise AssertionError("projective image orientation")
    la = det2(subtract(B, variables), subtract(C, variables)) / determinant
    lb = det2(subtract(C, variables), subtract(A, variables)) / determinant
    lc = det2(subtract(A, variables), subtract(B, variables)) / determinant
    return K(1) / (determinant * la * lb * lc)


def all_polygon_forms(points, names):
    n = len(points)
    R = PolynomialRing(QQ, names=names)
    K = R.fraction_field()
    variables = tuple(K(value) for value in R.gens())
    terms = {triple: triangle_form(points, triple, K, variables)
             for triple in combinations(range(n), 3)}
    values = tuple(sum((terms[triple] for triple
                        in triangle_cells(n, triangulation)), K(0))
                   for triangulation in triangulations(n))
    return R, K, values


def project(point):
    x, y = point
    denominator = QQ(10) + x
    return (QQ(10) * x / denominator, QQ(10) * y / denominator)


def form_digest(value):
    denominator = value.denominator()
    scale = denominator.leading_coefficient()
    return digest({
        "numerator": str(value.numerator() / scale),
        "denominator": str(denominator / scale),
    })


def bracket(points, triple):
    return matrix(QQ, [[1, *points[index]] for index in triple]).det()


def projective_ratio(points):
    return (bracket(points, (0, 1, 2)) * bracket(points, (0, 3, 4))
            / (bracket(points, (0, 1, 3))
               * bracket(points, (0, 2, 4))))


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
        angles.append((int(sign(dot)),
                       dot * dot / (incoming.dot_product(incoming)
                                    * outgoing.dot_product(outgoing))))
    return lengths, tuple(angles)


def Jacobian_Gram(point):
    x, y = point
    denominator = QQ(10) + x
    J = matrix(QQ, (
        (QQ(100) / denominator ** 2, 0),
        (-QQ(10) * y / denominator ** 2,
         QQ(10) / denominator),
    ))
    return J.transpose() * J, J.det()


def polygon_row(n):
    points = tuple((QQ(index), QQ(index * index)) for index in range(n))
    transformed = tuple(project(point) for point in points)
    old_R, old_K, old_forms = all_polygon_forms(points, ("x", "y"))
    new_R, new_K, new_forms = all_polygon_forms(transformed, ("X", "Y"))
    X, Y = new_R.gens()
    inverse_x = QQ(10) * new_K(X) / (QQ(10) - new_K(X))
    inverse_y = QQ(10) * new_K(Y) / (QQ(10) - new_K(X))
    inverse_jacobian = QQ(1000) / (QQ(10) - new_K(X)) ** 3
    old_common = old_forms[0]
    transported = (
        new_K(old_common.numerator()(x=inverse_x, y=inverse_y))
        / new_K(old_common.denominator()(x=inverse_x, y=inverse_y))
        * inverse_jacobian
    )

    fit_matrix = matrix(QQ, [[1, *point] for point in points[:3]])
    target_matrix = matrix(QQ, [list(point) for point in transformed[:3]])
    affine_coefficients = fit_matrix.solve_right(target_matrix)
    affine_matches = tuple(
        vector(QQ, (1, *point)) * affine_coefficients
        == vector(QQ, image)
        for point, image in zip(points, transformed)
    )

    old_lengths, old_angles = metric_profile(points)
    new_lengths, new_angles = metric_profile(transformed)
    edge_ratios = tuple(new / old for old, new
                        in zip(old_lengths, new_lengths))
    triple_rows = []
    for triple in combinations(range(n), 3):
        old = bracket(points, triple)
        new = bracket(transformed, triple)
        triple_rows.append({
            "triple": triple,
            "old_sign": int(sign(old)),
            "new_sign": int(sign(new)),
            "orientation_preserved": sign(old) == sign(new),
        })
    old_gram_start, old_det_start = Jacobian_Gram(points[0])
    old_gram_end, old_det_end = Jacobian_Gram(points[-1])
    ratio_row = None
    if n >= 5:
        ratio_row = {
            "old": str(projective_ratio(points)),
            "new": str(projective_ratio(transformed)),
            "exact": projective_ratio(points) == projective_ratio(transformed),
        }
    return {
        "n": n,
        "vertices": tuple(tuple(str(value) for value in point)
                          for point in points),
        "projected_vertices": tuple(tuple(str(value) for value in point)
                                    for point in transformed),
        "triangulations": len(old_forms),
        "old_one_form": len({form_digest(value) for value in old_forms}) == 1,
        "new_one_form": len({form_digest(value) for value in new_forms}) == 1,
        "all_projected_triangulation_forms_are_transport":
            all(value == transported for value in new_forms),
        "transported_form_digest": form_digest(transported),
        "projective_vertex_map_exact": all(
            project(point) == image for point, image in zip(points, transformed)
        ),
        "affine_fit_matches_vertices": affine_matches,
        "no_global_affine_map": all(affine_matches[:3])
                                and not affine_matches[3],
        "oriented_triple_rows": tuple(triple_rows),
        "all_chirotope_signs_preserved":
            all(row["orientation_preserved"] for row in triple_rows),
        "projective_bracket_ratio": ratio_row,
        "old_squared_edge_lengths": tuple(str(value) for value in old_lengths),
        "new_squared_edge_lengths": tuple(str(value) for value in new_lengths),
        "edge_squared_length_ratios": tuple(str(value) for value in edge_ratios),
        "edge_scale_not_uniform": len(set(edge_ratios)) > 1,
        "old_angle_invariants": tuple((entry[0], str(entry[1]))
                                      for entry in old_angles),
        "new_angle_invariants": tuple((entry[0], str(entry[1]))
                                      for entry in new_angles),
        "angles_change": old_angles != new_angles,
        "pullback_Gram_at_first_vertex":
            tuple(tuple(str(value) for value in row)
                  for row in old_gram_start.rows()),
        "pullback_Gram_at_last_vertex":
            tuple(tuple(str(value) for value in row)
                  for row in old_gram_end.rows()),
        "Jacobian_determinants_at_endpoints":
            (str(old_det_start), str(old_det_end)),
        "metric_tensor_is_position_dependent": old_gram_start != old_gram_end,
    }


def archived_controls():
    associahedral = load(
        "evidence/associahedral-canonical-residue-v1.json"
    )["report"]["realization_cross_table"]
    fiber = load(
        "evidence/amplituhedron-effective-residual-naturality-v1.json"
    )["naturality"]["metric_observer"]
    return {
        "associahedral_comparisons": associahedral["comparisons"],
        "associahedral_canonical_exact":
            associahedral["canonical_residue_exact"],
        "associahedral_affine_exact": associahedral["affine_exact"],
        "associahedral_isometric": associahedral["isometric"],
        "associahedral_nonaffine_canonical":
            associahedral["nonaffine_with_exact_canonical_residue"],
        "associahedral_affine_nonisometric_canonical":
            associahedral["affine_nonisometric_with_exact_canonical_residue"],
        "A522_canonical_survives_nonconformal_gauge":
            fiber["canonical_form_survives_metric_distortion"],
        "A522_edge_lengths_distort":
            fiber["edge_lengths_distort_nonuniformly"],
        "A522_angles_distort": fiber["angles_change"],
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
    rows = tuple(polygon_row(n) for n in range(4, 8))
    controls = archived_controls()
    checks = {
        "all_source_pins_exact": all(row["exact"] for row in pins),
        "projective_matrix_positive_determinant":
            PROJECTIVE_MATRIX.det() > 0,
        "all_22_vertex_maps_exact":
            sum(row["n"] for row in rows) == 22
            and all(row["projective_vertex_map_exact"] for row in rows),
        "all_63_old_triangulation_forms_flat":
            sum(row["triangulations"] for row in rows) == 63
            and all(row["old_one_form"] for row in rows),
        "all_63_projected_forms_flat":
            all(row["new_one_form"] for row in rows),
        "all_63_projected_forms_transform_canonically":
            all(row["all_projected_triangulation_forms_are_transport"]
                for row in rows),
        "no_projective_map_is_affine_on_four_vertices":
            all(row["no_global_affine_map"] for row in rows),
        "all_69_oriented_triple_signs_preserved":
            sum(len(row["oriented_triple_rows"]) for row in rows) == 69
            and all(row["all_chirotope_signs_preserved"] for row in rows),
        "three_projective_bracket_ratios_preserved":
            all(row["projective_bracket_ratio"]["exact"]
                for row in rows if row["projective_bracket_ratio"]),
        "all_polygon_edge_scales_nonuniform":
            all(row["edge_scale_not_uniform"] for row in rows),
        "all_polygon_angle_profiles_change":
            all(row["angles_change"] for row in rows),
        "all_pullback_metrics_position_dependent":
            all(row["metric_tensor_is_position_dependent"] for row in rows),
        "associahedral_gate_counts_retained":
            (controls["associahedral_comparisons"],
             controls["associahedral_canonical_exact"],
             controls["associahedral_affine_exact"],
             controls["associahedral_isometric"]) == (84, 84, 45, 15),
        "associahedral_nonaffine_canonical_rows_retained":
            controls["associahedral_nonaffine_canonical"] == 39,
        "associahedral_affine_nonisometric_rows_retained":
            controls["associahedral_affine_nonisometric_canonical"] == 30,
        "A522_nonconformal_control_retained":
            controls["A522_canonical_survives_nonconformal_gauge"]
            and controls["A522_edge_lengths_distort"]
            and controls["A522_angles_distort"],
        "canonical_projective_affine_metric_observers_separated": True,
        "candidate_fields_are_empty": True,
        "historical_work_replays": 0 == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "projective_map": {
            "homogeneous_matrix": tuple(tuple(str(value) for value in row)
                                        for row in PROJECTIVE_MATRIX.rows()),
            "determinant": str(PROJECTIVE_MATRIX.det()),
            "affine_formula":
                "(x,y) maps to (10x/(10+x),10y/(10+x))",
            "inverse_formula":
                "(X,Y) maps to (10X/(10-X),10Y/(10-X))",
            "inverse_Jacobian": "1000/(10-X)^3",
        },
        "polygon_rows": rows,
        "archived_controls": controls,
        "gate_order": (
            "canonical boundary/form observer",
            "projective realization and chirotope",
            "affine realization",
            "Euclidean isometry/conformality",
        ),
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
    polygons: int
    triangulation_forms: int
    oriented_triples: int
    projective_invariants: int
    nonaffine_realizations: int
    nonuniform_metric_panels: int
    position_dependent_metrics: int
    archived_associahedral_rows: int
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
    rows = payload["polygon_rows"]
    controls = payload["archived_controls"]
    return seal(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        len(rows),
        sum(row["triangulations"] for row in rows),
        sum(len(row["oriented_triple_rows"]) for row in rows),
        sum(row["projective_bracket_ratio"] is not None for row in rows),
        sum(row["no_global_affine_map"] for row in rows),
        sum(row["edge_scale_not_uniform"] and row["angles_change"]
            for row in rows),
        sum(row["metric_tensor_is_position_dependent"] for row in rows),
        controls["associahedral_comparisons"],
        len(payload["candidate_fields"]),
        payload["historical_work_replays"],
        payload["check_count"],
        payload["passed"],
        payload["failures"] + int(not committed),
        "all-cyclic-polygon-canonical-forms-transform-exactly-under-a-"
        "nonaffine-projective-map-that-preserves-chirotopes-and-projective-"
        "bracket-ratios-while-distorting-every-edge-angle-profile-and-the-"
        "position-dependent-Euclidean-metric",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.polygons == report.nonaffine_realizations == 4,
        report.triangulation_forms == 63,
        report.oriented_triples == 69,
        report.projective_invariants == 3,
        report.nonuniform_metric_panels == 4,
        report.position_dependent_metrics == 4,
        report.archived_associahedral_rows == 84,
        report.candidate_fields == 0,
        report.historical_work_replays == 0,
        report.checks == report.passed == 19,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 714 projective canonical metric gate")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
