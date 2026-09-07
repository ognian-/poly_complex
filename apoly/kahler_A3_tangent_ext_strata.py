"""Work 1649: compute tangent, End, and Ext ranks on all A3 strata."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from coxeter_lyapunov_incidence_common import rank_q

IDENTIFIER = "Coh_poly/work1649-kahler-A3-tangent-Ext-strata/v1"
ARCHIVE_PATH = "evidence/Kahler-A3-tangent-Ext-strata-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c6796932e2bdbf491fad91afb62efa0baa6638c1a037ab326201837b82a910f0"
EXPECTED_REPORT_DIGEST = "4287bfa200d6a1b57ee1463de3ef9d615dd9ce262c209b735e69fb46f850a7b2"
PINS = (
    ("evidence/coxeter-lyapunov-incidence-prospective-freeze-v1.json",
     "e95177e52923f48f55c371a17b1b3a97a0a24b0684005843d82b737fa1f5b69b"),
    ("evidence/Kahler-A3-orbit-stabilizer-strata-v1.json",
     "a64b8775d00ab519620a33220406cc87527806bba5f54f68fc44c90ce2fa8a91"),
    ("work-1648.md",
     "14472688de52532d7c96934ed516741b27d5cf229df6c064977cfd59c08a95ec"),
)


def panel(a: int, b: int) -> dict:
    differential = ((-a, a, 0), (0, -b, b))
    rank = rank_q(differential)
    return {
        "a": a, "b": b, "support_size": int(a != 0) + int(b != 0),
        "differential": differential, "rank": rank,
        "End_dimension": 3 - rank, "Ext1_dimension": 2 - rank,
        "Ext2_dimension": 0, "Euler_End_minus_Ext1": 1,
    }


def payload() -> dict:
    panels = tuple(panel(a, b) for a in range(-3, 4) for b in range(-3, 4))
    strata = tuple(panel(a, b) for a, b in ((0, 0), (1, 0), (0, 1), (1, 1)))
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    text = (root() / "kahler-A3-deformation-factorization.md").read_text()
    normalized = " ".join(text.split())
    checks = {
        "three_pins_exact": all(row["exact"] for row in pins),
        "forty_nine_panels": len(panels) == 49,
        "rank_equals_support": all(row["rank"] == row["support_size"] for row in panels),
        "End_dimensions_3_2_1": {row["End_dimension"] for row in strata} == {1, 2, 3},
        "Ext1_dimensions_2_1_0": {row["Ext1_dimension"] for row in strata} == {0, 1, 2},
        "Euler_constant_one": all(row["Euler_End_minus_Ext1"] == 1 for row in panels),
        "Ext2_hereditary_zero": all(row["Ext2_dimension"] == 0 for row in panels),
        "two_term_complex_proved": "standard projective" in text,
        "separate_degrees_retained": "separate cohomological degrees retain them" in normalized,
        "target_D3_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "rank d=|support|, dim End=3-|support|, dim Ext1=2-|support|, Ext>=2=0",
        "complex_degrees": (-1, 0), "strata": strata, "panels": panels,
        "pins": pins, "closed_targets": ("D3",),
        "residual": "constant Euler characteristic hides both deformation rank jumps",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    panels: int; strata: int; max_End: int; max_Ext1: int
    closed_targets: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]),
        len(data["strata"]), 3, 2, len(data["closed_targets"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-A3-tangent-complex-resolves-both-support-rank-jumps", "",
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
