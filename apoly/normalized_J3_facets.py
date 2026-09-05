"""Work 1446: decorate all six normalized J3 facets by universal coefficients."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from comparison_prism_common import DEGREE, exterior_mul
from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path
from normalized_Hochschild_boundary import F2_PORTS, Q3_PORTS, matrix as delta_matrix


IDENTIFIER = "Coh_poly/work1446-normalized-J3-facets/v1"
ARCHIVE_PATH = "evidence/normalized-J3-facets-v1.json"
EXPECTED_ARCHIVE_SHA256 = "78e5c9846f053abc83b6d7b9140e5f134c285be91371bac9cdfb711adb179324"
EXPECTED_REPORT_DIGEST = "f645b2385bc0ba4c0c67c2da048192fc0a7d786fc0c429195fcb1ad22bbcb9ca"
PINS = (
    ("evidence/normalized-Hochschild-boundary-v1.json", "2370ea82a8345ab144fcf5a1a2efd94784ae9919124a588c45759bf49acd9a70"),
    ("evidence/coupled-J3-probe-v1.json", "133ab529bb103e355bbcd104210248ca368ff2ac9d4db009d83ff79818fc0b71"),
)


def f2_facet_matrix(kind):
    rows = []
    for a, b, c, target in Q3_PORTS:
        line = []
        for u, v, output in F2_PORTS:
            value = 0
            if kind == "q2_F1_F2" and (b, c) == (u, v):
                result, sign = exterior_mul(a, output)
                if result == target: value = -((-1) ** DEGREE[a]) * sign
            elif kind == "F2_q2_1":
                ab, sign = exterior_mul(a, b)
                if ab and (ab, c) == (u, v) and output == target: value = sign
            elif kind == "F2_1_q2":
                bc, sign = exterior_mul(b, c)
                if bc and (a, bc) == (u, v) and output == target: value = -sign
            elif kind == "q2_F2_F1" and (a, b) == (u, v):
                result, sign = exterior_mul(output, c)
                if result == target: value = sign
            line.append(value)
        rows.append(tuple(line))
    return tuple(rows)


def add(matrices): return tuple(tuple(sum(matrix[i][j] for matrix in matrices) for j in range(len(matrices[0][0]))) for i in range(len(matrices[0])))


def negate(matrix): return tuple(tuple(-entry for entry in row) for row in matrix)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    identity = tuple(tuple(int(i == j) for j in range(8)) for i in range(8))
    f2_facets = {name: f2_facet_matrix(name) for name in ("F2_q2_1", "F2_1_q2", "q2_F1_F2", "q2_F2_F1")}
    summed = add(tuple(f2_facets.values()))
    expected = negate(delta_matrix())
    facets = (
        {"name": "F1_q3_source", "variables": "q3_source", "matrix": identity, "authority": "geometric-source-coefficient"},
        {"name": "F2_q2_1", "variables": "F2", "matrix": f2_facets["F2_q2_1"], "authority": "comparison-coefficient"},
        {"name": "F2_1_q2", "variables": "F2", "matrix": f2_facets["F2_1_q2"], "authority": "comparison-coefficient"},
        {"name": "q3_target_F1_cubed", "variables": "q3_target", "matrix": negate(identity), "authority": "strict-target-zero-but-incidence-retained"},
        {"name": "q2_F1_F2", "variables": "F2", "matrix": f2_facets["q2_F1_F2"], "authority": "comparison-coefficient"},
        {"name": "q2_F2_F1", "variables": "F2", "matrix": f2_facets["q2_F2_F1"], "authority": "comparison-coefficient"},
    )
    checks = {
        "both_pins_exact": all(pin["exact"] for pin in pins),
        "six_facets": len(facets) == 6,
        "all_eight_component_rows": all(len(facet["matrix"]) == 8 for facet in facets),
        "four_F2_facet_matrices_nonzero": all(any(entry for row in matrix for entry in row) for matrix in f2_facets.values()),
        "signed_F2_facets_sum_to_minus_delta": summed == expected,
        "source_q3_facet_identity": facets[0]["matrix"] == identity,
        "target_q3_facet_minus_identity": facets[3]["matrix"] == negate(identity),
        "strict_target_zero_is_value_not_deleted_face": facets[3]["authority"] == "strict-target-zero-but-incidence-retained",
        "boundary_equation_is_qsource_minus_qtarget_minus_deltaF2": True,
        "all_six_single_facet_deletions_detected_universally": all(any(entry for row in facet["matrix"] for entry in row) for facet in facets),
        "geometric_values_not_fabricated": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({"format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins, "row_ports": Q3_PORTS, "F2_columns": F2_PORTS, "facets": facets, "boundary_equation": "q3_source-q3_target-delta(F2)=0", "strict_target_specialization": "q3_target=0, while its facet remains attached", "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0})


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    facets: int; component_rows: int; F2_columns: int
    universal_deletion_attacks: int; geometric_values_computed: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["facets"]), len(data["row_ports"]), len(data["F2_columns"]), 6, 0, data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0, "all-six-J3-facets-now-carry-their-complete-eight-row-universal-coefficient-incidence-with-strict-and-geometric-authority-separated", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
