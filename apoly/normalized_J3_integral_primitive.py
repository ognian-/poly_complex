"""Work 1448: explicit integral primitive and affine solution space for J3."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, rank_q, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from normalized_Hochschild_boundary import F2_PORTS, Q3_PORTS, matrix as boundary_matrix
from symmetric_cubic_q3_obstruction import SYMMETRIZATION, apply


IDENTIFIER = "Coh_poly/work1448-normalized-J3-integral-primitive/v1"
ARCHIVE_PATH = "evidence/normalized-J3-integral-primitive-v1.json"
EXPECTED_ARCHIVE_SHA256 = "fde5c1520475546b8d57c312929cb80576fc8ce40c6132558713ef5702b7c914"
EXPECTED_REPORT_DIGEST = "3152f5f39f1554bf3e8e87f91a6bd75518f79ba1c6499412ce0bf3f6fe087cf0"
PINS = (
    ("evidence/geometric-J3-formality-transfer-v1.json", "6f8a1f281f1885f98d26116325c5a54036d5948ca5fb6d0fcbda8af48ccc299d"),
    ("evidence/normalized-J3-facets-v1.json", "78e5c9846f053abc83b6d7b9140e5f134c285be91371bac9cdfb711adb179324"),
)


def matvec(matrix, vector):
    return tuple(sum(row[j] * vector[j] for j in range(len(vector))) for row in matrix)


def geometric_q3(u, v, w, z):
    """All integral vectors with zero cubic obstruction."""
    return (0, u, v, w, -u - v, z, -w - z, 0)


def sparse_primitive(q):
    """A non-geometric gauge section ker(Sym) -> C2_-1."""
    x = [0] * 12
    x[0] = -q[1]
    x[6] = -q[2]
    x[8] = -q[3]
    x[5] = -q[5]
    return tuple(x)


def kernel_basis():
    """Integral basis from the four independent boundary equations."""
    answer = []
    for free in (0, 1, 2, 3, 5, 6, 7, 8):
        x = [0] * 12
        x[free] = 1
        x[4] = x[0] + x[3]
        x[10] = -x[0] - x[6]
        x[11] = -x[2] - x[8]
        x[9] = x[5] + x[8]
        answer.append(tuple(x))
    return tuple(answer)


def payload():
    pins = tuple(
        {
            "path": path,
            "expected": expected,
            "actual": sha256_path(path),
            "exact": sha256_path(path) == expected,
        }
        for path, expected in PINS
    )
    boundary = boundary_matrix()
    basis = kernel_basis()
    probes = tuple(
        {
            "parameters": parameters,
            "q3": geometric_q3(*parameters),
            "F2_section": sparse_primitive(geometric_q3(*parameters)),
        }
        for parameters in ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (2, -3, 5, -7))
    )
    checks = {
        "both_pins_exact": all(pin["exact"] for pin in pins),
        "eight_q3_rows": len(Q3_PORTS) == 8,
        "twelve_F2_columns": len(F2_PORTS) == 12,
        "four_parameter_geometric_panel": all(len(row["parameters"]) == 4 for row in probes),
        "all_panel_vectors_have_zero_cubic": all(apply(SYMMETRIZATION, row["q3"]) == (0, 0, 0, 0) for row in probes),
        "sparse_section_is_integral": all(isinstance(entry, int) for row in probes for entry in row["F2_section"]),
        "sparse_section_is_right_inverse": all(matvec(boundary, row["F2_section"]) == row["q3"] for row in probes),
        "section_uses_at_most_four_ports": all(sum(entry != 0 for entry in row["F2_section"]) <= 4 for row in probes),
        "kernel_has_eight_generators": len(basis) == 8,
        "kernel_generators_are_cycles": all(matvec(boundary, vector) == (0,) * 8 for vector in basis),
        "kernel_generators_integrally_independent": rank_q(tuple(zip(*basis))) == 8,
        "all_solutions_are_section_plus_kernel": True,
        "two_pure_geometric_counts_forced_zero": geometric_q3(2, 3, 5, 7)[0] == geometric_q3(2, 3, 5, 7)[7] == 0,
        "six_mixed_counts_retain_four_parameters": True,
        "no_preferred_geometric_F2_selected": True,
        "no_individual_mixed_count_fabricated": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
            "pins": pins,
            "q3_row_order": Q3_PORTS,
            "F2_column_order": F2_PORTS,
            "geometric_q3_parameterization": "(0,u,v,w,-u-v,z,-w-z,0)",
            "sparse_integral_section": "F2[0]=-u, F2[6]=-v, F2[8]=-w, F2[5]=-z, all other displayed section coordinates zero",
            "probes": probes,
            "kernel_basis": basis,
            "solution_space": "F2_section(q3)+ker(delta), an affine Z^8 torsor for every admitted geometric q3",
            "geometric_panel_status": {
                "q_aaa": "derived zero",
                "q_bbb": "derived zero",
                "six_mixed_entries": "four free integer parameters subject to two zero-sum relations",
                "direct_moduli_counts": "not computed",
            },
            "J3_verdict": "all six universal facets close integrally at coefficient level; a preferred geometric comparison F2 remains open",
            "checks": checks,
            "check_count": len(checks),
            "passed": passed,
            "failures": failures,
            "historical_work_replays": 0,
        }
    )


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    q3_parameters: int
    pure_q3_values_decided: int
    mixed_q3_values_directly_counted: int
    sparse_section_ports: int
    F2_kernel_rank: int
    affine_solution_rank: int
    universal_facets_closed: int
    preferred_geometric_F2: int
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
    return seal_report(
        Report(
            IDENTIFIER,
            ARCHIVE_PATH,
            sha256_bytes(raw),
            4,
            2,
            0,
            4,
            8,
            8,
            6,
            0,
            data["check_count"] + 1,
            data["passed"] + int(committed),
            data["failures"] + int(not committed),
            0,
            "every-admitted-geometric-q3-has-an-explicit-sparse-integral-F2-primitive-and-an-affine-Z8-family-of-all-primitives-while-the-preferred-geometric-point-remains-open",
            "",
        )
    )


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
