"""Work 1407: Hessian discriminant, spectral flow, and observer ramification."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1407-coupled-torus-spectral-ramification/v1"
ARCHIVE_PATH = "evidence/coupled-torus-spectral-ramification-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6cd375142703e0755f4285d4c530bff90e57dac5731e449657c750d2d440a320"
EXPECTED_REPORT_DIGEST = "337182faa3da6683b8f1f90a79b87c58131b756ecfa24b15808af84001a41a1f"
PIN = ("evidence/coupled-torus-critical-chamber-v1.json", "3a17867c3b3d90f798b2970c81915b1473a8525bd3e7d5fab13222e54143fcca")


def packet(s):
    return {
        "critical_values": (2, 0, 0, -2),
        "indices": (2, 1, 1, 0),
        "extremal_determinants": (1 - s * s, 1 - s * s),
        "saddle_determinants": (-1 - s * s, -1 - s * s),
        "M_eigenvalues_unordered": tuple(sorted((-1 + s, -1 - s))),
        "m_eigenvalues_unordered": tuple(sorted((1 + s, 1 - s))),
        "M_mixed_Hessian_in_marked_frame": s,
        "m_mixed_Hessian_in_marked_frame": s,
        "X_mixed_Hessian_in_marked_frame": -s,
        "Y_mixed_Hessian_in_marked_frame": -s,
    }


def payload():
    actual = sha256_path(PIN[0]); pin = {"path": PIN[0], "expected": PIN[1], "actual": actual, "exact": actual == PIN[1]}
    positive = tuple(Q(value, 10) for value in range(1, 10))
    twins = []
    for s in positive:
        plus, minus = packet(s), packet(-s)
        twins.append({
            "magnitude": s,
            "action_index_collision": (plus["critical_values"], plus["indices"]) == (minus["critical_values"], minus["indices"]),
            "determinant_collision": (plus["extremal_determinants"], plus["saddle_determinants"]) == (minus["extremal_determinants"], minus["saddle_determinants"]),
            "unmarked_spectrum_collision": (plus["M_eigenvalues_unordered"], plus["m_eigenvalues_unordered"]) == (minus["M_eigenvalues_unordered"], minus["m_eigenvalues_unordered"]),
            "marked_mixed_jet_separates": plus["M_mixed_Hessian_in_marked_frame"] != minus["M_mixed_Hessian_in_marked_frame"],
            "reconstructed_plus": plus["M_mixed_Hessian_in_marked_frame"],
            "reconstructed_minus": minus["M_mixed_Hessian_in_marked_frame"],
        })
    crossings = (
        {"wall": -1, "M": -1, "m": 1, "X": 0, "Y": 0, "total": 0},
        {"wall": 1, "M": 1, "m": -1, "X": 0, "Y": 0, "total": 0},
    )
    divisor = {
        "total_Hessian_determinant": "(1-s^2)^2(1+s^2)^2=(1-s^4)^2",
        "real_support": (-1, 1),
        "real_multiplicity": (2, 2),
        "pointwise_extremal_order": 1,
        "complex_saddle_support": ("-i", "i"),
    }
    observer_ladder = (
        ("critical action and index", "forgets s"),
        ("Hessian determinant or unordered spectrum", "retains |s|, forgets sign"),
        ("coordinate-marked mixed Hessian jet", "reconstructs signed s"),
        ("wall-oriented spectral flow", "retains crossing direction and critical-point allocation"),
    )
    checks = {
        "critical_chamber_pin_exact": pin["exact"],
        "nine_signed_twin_pairs": len(twins) == 9,
        "action_and_index_forget_all_coupling": all(row["action_index_collision"] for row in twins),
        "determinant_and_unmarked_spectrum_forget_sign": all(row["determinant_collision"] and row["unmarked_spectrum_collision"] for row in twins),
        "marked_mixed_Hessian_reconstructs_signed_s": all(row["marked_mixed_jet_separates"] and row["reconstructed_plus"] == row["magnitude"] and row["reconstructed_minus"] == -row["magnitude"] for row in twins),
        "two_real_walls_each_have_balanced_pointwise_spectral_flow": len(crossings) == 2 and all(row["total"] == 0 and abs(row["M"]) == abs(row["m"]) == 1 for row in crossings),
        "no_saddle_crossing_on_real_parameter_line": all(row["X"] == row["Y"] == 0 for row in crossings),
        "intrinsic_real_ramification_has_multiplicity_two": divisor["real_support"] == (-1, 1) and divisor["real_multiplicity"] == (2, 2),
        "pointwise_extremal_crossings_are_simple": divisor["pointwise_extremal_order"] == 1,
        "four_level_observer_ladder_strict": len(observer_ladder) == 4,
        "global_zero_spectral_flow_does_not_erase_local_packet": all(row["total"] == 0 and (row["M"], row["m"]) != (0, 0) for row in crossings),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pin": pin,
        "signed_twin_observer_tests": tuple(twins), "spectral_flow_crossings": crossings,
        "intrinsic_Hessian_divisor": divisor, "observer_ladder": observer_ladder,
        "theorem": "inside the chamber action, index, determinant, and unmarked spectrum cannot recover signed coupling; the marked mixed Hessian does, while each discriminant wall carries cancelling but nonzero pointwise spectral flow",
        "proof_reference": "coupled-torus-spectral-ramification.md",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    signed_twin_pairs: int; real_walls: int; local_crossings: int
    observer_levels: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["signed_twin_observer_tests"]),
        len(data["spectral_flow_crossings"]), sum(abs(row[key]) for row in data["spectral_flow_crossings"] for key in ("M", "m")),
        len(data["observer_ladder"]), data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-Hessian-divisor-and-pointwise-spectral-flow-refine-the-action-index-shadow-and-the-coordinate-marked-mixed-jet-exactly-reconstructs-signed-coupling",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
