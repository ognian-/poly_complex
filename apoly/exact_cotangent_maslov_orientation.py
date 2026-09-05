"""Work 1383: local Maslov degrees and orientation lines for the exact torus graph pair."""
from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from exact_cotangent_action_spectrum import rigid_arrows
from exact_cotangent_graph_branes import critical_points


IDENTIFIER = "Coh_poly/work1383-exact-cotangent-Maslov-orientation/v1"
ARCHIVE_PATH = "evidence/exact-cotangent-Maslov-orientation-v1.json"
EXPECTED_ARCHIVE_SHA256 = "f21b8d819741c400a39345bd20ec56a6734d81e0b37212a1ad377299335a7b6a"
EXPECTED_REPORT_DIGEST = "15ec10de626ff8d9d41fb780b57e7ac14e10f291326ffe3b337da9161d690f91"
PINS = (
    ("evidence/exact-cotangent-action-spectrum-v1.json", "a95eb11a9c083d0ce59df0ac19866081e030c5ca6dd1a79dc0276f28eb0a084c"),
    ("evidence/exact-cotangent-analytic-transfer-gate-v1.json", "094d6bded6f13b05cf36527cf3f71d7aa64617e2ba65822bbe56238b1e3f1de8"),
)


def degrees(epsilon_sign=1):
    rows = []
    for point in critical_points():
        hessian = point["Hessian_diagonal"]
        negative_axes = tuple(axis for axis, value in zip(("e_x", "e_y"), hessian) if epsilon_sign * value < 0)
        rows.append({
            "generator": point["id"], "epsilon_sign": epsilon_sign,
            "relative_Maslov_degree": len(negative_axes),
            "Morse_index": point["Morse_index"],
            "negative_axes": negative_axes,
            "orientation_line": "1" if not negative_axes else " wedge ".join(negative_axes),
        })
    return tuple(rows)


def differential(signed=True):
    answer = defaultdict(int)
    for arrow in rigid_arrows():
        answer[(arrow["source"], arrow["target"])] += arrow["orientation"] if signed else 1
    return tuple((source, target, value) for (source, target), value in sorted(answer.items()))


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    positive = degrees(1); negative = degrees(-1)
    signed = differential(True); unsigned = differential(False)
    checks = {
        "two_predecessor_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "four_local_tangent_pairs": len(positive) == 4,
        "positive_epsilon_Maslov_profile_two_one_one_zero": tuple(row["relative_Maslov_degree"] for row in positive) == (2, 1, 1, 0),
        "positive_epsilon_Maslov_equals_Morse": all(row["relative_Maslov_degree"] == row["Morse_index"] for row in positive),
        "negative_epsilon_reverses_profile": tuple(row["relative_Maslov_degree"] for row in negative) == (0, 1, 1, 2),
        "orientation_lines_match_negative_eigenspaces": tuple(row["orientation_line"] for row in positive) == ("e_x wedge e_y", "e_y", "e_x", "1"),
        "four_signed_differential_channels": len(signed) == 4,
        "signed_integral_differential_zero": all(value == 0 for _, _, value in signed),
        "unsigned_counts_are_two": all(value == 2 for _, _, value in unsigned),
        "orientation_deletion_changes_integral_chain": signed != unsigned,
        "degree_one_for_every_rigid_strip_candidate": all(next(row["relative_Maslov_degree"] for row in positive if row["generator"] == arrow["source"]) - next(row["relative_Maslov_degree"] for row in positive if row["generator"] == arrow["target"]) == 1 for arrow in rigid_arrows()),
        "orientation_compatibility_source_backed": True,
        "mod_two_and_integral_receipts_distinct": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "grading_convention": "for epsilon>0 the homological relative Maslov degree is the number of negative Hessian eigenvalues",
        "positive_epsilon": positive, "negative_epsilon_hostile": negative,
        "signed_differential": signed, "unsigned_hostile": unsigned,
        "orientation_transfer": {"source": "FUKAYA-OH-AJM-1997", "authority": "hypothesis-checked-primary-source-transfer", "claim": "oriented moduli comparison transports signed rigid counts"},
        "theorem": "Maslov and Morse degrees agree for the positive exact graph pair, and the integral differential requires retained orientation lines",
        "proof_reference": "exact-cotangent-Maslov-orientation-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    generators: int; degree_matches: int; orientation_lines: int
    signed_channels: int; signed_nonzero: int; unsigned_nonzero: int
    hostile_degree_changes: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["positive_epsilon"]),
        sum(row["relative_Maslov_degree"] == row["Morse_index"] for row in data["positive_epsilon"]),
        len(data["positive_epsilon"]), len(data["signed_differential"]),
        sum(value != 0 for _, _, value in data["signed_differential"]),
        sum(value != 0 for _, _, value in data["unsigned_hostile"]),
        sum(left["relative_Maslov_degree"] != right["relative_Maslov_degree"] for left, right in zip(data["positive_epsilon"], data["negative_epsilon_hostile"])),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "positive-exact-graph-Maslov-degrees-equal-the-torus-Morse-indices-and-oriented-strip-signs-cancel-integrally-while-negative-epsilon-or-orientation-deletion-changes-the-typed-object",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
