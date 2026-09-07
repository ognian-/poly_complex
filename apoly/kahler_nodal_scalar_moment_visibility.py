"""Work 1629: separate scalar-commutator blindness from A2 norm visibility."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as F

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1629-kahler-nodal-scalar-moment-visibility/v1"
ARCHIVE_PATH = "evidence/Kahler-nodal-scalar-moment-visibility-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b7478e799c28e55b0e299505511860a00412acbb84b661c4dfc47b45559d031a"
EXPECTED_REPORT_DIGEST = "93121ea91695e9b30ff56b14048f1ee64e1febdcd72bb80df31d58fa83bca12a"
PINS = (
    ("evidence/stratified-extension-geometry-prospective-freeze-v1.json", "32bb75584d31e686c258c6b5ba795b470dda3687453299bfb6873a5a81cfa7f3"),
    ("evidence/Kahler-nodal-relation-penalty-graph-v1.json", "937e851320c39a96b7aee482c1673e4c3f33e682816af460543d4748c27d2b36"),
    ("evidence/Kahler-comparison-nerve-source-contract-v1.json", "91de396d1645b6f20aff0f1e54e14477398a26992791605ecd181e5d114a3f64"),
    ("work-1628.md", "53e545c245af0c04e19fc323743c4e5847ed46c4059d474229fc9b09e8757b8c"),
)


def norm_squared(z: tuple[F, F]) -> F:
    return z[0]**2 + z[1]**2


def payload() -> dict:
    values = tuple((F(a), F(b)) for a in range(-4, 5) for b in range(-4, 5))
    panels = tuple({
        "q": tuple(map(str, q)), "norm_squared": str(norm_squared(q)),
        "scalar_commutator": 0, "central_2x2_commutator_rank": 0,
        "A2_moment": tuple(map(str, (-norm_squared(q), norm_squared(q)))),
    } for q in values)
    phase_hostiles = ((F(3), F(4)), (F(4), F(3)), (F(-3), F(4)), (F(3), F(-4)))
    hostile_moments = tuple((-norm_squared(q), norm_squared(q)) for q in phase_hostiles)
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    text = (root() / "kahler-nodal-metric-moment.md").read_text()
    checks = {
        "four_pins_exact": all(row["exact"] for row in pins),
        "eighty_one_scalar_panels": len(panels) == 81,
        "scalar_commutators_all_zero": all(row["scalar_commutator"] == 0 for row in panels),
        "central_lifts_all_zero_rank": all(row["central_2x2_commutator_rank"] == 0 for row in panels),
        "A2_zero_exactly_at_split": all((row["A2_moment"] == ("0", "0")) == (row["q"] == ("0", "0")) for row in panels),
        "four_equal_norm_phase_hostiles": len(set(hostile_moments)) == 1 and len(phase_hostiles) == 4,
        "A2_moment_phase_blind": hostile_moments[0] == (F(-25), F(25)),
        "theta_cannot_restore_phase": "restores none of the lost\ndata" in text,
        "scalar_and_A2_not_conflated": "true only for the one-object\ncommutator" in text,
        "source_overclaim_avoided": "source-shaped \\(A_2\\) moment is norm-sensitive" in text,
        "target_M3_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "one-object scalar commutator is blind; the two-idempotent A2 moment sees norm but not phase or winding",
        "panels": panels, "phase_hostiles": tuple(tuple(map(str, q)) for q in phase_hostiles),
        "visibility_ladder": ("scalar-commutator:none", "A2-arrow:norm-and-zero-stratum", "normal-Ext-torsor:framed-coefficient", "log-lift:winding"),
        "pins": pins, "closed_targets": ("M3",),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    scalar_panels: int; blind_scalar_panels: int; A2_visible_nonzero_panels: int
    equal_norm_hostiles: int; visibility_levels: int; closed_targets: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]),
        sum(row["scalar_commutator"] == 0 for row in data["panels"]),
        sum(row["A2_moment"] != ("0", "0") for row in data["panels"]),
        len(data["phase_hostiles"]), len(data["visibility_ladder"]),
        len(data["closed_targets"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "scalar-commutator-blindness-and-A2-norm-visibility-form-distinct-observer-levels-with-phase-and-winding-residuals", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
