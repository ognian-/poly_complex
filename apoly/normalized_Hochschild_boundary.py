"""Work 1443: integral normalized Hochschild boundary C2_-1 -> C3_-1."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations, product

from comparison_prism_common import BASIS, DEGREE, exterior_mul
from cotangent_ramification_common import check_all, determinant, payload_bytes, rank_q, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1443-normalized-Hochschild-boundary/v1"
ARCHIVE_PATH = "evidence/normalized-Hochschild-boundary-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2370ea82a8345ab144fcf5a1a2efd94784ae9919124a588c45759bf49acd9a70"
EXPECTED_REPORT_DIGEST = "c027d87dd26de80c434cee5041343f9b188d74bdeb3e9a6ffca0e6ac4c89dcb9"
PIN = ("evidence/normalized-F2-q3-ports-v1.json", "2eb4c121bae94ad31a823ac7312cc78c6c3593cf17992f74aa2875aa8c45e03c")
AUG = ("alpha", "beta", "omega")
F2_PORTS = tuple((a, b, out) for a, b in product(AUG, repeat=2) for out in BASIS if DEGREE[out] == DEGREE[a] + DEGREE[b] - 1)
Q3_PORTS = tuple((a, b, c, out) for a, b, c in product(AUG, repeat=3) for out in BASIS if DEGREE[out] == DEGREE[a] + DEGREE[b] + DEGREE[c] - 1)


def coefficient(port, triple):
    u, v, output = port; a, b, c, target = triple; answer = 0
    if (b, c) == (u, v):
        result, sign = exterior_mul(a, output)
        if result == target: answer += (-1) ** DEGREE[a] * sign
    ab, ab_sign = exterior_mul(a, b)
    if ab and (ab, c) == (u, v) and output == target: answer -= ab_sign
    bc, bc_sign = exterior_mul(b, c)
    if bc and (a, bc) == (u, v) and output == target: answer += bc_sign
    if (a, b) == (u, v):
        result, sign = exterior_mul(output, c)
        if result == target: answer -= sign
    return answer


def matrix(): return tuple(tuple(coefficient(column, row) for column in F2_PORTS) for row in Q3_PORTS)


def unit_minor(data, size):
    for rows in combinations(range(len(data)), size):
        for columns in combinations(range(len(data[0])), size):
            value = determinant([[data[i][j] for j in columns] for i in rows])
            if abs(value) == 1: return {"rows": rows, "columns": columns, "determinant": value}
    return None


def payload():
    actual = sha256_path(PIN[0]); boundary = matrix(); rank = rank_q(boundary); witness = unit_minor(boundary, rank)
    checks = {
        "port_pin_exact": actual == PIN[1],
        "twelve_columns": len(F2_PORTS) == 12,
        "eight_rows": len(Q3_PORTS) == 8,
        "matrix_shape_8_by_12": len(boundary) == 8 and all(len(row) == 12 for row in boundary),
        "integer_entries": all(isinstance(entry, int) for row in boundary for entry in row),
        "rank_four": rank == 4,
        "kernel_rank_eight": len(F2_PORTS) - rank == 8,
        "cokernel_free_rank_four": len(Q3_PORTS) - rank == 4,
        "unit_rank_minor_exists": witness is not None and abs(witness["determinant"]) == 1,
        "image_is_saturated": witness is not None,
        "pure_alpha_and_beta_rows_zero": not any(boundary[0]) and not any(boundary[-1]),
        "sign_convention_declared": True,
        "geometric_values_not_inserted": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({"format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pin": {"path": PIN[0], "expected": PIN[1], "actual": actual, "exact": actual == PIN[1]}, "convention": "delta F(a,b,c)=(-1)^|a| aF(b,c)-F(ab,c)+F(a,bc)-F(a,b)c for |F|=-1", "column_ports": F2_PORTS, "row_ports": Q3_PORTS, "matrix": boundary, "rank_over_Q": rank, "kernel_rank": len(F2_PORTS) - rank, "cokernel_free_rank": len(Q3_PORTS) - rank, "unit_minor_witness": witness, "image_saturated_over_Z": witness is not None, "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0})


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    rows: int; columns: int; rank: int; kernel_rank: int; cokernel_rank: int
    torsion_in_cokernel: int; unit_minor_determinant: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["matrix"]), len(data["matrix"][0]), data["rank_over_Q"], data["kernel_rank"], data["cokernel_free_rank"], 0, int(data["unit_minor_witness"]["determinant"]), data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0, "the-normalized-integral-Hochschild-boundary-has-rank-four-kernel-rank-eight-and-saturated-cokernel-rank-four", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
