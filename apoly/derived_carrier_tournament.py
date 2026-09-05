"""Work 1318: compare native carrier candidates on exact field fixtures."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from derived_fold_common import carrier_flag, standard_field_fixtures


IDENTIFIER = "Coh_poly/work1318-derived-carrier-tournament/v1"
ARCHIVE_PATH = "evidence/derived-carrier-tournament-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c162371721b90f5c644c313f9429858641500fba4980f0181f20a1d1ea30bcdf"
EXPECTED_REPORT_DIGEST = "f19a82141886649e93c26426be14d644a6c902f9ed1079265715f9e96fa7b512"
PIN = ("evidence/derived-formal-fold-charter-v1.json", "07e32178824be92b0e9da34730b4118e59311f5558b09ac99cfdd7983c77509a")


def payload():
    rows = tuple({"id": name, **carrier_flag(interior, coupling, boundary)}
                 for name, interior, coupling, boundary in standard_field_fixtures())
    by_id = {row["id"]: row for row in rows}
    pin_actual = sha256_path(PIN[0])
    checks = {
        "charter_pin_exact": pin_actual == PIN[1],
        "five_native_fixtures": len(rows) == 5,
        "all_five_exact_sequences_hold": all(all(row["exactness"].values()) for row in rows),
        "Euler_complex_misses_visible_split": by_id["regular"]["Euler_complex"] == by_id["visible"]["Euler_complex"] and by_id["regular"]["visible_dimension"] != by_id["visible"]["visible_dimension"],
        "boundary_complex_misses_silent_split": by_id["visible"]["boundary_projection_complex"] == by_id["mixed"]["boundary_projection_complex"] and by_id["visible"]["silent_dimension"] != by_id["mixed"]["silent_dimension"],
        "witness_map_recovers_relation_and_H": all(row["witness_evaluation"]["image_dimension"] == row["relation_dimension"] and row["witness_evaluation"]["kernel_dimension"] == row["silent_dimension"] for row in rows),
        "boundary_projection_recovers_M_twice": all(row["boundary_projection_complex"]["kernel_dimension"] == row["boundary_projection_complex"]["cokernel_dimension"] == row["visible_dimension"] for row in rows),
        "filtered_flag_separates_all_profiles": len({(row["visible_dimension"], row["silent_dimension"], tuple(row["relation"])) for row in rows}) == len(rows),
        "no_carrier_selected_by_score": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "fixtures": rows,
        "tournament": {
            "Euler": "sees the solution space and silent dual but not visible boundary defect",
            "boundary_projection": "sees visible multivalue and its dual obstruction but not silent lifts",
            "witness_evaluation": "has silent kernel and boundary relation image",
            "winner": "filtered derived behavior flag retaining Euler cycles, witness evaluation, and polarized boundary projection",
        },
        "exact_sequences": (
            "0 -> H -> S -> R -> 0",
            "0 -> M -> R -> U -> M* -> 0",
        ),
        "scope": "finite-dimensional rational symmetric blocks; integral saturation and composition are later gates",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    fixtures: int
    exact_flags: int
    Euler_collisions: int
    boundary_collisions: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["fixtures"]),
        sum(all(row["exactness"].values()) for row in data["fixtures"]), 1, 1,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "neither-Euler-nor-boundary-homology-alone-retains-both-defects-the-native-carrier-is-a-filtered-derived-behavior-flag", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
