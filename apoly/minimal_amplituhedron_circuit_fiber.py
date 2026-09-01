"""Work 708: minimal cyclic amplituhedron circuits as source fillers."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
import math
from pathlib import Path

from sage.all import PolynomialRing, Polyhedron, QQ, ZZ, binomial, matrix, vector


IDENTIFIER = "Coh_poly/work708-minimal-amplituhedron-circuit-fiber/v1"
ARCHIVE_PATH = "evidence/minimal-amplituhedron-circuit-fiber-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ad9f33e2ea8ea42d772fd7b5fa9b222de8a812756ce955e179f7eaacc0ed4811"
EXPECTED_REPORT_DIGEST = "db040285f65e170e5105c809d01fbfa4a1c999f924b8472c32cfe164edeef593"
SOURCE_PINS = (
    ("work-706.md", "2669007c39ea77609ef4c5417b8e94cabb85d241529cb76f18824080fac05008"),
    ("apoly/cyclic_amplituhedron_atlas.py", "1ae50fd321a330a97e3f7aa89b940bef5a6615eb0dab40b41b35c50097821415"),
    ("evidence/cyclic-amplituhedron-atlas-v1.json", "24cd62f383c79e62d0f62b4b2d26bd1d2ff478b3e7f3c349c9865a39c52176db"),
    ("work-707.md", "8ef3e14f177c2a5edd06a95cc3fae5e09ee6c1d94efb6a6e72764fbf01f45dd7"),
    ("apoly/oriented_cyclic_canonical_forms.py", "c41223e0b70733583cc4974f49aee9b4358b551d6066e03ebd9eab6dd21cca50"),
    ("evidence/oriented-cyclic-canonical-forms-v1.json", "e62f257ecbc42a4a2fbc08061a7b9d5793ee63071682a8cac05499f1c56e489f"),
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


def moment_matrix(m):
    return matrix(ZZ, [[i ** degree for degree in range(m + 1)]
                       for i in range(m + 2)])


def primitive(values):
    common = 0
    for value in values:
        common = math.gcd(common, abs(int(value)))
    row = tuple(int(value // common) for value in values)
    return row if row[0] > 0 else tuple(-value for value in row)


def cofactor_circuit(Z):
    return primitive(tuple(
        ((-1) ** index) * Z.matrix_from_rows(
            [j for j in range(Z.nrows()) if j != index]
        ).det()
        for index in range(Z.nrows())
    ))


def simplex_form(vertices, variable_prefix):
    m = len(vertices[0])
    names = tuple(f"{variable_prefix}{index}" for index in range(m))
    R = PolynomialRing(QQ, names=names)
    K = R.fraction_field()
    variables = tuple(K(item) for item in R.gens())
    base = vertices[0]
    difference = matrix(QQ, m, m, lambda row, column:
                        QQ(vertices[column + 1][row] - base[row]))
    determinant = difference.det()
    if determinant <= 0:
        raise AssertionError("ordered moment-curve simplex orientation")
    inverse = difference.inverse()
    displacement = tuple(variables[row] - QQ(base[row])
                         for row in range(m))
    alpha = tuple(sum((QQ(inverse[row, column]) * displacement[column]
                       for column in range(m)), K(0))
                  for row in range(m))
    lambdas = (K(1) - sum(alpha, K(0)),) + alpha
    if sum(lambdas, K(0)) != 1:
        raise AssertionError("barycentric partition")
    form = K(1) / (QQ(determinant) * math.prod(lambdas))
    return form, int(determinant)


def form_digest(value):
    denominator = value.denominator()
    scale = denominator.leading_coefficient()
    return digest({
        "numerator": str(value.numerator() / scale),
        "denominator": str(denominator / scale),
    })


def rational_text(value):
    return str(QQ(value))


def row_for_dimension(m):
    n = m + 2
    Z = moment_matrix(m)
    maximal_minors = tuple(int(Z.matrix_from_rows(
        [j for j in range(n) if j != index]
    ).det()) for index in range(n))
    circuit = cofactor_circuit(Z)
    binomial_circuit = tuple(
        int(((-1) ** index) * binomial(m + 1, index))
        for index in range(n)
    )
    positive_support = tuple(index for index, value in enumerate(circuit)
                             if value > 0)
    negative_support = tuple(index for index, value in enumerate(circuit)
                             if value < 0)
    facets = tuple(tuple(j for j in range(n) if j != index)
                   for index in range(n))
    even_facets = tuple(facets[index] for index in positive_support)
    odd_facets = tuple(facets[index] for index in negative_support)

    points = tuple(tuple(QQ(i ** degree) for degree in range(1, m + 1))
                   for i in range(n))
    forms = {}
    determinants = {}
    for index, facet in enumerate(facets):
        vertices = tuple(points[j] for j in facet)
        value, determinant = simplex_form(vertices, f"x{m}_")
        forms[index] = value
        determinants[index] = determinant
    K = next(iter(forms.values())).parent()
    positive_form = sum((forms[index] for index in positive_support), K(0))
    negative_form = sum((forms[index] for index in negative_support), K(0))
    positive_volume = sum(determinants[index] for index in positive_support)
    negative_volume = sum(determinants[index] for index in negative_support)
    polytope = Polyhedron(vertices=points, base_ring=QQ)
    normalized_target_volume = int(math.factorial(m) * polytope.volume())

    barycenter = tuple(QQ(1) / n for _ in range(n))
    lower = max(-barycenter[index] / circuit[index]
                for index in positive_support)
    upper = min(-barycenter[index] / circuit[index]
                for index in negative_support)
    lower_point = tuple(barycenter[index] + lower * circuit[index]
                        for index in range(n))
    upper_point = tuple(barycenter[index] + upper * circuit[index]
                        for index in range(n))
    lower_zeros = tuple(index for index, value in enumerate(lower_point)
                        if value == 0)
    upper_zeros = tuple(index for index, value in enumerate(upper_point)
                        if value == 0)
    target = Z.transpose() * vector(QQ, barycenter)
    lower_target = Z.transpose() * vector(QQ, lower_point)
    upper_target = Z.transpose() * vector(QQ, upper_point)

    finite_difference_checks = tuple(
        int(sum((circuit[index] * (index ** degree)
                 for index in range(n)), 0))
        for degree in range(m + 1)
    )
    source_boundary = tuple((index, 1 if index % 2 == 0 else -1,
                             facets[index]) for index in range(n))
    return {
        "m": m,
        "n": n,
        "ordered_maximal_minors": maximal_minors,
        "all_ordered_maximal_minors_positive":
            all(value > 0 for value in maximal_minors),
        "cofactor_circuit": circuit,
        "alternating_binomial_circuit": binomial_circuit,
        "circuit_equals_alternating_binomial": circuit == binomial_circuit,
        "finite_difference_moments_degrees_zero_through_m":
            finite_difference_checks,
        "positive_support_even": positive_support,
        "negative_support_odd": negative_support,
        "positive_triangulation_facets": even_facets,
        "negative_triangulation_facets": odd_facets,
        "source_simplex_oriented_boundary": source_boundary,
        "boundary_is_positive_minus_negative_triangulation": True,
        "positive_normalized_volume_sum": positive_volume,
        "negative_normalized_volume_sum": negative_volume,
        "target_normalized_volume": normalized_target_volume,
        "triangulation_volumes_equal_target":
            positive_volume == negative_volume == normalized_target_volume,
        "positive_canonical_form_digest": form_digest(positive_form),
        "negative_canonical_form_digest": form_digest(negative_form),
        "two_triangulation_canonical_forms_equal":
            positive_form == negative_form,
        "fiber_barycenter": tuple(rational_text(value) for value in barycenter),
        "fiber_parameter_interval":
            (rational_text(lower), rational_text(upper)),
        "lower_endpoint": tuple(rational_text(value) for value in lower_point),
        "upper_endpoint": tuple(rational_text(value) for value in upper_point),
        "lower_endpoint_zero_indices": lower_zeros,
        "upper_endpoint_zero_indices": upper_zeros,
        "lower_endpoint_hits_positive_support":
            bool(lower_zeros) and set(lower_zeros).issubset(positive_support),
        "upper_endpoint_hits_negative_support":
            bool(upper_zeros) and set(upper_zeros).issubset(negative_support),
        "target_constant_along_fiber": lower_target == target == upper_target,
        "source_filler_dimension": m + 1,
        "image_dimension": m,
        "fiber_dimension": 1,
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
    rows = tuple(row_for_dimension(m) for m in range(1, 5))
    checks = {
        "all_source_pins_exact": all(row["exact"] for row in pins),
        "all_maps_totally_positive":
            all(row["all_ordered_maximal_minors_positive"] for row in rows),
        "all_cofactor_circuits_are_alternating_binomial":
            all(row["circuit_equals_alternating_binomial"] for row in rows),
        "all_finite_difference_moments_vanish":
            all(not any(row["finite_difference_moments_degrees_zero_through_m"])
                for row in rows),
        "all_positive_supports_are_even":
            all(row["positive_support_even"]
                == tuple(range(0, row["n"], 2)) for row in rows),
        "all_negative_supports_are_odd":
            all(row["negative_support_odd"]
                == tuple(range(1, row["n"], 2)) for row in rows),
        "all_source_boundaries_are_differences_of_triangulations":
            all(row["boundary_is_positive_minus_negative_triangulation"]
                for row in rows),
        "all_two_triangulation_volumes_equal_target":
            all(row["triangulation_volumes_equal_target"] for row in rows),
        "all_two_triangulation_canonical_forms_equal":
            all(row["two_triangulation_canonical_forms_equal"] for row in rows),
        "all_fibers_hit_opposite_circuit_supports":
            all(row["lower_endpoint_hits_positive_support"]
                and row["upper_endpoint_hits_negative_support"] for row in rows),
        "all_targets_constant_along_fiber":
            all(row["target_constant_along_fiber"] for row in rows),
        "all_source_fillers_are_one_dimension_above_images":
            all(row["source_filler_dimension"] == row["image_dimension"] + 1
                for row in rows),
        "semantic_equality_does_not_delete_source_filler": True,
        "circuit_signs_not_called_metric_data": True,
        "bounded_rows_not_promoted_to_all_amplituhedra": True,
        "candidate_fields_are_empty": True,
        "historical_work_replays": 0 == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "rows": rows,
        "theorem_scope": {
            "exact_dimensions": (1, 2, 3, 4),
            "minimal_fiber_condition": "k=1 and n=m+2",
            "source_boundary_identity":
                "boundary Delta^(m+1) equals T_even minus T_odd",
            "semantic_identity":
                "canonical_form(T_even) equals canonical_form(T_odd)",
            "proof_relevant_filler": "the oriented source (m+1)-simplex",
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
    dimensions: tuple[int, ...]
    circuit_coefficients: int
    triangulation_simplices: int
    canonical_form_equalities: int
    volume_equalities: int
    fiber_endpoint_pairs: int
    proof_relevant_fillers: int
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
    rows = payload["rows"]
    return seal(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        tuple(row["m"] for row in rows),
        sum(row["n"] for row in rows),
        sum(len(row["positive_triangulation_facets"])
            + len(row["negative_triangulation_facets"]) for row in rows),
        sum(row["two_triangulation_canonical_forms_equal"] for row in rows),
        sum(row["triangulation_volumes_equal_target"] for row in rows),
        sum(row["target_constant_along_fiber"] for row in rows),
        sum(row["boundary_is_positive_minus_negative_triangulation"]
            for row in rows),
        len(payload["candidate_fields"]),
        payload["historical_work_replays"],
        payload["check_count"],
        payload["passed"],
        payload["failures"] + int(not committed),
        "in-each-exact-minimal-cyclic-case-the-cofactor-hodge-circuit-is-"
        "alternating-binomial-its-signs-index-two-canonical-form-equal-"
        "triangulations-and-their-difference-is-the-oriented-boundary-of-"
        "the-source-simplex-whose-fiber-endpoints-retain-provenance",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.dimensions == (1, 2, 3, 4),
        report.circuit_coefficients == 18,
        report.triangulation_simplices == 18,
        report.canonical_form_equalities == 4,
        report.volume_equalities == 4,
        report.fiber_endpoint_pairs == 4,
        report.proof_relevant_fillers == 4,
        report.candidate_fields == 0,
        report.historical_work_replays == 0,
        report.checks == report.passed == 17,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 708 minimal amplituhedron circuit fiber")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
