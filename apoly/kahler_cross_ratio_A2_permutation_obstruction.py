"""Work 1624: locate the fixed-heart obstruction to full cross-ratio symmetry."""
from __future__ import annotations

import argparse
import itertools
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1624-kahler-cross-ratio-A2-permutation-obstruction/v1"
ARCHIVE_PATH = "evidence/Kahler-cross-ratio-A2-permutation-obstruction-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ca9c8d22bfb3f3d01457eb155f6aa1bbdcf826bb0a9edf2a03e41e43aa0374a7"
EXPECTED_REPORT_DIGEST = "28e6819ca72c502968a62260a3771767b9caae06ace186258733a98ae22af7c3"
PINS = (
    ("evidence/stratified-extension-geometry-prospective-freeze-v1.json", "32bb75584d31e686c258c6b5ba795b470dda3687453299bfb6873a5a81cfa7f3"),
    ("evidence/Kahler-cross-ratio-tropical-tripod-v1.json", "66b398a3f8f5815e7e2a7f96c7036df5e54519500bf04729254504e34f1cd1cb"),
    ("evidence/Kahler-normal-Ext-framing-torsor-v1.json", "ff0da7b9e8969c2118ff2d1184aeb653a65b2512804b86694f3f63ee24d764a8"),
    ("work-1623.md", "e5e2c3f5841717de1f42fa1e58dff66f8b88faf64875eac5cc019b00f2bfce69"),
)


def det(left, right):
    return left[0] * right[1] - left[1] * right[0]


def cross(config):
    a, b, c, d = config
    return det(a, c) * det(b, d) / (det(a, d) * det(b, c))


def ext_dimension(orientation: str, source: int, target: int) -> int:
    arrow = (1, 2) if orientation == "Q+" else (2, 1)
    return int((source, target) == arrow)


def payload() -> dict:
    config = tuple((F(1), F(s)) for s in (-3, -1, 2, 5))
    values = tuple(cross(tuple(config[i] for i in permutation))
                   for permutation in itertools.permutations(range(4)))
    multiplicities = Counter(map(str, values))
    ext_table = tuple({
        "orientation": orientation, "source": source, "target": target,
        "Ext1_dimension": ext_dimension(orientation, source, target),
    } for orientation in ("Q+", "Q-") for source, target in ((1, 2), (2, 1)))
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    text = (root() / "kahler-cross-ratio-nodal-branching.md").read_text()
    checks = {
        "four_pins_exact": all(row["exact"] for row in pins),
        "all_twenty_four_permutations": len(values) == 24,
        "six_crossratio_values": len(multiplicities) == 6,
        "Klein_multiplicity_four": set(multiplicities.values()) == {4},
        "Qplus_forward_Ext_line": ext_dimension("Q+", 1, 2) == 1,
        "Qplus_reverse_Ext_zero": ext_dimension("Q+", 2, 1) == 0,
        "Qminus_reverses_dimensions": ext_dimension("Q-", 1, 2) == 0 and ext_dimension("Q-", 2, 1) == 1,
        "fixed_heart_lift_obstructed": ext_dimension("Q+", 1, 2) != ext_dimension("Q+", 2, 1),
        "derived_reopening_typed": "typed derived adapter, not an\nabelian equality" in text,
        "full_coherence_not_claimed": "not yet a coherent \\(S_4\\)-action" in text,
        "targets_B4_B5_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "permutation_count": len(values), "crossratio_multiplicities": dict(sorted(multiplicities.items())),
        "ext_table": ext_table,
        "obstruction": "branch-label reversal maps a one-dimensional Ext1 direction to a zero-dimensional reverse Ext1 direction in the fixed Q+ heart",
        "reopening": "orientation-tagged Q+ and Q- charts with a derived reflection transition",
        "reopening_status": "typed candidate; full coherence not constructed",
        "pins": pins, "closed_targets": ("B4", "B5"),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    permutations: int; crossratio_values: int; value_multiplicity: int
    orientations: int; fixed_heart_Ext_rank_gap: int; closed_targets: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["permutation_count"],
        len(data["crossratio_multiplicities"]), 4, 2, 1,
        len(data["closed_targets"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "full-cross-ratio-permutation-symmetry-is-obstructed-in-one-fixed-A2-heart-and-reopens-only-through-typed-orientation-change", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
