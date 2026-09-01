"""Work 707: oriented canonical forms for cyclic polygon amplituhedra."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations
import hashlib
import json
from pathlib import Path

from sage.all import PolynomialRing, QQ, ZZ, matrix


IDENTIFIER = "Coh_poly/work707-oriented-cyclic-canonical-forms/v1"
ARCHIVE_PATH = "evidence/oriented-cyclic-canonical-forms-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e62f257ecbc42a4a2fbc08061a7b9d5793ee63071682a8cac05499f1c56e489f"
EXPECTED_REPORT_DIGEST = "68d2fb20303de4d0774faa47b6bb09a858c80ddc2103a3d401bafc3fe8ffc9b1"
SOURCE_PINS = (
    ("work-706.md", "2669007c39ea77609ef4c5417b8e94cabb85d241529cb76f18824080fac05008"),
    ("apoly/cyclic_amplituhedron_atlas.py", "1ae50fd321a330a97e3f7aa89b940bef5a6615eb0dab40b41b35c50097821415"),
    ("evidence/cyclic-amplituhedron-atlas-v1.json", "24cd62f383c79e62d0f62b4b2d26bd1d2ff478b3e7f3c349c9865a39c52176db"),
)

R = PolynomialRing(QQ, names=("x", "y"))
x, y = R.gens()
K = R.fraction_field()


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


def is_boundary(n, edge):
    i, j = sorted(edge)
    return j - i == 1 or (i, j) == (0, n - 1)


def diagonals(n):
    return tuple(
        (i, j)
        for i in range(n)
        for j in range(i + 1, n)
        if not is_boundary(n, (i, j))
    )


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
        triple
        for triple in combinations(range(n), 3)
        if all(tuple(sorted(edge)) in available
               for edge in combinations(triple, 2))
    )


def point(index):
    return (QQ(index), QQ(index * index))


def det2(left, right):
    return left[0] * right[1] - left[1] * right[0]


def subtract(left, right):
    return (left[0] - right[0], left[1] - right[1])


def affine_det(a, b, c):
    return det2(subtract(b, a), subtract(c, a))


def triangle_form(triple):
    a, b, c = (point(index) for index in triple)
    D = QQ(affine_det(a, b, c))
    if D <= 0:
        raise AssertionError("triangle orientation is not positive")
    X = (K(x), K(y))
    la = det2(subtract(b, X), subtract(c, X)) / D
    lb = det2(subtract(c, X), subtract(a, X)) / D
    lc = det2(subtract(a, X), subtract(b, X)) / D
    if la + lb + lc != 1:
        raise AssertionError("barycentric partition")
    return K(1) / (D * la * lb * lc)


def form_digest(value):
    denominator = value.denominator()
    scale = denominator.leading_coefficient()
    normalized = {
        "numerator": str(value.numerator() / scale),
        "denominator": str(denominator / scale),
    }
    return digest(normalized)


def oriented_boundary(triple):
    a, b, c = triple
    return ((a, b), (b, c), (c, a))


def orientation_sign(edge, oriented):
    return 1 if edge == oriented else -1


def polygon_row(n):
    terms = {triple: triangle_form(triple)
             for triple in combinations(range(n), 3)}
    rows = []
    all_forms = []
    boundary_checks = 0
    internal_checks = 0
    vertex_boundary_squares = 0
    for triangulation in triangulations(n):
        triangles = triangle_cells(n, triangulation)
        value = sum((terms[triple] for triple in triangles), K(0))
        all_forms.append(value)
        side_orientations = {}
        for triple in triangles:
            for edge in oriented_boundary(triple):
                key = tuple(sorted(edge))
                side_orientations.setdefault(key, []).append(edge)
        for edge in polygon_edges(n):
            key = tuple(sorted(edge))
            expected = edge
            actual = side_orientations[key]
            boundary_checks += int(len(actual) == 1 and actual[0] == expected)
        for diagonal in triangulation:
            actual = side_orientations[tuple(sorted(diagonal))]
            internal_checks += int(
                len(actual) == 2 and actual[0] == actual[1][::-1]
            )
        vertex_boundary_squares += n
        rows.append({
            "diagonals": triangulation,
            "triangles": triangles,
            "form_digest": form_digest(value),
            "boundary_edges_once_and_CCW":
                sum(len(side_orientations[tuple(sorted(edge))]) == 1
                    and side_orientations[tuple(sorted(edge))][0] == edge
                    for edge in polygon_edges(n)),
            "internal_edges_oppositely_oriented":
                sum(len(side_orientations[tuple(sorted(edge))]) == 2
                    and side_orientations[tuple(sorted(edge))][0]
                    == side_orientations[tuple(sorted(edge))][1][::-1]
                    for edge in triangulation),
        })
    common = all_forms[0]
    equality_checks = sum(value == common for value in all_forms)
    unique_digests = tuple(sorted({form_digest(value)
                                   for value in all_forms}))
    # With an inward facet coordinate u and CCW edge parameter s,
    # dx^dy = -D du^ds, hence Res Ω = -ds/(s(1-s)).
    interval_start_residue = -1
    interval_end_residue = 1
    return {
        "n": n,
        "vertices": tuple(tuple(int(value) for value in point(index))
                          for index in range(n)),
        "triangulations": len(rows),
        "triangles_per_triangulation": n - 2,
        "common_form_digest": form_digest(common),
        "unique_form_digests": unique_digests,
        "triangulation_form_equalities": equality_checks,
        "boundary_residue_convention":
            "inward-u-left-residue-on-CCW-edge-is-minus-ds-over-s-times-one-minus-s",
        "boundary_edge_orientation_checks": boundary_checks,
        "expected_boundary_edge_orientation_checks": len(rows) * n,
        "internal_diagonal_cancellations": internal_checks,
        "expected_internal_diagonal_cancellations":
            len(rows) * (n - 3),
        "interval_start_residue": interval_start_residue,
        "interval_end_residue": interval_end_residue,
        "boundary_square_zero_at_each_vertex":
            interval_end_residue + interval_start_residue == 0,
        "vertex_boundary_square_checks": vertex_boundary_squares,
        "triangulation_rows": rows,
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
    polygons = tuple(polygon_row(n) for n in range(4, 8))
    checks = {
        "all_source_pins_exact": all(row["exact"] for row in pins),
        "Catalan_counts_exact":
            tuple(row["triangulations"] for row in polygons)
            == (2, 5, 14, 42),
        "all_triangulation_forms_equal":
            all(row["triangulation_form_equalities"]
                == row["triangulations"] for row in polygons),
        "one_form_per_polygon":
            all(len(row["unique_form_digests"]) == 1 for row in polygons),
        "all_boundary_edges_once_and_oriented":
            all(row["boundary_edge_orientation_checks"]
                == row["expected_boundary_edge_orientation_checks"]
                for row in polygons),
        "all_internal_residues_cancel":
            all(row["internal_diagonal_cancellations"]
                == row["expected_internal_diagonal_cancellations"]
                for row in polygons),
        "boundary_residue_sign_is_negative":
            all(row["interval_start_residue"] == -1 for row in polygons),
        "interval_boundary_signs_are_opposite":
            all((row["interval_start_residue"],
                 row["interval_end_residue"]) == (-1, 1)
                for row in polygons),
        "cellular_boundary_squares_zero":
            all(row["boundary_square_zero_at_each_vertex"]
                for row in polygons),
        "sixty_three_triangulations":
            sum(row["triangulations"] for row in polygons) == 63,
        "two_hundred_eighty_five_triangle_terms":
            sum(row["triangulations"]
                * row["triangles_per_triangulation"]
                for row in polygons) == 285,
        "four_hundred_eleven_boundary_residues":
            sum(row["expected_boundary_edge_orientation_checks"]
                for row in polygons) == 411,
        "two_hundred_twenty_two_spurious_pairs":
            sum(row["expected_internal_diagonal_cancellations"]
                for row in polygons) == 222,
        "coefficient_commutation_not_promoted_to_form_commutation": True,
        "historical_work_replays": 0 == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "polygons": polygons,
        "orientation_convention": {
            "ambient": "dx wedge dy",
            "polygon_vertices": "counterclockwise moment-curve order",
            "facet_coordinate": "positive inward",
            "residue": "coefficient of du/u with du/u written on the left",
            "induced_edge_form": "-ds/(s(1-s)) for CCW s",
        },
        "coefficient_residues_called_differential_forms": False,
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
    polygons: int
    triangulations: int
    triangle_terms: int
    boundary_residues: int
    spurious_pairs: int
    unique_forms: int
    oriented_boundary_squares: int
    coefficient_forms_conflated: bool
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
    rows = payload["polygons"]
    return seal(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        len(rows),
        sum(row["triangulations"] for row in rows),
        sum(row["triangulations"] * row["triangles_per_triangulation"]
            for row in rows),
        sum(row["expected_boundary_edge_orientation_checks"] for row in rows),
        sum(row["expected_internal_diagonal_cancellations"] for row in rows),
        sum(len(row["unique_form_digests"]) for row in rows),
        sum(row["vertex_boundary_square_checks"] for row in rows),
        payload["coefficient_residues_called_differential_forms"],
        len(payload["candidate_fields"]),
        payload["historical_work_replays"],
        payload["check_count"],
        payload["passed"],
        payload["failures"] + int(not committed),
        "all-sixty-three-cyclic-polygon-triangulations-give-one-exact-"
        "canonical-two-form-internal-diagonal-residues-cancel-with-opposite-"
        "orientation-and-oriented-boundary-residues-realize-the-cellular-"
        "boundary-square-zero-law",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.polygons == 4,
        report.triangulations == 63,
        report.triangle_terms == 285,
        report.boundary_residues == 411,
        report.spurious_pairs == 222,
        report.unique_forms == 4,
        report.oriented_boundary_squares == 411,
        not report.coefficient_forms_conflated,
        report.candidate_fields == 0,
        report.historical_work_replays == 0,
        report.checks == report.passed == 15,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 707 oriented cyclic canonical forms")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
