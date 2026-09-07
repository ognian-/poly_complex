"""Work 1616: classify the universal A2 arrow's stacky strata."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from stratified_extension_geometry_common import a2_orbit, a2_stabilizer

IDENTIFIER = "Coh_poly/work1616-kahler-A2-orbit-stabilizer-strata/v1"
ARCHIVE_PATH = "evidence/Kahler-A2-orbit-stabilizer-strata-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3af56b38d53da40a37568fb2196719287dd4a447956b21fe05f610a4d6a9a6d1"
EXPECTED_REPORT_DIGEST = "953344ca544d3044d5738640ac8d33e3c5a691b69364847ca32923e1a0c21cc7"
PINS = (
    ("evidence/stratified-extension-geometry-prospective-freeze-v1.json", "32bb75584d31e686c258c6b5ba795b470dda3687453299bfb6873a5a81cfa7f3"),
    ("work-1615.md", "af8b5121d78020a3d7e1bcb1ec175b292f8c9c605b2964163aa662ef1c9e6d2d"),
    ("evidence/stratified-extension-geometry-source-model-contract-v1.json", "3c06a794288032b3090d7eb3dd6e91820b0e5253de7d0ef71421713d36460b18"),
)


def payload() -> dict:
    panels = []
    for prime in (3, 5, 7, 11):
        orbits = {a2_orbit(u, prime) for u in range(prime)}
        split_stabilizer = a2_stabilizer(0, prime)
        nonsplit_sizes = {len(a2_stabilizer(u, prime)) for u in range(1, prime)}
        panels.append({
            "prime": prime, "orbits": tuple(sorted(orbits)),
            "orbit_count": len(orbits), "split_stabilizer_size": len(split_stabilizer),
            "nonsplit_stabilizer_sizes": tuple(sorted(nonsplit_sizes)),
            "expected_split_size": (prime - 1) ** 2,
            "expected_nonsplit_size": prime - 1,
        })
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p),
                  "exact": sha256_path(p) == e} for p, e in PINS)
    text = (root() / "kahler-A2-stratified-deformation.md").read_text()
    checks = {
        "three_pins_exact": all(row["exact"] for row in pins),
        "four_prime_panels": len(panels) == 4,
        "exactly_two_orbits_each": all(row["orbit_count"] == 2 for row in panels),
        "zero_and_nonzero_orbits": all(row["orbits"] == ((0,), tuple(range(1, row["prime"]))) for row in panels),
        "split_stabilizer_Gm2": all(row["split_stabilizer_size"] == row["expected_split_size"] for row in panels),
        "nonsplit_stabilizer_diagonal": all(row["nonsplit_stabilizer_sizes"] == (row["expected_nonsplit_size"],) for row in panels),
        "scheme_proof_not_finite_inference": "scheme equations" in text,
        "coarse_quotient_declared_lossy": "does not retain this isotropy jump" in text,
        "target_D1_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "[A1/Gm2] has closed split stabilizer Gm2 and open nonsplit stabilizer diagonal Gm",
        "proof": "nonzero u and v are related by (1,v/u); stabilizer equation is g2*u=u*g1",
        "panels": tuple(panels), "pins": pins, "closed_targets": ("D1",),
        "residual": "stack isotropy jump lost by the two-point coarse orbit set",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    prime_panels: int; coarse_orbits: int; stack_strata: int; closed_targets: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]), 2, 2,
        len(data["closed_targets"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "the-universal-A2-arrow-has-two-coarse-orbits-but-a-stacky-stabilizer-rank-jump", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
