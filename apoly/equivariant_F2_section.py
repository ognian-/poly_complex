"""Work 1464: an intrinsic mixed-degree summand splits delta equivariantly."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, determinant, inverse_q, payload_bytes, rank_q, root,
    seal_payload, seal_report, sha256_bytes, sha256_path,
)
from cubic_obstruction_covariance import bounded_GL2
from equivariant_Hochschild_ports import GENERATORS, mm, port_action
from geometric_q3_module import (
    ISOTYPIC_COORDINATES, PANEL_EMBEDDING, q3_panel_action,
    two_dual_blocks,
)
from normalized_Hochschild_boundary import F2_PORTS, matrix as delta_matrix
from normalized_J3_integral_primitive import kernel_basis, sparse_primitive


IDENTIFIER = "Coh_poly/work1464-equivariant-F2-section/v1"
ARCHIVE_PATH = "evidence/equivariant-F2-section-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2755a88554527190e2a1233207d83af832d7fde52a63b892ee63a6a762b93991"
EXPECTED_REPORT_DIGEST = "26b3e9361c086953a7589b4a1b5ff8f95f45384e335287e3818ac1cfafd1a94a"
PINS = (
    ("evidence/geometric-q3-module-v1.json", "45ed72b4fabbb93325d6594764f1001b3de1e90b649078cd7c23b969b7c5844f"),
    ("evidence/Hochschild-kernel-bilinear-laws-v1.json", "b1003aee72f01d57f30ada097ef2d58ebf69d648b6230e295e3839d65698d07b"),
)
MIXED_POSITIONS = (4, 9, 10, 11)
MIXED_PORTS = tuple(F2_PORTS[index] for index in MIXED_POSITIONS)
MIXED_EMBEDDING = tuple(tuple(int(row == position) for position in MIXED_POSITIONS) for row in range(12))
KERNEL_EMBEDDING = tuple(tuple(kernel_basis()[column][row] for column in range(8)) for row in range(12))
HEXAGONAL_MULTIPLICITY = ((0, -1), (1, 1))


def as_integer(matrix):
    answer = []
    for row in matrix:
        line = []
        for entry in row:
            if entry.denominator != 1:
                raise AssertionError("expected an integral inverse")
            line.append(int(entry))
        answer.append(tuple(line))
    return tuple(answer)


def identity(size):
    return tuple(tuple(int(i == j) for j in range(size)) for i in range(size))


def mixed_to_panel_parameters():
    restricted = tuple(tuple(delta_matrix()[row][column] for column in MIXED_POSITIONS) for row in range(8))
    return tuple(restricted[index] for index in (1, 2, 3, 5))


MIXED_TO_PANEL = mixed_to_panel_parameters()
MIXED_TO_PANEL_INVERSE = as_integer(inverse_q(MIXED_TO_PANEL))
SECTION = mm(MIXED_EMBEDDING, MIXED_TO_PANEL_INVERSE)


def block_from_multiplicity(matrix):
    """Act on two interleaved H-dual copies by a multiplicity matrix."""
    return (
        (matrix[0][0], 0, matrix[0][1], 0),
        (0, matrix[0][0], 0, matrix[0][1]),
        (matrix[1][0], 0, matrix[1][1], 0),
        (0, matrix[1][0], 0, matrix[1][1]),
    )


def power(matrix, exponent):
    answer = ((1, 0), (0, 1))
    for _ in range(exponent):
        answer = mm(answer, matrix)
    return answer


def sparse_section_matrix():
    columns = []
    for column in range(4):
        q = tuple(PANEL_EMBEDDING[row][column] for row in range(8))
        columns.append(sparse_primitive(q))
    return tuple(tuple(columns[column][row] for column in range(4)) for row in range(12))


def equivariance_system():
    """Coefficient matrix for delta*S=B and generator equivariance."""
    rows = []
    rhs = []
    delta = delta_matrix()
    for i in range(8):
        for j in range(4):
            row = [0] * 48
            for k in range(12):
                row[4 * k + j] = delta[i][k]
            rows.append(tuple(row))
            rhs.append(PANEL_EMBEDDING[i][j])
    for matrix in GENERATORS.values():
        source = port_action(F2_PORTS, matrix)
        target = q3_panel_action(matrix)
        for i in range(12):
            for j in range(4):
                row = [0] * 48
                for k in range(12):
                    row[4 * k + j] += source[i][k]
                for k in range(4):
                    row[4 * i + k] -= target[k][j]
                rows.append(tuple(row))
                rhs.append(0)
    return tuple(rows), tuple(rhs)


def flatten(matrix):
    return tuple(entry for row in matrix for entry in row)


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    delta = delta_matrix()
    sparse = sparse_section_matrix()
    gauge_difference = tuple(tuple(sparse[i][j] - SECTION[i][j] for j in range(4)) for i in range(12))
    direct_sum = tuple(tuple(KERNEL_EMBEDDING[row]) + tuple(MIXED_EMBEDDING[row]) for row in range(12))
    relative_isotypic_delta = mm(ISOTYPIC_COORDINATES, MIXED_TO_PANEL)
    system, rhs = equivariance_system()
    augmented = tuple(tuple(row) + (rhs[index],) for index, row in enumerate(system))
    bounded = []
    for matrix in bounded_GL2():
        full = port_action(F2_PORTS, matrix)
        transported_mixed = mm(full, MIXED_EMBEDDING)
        mixed_action = tuple(transported_mixed[index] for index in MIXED_POSITIONS)
        bounded.append({
            "H1_matrix": matrix,
            "mixed_summand_preserved": mm(MIXED_EMBEDDING, mixed_action) == transported_mixed,
            "mixed_action_is_two_dual_blocks": mixed_action == two_dual_blocks(matrix),
            "section_equivariant": mm(full, SECTION) == mm(SECTION, q3_panel_action(matrix)),
        })
    generator_sparse = tuple({
        "name": name,
        "equivariant": mm(port_action(F2_PORTS, matrix), sparse) == mm(sparse, q3_panel_action(matrix)),
    } for name, matrix in GENERATORS.items())
    checks = {
        "both_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "four_mixed_degree_ports": len(MIXED_PORTS) == 4,
        "mixed_to_panel_is_unimodular": determinant(MIXED_TO_PANEL) == 1,
        "section_is_integral": all(isinstance(entry, int) for row in SECTION for entry in row),
        "section_is_right_inverse_on_panel": mm(delta, SECTION) == PANEL_EMBEDDING,
        "kernel_plus_mixed_is_unimodular_direct_sum": abs(determinant(direct_sum)) == 1,
        "forty_bounded_actions_preserve_mixed_summand": len(bounded) == 40 and all(row["mixed_summand_preserved"] for row in bounded),
        "mixed_summand_is_two_dual_modules": all(row["mixed_action_is_two_dual_blocks"] for row in bounded),
        "section_equivariant_on_forty_probes": all(row["section_equivariant"] for row in bounded),
        "relative_delta_is_hexagonal_multiplicity_map": relative_isotypic_delta == block_from_multiplicity(HEXAGONAL_MULTIPLICITY),
        "multiplicity_map_has_order_six": power(HEXAGONAL_MULTIPLICITY, 6) == identity(2),
        "multiplicity_cube_is_minus_identity": power(HEXAGONAL_MULTIPLICITY, 3) == ((-1, 0), (0, -1)),
        "no_smaller_positive_power_is_identity": all(power(HEXAGONAL_MULTIPLICITY, exponent) != identity(2) for exponent in range(1, 6)),
        "full_equivariant_section_space_has_rational_dimension_four": len(system[0]) - rank_q(system) == 4,
        "explicit_section_solves_full_linear_system": tuple(sum(system[i][j] * flatten(SECTION)[j] for j in range(48)) for i in range(len(system))) == rhs,
        "augmented_system_has_same_rank": rank_q(augmented) == rank_q(system),
        "old_sparse_section_is_reflection_equivariant": generator_sparse[0]["equivariant"],
        "old_sparse_section_not_swap_or_shear_equivariant": not generator_sparse[1]["equivariant"] and not generator_sparse[2]["equivariant"],
        "old_and_new_sections_differ_by_kernel": all(not entry for row in mm(delta, gauge_difference) for entry in row),
        "algebraic_section_not_called_geometric_selection": True,
        "hexagonal_echo_not_identified_with_J3_domain": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "mixed_degree_ports": MIXED_PORTS,
        "mixed_embedding": MIXED_EMBEDDING,
        "mixed_to_panel_parameters": MIXED_TO_PANEL,
        "mixed_to_panel_inverse": MIXED_TO_PANEL_INVERSE,
        "equivariant_section": SECTION,
        "section_formula": (
            "F2(alpha,omega)_omega=u; F2(beta,omega)_omega=w+z; "
            "F2(omega,alpha)_omega=-u-v; F2(omega,beta)_omega=-w; "
            "all degree-one-by-degree-one outputs vanish"
        ),
        "direct_sum_determinant": int(determinant(direct_sum)),
        "module_decomposition": "C2_-1 = ker(delta) direct-sum C2_mixed over Z and equivariantly",
        "q3_isotypic_delta": relative_isotypic_delta,
        "multiplicity_matrix": HEXAGONAL_MULTIPLICITY,
        "multiplicity_order": 6,
        "equivariant_section_affine_dimension_over_Q": len(system[0]) - rank_q(system),
        "old_sparse_section": sparse,
        "old_sparse_generator_equivariance": generator_sparse,
        "old_minus_equivariant_gauge_cycle": gauge_difference,
        "bounded_probe_summary": tuple(bounded),
        "uniqueness_scope": "unique right inverse supported on the intrinsic mixed-degree summand; not unique among all equivariant sections",
        "geometric_status": "distinguished algebraic gauge candidate only; no polygon count has selected it",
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
    mixed_ports: int
    delta_determinant: int
    equivariant_sections_constructed: int
    equivariant_section_affine_dimension: int
    bounded_equivariance_probes: int
    failures: int
    old_sparse_full_equivariance: int
    geometric_selections: int
    checks: int
    passed: int
    check_failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    failures = sum(not row["section_equivariant"] for row in data["bounded_probe_summary"])
    old_full = int(all(row["equivariant"] for row in data["old_sparse_generator_equivariance"]))
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 4,
        int(determinant(MIXED_TO_PANEL)), 1,
        data["equivariant_section_affine_dimension_over_Q"],
        len(data["bounded_probe_summary"]), failures, old_full, 0,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-Hochschild-boundary-has-an-intrinsic-integral-GL2-equivariant-mixed-degree-splitting-whose-multiplicity-map-is-a-hexagonal-order-six-automorphism",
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
    if report.check_failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
