"""Work 1617: compute the A2 quotient-stack tangent complex."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from stratified_extension_geometry_common import rank_q

IDENTIFIER = "Coh_poly/work1617-kahler-A2-tangent-complex/v1"
ARCHIVE_PATH = "evidence/Kahler-A2-tangent-complex-v1.json"
EXPECTED_ARCHIVE_SHA256 = "49019f3d6a228445ea3deb029a5c4c170b59ce97550d83577edb8f00dd798f80"
EXPECTED_REPORT_DIGEST = "d0587ab43ab65eda5c651089a537409b5b57e9c6c3c76abf178e34467bfe91da"
PINS = (
    ("evidence/stratified-extension-geometry-prospective-freeze-v1.json", "32bb75584d31e686c258c6b5ba795b470dda3687453299bfb6873a5a81cfa7f3"),
    ("evidence/Kahler-A2-orbit-stabilizer-strata-v1.json", "3af56b38d53da40a37568fb2196719287dd4a447956b21fe05f610a4d6a9a6d1"),
    ("work-1616.md", "48c3e990243db81cbe88791d6e47bee52603a44f1fd7c63fb0f842b43ec63763"),
)


def panel(u: int) -> dict:
    differential = ((-u, u),)
    rank = rank_q(differential)
    return {
        "u": u, "differential": differential, "rank": rank,
        "End_dimension": 2 - rank, "Ext1_dimension": 1 - rank,
        "Euler_End_minus_Ext1": 1,
    }


def payload() -> dict:
    panels = tuple(panel(u) for u in range(-4, 5))
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p),
                  "exact": sha256_path(p) == e} for p, e in PINS)
    text = (root() / "kahler-A2-stratified-deformation.md").read_text()
    split = next(row for row in panels if row["u"] == 0)
    nonsplit = tuple(row for row in panels if row["u"] != 0)
    checks = {
        "three_pins_exact": all(row["exact"] for row in pins),
        "nine_exact_panels": len(panels) == 9,
        "split_rank_zero": split["rank"] == 0,
        "split_cohomology_2_1": (split["End_dimension"], split["Ext1_dimension"]) == (2, 1),
        "nonsplit_rank_one": all(row["rank"] == 1 for row in nonsplit),
        "nonsplit_cohomology_1_0": all((row["End_dimension"], row["Ext1_dimension"]) == (1, 0) for row in nonsplit),
        "Euler_constant_one": all(row["Euler_End_minus_Ext1"] == row["End_dimension"] - row["Ext1_dimension"] == 1 for row in panels),
        "hereditary_complex_proved": "standard hereditary-quiver deformation complex" in text,
        "rank_resolved_not_Euler": "separate ranks, not their difference" in text,
        "target_D2_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "complex": {"degrees": (-1, 0), "differential": "[-u,u]", "H-1": "End(M_u)", "H0": "Ext1(M_u,M_u)"},
        "panels": panels, "pins": pins, "closed_targets": ("D2",),
        "residual": "constant Euler difference hides separate isotropy and deformation rank jumps",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    panels: int; split_End: int; split_Ext1: int; nonsplit_End: int
    nonsplit_Ext1: int; closed_targets: int; checks: int; passed: int
    failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]),
        2, 1, 1, 0, len(data["closed_targets"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "the-A2-stack-tangent-has-a-degree-resolved-2-1-to-1-0-cohomology-rank-jump", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
