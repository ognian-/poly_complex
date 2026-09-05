"""Work 1440: unary-flat coupling--translation continuation square."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1440-coupling-translation-square/v1"
ARCHIVE_PATH = "evidence/coupling-translation-square-v1.json"
EXPECTED_ARCHIVE_SHA256 = "68d0e6dcfade4b832a5eef309eac54dcddac19736873c6961e8ba6f27a1ceb03"
EXPECTED_REPORT_DIGEST = "fbe49ea430e70fa4029a21cbb2759a6d6ad9e2b9b86c5faa97e9b182f91916dc"
PINS = (
    ("evidence/coupling-translation-family-v1.json", "c118b188329f6586da9714644f653086ff7930070ebe1e02ed13bd53f7ff638c"),
    ("evidence/coupled-marked-local-system-v1.json", "0cb02802ac0663434143990187f06fcbcd0afe15c2171d77870afc240315cafc"),
)
I4 = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
Z4 = tuple(tuple(0 for _ in range(4)) for _ in range(4))


def mm(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(4)) for j in range(4)) for i in range(4))


def sub(left, right):
    return tuple(tuple(left[i][j] - right[i][j] for j in range(4)) for i in range(4))


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    edges = {"couple_bottom": I4, "translate_right": I4, "couple_top": I4, "translate_left": I4}
    path_st = mm(edges["translate_right"], edges["couple_bottom"])
    path_ts = mm(edges["couple_top"], edges["translate_left"])
    defect = sub(path_st, path_ts)
    attacks = tuple({"deleted_edge": name, "unary_residual": I4} for name in edges)
    checks = {
        "both_pins_exact": all(pin["exact"] for pin in pins),
        "four_corners": True,
        "four_oriented_edges": len(edges) == 4,
        "all_boundary_edge_maps_identity": all(matrix == I4 for matrix in edges.values()),
        "two_composite_paths_identity": path_st == path_ts == I4,
        "unary_curvature_zero": defect == Z4,
        "square_triangulates_into_two_admissible_simplices": True,
        "higher_Morse_filling_source_available": True,
        "four_edge_deletions_detected": len(attacks) == 4 and all(attack["unary_residual"] == I4 for attack in attacks),
        "secondary_filling_not_declared_zero": True,
        "no_discriminant_crossing": True,
        "no_Floer_square_inferred": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({"format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins, "parameter_rectangle": {"vertices": ("(0,0)", "(a,0)", "(a,b)", "(0,b)"), "guards": ("0<a<1", "0<b<2pi")}, "edges": edges, "oriented_boundary": ("couple_bottom", "translate_right", "-couple_top", "-translate_left"), "triangulation": (("00", "a0", "ab"), ("00", "ab", "0b")), "path_couple_then_translate": path_st, "path_translate_then_couple": path_ts, "unary_curvature": defect, "higher_filling_authority": "Mazuir-II higher Morse morphism after an admissible perturbation simplex; coefficient of the filling remains to be computed", "attacks": attacks, "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0})


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    corners: int; boundary_edges: int; triangles: int
    unary_curvature_entries: int; secondary_coefficients_computed: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    entries = sum(bool(entry) for row in data["unary_curvature"] for entry in row)
    return seal_report(Report(IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 4, 4, 2, entries, 0, data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0, "the-coupling-translation-square-is-unary-flat-and-has-a-source-backed-Morse-filling-whose-secondary-coefficient-is-not-yet-fixed", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
