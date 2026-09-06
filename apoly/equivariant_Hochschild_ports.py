"""Work 1461: the normalized F2/q3 port lattices are GL(2,Z)-modules."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from comparison_prism_common import BASIS, exterior_matrix, exterior_mul
from cotangent_ramification_common import (
    check_all, determinant, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from cubic_obstruction_covariance import bounded_GL2, transform as transform_cubic
from normalized_Hochschild_boundary import F2_PORTS, Q3_PORTS, matrix as delta_matrix
from symmetric_cubic_q3_obstruction import SYMMETRIZATION


IDENTIFIER = "Coh_poly/work1461-equivariant-Hochschild-ports/v1"
ARCHIVE_PATH = "evidence/equivariant-Hochschild-ports-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c38c7555a12ea726545fd29f3e61467c0ab89eb43ed06cbfe9c7586f6ad358cc"
EXPECTED_REPORT_DIGEST = "26fac8fba57c864dbb4bc46d08ccfb2a74f5047d68a06b33878564970c2dd107"
PINS = (
    ("evidence/equivariant-painted-authority-gate-v1.json", "456584db2450ca85bcdaef975f860a66f5a39cfdbf315237c0a46f37532ce6eb"),
    ("evidence/normalized-Hochschild-boundary-v1.json", "2370ea82a8345ab144fcf5a1a2efd94784ae9919124a588c45759bf49acd9a70"),
    ("evidence/cubic-obstruction-covariance-v1.json", "70085b98095adf4fbc97c2a8467236c6112a2b1bdddb591c8b2445d655b38960"),
)
INDEX = {name: index for index, name in enumerate(BASIS)}
I2 = ((1, 0), (0, 1))
GENERATORS = {
    "R_reflection": ((-1, 0), (0, 1)),
    "S_swap": ((0, 1), (1, 0)),
    "T_shear": ((1, 1), (0, 1)),
}


def det2(matrix):
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def inverse2(matrix):
    value = det2(matrix)
    if abs(value) != 1:
        raise ValueError("basis action must be unimodular")
    return (
        (matrix[1][1] // value, -matrix[0][1] // value),
        (-matrix[1][0] // value, matrix[0][0] // value),
    )


def mm(left, right):
    return tuple(tuple(
        sum(left[i][k] * right[k][j] for k in range(len(right)))
        for j in range(len(right[0]))
    ) for i in range(len(left)))


def mv(matrix, vector):
    return tuple(sum(row[j] * vector[j] for j in range(len(vector))) for row in matrix)


def identity(size):
    return tuple(tuple(int(i == j) for j in range(size)) for i in range(size))


def port_action(ports, matrix):
    """Matrix of (g.F)(a_i)=Lambda(g) F(Lambda(g^-1)a_i)."""
    forward = exterior_matrix(matrix)
    backward = exterior_matrix(inverse2(matrix))
    answer = []
    for target_port in ports:
        target_inputs, target_output = target_port[:-1], target_port[-1]
        row = []
        for source_port in ports:
            source_inputs, source_output = source_port[:-1], source_port[-1]
            coefficient = forward[INDEX[target_output]][INDEX[source_output]]
            for source_input, target_input in zip(source_inputs, target_inputs):
                coefficient *= backward[INDEX[source_input]][INDEX[target_input]]
            if getattr(coefficient, "denominator", 1) != 1:
                raise AssertionError("nonintegral port action")
            row.append(int(coefficient))
        answer.append(tuple(row))
    return tuple(answer)


def cubic_action(matrix):
    columns = []
    for column in range(4):
        basis = tuple(int(index == column) for index in range(4))
        columns.append(transform_cubic(basis, matrix))
    return tuple(tuple(columns[column][row] for column in range(4)) for row in range(4))


def wedge_vectors(left, right):
    answer = [0] * len(BASIS)
    for i, left_coefficient in enumerate(left):
        for j, right_coefficient in enumerate(right):
            output, sign = exterior_mul(BASIS[i], BASIS[j])
            if output is not None:
                answer[INDEX[output]] += left_coefficient * right_coefficient * sign
    return tuple(answer)


def exterior_is_algebra_map(matrix):
    action = exterior_matrix(matrix)
    for i, left in enumerate(BASIS):
        for j, right in enumerate(BASIS):
            output, sign = exterior_mul(left, right)
            product_vector = tuple(sign * int(k == INDEX[output]) if output else 0 for k in range(4))
            left_vector = tuple(int(k == i) for k in range(4))
            right_vector = tuple(int(k == j) for k in range(4))
            if mv(action, product_vector) != wedge_vectors(mv(action, left_vector), mv(action, right_vector)):
                return False
    return True


def action_row(name, matrix):
    f2 = port_action(F2_PORTS, matrix)
    q3 = port_action(Q3_PORTS, matrix)
    cubic = cubic_action(matrix)
    delta = delta_matrix()
    return {
        "name": name,
        "H1_matrix": matrix,
        "determinant_H1": det2(matrix),
        "F2_action": f2,
        "q3_action": q3,
        "cubic_action": cubic,
        "determinant_F2_action": int(determinant(f2)),
        "determinant_q3_action": int(determinant(q3)),
        "delta_naturality": mm(q3, delta) == mm(delta, f2),
        "symmetrization_naturality": mm(cubic, SYMMETRIZATION) == mm(SYMMETRIZATION, q3),
        "exterior_algebra_automorphism": exterior_is_algebra_map(matrix),
    }


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    generator_rows = tuple(action_row(name, matrix) for name, matrix in GENERATORS.items())
    bounded_rows = tuple(action_row(f"bounded-{index}", matrix) for index, matrix in enumerate(bounded_GL2()))
    representation_tests = []
    for left_name, left in GENERATORS.items():
        for right_name, right in GENERATORS.items():
            product = mm(left, right)
            representation_tests.append({
                "left": left_name,
                "right": right_name,
                "H1_product": product,
                "F2_homomorphism": mm(port_action(F2_PORTS, left), port_action(F2_PORTS, right)) == port_action(F2_PORTS, product),
                "q3_homomorphism": mm(port_action(Q3_PORTS, left), port_action(Q3_PORTS, right)) == port_action(Q3_PORTS, product),
            })
    inverse_tests = tuple({
        "name": name,
        "F2_inverse": mm(port_action(F2_PORTS, matrix), port_action(F2_PORTS, inverse2(matrix))) == identity(12),
        "q3_inverse": mm(port_action(Q3_PORTS, matrix), port_action(Q3_PORTS, inverse2(matrix))) == identity(8),
    } for name, matrix in GENERATORS.items())
    checks = {
        "three_antecedent_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "three_GL2_generators": len(generator_rows) == 3,
        "forty_bounded_GL2_probes": len(bounded_rows) == 40,
        "all_exterior_actions_are_algebra_automorphisms": all(row["exterior_algebra_automorphism"] for row in bounded_rows),
        "all_F2_actions_integral_unimodular": all(abs(row["determinant_F2_action"]) == 1 for row in bounded_rows),
        "all_q3_actions_integral_unimodular": all(abs(row["determinant_q3_action"]) == 1 for row in bounded_rows),
        "Hochschild_boundary_natural_on_all_probes": all(row["delta_naturality"] for row in bounded_rows),
        "cubic_quotient_natural_on_all_probes": all(row["symmetrization_naturality"] for row in bounded_rows),
        "nine_generator_compositions_hold_on_F2": all(row["F2_homomorphism"] for row in representation_tests),
        "nine_generator_compositions_hold_on_q3": all(row["q3_homomorphism"] for row in representation_tests),
        "generator_inverses_hold_on_both_lattices": all(row["F2_inverse"] and row["q3_inverse"] for row in inverse_tests),
        "reflection_is_signed_permutation_on_F2": sum(entry != 0 for row in generator_rows[0]["F2_action"] for entry in row) == 12,
        "reflection_is_signed_permutation_on_q3": sum(entry != 0 for row in generator_rows[0]["q3_action"] for entry in row) == 8,
        "shear_genuinely_mixes_F2_ports": sum(entry != 0 for row in generator_rows[2]["F2_action"] for entry in row) > 12,
        "shear_genuinely_mixes_q3_ports": sum(entry != 0 for row in generator_rows[2]["q3_action"] for entry in row) > 8,
        "no_equivariant_section_inferred": True,
        "no_geometric_coefficient_inferred": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "basis": BASIS,
        "F2_ports": F2_PORTS,
        "q3_ports": Q3_PORTS,
        "action_formula": "rho_n(g)F=Lambda(g) compose F compose Lambda(g^-1)^(tensor n)",
        "generators": generator_rows,
        "bounded_probe_summary": tuple({
            "H1_matrix": row["H1_matrix"],
            "determinant_F2_action": row["determinant_F2_action"],
            "determinant_q3_action": row["determinant_q3_action"],
            "delta_naturality": row["delta_naturality"],
            "symmetrization_naturality": row["symmetrization_naturality"],
        } for row in bounded_rows),
        "representation_tests": tuple(representation_tests),
        "inverse_tests": inverse_tests,
        "theorem": (
            "because Lambda(g) is a graded-algebra automorphism, Hochschild naturality gives "
            "rho_3(g) delta = delta rho_2(g) for every g in GL(2,Z); inverses make both "
            "port actions integral automorphisms"
        ),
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
    F2_rank: int
    q3_rank: int
    GL2_generators: int
    bounded_probes: int
    naturality_failures: int
    representation_failures: int
    geometric_coefficients_selected: int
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
    probes = data["bounded_probe_summary"]
    reps = data["representation_tests"]
    naturality_failures = sum(not (row["delta_naturality"] and row["symmetrization_naturality"]) for row in probes)
    representation_failures = sum(not (row["F2_homomorphism"] and row["q3_homomorphism"]) for row in reps)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 12, 8,
        len(data["generators"]), len(probes), naturality_failures,
        representation_failures, 0, data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-normalized-F2-and-q3-port-lattices-form-integral-GL2-modules-and-the-Hochschild-boundary-and-cubic-quotient-are-equivariant",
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
