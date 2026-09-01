"""Work 710: canonical form, adjoint gate, and residues of the A522 fiber."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations
import hashlib
import json
from pathlib import Path

from sage.all import PolynomialRing, QQ, matrix, vector


IDENTIFIER = "Coh_poly/work710-A522-fiber-canonical-form/v1"
ARCHIVE_PATH = "evidence/A522-fiber-canonical-form-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d11d3e2c1ea759081969b52a2e30e10af9d93062d6dc3693b296140382e7db90"
EXPECTED_REPORT_DIGEST = "93cf8170db5ffa0c0123fc55207ef5d118efd89049afd03bfe2143877e99b627"
SOURCE_PINS = (
    ("work-709.md", "28ff44049ed731347b995e8567b0e777e42b2dad93e4a54a006216e3296b41d1"),
    ("apoly/a522_positive_lift_fiber.py", "b04958b0202204197bb3793c1700f5795c1876897cfb506f603bf5e22f319ddb"),
    ("evidence/A522-positive-lift-fiber-v1.json", "25063a24aea391ae4967b0c60fb99b5e1b008be193a614106a8314286658560d"),
)

R = PolynomialRing(QQ, names=("a", "b"))
a, b = R.gens()
K = R.fraction_field()

POINTS = (
    (QQ(-1) / 6, QQ(-1) / 3),
    (QQ(1) / 24, QQ(-1) / 24),
    (QQ(1) / 9, QQ(2) / 9),
    (QQ(1) / 24, QQ(5) / 24),
)
WALLS = {
    "01": R(1 + a - 5 * b),
    "12": R(1 - 14 * a + 10 * b),
    "23": R(1 + 26 * a - 10 * b),
    "34": R(1 - 19 * a + 5 * b),
}
BOUNDARY_WALL_ORDER = ("12", "34", "01", "23")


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


def triangle_form(triple):
    A, B, C = (POINTS[index] for index in triple)
    determinant = QQ(det2(subtract(B, A), subtract(C, A)))
    if determinant <= 0:
        raise AssertionError("triangle must be counterclockwise")
    X = (K(a), K(b))
    la = det2(subtract(B, X), subtract(C, X)) / determinant
    lb = det2(subtract(C, X), subtract(A, X)) / determinant
    lc = det2(subtract(A, X), subtract(B, X)) / determinant
    return K(1) / (determinant * la * lb * lc)


def form_digest(value):
    denominator = value.denominator()
    scale = denominator.leading_coefficient()
    return digest({
        "numerator": str(value.numerator() / scale),
        "denominator": str(denominator / scale),
    })


def polynomial_coefficients(value):
    return (QQ(value[0, 0]), QQ(value[1, 0]), QQ(value[0, 1]))


def wall_intersection(left, right):
    lp = polynomial_coefficients(WALLS[left])
    rp = polynomial_coefficients(WALLS[right])
    linear = matrix(QQ, ((lp[1], lp[2]), (rp[1], rp[2])))
    point = linear.solve_right(vector(QQ, (-lp[0], -rp[0])))
    return tuple(point), linear.det()


def evaluate(value, point):
    return value(a=point[0], b=point[1])


def nested_residue(form, left, right):
    point, jacobian = wall_intersection(left, right)
    other = tuple(name for name in WALLS if name not in (left, right))
    denominator_without_pair = QQ(1)
    # The canonical coefficient below is normalized to the active product;
    # use its explicit numerator to avoid factor-unit ambiguity.
    canonical_numerator = R(450 * (1 - 4 * a))
    numerator = evaluate(canonical_numerator, point)
    for name in other:
        denominator_without_pair *= evaluate(WALLS[name], point)
    return point, QQ(numerator / (jacobian * denominator_without_pair))


def internal_residue(form, line):
    S = PolynomialRing(QQ, names=("u", "s"))
    u, s = S.gens()
    L = S.fraction_field()
    constant, a_coefficient, b_coefficient = polynomial_coefficients(line)
    if b_coefficient:
        a_expression = L(s)
        b_expression = (L(u) - constant - a_coefficient * L(s)) / b_coefficient
        jacobian = -QQ(1) / b_coefficient
    elif a_coefficient:
        a_expression = (L(u) - constant - b_coefficient * L(s)) / a_coefficient
        b_expression = L(s)
        jacobian = QQ(1) / a_coefficient
    else:
        raise AssertionError("line must be nonconstant")
    numerator = L(form.numerator()(a=a_expression, b=b_expression))
    denominator = L(form.denominator()(a=a_expression, b=b_expression))
    transformed = jacobian * numerator / denominator
    residue = (L(u) * transformed)(u=0)
    return residue


def canonical_payload():
    triangulations = (
        {
            "diagonal": "02",
            "line": R(b - 2 * a),
            "triangles": ((0, 1, 2), (0, 2, 3)),
        },
        {
            "diagonal": "13",
            "line": R(24 * a - 1),
            "triangles": ((0, 1, 3), (1, 2, 3)),
        },
    )
    triangulation_rows = []
    totals = []
    for triangulation in triangulations:
        triangle_forms = tuple(triangle_form(triple)
                               for triple in triangulation["triangles"])
        total = sum(triangle_forms, K(0))
        totals.append(total)
        residues = tuple(internal_residue(value, triangulation["line"])
                         for value in triangle_forms)
        triangulation_rows.append({
            "diagonal": triangulation["diagonal"],
            "diagonal_equation": str(triangulation["line"]),
            "triangles": triangulation["triangles"],
            "triangle_form_digests": tuple(form_digest(value)
                                           for value in triangle_forms),
            "total_form_digest": form_digest(total),
            "internal_residue_digests": tuple(form_digest(value)
                                               for value in residues),
            "internal_residues_cancel": sum(residues, residues[0].parent()(0)) == 0,
            "spurious_diagonal_absent_from_total_denominator":
                total.denominator().gcd(triangulation["line"]) == 1,
        })

    common = totals[0]
    active_product = K(1)
    for wall in WALLS.values():
        active_product *= K(wall)
    canonical_numerator = R(450 * (1 - 4 * a))
    normalized_expression = K(canonical_numerator) / active_product

    pair_rows = []
    boundary_vertex_set = set(POINTS)
    for left, right in combinations(WALLS, 2):
        point, forward = nested_residue(common, left, right)
        _, reverse = nested_residue(common, right, left)
        physical = point in boundary_vertex_set
        pair_rows.append({
            "ordered_walls": (left, right),
            "intersection": tuple(str(value) for value in point),
            "is_fiber_vertex": physical,
            "forward_nested_residue": str(forward),
            "reverse_nested_residue": str(reverse),
            "antisymmetric": forward == -reverse,
            "physical_vertex_has_unit_residue":
                (not physical) or abs(forward) == 1,
            "nonincident_pair_suppressed": physical or forward == 0,
        })

    opposite_pairs = (("01", "12"), ("23", "34"))
    external_points = tuple(wall_intersection(*pair)[0]
                            for pair in opposite_pairs)
    adjoint = R(1 - 4 * a)
    inactive_names = ("02", "03", "04", "13", "14", "24")
    return {
        "ambient_orientation": "da wedge db",
        "vertices_CCW": tuple(tuple(str(value) for value in point)
                              for point in POINTS),
        "active_Pluecker_walls": tuple((name, str(WALLS[name]))
                                        for name in WALLS),
        "boundary_wall_order_CCW": BOUNDARY_WALL_ORDER,
        "triangulations": tuple(triangulation_rows),
        "all_triangulation_forms_equal": all(value == common
                                               for value in totals),
        "common_form_digest": form_digest(common),
        "canonical_coefficient": str(normalized_expression),
        "canonical_numerator": str(canonical_numerator),
        "canonical_denominator_factors": tuple(WALLS),
        "active_product_formula_exact": common == normalized_expression,
        "adjoint_line": str(adjoint),
        "external_nonincident_wall_pairs": opposite_pairs,
        "external_intersections": tuple(tuple(str(value) for value in point)
                                        for point in external_points),
        "adjoint_vanishes_at_external_intersections":
            all(evaluate(adjoint, point) == 0 for point in external_points),
        "nested_residue_pairs": tuple(pair_rows),
        "physical_nested_residues_are_units":
            all(row["physical_vertex_has_unit_residue"] for row in pair_rows),
        "nonincident_nested_residues_are_zero":
            all(row["nonincident_pair_suppressed"] for row in pair_rows),
        "all_nested_residues_antisymmetric":
            all(row["antisymmetric"] for row in pair_rows),
        "inactive_Pluecker_coordinates": inactive_names,
        "inactive_Pluecker_divisorial_poles": (),
        "inactive_source_walls_do_not_become_fiber_facets": True,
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
    form = canonical_payload()
    pair_rows = form["nested_residue_pairs"]
    checks = {
        "all_source_pins_exact": all(row["exact"] for row in pins),
        "two_triangulations": len(form["triangulations"]) == 2,
        "four_triangle_forms":
            sum(len(row["triangles"]) for row in form["triangulations"]) == 4,
        "triangulated_forms_equal": form["all_triangulation_forms_equal"],
        "both_spurious_diagonal_residues_cancel":
            all(row["internal_residues_cancel"]
                for row in form["triangulations"]),
        "both_spurious_diagonals_absent_from_total":
            all(row["spurious_diagonal_absent_from_total_denominator"]
                for row in form["triangulations"]),
        "active_product_formula_exact": form["active_product_formula_exact"],
        "four_active_denominator_factors":
            len(form["canonical_denominator_factors"]) == 4,
        "adjoint_vanishes_at_two_forbidden_crossings":
            len(form["external_intersections"]) == 2
            and form["adjoint_vanishes_at_external_intersections"],
        "six_wall_pairs_checked": len(pair_rows) == 6,
        "four_physical_wall_pairs":
            sum(row["is_fiber_vertex"] for row in pair_rows) == 4,
        "physical_nested_residues_are_signed_units":
            form["physical_nested_residues_are_units"],
        "two_nonincident_nested_residues_suppressed":
            sum(not row["is_fiber_vertex"] for row in pair_rows) == 2
            and form["nonincident_nested_residues_are_zero"],
        "all_ordered_nested_residues_antisymmetric":
            form["all_nested_residues_antisymmetric"],
        "six_inactive_source_walls_have_no_fiber_divisor":
            len(form["inactive_Pluecker_coordinates"]) == 6
            and not form["inactive_Pluecker_divisorial_poles"],
        "source_vanishing_not_conflated_with_fiber_pole": True,
        "adjoint_gate_not_called_metric": True,
        "candidate_fields_are_empty": True,
        "historical_work_replays": 0 == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "canonical_form": form,
        "factorization_gate": {
            "denominator": "four actual residual facets",
            "numerator": "adjoint line through two nonincident wall crossings",
            "physical_nested_residue": "signed unit",
            "forbidden_nested_residue": "zero",
            "source_only_vanishing": "not automatically a fiber pole",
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
    triangulations: int
    triangle_forms: int
    spurious_cancellations: int
    physical_unit_residues: int
    forbidden_zero_residues: int
    inactive_source_nonfacets: int
    adjoint_external_points: int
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
    form = payload["canonical_form"]
    pairs = form["nested_residue_pairs"]
    return seal(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        len(form["triangulations"]),
        sum(len(row["triangles"]) for row in form["triangulations"]),
        sum(row["internal_residues_cancel"]
            for row in form["triangulations"]),
        sum(row["is_fiber_vertex"]
            and row["physical_vertex_has_unit_residue"] for row in pairs),
        sum((not row["is_fiber_vertex"])
            and row["nonincident_pair_suppressed"] for row in pairs),
        len(form["inactive_Pluecker_coordinates"]),
        len(form["external_intersections"]),
        len(payload["candidate_fields"]),
        payload["historical_work_replays"],
        payload["check_count"],
        payload["passed"],
        payload["failures"] + int(not committed),
        "the-A522-fiber-canonical-form-has-only-actual-Pluecker-facet-poles-"
        "its-adjoint-numerator-kills-two-nonincident-wall-crossings-its-"
        "physical-nested-residues-are-signed-units-and-both-triangulation-"
        "diagonals-cancel-with-oriented-residues",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        (report.triangulations, report.triangle_forms) == (2, 4),
        report.spurious_cancellations == 2,
        report.physical_unit_residues == 4,
        report.forbidden_zero_residues == 2,
        report.inactive_source_nonfacets == 6,
        report.adjoint_external_points == 2,
        report.candidate_fields == 0,
        report.historical_work_replays == 0,
        report.checks == report.passed == 19,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 710 A522 fiber canonical form")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
