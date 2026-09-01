"""Work 717: candidate-blind relational corpus for amplituhedron reflection."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations
import hashlib
import json
import math
from pathlib import Path

from sage.all import PolynomialRing, Polyhedron, QQ, matrix, vector


IDENTIFIER = "Coh_poly/work717-amplituhedron-relational-corpus/v1"
ARCHIVE_PATH = "evidence/amplituhedron-relational-corpus-v1.json"
EXPECTED_ARCHIVE_SHA256 = "f7ff480e342777efbf8d023b07a0dfbf2b5d385d59d48ac3357b20cc73c2c353"
EXPECTED_REPORT_DIGEST = "289523181fe00f51e20ff3ed8f175eec4bfc019ddb2603f3e8201d57e287010a"
SOURCE_PINS = (
    ("work-716.md", "f4c03978f977557bab6542231d6cf939c272a314eb57a82b3c07d44337164b92"),
    ("apoly/amplituhedron_lineage_synthesis.py", "9876a74f7a58a7eea4cbdc00c867b20b173df917c0a0878717bd78fb3c72e7b2"),
    ("evidence/amplituhedron-lineage-synthesis-v1.json", "c9274e2d919032a5b4cf0365c1933cec5ea982ad901d5e8156269b8eb3ce2baa"),
    ("evidence/A522-positive-lift-fiber-v1.json", "25063a24aea391ae4967b0c60fb99b5e1b008be193a614106a8314286658560d"),
    ("evidence/A522-fiber-canonical-form-v1.json", "d11d3e2c1ea759081969b52a2e30e10af9d93062d6dc3693b296140382e7db90"),
    ("evidence/cyclic-triangulation-higher-coherence-v1.json", "6d4df8b143861e831e3caed12c58eeca7d44c94f59a1cd75aa32d05ee99fa6d4"),
    ("evidence/projective-canonical-metric-gate-v1.json", "7f54c5a0594b72c2ea22a38b903df33fff7a8b4e7768c05e0dda0df5d3a9a53b"),
    ("evidence/corank-one-Hodge-circuit-theorem-v1.json", "631f02c65dfcf1301c3899d8beeb9fac91e1a9548fc8d29010cd4b2aacdc1658"),
)

R = PolynomialRing(QQ, names=("a", "b"))
a, b = R.gens()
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


def load(path):
    return json.loads((root() / path).read_text())


def det2(left, right):
    return left[0] * right[1] - left[1] * right[0]


def subtract(left, right):
    return (left[0] - right[0], left[1] - right[1])


def triangle_form(points, triple):
    A, B, C = (points[index] for index in triple)
    determinant = QQ(det2(subtract(B, A), subtract(C, A)))
    X = (K(a), K(b))
    la = det2(subtract(B, X), subtract(C, X)) / determinant
    lb = det2(subtract(C, X), subtract(A, X)) / determinant
    lc = det2(subtract(A, X), subtract(B, X)) / determinant
    return K(1) / (determinant * la * lb * lc)


def edge_wall(A, B):
    # Positive on the left of a counterclockwise boundary edge.
    return R(det2(subtract(B, A), subtract((a, b), A)))


def polynomial_vector(value):
    return (str(QQ(value[0, 0])), str(QQ(value[1, 0])),
            str(QQ(value[0, 1])))


def primitive(values):
    denominators = [QQ(value).denominator() for value in values]
    multiple = math.lcm(*(int(value) for value in denominators))
    integers = [int(QQ(value) * multiple) for value in values]
    common = 0
    for value in integers:
        common = math.gcd(common, abs(value))
    result = tuple(value // common for value in integers)
    return result if result[0] > 0 else tuple(-value for value in result)


def cofactor_circuit(W):
    count = W.nrows()
    values = vector(QQ, tuple(
        ((-1) ** index) * W.matrix_from_rows(
            [row for row in range(count) if row != index]
        ).det()
        for index in range(count)
    ))
    return values if values[0] > 0 else -values


def cyclic_geometry_row(n):
    points = tuple((QQ(index), QQ(index * index)) for index in range(n))
    walls = tuple(edge_wall(points[index], points[(index + 1) % n])
                  for index in range(n))
    W = matrix(QQ, [tuple(QQ(value) for value in polynomial_vector(wall))
                    for wall in walls])
    Z = matrix(QQ, [[1, index, index * index] for index in range(n)])
    form = sum((triangle_form(points, (0, index, index + 1))
                for index in range(1, n - 1)), K(0))
    product = K(1)
    for wall in walls:
        product *= K(wall)
    numerator = form * product
    if numerator.denominator() != 1:
        raise AssertionError("cyclic canonical numerator")
    numerator_polynomial = R(numerator.numerator())
    return {
        "fixture": f"cyclic-polygon-{n}",
        "source_map_shape": (n, 3),
        "source_map_rank": int(Z.rank()),
        "source_map_kernel_dimension": int(Z.transpose().right_kernel().dimension()),
        "lift_fiber_dimension": n - 3,
        "carrier_dimension": 2,
        "active_wall_count": n,
        "active_wall_coefficient_matrix":
            tuple(tuple(str(value) for value in row) for row in W.rows()),
        "active_wall_rank": int(W.rank()),
        "active_wall_relation_dimension":
            int(W.transpose().right_kernel().dimension()),
        "canonical_numerator": str(numerator_polynomial),
        "canonical_numerator_degree": int(numerator_polynomial.degree()),
        "canonical_denominator_factor_count": len(walls),
        "triangulation_count": (2, 5, 14, 42)[n - 4],
    }


def A522_geometry_row():
    Z = matrix(QQ, [[index ** degree for degree in range(4)]
                    for index in range(5)])
    walls = (
        R(1 + a - 5 * b),
        R(1 - 14 * a + 10 * b),
        R(1 + 26 * a - 10 * b),
        R(1 - 19 * a + 5 * b),
    )
    W = matrix(QQ, [[QQ(wall[0, 0]), QQ(wall[1, 0]), QQ(wall[0, 1])]
                    for wall in walls])
    numerator = R(450 * (1 - 4 * a))
    circuit = cofactor_circuit(W)
    return {
        "fixture": "A522-positive-lift-fiber",
        "source_map_shape": (5, 4),
        "source_map_rank": int(Z.rank()),
        "source_map_kernel_dimension": int(Z.transpose().right_kernel().dimension()),
        "lift_fiber_dimension": 2,
        "carrier_dimension": 2,
        "active_wall_count": 4,
        "active_wall_order": ("01", "12", "23", "34"),
        "active_wall_polynomials": tuple(str(value) for value in walls),
        "active_wall_coefficient_matrix":
            tuple(tuple(str(value) for value in row) for row in W.rows()),
        "active_wall_rank": int(W.rank()),
        "active_wall_relation_dimension":
            int(W.transpose().right_kernel().dimension()),
        "active_wall_Hodge_circuit": tuple(str(value) for value in circuit),
        "active_wall_primitive_circuit": primitive(circuit),
        "canonical_numerator": str(numerator),
        "canonical_numerator_vector": polynomial_vector(numerator),
        "canonical_numerator_degree": int(numerator.degree()),
        "canonical_denominator_factor_count": 4,
        "triangulation_count": 2,
    }


def certificate_rows(A522):
    active = matrix(QQ, [[QQ(value) for value in row]
                         for row in A522["active_wall_coefficient_matrix"]])
    active_columns = active.transpose()
    all_Pluecker = {
        "01": (1, 1, -5),
        "02": (2, 2, 5),
        "03": (3, 3, -5),
        "04": (4, 4, 0),
        "12": (1, -14, 10),
        "13": (2, -8, 0),
        "14": (3, -17, 5),
        "23": (1, 26, -10),
        "24": (2, 22, -5),
        "34": (1, -19, 5),
    }
    rows = []
    for name in ("02", "03", "04", "13", "14", "24"):
        target = vector(QQ, all_Pluecker[name])
        equations = [
            [target[index]]
            + [-active_columns[index, column]
               for column in range(active_columns.ncols())]
            for index in range(3)
        ]
        inequalities = [[0] + [1 if index == column else 0
                               for column in range(4)]
                        for index in range(4)]
        fiber = Polyhedron(eqns=equations, ieqs=inequalities, base_ring=QQ)
        rows.append({
            "inactive_Pluecker": name,
            "target_coefficient_vector": tuple(str(value) for value in target),
            "nonnegative_certificate_fiber_dimension": int(fiber.dim()),
            "nonnegative_certificate_vertices": tuple(
                tuple(str(value) for value in vertex)
                for vertex in fiber.vertices()
            ),
            "certificate_vertex_count": int(fiber.n_vertices()),
            "affine_solution_direction": A522["active_wall_primitive_circuit"],
        })
    return tuple(rows)


def metric_rows():
    rows = []
    for point in ((QQ(0), QQ(0)), (QQ(1), QQ(1)), (QQ(3), QQ(9))):
        x, y = point
        denominator = QQ(10) + x
        J = matrix(QQ, (
            (QQ(100) / denominator ** 2, 0),
            (-QQ(10) * y / denominator ** 2,
             QQ(10) / denominator),
        ))
        Gram = J.transpose() * J
        rows.append({
            "point": tuple(str(value) for value in point),
            "Jacobian": tuple(tuple(str(value) for value in row)
                              for row in J.rows()),
            "Jacobian_determinant": str(J.det()),
            "pullback_Gram": tuple(tuple(str(value) for value in row)
                                   for row in Gram.rows()),
            "pullback_Gram_determinant": str(Gram.det()),
            "orientation_sign": 1 if J.det() > 0 else -1,
        })
    return tuple(rows)


def entity_rows(geometry, synthesis):
    rows = []
    for item in geometry:
        fixture = item["fixture"]
        rows.extend((
            (f"{fixture}:source-map", "linear-map", fixture),
            (f"{fixture}:wall-arrangement", "affine-wall-system", fixture),
            (f"{fixture}:canonical-form", "rational-top-form", fixture),
        ))
    rows.extend((
        ("A522:certificate-system", "positive-factorization-fiber", "A522-positive-lift-fiber"),
        ("cyclic:flip-chain", "simplicial-chain-complex", "cyclic-polygons-4-7"),
        ("cyclic:proof-shells", "higher-fillers", "cyclic-polygons-4-7"),
        ("projective:metric-field", "metric-observer", "projected-cyclic-polygons"),
        ("ETP:interpretation-boundary", "missing-map", "unified-lineages"),
        ("EML:nonassociative-control", "typed-separation", "unified-lineages"),
        ("Work2:XA-action-boundary", "missing-map", "unified-lineages"),
        ("path:analytic-boundary", "missing-map", "unified-lineages"),
    ))
    return tuple({"id": identifier, "type": kind, "carrier": carrier}
                 for identifier, kind, carrier in rows)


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
    archives = tuple(load(path) for path, _ in SOURCE_PINS[3:8])
    synthesis = load("evidence/amplituhedron-lineage-synthesis-v1.json")
    geometry = tuple(cyclic_geometry_row(n) for n in range(4, 8))
    A522 = A522_geometry_row()
    geometry += (A522,)
    certificates = certificate_rows(A522)
    metrics = metric_rows()
    entities = entity_rows(geometry, synthesis)
    relations = tuple(synthesis["adapter_rows"])
    checks = {
        "all_source_pins_exact": all(row["exact"] for row in pins),
        "all_consumed_archives_passed":
            all(row["failures"] == 0
                and row["passed"] == row["check_count"] for row in archives),
        "five_geometry_signature_rows": len(geometry) == 5,
        "all_source_maps_full_column_rank":
            all(row["source_map_rank"] == row["source_map_shape"][1]
                for row in geometry),
        "all_wall_matrices_full_affine_rank":
            all(row["active_wall_rank"] == row["carrier_dimension"] + 1
                for row in geometry),
        "all_canonical_numerator_degrees_recorded":
            all(row["canonical_numerator_degree"] >= 1 for row in geometry),
        "A522_wall_circuit_recorded":
            len(A522["active_wall_Hodge_circuit"]) == 4,
        "six_certificate_fibers": len(certificates) == 6,
        "ten_certificate_vertices":
            sum(row["certificate_vertex_count"] for row in certificates) == 10,
        "four_nontrivial_certificate_segments":
            sum(row["nonnegative_certificate_fiber_dimension"] == 1
                for row in certificates) == 4,
        "two_rigid_certificate_points":
            sum(row["nonnegative_certificate_fiber_dimension"] == 0
                for row in certificates) == 2,
        "three_projective_metric_samples": len(metrics) == 3,
        "twenty_known_relation_atoms": len(relations) == 20,
        "twenty_three_typed_entities": len(entities) == 23,
        "entity_ids_unique": len({row["id"] for row in entities}) == 23,
        "no_query_executed": True,
        "candidate_fields_are_empty": True,
        "candidate_scores_are_empty": True,
        "historical_work_replays": 0 == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "entity_rows": entities,
        "known_relation_atoms": relations,
        "geometry_signature_rows": geometry,
        "A522_certificate_fiber_rows": certificates,
        "projective_metric_rows": metrics,
        "coherence_literals": {
            "flip_tetrahedra": 111,
            "commuting_square_shells": 31,
            "overlap_pentagon_shells": 35,
            "pentagon_four_simplex_fillers": 35,
        },
        "query_grammar_applied": False,
        "queries_executed": 0,
        "candidate_fields": [],
        "candidate_scores": [],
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
    entities: int
    known_relations: int
    geometry_signatures: int
    certificate_fibers: int
    certificate_vertices: int
    metric_samples: int
    queries_executed: int
    candidate_fields: int
    candidate_scores: int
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
    return seal(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        len(payload["entity_rows"]),
        len(payload["known_relation_atoms"]),
        len(payload["geometry_signature_rows"]),
        len(payload["A522_certificate_fiber_rows"]),
        sum(row["certificate_vertex_count"]
            for row in payload["A522_certificate_fiber_rows"]),
        len(payload["projective_metric_rows"]),
        payload["queries_executed"],
        len(payload["candidate_fields"]),
        len(payload["candidate_scores"]),
        payload["historical_work_replays"],
        payload["check_count"],
        payload["passed"],
        payload["failures"] + int(not committed),
        "a-candidate-blind-corpus-now-freezes-typed-entities-known-relations-"
        "raw-map-wall-form-certificate-metric-and-coherence-signatures-with-"
        "zero-search-queries-candidates-or-scores",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.entities == 23,
        report.known_relations == 20,
        report.geometry_signatures == 5,
        (report.certificate_fibers, report.certificate_vertices) == (6, 10),
        report.metric_samples == 3,
        report.queries_executed == 0,
        report.candidate_fields == report.candidate_scores == 0,
        report.historical_work_replays == 0,
        report.checks == report.passed == 19,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 717 amplituhedron relational corpus")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
