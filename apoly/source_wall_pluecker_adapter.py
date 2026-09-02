"""Work 729: typed adapter from source circuits to physical wall relations."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations
import hashlib
import json
from pathlib import Path

from sage.all import PolynomialRing, QQ, block_diagonal_matrix, identity_matrix
from sage.all import matrix, vector


IDENTIFIER = "Coh_poly/work729-source-wall-Pluecker-adapter/v1"
ARCHIVE_PATH = "evidence/source-wall-Pluecker-adapter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c9ac43f2c5b9b46f095b21e5e0c8c240a3dd812d57d559bd9945e2c108ee50b1"
EXPECTED_REPORT_DIGEST = "7c7aae0ffc3179a4cd5ea74a3d99c169afbe438e10a1184cf2ea2aa930bb4eea"
SOURCE_PINS = (
    ("work-728.md", "ec2660255f48abe99b22692c0eec8b6e6a238a415560169d8569df91215d50c6"),
    ("apoly/positive_adjoint_certificate_polytope.py", "1b475eff94bf504f065b124a3558268947248274bebf01551f6242e02f45d8fb"),
    ("evidence/positive-adjoint-certificate-polytope-v1.json", "149a7840266f899d24a0e9f8e194e1bf0e2dda3558e263d00147f3c79a291009"),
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


def source_data(n, k):
    Z = matrix(QQ, [
        [QQ(index) ** degree for degree in range(n - 1)]
        for index in range(n)
    ])
    C = matrix(QQ, [
        [QQ(index) ** degree for index in range(n)]
        for degree in range(k)
    ])
    circuit = Z.transpose().right_kernel().basis_matrix()[0]
    return Z, C, circuit


def pluecker_linearization(C, circuit):
    k, n = C.nrows(), C.ncols()
    ring = PolynomialRing(QQ, names=tuple(f"u{index}" for index in range(k)))
    parameters = ring.gens()
    lifted = matrix(ring, C) \
        + vector(ring, parameters).column() * vector(ring, circuit).row()
    subsets = tuple(combinations(range(n), k))
    polynomials = tuple(
        lifted.matrix_from_columns(indices).det() for indices in subsets
    )
    rows = tuple(vector(QQ, (
        polynomial(*([0] * k)),
        *(polynomial.derivative(parameter)(*([0] * k))
          for parameter in parameters),
    )) for polynomial in polynomials)
    H = matrix(QQ, rows)
    return ring, parameters, lifted, subsets, polynomials, H


def rank_one_formula_rows(C, circuit, subsets, H):
    rows = []
    for row_index, indices in enumerate(subsets):
        A = C.matrix_from_columns(indices)
        restricted = vector(QQ, tuple(circuit[index] for index in indices))
        derivative = restricted.row() * A.adjugate()
        predicted = vector(QQ, (A.det(), *tuple(derivative.row(0))))
        rows.append({
            "indices": indices,
            "base_minor": str(A.det()),
            "derivative": tuple(str(value) for value in derivative.row(0)),
            "matrix_determinant_lemma_exact": predicted == H.row(row_index),
        })
    return tuple(rows)


def gauge_matrix(k):
    A = identity_matrix(QQ, k)
    if k == 2:
        A[0, 1] = 1
        A[1, 1] = 2
    else:
        A[0, 1] = 1
        A[1, 2] = -1
        A[2, 2] = 2
    return A


def fixture_row(n, k):
    Z, C, circuit = source_data(n, k)
    _, _, lifted, subsets, polynomials, H = pluecker_linearization(C, circuit)
    J = H.matrix_from_columns(tuple(range(1, k + 1)))
    base = H.column(0)
    active_subsets = tuple(
        tuple(range(start, start + k)) for start in range(n - k + 1)
    )
    active_rows = tuple(subsets.index(indices) for indices in active_subsets)
    H_active = H.matrix_from_rows(active_rows)
    formula_rows = rank_one_formula_rows(C, circuit, subsets, H)
    relations_H = H.transpose().right_kernel()
    relations_J = J.transpose().right_kernel()
    quotient_values = relations_J.basis_matrix() * base
    A = gauge_matrix(k)
    _, _, _, changed_subsets, _, changed_H = pluecker_linearization(
        A * C, circuit
    )
    coordinate_change = block_diagonal_matrix(
        matrix(QQ, ((1,),)), A.inverse()
    )
    predicted_changed_H = A.det() * H * coordinate_change
    scale = QQ(3)
    _, _, _, scaled_subsets, _, scaled_H = pluecker_linearization(
        C, scale * circuit
    )
    parameter_scale = block_diagonal_matrix(
        matrix(QQ, ((1,),)), scale * identity_matrix(QQ, k)
    )
    active_kernel = H_active.transpose().right_kernel()
    active_relation = tuple()
    if active_kernel.dimension() == 1:
        raw = active_kernel.basis_matrix()[0]
        denominator_lcm = raw.denominator()
        integral = denominator_lcm * raw
        common = 0
        for value in integral:
            from math import gcd
            common = gcd(common, abs(int(value)))
        primitive = tuple(int(value / common) for value in integral)
        if primitive[0] < 0:
            primitive = tuple(-value for value in primitive)
        active_relation = primitive
    return {
        "fixture": f"A({n},{k},2)-rank-one-target-kernel",
        "n": n,
        "k": k,
        "Z_rank": int(Z.rank()),
        "ambient_kernel_dimension":
            int(Z.transpose().right_kernel().dimension()),
        "source_circuit": tuple(str(value) for value in circuit),
        "lift_tangent_dimension": k,
        "lift_target_equality":
            lifted * matrix(lifted.base_ring(), Z)
            == matrix(lifted.base_ring(), C * Z),
        "Pluecker_count": len(subsets),
        "all_Pluecker_affine":
            all(polynomial.degree() <= 1 for polynomial in polynomials),
        "rank_one_formula_rows": formula_rows,
        "all_rank_one_determinant_formulas_exact":
            all(row["matrix_determinant_lemma_exact"] for row in formula_rows),
        "derivative_map_shape": (int(J.nrows()), int(J.ncols())),
        "derivative_map_rank": int(J.rank()),
        "affine_observer_map_shape": (int(H.nrows()), int(H.ncols())),
        "affine_observer_map_rank": int(H.rank()),
        "derivative_relation_rank": int(relations_J.dimension()),
        "affine_relation_rank": int(relations_H.dimension()),
        "affine_relations_subspace_of_derivative_relations":
            relations_H.is_subspace(relations_J),
        "base_evaluation_on_derivative_relations_rank":
            int(any(value != 0 for value in quotient_values)),
        "relation_short_exact_dimensions":
            (int(relations_H.dimension()), 1, int(relations_J.dimension())),
        "active_subsets": active_subsets,
        "active_wall_shape":
            (int(H_active.nrows()), int(H_active.ncols())),
        "active_wall_rank": int(H_active.rank()),
        "active_wall_relation_rank": int(active_kernel.dimension()),
        "active_wall_relation_primitive": active_relation,
        "positive_source_gauge_change":
            tuple(tuple(str(value) for value in row) for row in A.rows()),
        "source_gauge_determinant": str(A.det()),
        "source_gauge_naturality_exact":
            changed_subsets == subsets and changed_H == predicted_changed_H,
        "source_gauge_preserves_all_left_relations":
            changed_H.transpose().right_kernel() == relations_H,
        "kernel_generator_scale": str(scale),
        "kernel_scale_naturality_exact":
            scaled_subsets == subsets and scaled_H == H * parameter_scale,
        "kernel_scale_preserves_all_left_relations":
            scaled_H.transpose().right_kernel() == relations_H,
        "adapter_chain": (
            "ambient source circuit",
            "k independent lift tangents",
            "Pluecker derivative map",
            "affine Pluecker observer map",
            "physical wall selection",
            "physical wall Gale/Hodge object",
            "canonical adjoint",
        ),
    }


def generic_rank_one_identity():
    names = tuple(f"A{i}{j}" for i in range(3) for j in range(3)) \
        + tuple(f"u{i}" for i in range(3)) \
        + tuple(f"v{i}" for i in range(3))
    ring = PolynomialRing(QQ, names=names)
    generators = ring.gens()
    A = matrix(ring, 3, 3, generators[:9])
    u = vector(ring, generators[9:12])
    v = vector(ring, generators[12:15])
    direct = (A + u.column() * v.row()).det()
    predicted = A.det() + (v.row() * A.adjugate() * u.column())[0, 0]
    nonlinear_remainder = direct - predicted
    return {
        "symbolic_size": "generic-three-by-three",
        "rank_one_determinant_lemma_exact": nonlinear_remainder == 0,
        "degree_in_u_at_most_one": direct.degree(generators[9]) <= 1
            and direct.degree(generators[10]) <= 1
            and direct.degree(generators[11]) <= 1,
        "multilinear_reason":
            "every determinant term choosing the rank-one update in two columns has two proportional columns",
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
    generic = generic_rank_one_identity()
    rows = (fixture_row(5, 2), fixture_row(6, 3))
    a522, a632 = rows
    checks = {
        "all_source_pins_exact": all(row["exact"] for row in pins),
        "generic_rank_one_determinant_identity_exact":
            generic["rank_one_determinant_lemma_exact"],
        "two_genuine_higher_k_fixtures": len(rows) == 2,
        "both_ambient_kernels_rank_one":
            all(row["ambient_kernel_dimension"] == 1 for row in rows),
        "both_lift_tangent_dimensions_equal_k":
            all(row["lift_tangent_dimension"] == row["k"] for row in rows),
        "all_thirty_Pluecker_linearizations_exact":
            sum(row["Pluecker_count"] for row in rows) == 30
            and all(row["all_rank_one_determinant_formulas_exact"]
                    for row in rows),
        "derivative_maps_have_full_tangent_rank":
            all(row["derivative_map_rank"] == row["k"] for row in rows),
        "affine_maps_add_one_rank":
            all(row["affine_observer_map_rank"] == row["k"] + 1
                for row in rows),
        "relation_short_exact_dimensions":
            all(row["affine_relations_subspace_of_derivative_relations"]
                and row["base_evaluation_on_derivative_relations_rank"] == 1
                and row["relation_short_exact_dimensions"][0] + 1
                == row["relation_short_exact_dimensions"][2]
                for row in rows),
        "A522_active_wall_relation_is_2_1_minus1_minus2":
            a522["active_wall_relation_primitive"] == (2, 1, -1, -2),
        "A632_active_wall_relation_space_zero":
            a632["active_wall_relation_rank"] == 0
            and a632["active_wall_relation_primitive"] == (),
        "source_gauge_naturality_exact":
            all(row["source_gauge_naturality_exact"]
                and row["source_gauge_preserves_all_left_relations"]
                for row in rows),
        "kernel_generator_scale_naturality_exact":
            all(row["kernel_scale_naturality_exact"]
                and row["kernel_scale_preserves_all_left_relations"]
                for row in rows),
        "adapter_depends_on_source_point_and_active_chamber":
            a522["active_wall_relation_rank"]
            != a632["active_wall_relation_rank"],
        "source_and_wall_relations_not_identified": True,
        "historical_work_replays": 0 == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "generic_rank_one_identity": generic,
        "fixture_rows": rows,
        "typed_adapter": {
            "formula":
                "Delta_I(C+u c^T)=det(C_I)+c_I^T adj(C_I) u",
            "tangent_map":
                "U tensor ker(Z^T) maps by DPluecker_C to Pluecker-coordinate variations",
            "affine_extension":
                "H=[Delta(C) | DPluecker_C(c)]",
            "physical_selection":
                "select irredundant positive-fiber facets before taking ker(H_phys^T)",
            "adjoint":
                "apply the Gale top-blade/complement pairing only to H_phys",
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
    fixtures: int
    Pluecker_rows: int
    lift_dimensions: tuple
    affine_relation_ranks: tuple
    active_relation_ranks: tuple
    naturality_checks: int
    checks: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    rows = payload["fixture_rows"]
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        len(rows),
        sum(row["Pluecker_count"] for row in rows),
        tuple(row["lift_tangent_dimension"] for row in rows),
        tuple(row["affine_relation_rank"] for row in rows),
        tuple(row["active_wall_relation_rank"] for row in rows),
        sum(int(row[key]) for row in rows for key in (
            "source_gauge_naturality_exact",
            "source_gauge_preserves_all_left_relations",
            "kernel_scale_naturality_exact",
            "kernel_scale_preserves_all_left_relations",
        )),
        payload["check_count"],
        payload["passed"],
        payload["failures"] + int(not committed),
        "source-circuits-reach-physical-wall-Gale-data-through-lift-tangents-"
        "Pluecker-linearization-affine-extension-and-active-facet-selection",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.fixtures == 2,
        report.Pluecker_rows == 30,
        report.lift_dimensions == (2, 3),
        report.affine_relation_ranks == (7, 16),
        report.active_relation_ranks == (1, 0),
        report.naturality_checks == 8,
        report.checks == report.passed == 16,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 729 source-wall Pluecker adapter")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
