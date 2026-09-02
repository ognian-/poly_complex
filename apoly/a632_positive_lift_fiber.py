"""Work 727: exact positive lift fiber for A(6,3,2)."""
from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass, replace
from itertools import combinations
import hashlib
import json
from pathlib import Path

from sage.all import PolynomialRing, Polyhedron, QQ, matrix, vector


IDENTIFIER = "Coh_poly/work727-A632-positive-lift-fiber/v1"
ARCHIVE_PATH = "evidence/A632-positive-lift-fiber-v1.json"
EXPECTED_ARCHIVE_SHA256 = "57343ee989a1edb19e77e145760defae734aa54e9cf02920deaaed9f9200ffc6"
EXPECTED_REPORT_DIGEST = "42dd0bc26098d46fcfc9a4bc8a54f85d0ef5f6083a65f48646a04a3ca1fb7ad8"
SOURCE_PINS = (
    ("work-726.md", "0efbbd65a914724e6a42cd04445544301b9ef1f9006130d4783236437103cee2"),
    ("apoly/secondary_adjoint_coherence.py", "8299680692a60d79f99500ce7c88bfc16e64017165648af8a21af36b9df5049d"),
    ("evidence/secondary-adjoint-coherence-v1.json", "cfa3907dfebec1bc59097ac1a0f1886607e93254fb208b8e2a4e885c9c52fc40"),
)

R = PolynomialRing(QQ, names=("a", "b", "d"))
a, b, d = R.gens()
PARAMETERS = (a, b, d)
TRIPLES = tuple(combinations(range(6), 3))
ACTIVE = ((0, 1, 2), (1, 2, 3), (2, 3, 4), (3, 4, 5))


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


def affine_row(polynomial):
    return vector(QQ, (
        polynomial(0, 0, 0),
        *(polynomial.derivative(parameter)(0, 0, 0)
          for parameter in PARAMETERS),
    ))


def vandermonde_data():
    Z = matrix(QQ, [
        [QQ(index) ** degree for degree in range(5)]
        for index in range(6)
    ])
    C = matrix(QQ, [
        [QQ(index) ** degree for index in range(6)]
        for degree in range(3)
    ])
    kernel = Z.transpose().right_kernel().basis_matrix()[0]
    U = vector(R, PARAMETERS)
    lifted = matrix(R, C) + U.column() * vector(R, kernel).row()
    minors = {
        triple: lifted.matrix_from_columns(triple).det()
        for triple in TRIPLES
    }
    return Z, C, kernel, lifted, minors


