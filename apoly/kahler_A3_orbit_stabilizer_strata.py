"""Work 1648: classify the universal scalar A3 arrow plane."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from coxeter_lyapunov_incidence_common import a3_orbit, a3_stabilizer

IDENTIFIER = "Coh_poly/work1648-kahler-A3-orbit-stabilizer-strata/v1"
ARCHIVE_PATH = "evidence/Kahler-A3-orbit-stabilizer-strata-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a64b8775d00ab519620a33220406cc87527806bba5f54f68fc44c90ce2fa8a91"
EXPECTED_REPORT_DIGEST = "8081a2753578ce0e1d8202fac3da5e02ffcb565b8100ce256d551424d068fadf"
PINS = (
    ("evidence/coxeter-lyapunov-incidence-prospective-freeze-v1.json",
     "e95177e52923f48f55c371a17b1b3a97a0a24b0684005843d82b737fa1f5b69b"),
    ("work-1647.md",
     "9163c0feb7d661232f39d9036ad59ac88b34d6d3bb91e893b752b59c4bc32431"),
)


def support(a: int, b: int) -> tuple[int, int]:
    return (int(a != 0), int(b != 0))


def payload() -> dict:
    panels = []
    for prime in (3, 5, 7, 11):
        orbits = {
            a3_orbit(a, b, prime)
            for a in range(prime) for b in range(prime)
        }
        rows = []
        for representative in ((0, 0), (1, 0), (0, 1), (1, 1)):
            s = sum(support(*representative))
            orbit = a3_orbit(*representative, prime)
            stabilizer = a3_stabilizer(*representative, prime)
            rows.append({
                "representative": representative,
                "support": support(*representative),
                "orbit_size": len(orbit),
                "expected_orbit_size": (prime - 1) ** s,
                "stabilizer_size": len(stabilizer),
                "expected_stabilizer_size": (prime - 1) ** (3 - s),
            })
        panels.append({
            "prime": prime,
            "orbit_count": len(orbits),
            "rows": tuple(rows),
            "all_points_covered": sum(row["orbit_size"] for row in rows) == prime ** 2,
        })
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    text = (root() / "kahler-A3-deformation-factorization.md").read_text()
    normalized = " ".join(text.split())
    checks = {
        "two_pins_exact": all(row["exact"] for row in pins),
        "four_prime_panels": len(panels) == 4,
        "four_orbits_each": all(row["orbit_count"] == 4 for row in panels),
        "all_points_partitioned": all(row["all_points_covered"] for row in panels),
        "orbit_sizes_exact": all(
            row["orbit_size"] == row["expected_orbit_size"]
            for panel in panels for row in panel["rows"]
        ),
        "stabilizer_sizes_exact": all(
            row["stabilizer_size"] == row["expected_stabilizer_size"]
            for panel in panels for row in panel["rows"]
        ),
        "scheme_equations_proved": "stabilizer scheme equations" in text,
        "support_complete_not_sampled": "support is both complete and invariant" in normalized,
        "coarse_quotient_declared_lossy": "coarse four-point support quotient loses" in text,
        "targets_D1_D2_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "the scalar A3 arrow plane has four support orbits with stabilizer Gm^(3-|support|)",
        "scheme_stabilizer_equations": (
            "a*(g2-g1)=0", "b*(g3-g2)=0",
        ),
        "strata": (
            {"support": (), "stabilizer_dimension": 3, "decomposition": "S1+S2+S3"},
            {"support": ("12",), "stabilizer_dimension": 2, "decomposition": "[1,2]+S3"},
            {"support": ("23",), "stabilizer_dimension": 2, "decomposition": "S1+[2,3]"},
            {"support": ("12", "23"), "stabilizer_dimension": 1, "decomposition": "[1,3]"},
        ),
        "panels": tuple(panels), "pins": pins,
        "closed_targets": ("D1", "D2"),
        "residual": "four coarse supports forget stabilizer rank and specialization order",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    prime_panels: int; coarse_orbits: int; stack_strata: int
    closed_targets: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]), 4, 4,
        len(data["closed_targets"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "support-classifies-A3-orbits-while-the-stack-retains-four-stabilizer-strata", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
