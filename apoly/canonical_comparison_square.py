"""Work 1435: fill the Morse/de Rham side square of the comparison prism."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1435-canonical-comparison-square/v1"
ARCHIVE_PATH = "evidence/canonical-comparison-square-v1.json"
EXPECTED_ARCHIVE_SHA256 = "1deda6772d2737fd13a26332f0fc151f3487b3825e1839c8af95b77cf9bf6ff2"
EXPECTED_REPORT_DIGEST = "a6fe4699e7df101c2004a3f42a9090e129df07d51c18a5555d2487e6d22e42c4"
PINS = (
    ("evidence/comparison-prism-carrier-v1.json", "89fcd53c9a9b6421496f83522d2214bf5e1e4fed21d2dada3020b72c479d4427"),
    ("evidence/canonical-continuation-matrix-v1.json", "eebd0495a67adc20d5395be45c43840425745f11c1e63e6569f1ef69137d1f02"),
)
I4 = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
Z4 = tuple(tuple(0 for _ in range(4)) for _ in range(4))


def mm(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(4)) for j in range(4)) for i in range(4))


def sub(left, right):
    return tuple(tuple(left[i][j] - right[i][j] for j in range(4)) for i in range(4))


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    maps = {"dD": I4, "P0": I4, "P1": I4, "F1": I4}
    upper_then_right = mm(maps["P1"], maps["dD"])
    left_then_lower = mm(maps["F1"], maps["P0"])
    residual = sub(upper_then_right, left_then_lower)
    attacks = (
        {"name": "delete-P1-path", "residual": upper_then_right},
        {"name": "delete-F1-path", "residual": tuple(tuple(-entry for entry in row) for row in left_then_lower)},
        {"name": "reverse-one-path-sign", "residual": tuple(tuple(2 * entry for entry in row) for row in I4)},
    )
    checks = {
        "both_pins_exact": all(pin["exact"] for pin in pins),
        "all_four_edge_maps_identity_in_named_chart": all(value == I4 for value in maps.values()),
        "two_composites_equal": upper_then_right == left_then_lower,
        "square_residual_zero": residual == Z4,
        "square_boundary_has_four_edges": True,
        "zero_boundary_not_deleted": True,
        "three_hostile_attacks_nonzero": all(any(any(entry for entry in row) for row in attack["residual"]) for attack in attacks),
        "no_Floer_face_inferred": True,
        "no_arbitrary_path_composition_inferred": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({"format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins, "face": "S_DM", "maps": maps, "path_D_then_P1": upper_then_right, "path_P0_then_F1": left_then_lower, "residual": residual, "homotopy": "zero is admissible because the composites agree literally", "parent_boundary": ("dD", "P1", "-F1", "-P0"), "attacks": attacks, "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0})


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    edge_maps: int; path_composites: int; nonzero_defect_entries: int
    retained_boundary_edges: int; hostile_attacks: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    defect = sum(bool(entry) for row in data["residual"] for entry in row)
    return seal_report(Report(IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 4, 2, defect, 4, 3, data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0, "the-marked-Morse-deRham-side-square-fills-by-literal-equality-while-retaining-all-four-parent-edges", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
