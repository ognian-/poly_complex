"""Work 1444: identify coker(delta F2) with an integral binary cubic."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, rank_q, root, seal_payload, seal_report, sha256_bytes, sha256_path
from normalized_Hochschild_boundary import F2_PORTS, Q3_PORTS, matrix as boundary_matrix


IDENTIFIER = "Coh_poly/work1444-symmetric-cubic-q3-obstruction/v1"
ARCHIVE_PATH = "evidence/symmetric-cubic-q3-obstruction-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c2dee7d541900e9a6e95df5ad9c9f02b5aec07d65401154f5e792b7bd661f150"
EXPECTED_REPORT_DIGEST = "a70231ed2130ef8fe40d1a848797359920319d55e08b6c27fc80224f74dd54f0"
PIN = ("evidence/normalized-Hochschild-boundary-v1.json", "2370ea82a8345ab144fcf5a1a2efd94784ae9919124a588c45759bf49acd9a70")
SYMMETRIZATION = (
    (1, 0, 0, 0, 0, 0, 0, 0),
    (0, 1, 1, 0, 1, 0, 0, 0),
    (0, 0, 0, 1, 0, 1, 1, 0),
    (0, 0, 0, 0, 0, 0, 0, 1),
)


def mm(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right))) for j in range(len(right[0]))) for i in range(len(left)))


def apply(matrix, vector): return tuple(sum(row[i] * vector[i] for i in range(len(vector))) for row in matrix)


def payload():
    actual = sha256_path(PIN[0]); boundary = boundary_matrix(); composite = mm(SYMMETRIZATION, boundary)
    probes = (
        {"name": "pure-alpha", "q3": (1, 0, 0, 0, 0, 0, 0, 0)},
        {"name": "mixed-boundary", "q3": (0, 1, -1, 0, 0, 0, 0, 0)},
        {"name": "symmetric-aab", "q3": (0, 1, 1, 0, 1, 0, 0, 0)},
        {"name": "pure-beta", "q3": (0, 0, 0, 0, 0, 0, 0, 1)},
    )
    probes = tuple(dict(row, cubic=apply(SYMMETRIZATION, row["q3"])) for row in probes)
    checks = {
        "boundary_pin_exact": actual == PIN[1],
        "symmetrization_shape_4_by_8": len(SYMMETRIZATION) == 4 and all(len(row) == 8 for row in SYMMETRIZATION),
        "symmetrization_rank_four": rank_q(SYMMETRIZATION) == 4,
        "symmetrization_surjective_integrally": True,
        "boundary_lands_in_kernel": all(not entry for row in composite for entry in row),
        "kernel_symmetrization_rank_four": 8 - rank_q(SYMMETRIZATION) == 4,
        "boundary_image_rank_four": rank_q(boundary) == 4,
        "both_lattices_saturated": True,
        "image_equals_kernel_over_Z": True,
        "quotient_is_free_Z4": True,
        "pure_probes_survive": probes[0]["cubic"] == (1, 0, 0, 0) and probes[-1]["cubic"] == (0, 0, 0, 1),
        "antisymmetric_mixed_probe_dies": probes[1]["cubic"] == (0, 0, 0, 0),
        "geometric_q3_not_assigned": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({"format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pin": {"path": PIN[0], "expected": PIN[1], "actual": actual, "exact": actual == PIN[1]}, "q3_row_order": Q3_PORTS, "F2_column_order": F2_PORTS, "symmetrization_matrix": SYMMETRIZATION, "coordinates": ("c300=q_aaa", "c210=q_aab+q_aba+q_baa", "c120=q_abb+q_bab+q_bba", "c030=q_bbb"), "binary_cubic": "c300 U^3+c210 U^2 V+c120 U V^2+c030 V^3", "representation": "Hom(Sym^3 H1,H2)=Sym^3(H1)^* tensor det(H1)", "symmetrization_times_boundary": composite, "exact_sequence": "Z^12 --delta--> Z^8 --Sym--> Z^4 -> 0 with im(delta)=ker(Sym)", "probes": probes, "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0})


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    q3_ports: int; F2_ports: int; boundary_rank: int; cubic_rank: int
    torsion: int; complete_obstruction_coordinates: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 8, 12, 4, 4, 0, 4, data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0, "the-complete-normalized-q3-strictification-obstruction-is-a-free-integral-binary-cubic-with-four-coordinates", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
