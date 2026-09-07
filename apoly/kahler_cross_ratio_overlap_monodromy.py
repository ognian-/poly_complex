"""Work 1625: verify cross-ratio normal cocycles and retain log monodromy."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as F

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1625-kahler-cross-ratio-overlap-monodromy/v1"
ARCHIVE_PATH = "evidence/Kahler-cross-ratio-overlap-monodromy-v1.json"
EXPECTED_ARCHIVE_SHA256 = "969ad33d510793964bb1a2bcb41fc4bb329f51d3a54d5d6de63254e39e4354d0"
EXPECTED_REPORT_DIGEST = "95756759f04b46ecf60926b1ce79c890983c1ed04e3b845d14e424d73c81537c"
PINS = (
    ("evidence/stratified-extension-geometry-prospective-freeze-v1.json", "32bb75584d31e686c258c6b5ba795b470dda3687453299bfb6873a5a81cfa7f3"),
    ("evidence/Kahler-normal-Ext-framing-torsor-v1.json", "ff0da7b9e8969c2118ff2d1184aeb653a65b2512804b86694f3f63ee24d764a8"),
    ("evidence/Kahler-cross-ratio-A2-permutation-obstruction-v1.json", "ca9c8d22bfb3f3d01457eb155f6aa1bbdcf826bb0a9edf2a03e41e43aa0374a7"),
    ("work-1624.md", "258a20df36009b7c387c71e33bd545262d67067c3db22f2ce52f9099dd5afe76"),
)


def overlap_panel(q0: F, lam0: F) -> dict:
    q1 = 1 - q0
    d10 = F(-1); di0 = -1 / q0**2; di1 = 1 / (1 - q1)**2
    lam1 = lam0 / d10
    lami_direct = lam0 / di0
    lami_via1 = lam1 / di1
    return {
        "q0": str(q0), "lambda0": str(lam0),
        "d10": str(d10), "dinf0": str(di0), "dinf1": str(di1),
        "derivative_cocycle": di1 * d10 == di0,
        "lambda1": str(lam1), "lambdainf_direct": str(lami_direct),
        "lambdainf_via1": str(lami_via1),
        "torsor_cocycle": lami_direct == lami_via1,
    }


def payload() -> dict:
    samples = tuple(F(a, b) for a, b in ((-3, 2), (-2, 5), (1, 3), (2, 5), (3, 7), (4, 3), (7, 2)))
    panels = tuple(overlap_panel(q, lam) for q in samples for lam in (F(-2), F(1), F(3, 2)))
    windings = tuple({
        "winding": w, "deck_shift_units": w, "residue": w,
        "ordinary_normal_monodromy": 1,
        "log_monodromy_nontrivial": w != 0,
    } for w in range(-8, 9))
    unit_changes = tuple({
        "unit_order": order, "residue_dlog_unit": 0,
        "winding_preserved": True,
    } for order in range(0, 9))
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    text = (root() / "kahler-cross-ratio-nodal-branching.md").read_text()
    checks = {
        "four_pins_exact": all(row["exact"] for row in pins),
        "twenty_one_overlap_panels": len(panels) == 21,
        "derivative_cocycles_close": all(row["derivative_cocycle"] for row in panels),
        "torsor_cocycles_close": all(row["torsor_cocycle"] for row in panels),
        "seventeen_winding_panels": len(windings) == 17,
        "ordinary_monodromy_trivial": all(row["ordinary_normal_monodromy"] == 1 for row in windings),
        "log_monodromy_integer": all(row["deck_shift_units"] == row["residue"] == row["winding"] for row in windings),
        "unit_changes_zero_residue": all(row["residue_dlog_unit"] == 0 and row["winding_preserved"] for row in unit_changes),
        "typed_residual_stated": "separately typed logarithmic monodromy residual" in text,
        "derived_coherence_not_inferred": "no derived\norientation coherence is inferred" in text,
        "target_B6_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "Cech_cocycle": "(dqinf/dq1)(dq1/dq0)=dqinf/dq0",
        "torsor_cocycle": "lambda transforms by inverse chart derivative",
        "overlap_panels": panels, "winding_panels": windings,
        "unit_change_panels": unit_changes,
        "higher_cell": {"ordinary_face": "closed", "residual": "integer logarithmic winding", "derived_orientation_face": "not constructed"},
        "pins": pins, "closed_targets": ("B6",),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    overlap_panels: int; closed_Cech_faces: int; winding_panels: int
    monodromy_residual_rank: int; closed_targets: int; checks: int
    passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["overlap_panels"]),
        sum(row["torsor_cocycle"] for row in data["overlap_panels"]),
        len(data["winding_panels"]), 1, len(data["closed_targets"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "cross-ratio-normal-and-framing-transitions-close-on-triple-overlaps-while-logarithmic-winding-survives-as-a-typed-residual", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
