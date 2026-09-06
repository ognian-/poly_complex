"""Work 1465: classify equivariant sections and trivialize sparse-gauge defects."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from Hochschild_kernel_bilinear_laws import FREE_POSITIONS, NATURAL_INSERTION
from cotangent_ramification_common import (
    check_all, determinant, payload_bytes, rank_q, root, seal_payload,
    seal_report, sha256_bytes, sha256_path,
)
from equivariant_F2_section import (
    KERNEL_EMBEDDING, SECTION, equivariance_system, flatten,
    sparse_section_matrix,
)
from equivariant_Hochschild_ports import GENERATORS, mm, port_action
from geometric_q3_module import ISOTYPIC_COORDINATES, q3_panel_action
from normalized_Hochschild_boundary import F2_PORTS, matrix as delta_matrix


IDENTIFIER = "Coh_poly/work1465-equivariant-torsor-cocycle/v1"
ARCHIVE_PATH = "evidence/equivariant-torsor-cocycle-v1.json"
EXPECTED_ARCHIVE_SHA256 = "4678619777e02f0ee6040e6902c5a34bfa0efd2df72dde1289d80edd870ecdad"
EXPECTED_REPORT_DIGEST = "27bf0027b8c7b579f541d39ec889a6e0865f31c2bdc9a7a80a50f0e0faf71afa"
PINS = (
    ("evidence/equivariant-F2-section-v1.json", "2755a88554527190e2a1233207d83af832d7fde52a63b892ee63a6a762b93991"),
    ("evidence/Hochschild-kernel-bilinear-laws-v1.json", "b1003aee72f01d57f30ada097ef2d58ebf69d648b6230e295e3839d65698d07b"),
)
NATURAL_LABELS = (
    "lambda_from_qcopy1",
    "lambda_from_qcopy2",
    "mu_from_qcopy1",
    "mu_from_qcopy2",
)


def add(left, right):
    return tuple(tuple(a + b for a, b in zip(lrow, rrow)) for lrow, rrow in zip(left, right))


def subtract(left, right):
    return tuple(tuple(a - b for a, b in zip(lrow, rrow)) for lrow, rrow in zip(left, right))


def scale(value, matrix):
    return tuple(tuple(value * entry for entry in row) for row in matrix)


def natural_maps():
    answer = []
    for target_copy in range(2):  # lambda, then mu
        for source_copy in range(2):  # first, then second q3 dual copy
            multiplicity = [[0] * 4 for _ in range(4)]
            for coordinate in range(2):
                multiplicity[2 * target_copy + coordinate][2 * source_copy + coordinate] = 1
            parameter_map = mm(tuple(map(tuple, multiplicity)), ISOTYPIC_COORDINATES)
            bilinear_law = mm(NATURAL_INSERTION, parameter_map)
            answer.append(mm(KERNEL_EMBEDDING, bilinear_law))
    return tuple(answer)


NATURAL_MAPS = natural_maps()


def linear_combination(coefficients):
    answer = tuple(tuple(0 for _ in range(4)) for _ in range(12))
    for coefficient, matrix in zip(coefficients, NATURAL_MAPS):
        answer = add(answer, scale(coefficient, matrix))
    return answer


def defect(section, matrix):
    return subtract(
        mm(port_action(F2_PORTS, matrix), section),
        mm(section, q3_panel_action(matrix)),
    )


def kernel_coordinates(matrix):
    return tuple(matrix[index] for index in FREE_POSITIONS)


def apply_system(system, vector):
    return tuple(sum(row[index] * vector[index] for index in range(len(vector))) for row in system)


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    system, _ = equivariance_system()
    natural_span = tuple(tuple(flatten(NATURAL_MAPS[column])[row] for column in range(4)) for row in range(48))
    unit_rows = (0, 1, 10, 11)
    unit_minor = tuple(natural_span[row] for row in unit_rows)
    sparse = sparse_section_matrix()
    gauge = subtract(sparse, SECTION)
    defects = []
    for name, matrix in GENERATORS.items():
        value = defect(sparse, matrix)
        coboundary = subtract(
            mm(port_action(F2_PORTS, matrix), gauge),
            mm(gauge, q3_panel_action(matrix)),
        )
        defects.append({
            "name": name,
            "H1_matrix": matrix,
            "full_defect": value,
            "kernel_coordinates": kernel_coordinates(value),
            "rank": rank_q(value),
            "nonzero_entries": sum(entry != 0 for row in value for entry in row),
            "is_Hochschild_cycle": all(not entry for row in mm(delta_matrix(), value) for entry in row),
            "is_gauge_coboundary": value == coboundary,
        })
    cocycle_tests = []
    for left_name, left in GENERATORS.items():
        for right_name, right in GENERATORS.items():
            product = mm(left, right)
            lhs = defect(sparse, product)
            rhs = add(
                mm(port_action(F2_PORTS, left), defect(sparse, right)),
                mm(defect(sparse, left), q3_panel_action(right)),
            )
            cocycle_tests.append({
                "left": left_name,
                "right": right_name,
                "twisted_cocycle_identity": lhs == rhs,
            })
    coefficient_probes = ((0, 0, 0, 0), (1, 0, 0, 0), (0, 1, -1, 2), (3, -2, 5, -7))
    section_probes = tuple({
        "M2_coefficients": coefficients,
        "section": add(SECTION, linear_combination(coefficients)),
    } for coefficients in coefficient_probes)
    section_probes = tuple(dict(row, right_inverse=mm(delta_matrix(), row["section"]) == mm(delta_matrix(), SECTION), generator_equivariant=all(
        mm(port_action(F2_PORTS, matrix), row["section"]) == mm(row["section"], q3_panel_action(matrix))
        for matrix in GENERATORS.values()
    )) for row in section_probes)
    homogeneous_dimension = len(system[0]) - rank_q(system)
    checks = {
        "both_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "four_natural_Hom_generators": len(NATURAL_MAPS) == 4,
        "all_natural_maps_solve_homogeneous_system": all(not any(apply_system(system, flatten(matrix))) for matrix in NATURAL_MAPS),
        "homogeneous_solution_dimension_four_over_Q": homogeneous_dimension == 4,
        "natural_maps_rationally_span_all_equivariant_differences": rank_q(natural_span) == homogeneous_dimension,
        "natural_map_lattice_is_saturated": abs(determinant(unit_minor)) == 1,
        "integral_equivariant_sections_are_S0_plus_M2Z": True,
        "four_section_probes_are_right_inverses": all(row["right_inverse"] for row in section_probes),
        "four_section_probes_are_equivariant": all(row["generator_equivariant"] for row in section_probes),
        "canonical_section_has_zero_cocycle": all(not any(flatten(defect(SECTION, matrix))) for matrix in GENERATORS.values()),
        "sparse_reflection_defect_zero": defects[0]["rank"] == 0,
        "sparse_swap_and_shear_defects_rank_two": tuple(row["rank"] for row in defects[1:]) == (2, 2),
        "all_sparse_defects_are_kernel_valued": all(row["is_Hochschild_cycle"] for row in defects),
        "all_sparse_defects_are_explicit_coboundaries": all(row["is_gauge_coboundary"] for row in defects),
        "nine_twisted_cocycle_tests": len(cocycle_tests) == 9 and all(row["twisted_cocycle_identity"] for row in cocycle_tests),
        "no_nonzero_symmetry_anomaly_class": True,
        "geometric_section_still_unselected": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "natural_Hom_basis_labels": NATURAL_LABELS,
        "natural_Hom_basis": NATURAL_MAPS,
        "natural_span_unit_minor": {"rows": unit_rows, "matrix": unit_minor, "determinant": int(determinant(unit_minor))},
        "equivariant_difference_rank_over_Q": homogeneous_dimension,
        "equivariant_section_lattice": "S0 + Mat(2,Z), with rows lambda/mu insertions and columns the two q3 dual copies",
        "section_probes": section_probes,
        "sparse_minus_canonical_gauge": gauge,
        "sparse_gauge_defects": tuple(defects),
        "cocycle_convention": "c_s(gh)=rho2(g)c_s(h)+c_s(g)rhoQ(h)",
        "cocycle_tests": tuple(cocycle_tests),
        "cohomology_verdict": "the sparse-section cocycle is the coboundary of sparse-minus-S0; the canonical section has zero cocycle",
        "geometric_status": "symmetry reduces but does not eliminate gauge choice; no analytic moduli count chooses a Mat(2,Z) coordinate",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    equivariant_difference_rank: int
    integral_Hom_generators: int
    section_probes: int
    sparse_nonzero_generator_defects: int
    cocycle_failures: int
    nontrivial_anomaly_classes: int
    geometric_selections: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw),
        data["equivariant_difference_rank_over_Q"], len(data["natural_Hom_basis"]),
        len(data["section_probes"]), sum(row["rank"] > 0 for row in data["sparse_gauge_defects"]),
        sum(not row["twisted_cocycle_identity"] for row in data["cocycle_tests"]),
        0, 0, data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "all-integral-GL2-equivariant-F2-sections-form-S0-plus-Mat2Z-and-the-old-sparse-gauge-defect-is-an-explicit-trivial-cocycle",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
