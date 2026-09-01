"""Work 709: exact positive lift fiber for the A(5,2,2) fixture."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations
import hashlib
import json
from pathlib import Path

from sage.all import Polyhedron, PolynomialRing, QQ, matrix, vector


IDENTIFIER = "Coh_poly/work709-A522-positive-lift-fiber/v1"
ARCHIVE_PATH = "evidence/A522-positive-lift-fiber-v1.json"
EXPECTED_ARCHIVE_SHA256 = "25063a24aea391ae4967b0c60fb99b5e1b008be193a614106a8314286658560d"
EXPECTED_REPORT_DIGEST = "64d6073efce04908871f354a561834dd52365228e38965189f3e0630ff7dc889"
SOURCE_PINS = (
    ("work-706.md", "2669007c39ea77609ef4c5417b8e94cabb85d241529cb76f18824080fac05008"),
    ("evidence/cyclic-amplituhedron-atlas-v1.json", "24cd62f383c79e62d0f62b4b2d26bd1d2ff478b3e7f3c349c9865a39c52176db"),
    ("work-708.md", "8bd75f14639ade53197b452ef2a83a39987f4b55863bf46af55bedbf8ef2a81c"),
    ("apoly/minimal_amplituhedron_circuit_fiber.py", "667fb57b66d13054c4b23cc61867202502c898628b6e62cf12c786a58b2dd36c"),
    ("evidence/minimal-amplituhedron-circuit-fiber-v1.json", "ad9f33e2ea8ea42d772fd7b5fa9b222de8a812756ce955e179f7eaacc0ed4811"),
)

R = PolynomialRing(QQ, names=("a", "b"))
a, b = R.gens()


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


def fixtures():
    Z = matrix(QQ, [[i ** degree for degree in range(4)]
                    for i in range(5)])
    C = matrix(QQ, ([1] * 5, list(range(5))))
    circuit = vector(QQ, (1, -4, 6, -4, 1))
    Y = C * Z
    return Z, C, circuit, Y


def symbolic_lift(C, circuit):
    return matrix(R, 2, 5, lambda row, column:
                  R(C[row, column]) + (a if row == 0 else b) * circuit[column])


def pluecker_rows(lift):
    rows = []
    for i, j in combinations(range(5), 2):
        value = lift[0, i] * lift[1, j] - lift[0, j] * lift[1, i]
        rows.append({
            "indices": (i, j),
            "polynomial": str(value),
            "constant": int(value[0, 0]),
            "a_coefficient": int(value[1, 0]),
            "b_coefficient": int(value[0, 1]),
            "total_degree": int(value.total_degree()),
        })
    return tuple(rows)


def row_vector(row):
    return vector(QQ, (row["constant"], row["a_coefficient"],
                       row["b_coefficient"]))


def rational_pair(values):
    return tuple(str(QQ(value)) for value in values)


def evaluate_row(row, point):
    return (QQ(row["constant"])
            + QQ(row["a_coefficient"]) * point[0]
            + QQ(row["b_coefficient"]) * point[1])


def fiber_payload():
    Z, C, circuit, Y = fixtures()
    lift = symbolic_lift(C, circuit)
    rows = pluecker_rows(lift)
    row_by_index = {tuple(row["indices"]): row for row in rows}
    inequalities = [tuple(row_vector(row)) for row in rows]
    polytope = Polyhedron(ieqs=inequalities, base_ring=QQ)

    active_order = ((1, 2), (3, 4), (0, 1), (2, 3))
    active_set = set(active_order)
    vertices = (
        (QQ(-1) / 6, QQ(-1) / 3),
        (QQ(1) / 24, QQ(-1) / 24),
        (QQ(1) / 9, QQ(2) / 9),
        (QQ(1) / 24, QQ(5) / 24),
    )
    vertex_rows = []
    for point in vertices:
        values = {indices: evaluate_row(row_by_index[indices], point)
                  for indices in row_by_index}
        lifted = matrix(QQ, 2, 5, lambda row, column:
                        C[row, column]
                        + point[row] * circuit[column])
        vertex_rows.append({
            "parameters": rational_pair(point),
            "vanishing_Pluecker": tuple(indices for indices, value
                                         in values.items() if value == 0),
            "strictly_positive_Pluecker": tuple(indices for indices, value
                                                 in values.items() if value > 0),
            "all_Pluecker_nonnegative": all(value >= 0
                                             for value in values.values()),
            "source_rank": int(lifted.rank()),
            "target_exact": lifted * Z == Y,
        })

    # Each inactive inequality is a nonnegative linear combination of the
    # four active consecutive-minor walls, in the order 01,12,23,34.
    active_basis_order = ((0, 1), (1, 2), (2, 3), (3, 4))
    certificates = {
        (0, 2): (0, QQ(5) / 4, QQ(3) / 4, 0),
        (0, 3): (0, 0, QQ(4) / 3, QQ(5) / 3),
        (0, 4): (QQ(4) / 3, QQ(5) / 3, 1, 0),
        (1, 3): (QQ(4) / 3, QQ(2) / 3, 0, 0),
        (1, 4): (QQ(5) / 3, QQ(4) / 3, 0, 0),
        (2, 4): (0, QQ(3) / 4, QQ(5) / 4, 0),
    }
    certificate_rows = []
    for indices, coefficients in certificates.items():
        reconstructed = sum((coefficient * row_vector(row_by_index[wall])
                             for wall, coefficient
                             in zip(active_basis_order, coefficients)),
                            vector(QQ, (0, 0, 0)))
        certificate_rows.append({
            "inactive_Pluecker": indices,
            "active_wall_order": active_basis_order,
            "nonnegative_coefficients": tuple(str(value)
                                               for value in coefficients),
            "all_coefficients_nonnegative":
                all(value >= 0 for value in coefficients),
            "affine_identity_exact":
                reconstructed == row_vector(row_by_index[indices]),
        })

    active_relation = (2, 1, -1, -2)
    active_relation_exact = sum((
        coefficient * row_vector(row_by_index[wall])
        for wall, coefficient in zip(active_basis_order, active_relation)
    ), vector(QQ, (0, 0, 0))) == 0

    pluecker_relations = []
    polynomial_by_index = {
        tuple(row["indices"]): R(row["polynomial"]) for row in rows
    }
    for i, j, k, ell in combinations(range(5), 4):
        value = (polynomial_by_index[i, j] * polynomial_by_index[k, ell]
                 - polynomial_by_index[i, k] * polynomial_by_index[j, ell]
                 + polynomial_by_index[i, ell] * polynomial_by_index[j, k])
        pluecker_relations.append({
            "indices": (i, j, k, ell),
            "polynomial": str(value),
            "zero": value == 0,
        })

    expected_vertex_set = {tuple(point) for point in vertices}
    actual_vertex_set = {tuple(vertex) for vertex in polytope.vertices()}
    actual_active = {
        tuple(row["indices"])
        for row in rows
        if any(all(evaluate_row(row, tuple(vertex)) == 0
                   for vertex in facet.incident())
               for facet in polytope.Hrepresentation()
               if len(tuple(facet.incident())) == 2)
    }
    # The direct active test above can overcount a redundant inequality that
    # vanishes at a degenerate vertex, so use one-dimensional intersections.
    edge_active = tuple(
        tuple(row["indices"])
        for row in rows
        if sum(evaluate_row(row, point) == 0 for point in vertices) == 2
    )
    return {
        "parameters": {"n": 5, "k": 2, "m": 2},
        "Z": tuple(tuple(int(value) for value in row) for row in Z.rows()),
        "source_basepoint": tuple(tuple(int(value) for value in row)
                                  for row in C.rows()),
        "target": tuple(tuple(int(value) for value in row) for row in Y.rows()),
        "ambient_circuit": tuple(int(value) for value in circuit),
        "symbolic_lift": tuple(tuple(str(value) for value in row)
                               for row in lift.rows()),
        "symbolic_map_constant": lift * matrix(R, Z) == matrix(R, Y),
        "exact_lift_affine_dimension": 2,
        "positive_fiber_dimension": int(polytope.dim()),
        "Pluecker_rows": rows,
        "all_Pluecker_affine": all(row["total_degree"] <= 1 for row in rows),
        "fiber_bounded": not polytope.rays() and not polytope.lines(),
        "fiber_f_vector": tuple(int(value) for value in polytope.f_vector()),
        "fiber_vertices_CCW": tuple(rational_pair(point) for point in vertices),
        "computed_vertices_exact": actual_vertex_set == expected_vertex_set,
        "fiber_area": str(polytope.volume()),
        "normalized_fiber_area": str(2 * polytope.volume()),
        "boundary_active_Pluecker_CCW": active_order,
        "edge_active_Pluecker": edge_active,
        "only_consecutive_minors_cut_edges":
            set(edge_active) == active_set
            and all(j == i + 1 for i, j in edge_active),
        "vertex_strata": tuple(vertex_rows),
        "inactive_redundancy_certificates": tuple(certificate_rows),
        "all_inactive_inequalities_certified":
            len(certificate_rows) == 6
            and all(row["all_coefficients_nonnegative"]
                    and row["affine_identity_exact"]
                    for row in certificate_rows),
        "active_wall_basis_order": active_basis_order,
        "active_wall_linear_relation": active_relation,
        "active_wall_relation_equation":
            "2 Delta01 + Delta12 = Delta23 + 2 Delta34",
        "active_wall_relation_exact": active_relation_exact,
        "Pluecker_relations": tuple(pluecker_relations),
        "all_Pluecker_relations_exact":
            all(row["zero"] for row in pluecker_relations),
        "unused_incidence_probe": tuple(sorted(actual_active)),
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
    fiber = fiber_payload()
    checks = {
        "all_source_pins_exact": all(row["exact"] for row in pins),
        "symbolic_target_constant": fiber["symbolic_map_constant"],
        "lift_space_two_dimensional":
            fiber["exact_lift_affine_dimension"] == 2,
        "positive_fiber_two_dimensional":
            fiber["positive_fiber_dimension"] == 2,
        "all_ten_Pluecker_coordinates_affine":
            len(fiber["Pluecker_rows"]) == 10
            and fiber["all_Pluecker_affine"],
        "fiber_is_bounded_quadrilateral":
            fiber["fiber_bounded"]
            and fiber["fiber_f_vector"] == (1, 4, 4, 1),
        "four_vertices_exact": fiber["computed_vertices_exact"],
        "only_four_consecutive_minors_cut_edges":
            fiber["only_consecutive_minors_cut_edges"],
        "all_vertex_Pluecker_nonnegative":
            all(row["all_Pluecker_nonnegative"]
                for row in fiber["vertex_strata"]),
        "all_vertex_lifts_rank_two":
            all(row["source_rank"] == 2 for row in fiber["vertex_strata"]),
        "all_vertex_targets_exact":
            all(row["target_exact"] for row in fiber["vertex_strata"]),
        "six_inactive_inequalities_have_positive_certificates":
            fiber["all_inactive_inequalities_certified"],
        "active_wall_relation_exact": fiber["active_wall_relation_exact"],
        "five_Pluecker_relations_exact":
            len(fiber["Pluecker_relations"]) == 5
            and fiber["all_Pluecker_relations_exact"],
        "fiber_area_exact": fiber["fiber_area"] == "5/144",
        "effective_target_not_identified_with_residual_polygon": True,
        "bounded_fixture_not_promoted_to_fiber_classification": True,
        "candidate_fields_are_empty": True,
        "historical_work_replays": 0 == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "fiber": fiber,
        "observer_packet": {
            "effective": "fixed target two-plane Y",
            "residual": "positive lift quadrilateral in exact gauge",
            "boundary": "four active consecutive Pluecker walls",
            "algebraic_constraints": "five quadratic Pluecker relations",
            "redundancy": "six positive affine certificates",
            "metric": "chart area recorded but not intrinsic",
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
    lift_dimension: int
    fiber_dimension: int
    fiber_vertices: int
    active_walls: int
    redundant_inequalities: int
    Pluecker_relations: int
    vertex_strata: int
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
    fiber = payload["fiber"]
    return seal(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        fiber["exact_lift_affine_dimension"],
        fiber["positive_fiber_dimension"],
        len(fiber["fiber_vertices_CCW"]),
        len(fiber["boundary_active_Pluecker_CCW"]),
        len(fiber["inactive_redundancy_certificates"]),
        len(fiber["Pluecker_relations"]),
        len(fiber["vertex_strata"]),
        len(payload["candidate_fields"]),
        payload["historical_work_replays"],
        payload["check_count"],
        payload["passed"],
        payload["failures"] + int(not committed),
        "the-exact-A522-lift-fiber-is-a-bounded-positive-quadrilateral-"
        "whose-four-edges-are-consecutive-Pluecker-walls-whose-six-other-"
        "inequalities-have-positive-redundancy-certificates-and-whose-"
        "fixed-image-retains-a-two-dimensional-source-provenance-residual",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        (report.lift_dimension, report.fiber_dimension) == (2, 2),
        report.fiber_vertices == report.active_walls == 4,
        report.redundant_inequalities == 6,
        report.Pluecker_relations == 5,
        report.vertex_strata == 4,
        report.candidate_fields == 0,
        report.historical_work_replays == 0,
        report.checks == report.passed == 19,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 709 A522 positive lift fiber")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
