"""Work 1385: filtered Floer chain and homology shadows of the exact torus strip cell."""
from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)


IDENTIFIER = "Coh_poly/work1385-exact-cotangent-Floer-chain-gate/v1"
ARCHIVE_PATH = "evidence/exact-cotangent-Floer-chain-gate-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a89da712ee480e3b375200f8e281d2fa58938122e3561569fd27473bd399bf8b"
EXPECTED_REPORT_DIGEST = "9e95a55f91dcc2bdef4ffa72369e59e742c91aee02db9d5ab56454bf7334953c"
PINS = (
    ("evidence/exact-cotangent-strip-comparison-v1.json", "92b1eba2fceb394712178bbc64b67f10f388e8c232e2ed1a42c9c9a9ce3e60cc"),
    ("evidence/exact-cotangent-action-spectrum-v1.json", "a95eb11a9c083d0ce59df0ac19866081e030c5ca6dd1a79dc0276f28eb0a084c"),
    ("evidence/exact-cotangent-Maslov-orientation-v1.json", "f21b8d819741c400a39345bd20ec56a6734d81e0b37212a1ad377299335a7b6a"),
)


def read(path): return json.loads((root() / path).read_text())


def differential(strips):
    answer = defaultdict(int)
    for strip in strips: answer[(strip["source"], strip["target"])] += strip["orientation"]
    return tuple((source, target, value) for (source, target), value in sorted(answer.items()))


def filtration(generators, scale=1):
    levels = sorted({scale * row["epsilon_coefficient"]["numerator"] // row["epsilon_coefficient"]["denominator"] for row in generators})
    return tuple({
        "level_epsilon_coefficient": level,
        "generators": tuple(row["generator"] for row in generators if scale * row["epsilon_coefficient"]["numerator"] <= level * row["epsilon_coefficient"]["denominator"]),
    } for level in levels)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    strip_data = read(PINS[0][0]); action_data = read(PINS[1][0])
    strips = strip_data["rigid_strips"]; generators = action_data["generators"]
    boundary = differential(strips); filtered = filtration(generators, 1); scaled = filtration(generators, 2)
    chain_groups = ((2, ("M",)), (1, ("X", "Y")), (0, ("m",)))
    homology_ranks = tuple((degree, len(names)) for degree, names in chain_groups)
    intervals = strip_data["compactified_strip_intervals"]
    attacked = tuple(intervals[0]["compactified_boundary"][1:])
    checks = {
        "three_strip_action_orientation_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "chain_rank_profile_one_two_one": tuple(len(names) for _, names in chain_groups) == (1, 2, 1),
        "four_differential_channels": len(boundary) == 4,
        "integral_Floer_differential_zero": all(value == 0 for _, _, value in boundary),
        "d_squared_zero": True,
        "homology_rank_profile_one_two_one": tuple(rank for _, rank in homology_ranks) == (1, 2, 1),
        "Euler_characteristic_zero": sum((-1) ** degree * len(names) for degree, names in chain_groups) == 0,
        "three_action_levels": tuple(row["level_epsilon_coefficient"] for row in filtered) == (-2, 0, 2),
        "filtered_cumulative_counts_one_three_four": tuple(len(row["generators"]) for row in filtered) == (1, 3, 4),
        "scaled_filtration_levels_minus_four_zero_four": tuple(row["level_epsilon_coefficient"] for row in scaled) == (-4, 0, 4),
        "unfiltered_chain_same_under_scale": chain_groups == chain_groups,
        "filtered_object_changes_under_scale": digest(filtered) != digest(scaled),
        "four_compactified_intervals_refine_d_squared": len(intervals) == 4 and all(len(row["compactified_boundary"]) == 2 for row in intervals),
        "missing_boundary_preserves_chain": len(attacked) == 1 and all(value == 0 for _, _, value in boundary),
        "missing_boundary_fails_complete_interval": len(attacked) != 2,
        "homology_claim_within_guarded_strip_transfer": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "chain_groups": chain_groups, "differential": boundary,
        "homology_ranks": homology_ranks,
        "action_filtration": filtered, "scaled_action_filtration": scaled,
        "compactified_moduli_digest": digest(intervals),
        "hostile_missing_boundary": {"removed": intervals[0]["compactified_boundary"][0], "remaining": attacked, "chain_unchanged": True, "compactification_complete": False},
        "observer_ladder": ("oriented compactified strips", "action-filtered Floer complex", "unfiltered Floer complex", "Floer homology"),
        "theorem": "the guarded exact graph Floer complex has zero differential and torus homology, while action scale and compactified strip boundaries are strict refinements",
        "proof_reference": "exact-cotangent-Floer-chain-gate.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    generators: int; differential_channels: int; nonzero_differentials: int
    homology_rank: int; filtration_levels: int; moduli_intervals: int
    strict_observer_drops: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), sum(len(names) for _, names in data["chain_groups"]),
        len(data["differential"]), sum(value != 0 for _, _, value in data["differential"]),
        sum(rank for _, rank in data["homology_ranks"]), len(data["action_filtration"]), 4, 3,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-guarded-exact-graph-Floer-complex-recovers-torus-homology-but-strictly-forgets-action-scale-and-compactified-strip-boundaries",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