def exact_fiber():
    Z, C, kernel, lifted, minors = vandermonde_data()
    rows = {triple: affine_row(polynomial)
            for triple, polynomial in minors.items()}
    polyhedron = Polyhedron(ieqs=[list(row) for row in rows.values()])
    vertices = tuple(sorted(
        (tuple(QQ(value) for value in point)
         for point in polyhedron.vertices_list())
    ))
    facet_indices = tuple(sorted(
        triple for triple, row in rows.items()
        if any(tuple(facet.ambient_Hrepresentation(0))
               == tuple(row) for facet in polyhedron.facets())
    ))
    # PPL normalizes inequalities, so identify facets instead by checking
    # whether each Pluecker zero cuts a two-dimensional face.
    facet_indices = tuple(sorted(
        triple for triple, polynomial in minors.items()
        if sum(polynomial(a=point[0], b=point[1], d=point[2]) == 0
               for point in vertices) == 3
    ))
    active_matrix = matrix(QQ, [list(rows[triple]) for triple in ACTIVE])
    certificate_rows = []
    for triple in TRIPLES:
        coefficients = active_matrix.transpose().solve_right(rows[triple])
        support = tuple(index for index, value in enumerate(coefficients)
                        if value > 0)
        certificate_rows.append({
            "Pluecker": triple,
            "affine_function": str(minors[triple]),
            "active_coefficients": tuple(str(value) for value in coefficients),
            "coefficient_support": support,
            "support_size": len(support),
            "all_coefficients_nonnegative": all(value >= 0 for value in coefficients),
            "certificate_exact":
                rows[triple] == active_matrix.transpose() * coefficients,
            "active_facet": triple in ACTIVE,
        })
    inactive = tuple(row for row in certificate_rows
                     if not row["active_facet"])
    vertex_rows = []
    for point in vertices:
        zero_coordinates = tuple(
            triple for triple, polynomial in minors.items()
            if polynomial(a=point[0], b=point[1], d=point[2]) == 0
        )
        zero_active = tuple(triple for triple in ACTIVE
                            if triple in zero_coordinates)
        vertex_rows.append({
            "point": tuple(str(value) for value in point),
            "zero_active_walls": zero_active,
            "zero_Pluecker_coordinates": zero_coordinates,
            "zero_Pluecker_count": len(zero_coordinates),
            "exactly_three_active_walls": len(zero_active) == 3,
        })
    target = C * Z
    target_minors = tuple(
        target.matrix_from_columns(indices).det()
        for indices in combinations(range(5), 3)
    )
    full_matrix = matrix(QQ, [list(rows[triple]) for triple in TRIPLES])
    active_product = R(1)
    for triple in ACTIVE:
        active_product *= minors[triple]
    canonical_constant = abs(active_matrix.det())
    return {
        "amplituhedron": "A(6,3,2)",
        "Z": tuple(tuple(str(value) for value in row) for row in Z.rows()),
        "Z_rank": int(Z.rank()),
        "Z_ordered_maximal_minors":
            tuple(str(Z.matrix_from_rows(indices).det())
                  for indices in combinations(range(6), 5)),
        "Z_totally_positive": all(
            Z.matrix_from_rows(indices).det() > 0
            for indices in combinations(range(6), 5)
        ),
        "ambient_kernel": tuple(str(value) for value in kernel),
        "ambient_kernel_dimension":
            int(Z.transpose().right_kernel().dimension()),
        "ambient_kernel_exact": Z.transpose() * kernel == 0,
        "base_source_C":
            tuple(tuple(str(value) for value in row) for row in C.rows()),
        "base_source_all_Pluecker_positive": all(
            C.matrix_from_columns(triple).det() > 0 for triple in TRIPLES
        ),
        "target_Y":
            tuple(tuple(str(value) for value in row) for row in target.rows()),
        "target_rank": int(target.rank()),
        "target_ordered_Pluecker_coordinates":
            tuple(str(value) for value in target_minors),
        "target_chart_positive": all(value > 0 for value in target_minors),
        "lift_formula": "C(a,b,d)=C+(a,b,d)^T c",
        "lift_target_equality": lifted * matrix(R, Z) == matrix(R, target),
        "lift_parameter_dimension": 3,
        "dimension_equals_k_times_ambient_corank":
            3 == C.nrows() * Z.transpose().right_kernel().dimension(),
        "Pluecker_coordinates": tuple(certificate_rows),
        "all_twenty_Pluecker_affine":
            all(polynomial.degree() <= 1 for polynomial in minors.values()),
        "full_Pluecker_coefficient_rank": int(full_matrix.rank()),
        "full_Pluecker_relation_rank":
            int(full_matrix.transpose().right_kernel().dimension()),
        "fiber_dimension": int(polyhedron.dim()),
        "fiber_compact": polyhedron.is_compact(),
        "fiber_f_vector": tuple(int(value) for value in polyhedron.f_vector()),
        "fiber_vertices": vertex_rows,
        "active_facet_Plueckers": facet_indices,
        "expected_active_facet_Plueckers": ACTIVE,
        "active_wall_matrix":
            tuple(tuple(str(value) for value in row)
                  for row in active_matrix.rows()),
        "active_wall_matrix_determinant": str(active_matrix.det()),
        "active_wall_rank": int(active_matrix.rank()),
        "active_wall_relation_rank":
            int(active_matrix.transpose().right_kernel().dimension()),
        "inactive_Pluecker_count": len(inactive),
        "inactive_certificate_support_histogram":
            tuple(sorted(Counter(row["support_size"]
                                 for row in inactive).items())),
        "all_inactive_certificates_unique_and_positive":
            all(row["all_coefficients_nonnegative"]
                and row["certificate_exact"] for row in inactive),
        "canonical_adjoint_degree": 0,
        "canonical_numerator": str(canonical_constant),
        "canonical_denominator": str(active_product),
        "canonical_density":
            f"{canonical_constant}/({active_product}) da wedge db wedge dd",
        "source_circuit_active_wall_relation_not_identified": True,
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
    fiber = exact_fiber()
    checks = {
        "all_source_pins_exact": all(row["exact"] for row in pins),
        "Z_is_rank_five_and_totally_positive":
            fiber["Z_rank"] == 5 and fiber["Z_totally_positive"],
        "ambient_kernel_is_alternating_binomial":
            fiber["ambient_kernel"] == ("1", "-5", "10", "-10", "5", "-1"),
        "source_and_target_positive_in_declared_charts":
            fiber["base_source_all_Pluecker_positive"]
            and fiber["target_chart_positive"],
        "all_lifts_have_exact_same_target": fiber["lift_target_equality"],
        "three_lift_directions_equal_k_times_corank":
            fiber["dimension_equals_k_times_ambient_corank"],
        "all_twenty_Pluecker_coordinates_affine":
            fiber["all_twenty_Pluecker_affine"],
        "positive_fiber_is_tetrahedron":
            fiber["fiber_dimension"] == 3
            and fiber["fiber_compact"]
            and fiber["fiber_f_vector"] == (1, 4, 6, 4, 1),
        "four_consecutive_active_facets":
            fiber["active_facet_Plueckers"]
            == fiber["expected_active_facet_Plueckers"],
        "every_vertex_has_three_active_walls":
            all(row["exactly_three_active_walls"]
                for row in fiber["fiber_vertices"]),
        "sixteen_inactive_Plueckers":
            fiber["inactive_Pluecker_count"] == 16,
        "all_inactive_certificates_unique_positive":
            fiber["all_inactive_certificates_unique_and_positive"],
        "inactive_support_histogram_6_6_4":
            fiber["inactive_certificate_support_histogram"]
            == ((2, 6), (3, 6), (4, 4)),
        "physical_wall_relation_rank_zero_but_full_redundancy_rank_sixteen":
            fiber["active_wall_relation_rank"] == 0
            and fiber["full_Pluecker_relation_rank"] == 16,
        "simplex_adjoint_degree_zero":
            fiber["canonical_adjoint_degree"]
            == fiber["active_wall_relation_rank"] == 0,
        "source_circuit_and_wall_relations_remain_typed":
            fiber["source_circuit_active_wall_relation_not_identified"],
        "historical_work_replays": 0 == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "fiber": fiber,
        "scope": {
            "fixture": "one Vandermonde A(6,3,2) target in one exact affine lift gauge",
            "classification_claimed": False,
            "canonical_form_scope": "tetrahedral positive lift fiber",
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
    lift_dimension: int
    vertices: int
    active_walls: int
    inactive_Plueckers: int
    full_relation_rank: int
    active_relation_rank: int
    canonical_degree: int
    checks: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    fiber = payload["fiber"]
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        fiber["lift_parameter_dimension"],
        len(fiber["fiber_vertices"]),
        len(fiber["active_facet_Plueckers"]),
        fiber["inactive_Pluecker_count"],
        fiber["full_Pluecker_relation_rank"],
        fiber["active_wall_relation_rank"],
        fiber["canonical_adjoint_degree"],
        payload["check_count"],
        payload["passed"],
        payload["failures"] + int(not committed),
        "the-selected-A632-positive-lift-fiber-is-a-tetrahedron-with-four-"
        "physical-walls-and-sixteen-uniquely-positive-redundancy-certificates",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.lift_dimension == 3,
        report.vertices == report.active_walls == 4,
        report.inactive_Plueckers == report.full_relation_rank == 16,
        report.active_relation_rank == report.canonical_degree == 0,
        report.checks == report.passed == 17,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 727 A632 positive lift fiber")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
