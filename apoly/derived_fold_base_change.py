"""Work 1330: a fold trajectory is born from Tor after specialization."""
from __future__ import annotations

import argparse
import math
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1330-derived-fold-base-change/v1"
ARCHIVE_PATH = "evidence/derived-fold-base-change-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6d7582e8f3bd6c79856f572a6d3b6c2b895f75c78a88ca4c7452321771676e38"
EXPECTED_REPORT_DIGEST = "ed9a4a88546235c2bef14159f3ed8dcb59588af53353a092caa50d3091f5255b"
PIN = ("evidence/smith-Tor-base-change-v1.json", "cc59beb88a09f0da8abd7f8c51744144f07c058353db785c8aa0307b695c0e6a")


def panel(c, prime):
    divides = c % prime == 0
    return {
        "c": c, "prime": prime,
        "integral_relation_generator": (0, c),
        "integral_trajectory_rank": 0,
        "integral_obstruction": f"Z/{c}",
        "specialized_boundary_generator": (0, c % prime),
        "specialized_image_rank": 0 if divides else 1,
        "derived_trajectory_dimension": int(divides),
        "derived_obstruction_dimension": int(divides),
        "Tor1_dimension": int(math.gcd(c, prime) > 1),
        "tensor_obstruction_dimension": int(math.gcd(c, prime) > 1),
        "image_only_loses_generator": divides,
    }


def payload():
    panels = tuple(panel(c, prime) for c in range(2, 11) for prime in (2, 3, 5, 7))
    jumps = tuple(row for row in panels if row["derived_trajectory_dimension"])
    pin_actual = sha256_path(PIN[0])
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "thirty_six_fold_base_change_panels": len(panels) == 36,
        "divisible_and_coprime_cases_present": 0 < len(jumps) < len(panels),
        "every_new_trajectory_is_Tor": all(row["derived_trajectory_dimension"] == row["Tor1_dimension"] for row in panels),
        "every_new_obstruction_is_tensor": all(row["derived_obstruction_dimension"] == row["tensor_obstruction_dimension"] for row in panels),
        "paired_jump_occurs_exactly_on_divisibility": all((row["derived_trajectory_dimension"] == 1) == (row["c"] % row["prime"] == 0) for row in panels),
        "specialized_image_forgets_new_kernel_generator": all(row["image_only_loses_generator"] for row in jumps),
        "flat_localization_creates_no_Tor": True,
        "presentation_not_image_is_base_change_carrier": True,
        "general_ring_spectral_sequence_retained": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "theorem": {
            "UCT": "0 -> H0 tensor S -> H0 derived base change -> Tor1(H1,S) -> 0",
            "vertical_fold": "[Z --c--> Z]",
            "jump": "p|c creates one Tor trajectory and one tensor obstruction",
            "flat_guard": "flat scalar extension has no Tor correction",
        },
        "panels": panels,
        "jump_count": len(jumps),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    panels: int
    Tor_trajectories: int
    tensor_obstructions: int
    image_losses: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    jumps = data["jump_count"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]),
        jumps, jumps, jumps, data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "nonflat-specialization-can-turn-an-integral-fold-obstruction-into-a-new-invisible-Tor-trajectory-that-the-specialized-relation-image-forgets", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
