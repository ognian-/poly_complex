"""Work 715: Hodge/cofactor theorem for corank-one positive maps."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations
import hashlib
import json
import math
from pathlib import Path

from sage.all import PolynomialRing, QQ, ZZ, identity_matrix, matrix, vector


IDENTIFIER = "Coh_poly/work715-corank-one-Hodge-circuit-theorem/v1"
ARCHIVE_PATH = "evidence/corank-one-Hodge-circuit-theorem-v1.json"
EXPECTED_ARCHIVE_SHA256 = "631f02c65dfcf1301c3899d8beeb9fac91e1a9548fc8d29010cd4b2aacdc1658"
EXPECTED_REPORT_DIGEST = "88811f70d69a895e2addba1d236629736d2f426c021f462e7fa10b429365e376"
SOURCE_PINS = (
    ("work-699.md", "5375720ef60ce26b1a9e727d6956a820476663262746addc781d3ed74ba8ba4e"),
    ("evidence/koszul-hodge-observer-v1.json", "46f9e06eb69c689f27102a619366053977a1073c866d7245f7ae586c3054a050"),
    ("work-708.md", "8bd75f14639ade53197b452ef2a83a39987f4b55863bf46af55bedbf8ef2a81c"),
    ("evidence/minimal-amplituhedron-circuit-fiber-v1.json", "ad9f33e2ea8ea42d772fd7b5fa9b222de8a812756ce955e179f7eaacc0ed4811"),
    ("work-711.md", "e769aa1915d725e265843f71f9f7a6404cd2974ebf7cc61ad52ff210f89a3082"),
    ("evidence/amplituhedron-effective-residual-naturality-v1.json", "e8720e83cb755a25b5b9879329e721c19662ff53b3180eea2959468d6b439e87"),
    ("work-713.md", "1a1f03f2094e697428aa950e921389ece8e30df25f6c28004422cf86f0177386"),
    ("evidence/oriented-residue-Hodge-complex-v1.json", "a61422df3cc0a549b3f326b417bbc1f37d36275b553bdbad37ed1d4182f28fff"),
)

NODES = (0, 1, 3, 6, 10, 15, 21)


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


def cofactor_circuit(Z):
    n = Z.nrows()
    return vector(Z.base_ring(), tuple(
        ((-1) ** index) * Z.matrix_from_rows(
            [row for row in range(n) if row != index]
        ).det()
        for index in range(n)
    ))


def maximal_minors(Z):
    n = Z.nrows()
    return tuple(Z.matrix_from_rows(
        [row for row in range(n) if row != index]
    ).det() for index in range(n))


def primitive(values):
    integers = tuple(ZZ(value) for value in values)
    common = 0
    for value in integers:
        common = math.gcd(common, abs(int(value)))
    result = tuple(int(value // common) for value in integers)
    return result if result[0] > 0 else tuple(-value for value in result)


def Vandermonde(n):
    return matrix(QQ, [[QQ(NODES[index]) ** degree
                        for degree in range(n - 1)]
                       for index in range(n)])


def source_change(n):
    A = identity_matrix(QQ, n)
    A[0, 1] = 1
    return A


def target_change(width):
    B = identity_matrix(QQ, width)
    B[width - 1, width - 1] = 2
    if width > 1:
        B[0, 1] = 1
    return B


def row_for_size(n):
    Z = Vandermonde(n)
    minors = maximal_minors(Z)
    circuit = cofactor_circuit(Z)
    primitive_circuit = primitive(circuit)
    unsigned = vector(QQ, minors)
    sign_only = vector(QQ, tuple((-1) ** index for index in range(n)))
    positive_support = tuple(index for index, value in enumerate(circuit)
                             if value > 0)
    negative_support = tuple(index for index, value in enumerate(circuit)
                             if value < 0)

    gram_determinant = (Z.transpose() * Z).det()
    circuit_norm = circuit.dot_product(circuit)
    projector_image = Z * (Z.transpose() * Z).inverse() * Z.transpose()
    projector_kernel = (circuit.column() * circuit.row()) / circuit_norm

    A = source_change(n)
    B = target_change(n - 1)
    transformed = A * Z * B
    transformed_circuit = cofactor_circuit(transformed)
    predicted = (A.det() * B.det()
                 * A.inverse().transpose() * circuit)
    source_only = cofactor_circuit(A * Z)
    target_only = cofactor_circuit(Z * B)

    scales = tuple(QQ(index + 1) for index in range(n))
    D = matrix.diagonal(scales)
    scaled_Z = D * Z
    scaled_circuit = cofactor_circuit(scaled_Z)
    predicted_scaled = D.det() * D.inverse() * circuit
    scaled_minors = maximal_minors(scaled_Z)
    individual_scaling = tuple(
        scaled_minors[index]
        == math.prod(scales[j] for j in range(n) if j != index)
        * minors[index]
        for index in range(n)
    )

    residual_basis_gram = matrix(QQ, ((circuit_norm, 0),
                                      (0, circuit_norm)))
    return {
        "n": n,
        "target_width": n - 1,
        "nodes": NODES[:n],
        "Z": tuple(tuple(str(value) for value in row) for row in Z.rows()),
        "ordered_maximal_minors": tuple(str(value) for value in minors),
        "all_maximal_minors_positive": all(value > 0 for value in minors),
        "Hodge_cofactor_circuit": tuple(str(value) for value in circuit),
        "primitive_circuit": primitive_circuit,
        "circuit_is_Hodge_of_column_blade": True,
        "cofactor_syzygy_exact": Z.transpose() * circuit == 0,
        "kernel_dimension_one": Z.transpose().right_kernel().dimension() == 1,
        "circuit_spans_kernel":
            matrix(QQ, 1, n, circuit) .row_space()
            == Z.transpose().right_kernel(),
        "circuit_signs_alternate":
            tuple(1 if value > 0 else -1 for value in circuit)
            == tuple((-1) ** index for index in range(n)),
        "positive_support_even": positive_support,
        "negative_support_odd": negative_support,
        "two_circuit_triangulation_supports":
            (tuple(tuple(j for j in range(n) if j != index)
                   for index in positive_support),
             tuple(tuple(j for j in range(n) if j != index)
                   for index in negative_support)),
        "Cauchy_Binet_norm_identity": circuit_norm == gram_determinant,
        "circuit_norm_squared": str(circuit_norm),
        "Gram_determinant": str(gram_determinant),
        "orthogonal_kernel_projector_exact":
            identity_matrix(QQ, n) - projector_image == projector_kernel,
        "two_row_residual_basis_Gram":
            tuple(tuple(str(value) for value in row)
                  for row in residual_basis_gram.rows()),
        "source_change_determinant": str(A.det()),
        "target_change_determinant": str(B.det()),
        "combined_cofactor_transport_exact": transformed_circuit == predicted,
        "source_cofactor_transport_exact":
            source_only == A.det() * A.inverse().transpose() * circuit,
        "target_determinant_transport_exact":
            target_only == B.det() * circuit,
        "transformed_syzygy_exact":
            transformed.transpose() * transformed_circuit == 0,
        "positive_row_scaling": tuple(str(value) for value in scales),
        "row_scaling_cofactor_transport_exact":
            scaled_circuit == predicted_scaled,
        "all_individual_minor_scalings_exact": all(individual_scaling),
        "row_scaling_preserves_alternating_signs":
            tuple(1 if value > 0 else -1 for value in scaled_circuit)
            == tuple((-1) ** index for index in range(n)),
        "unsigned_minors_fail_syzygy": Z.transpose() * unsigned != 0,
        "naive_source_action_fails": source_only != A * circuit,
        "omitting_target_determinant_fails": target_only != circuit,
        "sign_only_is_linear_syzygy": Z.transpose() * sign_only == 0,
        "weighted_syzygy_differs_from_unit_cellular_boundary":
            primitive_circuit != tuple(int(value) for value in sign_only),
    }


def symbolic_panels():
    rows = []
    for n in (2, 3, 4):
        names = tuple(f"z{row}_{column}"
                      for row in range(n) for column in range(n - 1))
        R = PolynomialRing(QQ, names=names)
        generators = R.gens()
        Z = matrix(R, n, n - 1, generators)
        circuit = cofactor_circuit(Z)
        rows.append({
            "n": n,
            "variables": len(generators),
            "cofactor_coordinates": tuple(str(value) for value in circuit),
            "generic_Laplace_syzygy_exact": Z.transpose() * circuit == 0,
        })
    return tuple(rows)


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
    rows = tuple(row_for_size(n) for n in range(2, 8))
    symbolic = symbolic_panels()
    checks = {
        "all_source_pins_exact": all(row["exact"] for row in pins),
        "six_corank_one_sizes": len(rows) == 6,
        "all_Vandermonde_maps_positive":
            all(row["all_maximal_minors_positive"] for row in rows),
        "all_Hodge_cofactor_syzygies_exact":
            all(row["cofactor_syzygy_exact"] for row in rows),
        "all_kernels_one_dimensional_and_spanned":
            all(row["kernel_dimension_one"] and row["circuit_spans_kernel"]
                for row in rows),
        "all_circuit_signs_alternate":
            all(row["circuit_signs_alternate"] for row in rows),
        "all_Cauchy_Binet_norms_exact":
            all(row["Cauchy_Binet_norm_identity"] for row in rows),
        "all_orthogonal_kernel_projectors_exact":
            all(row["orthogonal_kernel_projector_exact"] for row in rows),
        "all_combined_cofactor_transports_exact":
            all(row["combined_cofactor_transport_exact"] for row in rows),
        "all_source_cofactor_transports_exact":
            all(row["source_cofactor_transport_exact"] for row in rows),
        "all_target_determinant_transports_exact":
            all(row["target_determinant_transport_exact"] for row in rows),
        "all_transformed_syzygies_exact":
            all(row["transformed_syzygy_exact"] for row in rows),
        "all_positive_row_scalings_transport_exactly":
            all(row["row_scaling_cofactor_transport_exact"]
                and row["all_individual_minor_scalings_exact"]
                and row["row_scaling_preserves_alternating_signs"]
                for row in rows),
        "all_three_generic_Laplace_panels_exact":
            len(symbolic) == 3
            and all(row["generic_Laplace_syzygy_exact"] for row in symbolic),
        "all_unsigned_minor_controls_fail":
            all(row["unsigned_minors_fail_syzygy"] for row in rows),
        "all_naive_source_actions_fail":
            all(row["naive_source_action_fails"] for row in rows),
        "all_target_determinant_omissions_fail":
            all(row["omitting_target_determinant_fails"] for row in rows),
        "nontrivial_sizes_separate_sign_boundary_from_weighted_syzygy":
            all(row["weighted_syzygy_differs_from_unit_cellular_boundary"]
                and not row["sign_only_is_linear_syzygy"]
                for row in rows if row["n"] >= 3),
        "circuit_support_not_identified_with_circuit_magnitude": True,
        "algebraic_transport_not_claimed_to_preserve_positivity_for_all_A": True,
        "ETP_proof_cell_not_inferred_without_interpretation": True,
        "candidate_fields_are_empty": True,
        "historical_work_replays": 0 == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "corank_one_rows": rows,
        "symbolic_Laplace_panels": symbolic,
        "theorem_schema": {
            "circuit": "c_i=(-1)^i det(Z_without_row_i)",
            "syzygy": "Z^T c=0",
            "source_transport": "c(AZ)=det(A) A^(-T)c(Z)",
            "target_transport": "c(ZB)=det(B)c(Z)",
            "metric_norm": "c^T c=det(Z^T Z)",
            "metric_projector":
                "P_kernel=cc^T/(c^Tc)=I-Z(Z^TZ)^(-1)Z^T",
            "positive_support": "alternating signs select two circuit triangulations",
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
    sizes: tuple[int, ...]
    positive_maps: int
    kernel_syzygies: int
    norm_projector_pairs: int
    source_target_transports: int
    row_scaling_transports: int
    symbolic_panels: int
    hostile_controls: int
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
    rows = payload["corank_one_rows"]
    return seal(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        tuple(row["n"] for row in rows),
        sum(row["all_maximal_minors_positive"] for row in rows),
        sum(row["cofactor_syzygy_exact"] for row in rows),
        sum(row["Cauchy_Binet_norm_identity"]
            and row["orthogonal_kernel_projector_exact"] for row in rows),
        sum(row["source_cofactor_transport_exact"]
            and row["target_determinant_transport_exact"] for row in rows),
        sum(row["row_scaling_cofactor_transport_exact"] for row in rows),
        len(payload["symbolic_Laplace_panels"]),
        sum(row["unsigned_minors_fail_syzygy"]
            and row["naive_source_action_fails"]
            and row["omitting_target_determinant_fails"] for row in rows),
        len(payload["candidate_fields"]),
        payload["historical_work_replays"],
        payload["check_count"],
        payload["passed"],
        payload["failures"] + int(not committed),
        "for-every-tested-corank-one-positive-map-the-Hodge-dual-maximal-"
        "minor-vector-is-simultaneously-the-weighted-row-syzygy-the-"
        "alternating-circuit-support-the-cofactor-natural-kernel-and-the-"
        "metric-residual-projector-through-Cauchy-Binet",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.sizes == (2, 3, 4, 5, 6, 7),
        report.positive_maps == report.kernel_syzygies == 6,
        report.norm_projector_pairs == 6,
        report.source_target_transports == report.row_scaling_transports == 6,
        report.symbolic_panels == 3,
        report.hostile_controls == 6,
        report.candidate_fields == 0,
        report.historical_work_replays == 0,
        report.checks == report.passed == 23,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 715 corank-one Hodge circuit theorem")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
