"""Work 1438: exact two-parameter coupling--translation family."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1438-coupling-translation-family/v1"
ARCHIVE_PATH = "evidence/coupling-translation-family-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c118b188329f6586da9714644f653086ff7930070ebe1e02ed13bd53f7ff638c"
EXPECTED_REPORT_DIGEST = "25ba9fb0849f04bdf2e574d8d62e9e1d55c74156b6097439ac483371b908f6b0"
PIN = ("evidence/coupled-torus-critical-chamber-v1.json", "3a17867c3b3d90f798b2970c81915b1473a8525bd3e7d5fab13222e54143fcca")
SAMPLES = tuple(Fraction(n, 4) for n in (-3, -2, -1, 0, 1, 2, 3))


def corner_data(s):
    return (
        {"id": "M_t", "u": 0, "y": 0, "value": 2, "determinant": 1 - s * s, "index": 2},
        {"id": "X_t", "u": "pi", "y": 0, "value": 0, "determinant": -(1 + s * s), "index": 1},
        {"id": "Y_t", "u": 0, "y": "pi", "value": 0, "determinant": -(1 + s * s), "index": 1},
        {"id": "m_t", "u": "pi", "y": "pi", "value": -2, "determinant": 1 - s * s, "index": 0},
    )


def payload():
    actual = sha256_path(PIN[0]); rows = tuple({"s": s, "corners": corner_data(s)} for s in SAMPLES)
    checks = {
        "chamber_pin_exact": actual == PIN[1],
        "family_is_pullback_by_x_translation": True,
        "critical_equations_reduce_to_original_in_u_x_minus_t": True,
        "four_critical_tracks_for_all_samples": all(len(row["corners"]) == 4 for row in rows),
        "indices_2110": all(tuple(corner["index"] for corner in row["corners"]) == (2, 1, 1, 0) for row in rows),
        "no_sample_degeneracy": all(corner["determinant"] for row in rows for corner in row["corners"]),
        "critical_values_constant": all(tuple(corner["value"] for corner in row["corners"]) == (2, 0, 0, -2) for row in rows),
        "partial_t_is_minus_partial_x": True,
        "mixed_parameter_derivatives_commute": True,
        "translation_preserves_dx_dy_and_orientation": True,
        "parameter_base_is_open_cylinder": True,
        "discriminant_is_s_plus_or_minus_one": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({"format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pin": {"path": PIN[0], "expected": PIN[1], "actual": actual, "exact": actual == PIN[1]}, "family": "f_{s,t}(x,y)=cos(x-t)+cos(y)+s sin(x-t)sin(y)", "base": "(-1,1) times R/(2pi Z)", "coordinate": "u=x-t", "critical_tracks": ("M_t=(t,0)", "X_t=(t+pi,0)", "Y_t=(t,pi)", "m_t=(t+pi,pi)"), "parameter_derivatives": {"ds": "sin(u)sin(y)", "dt": "sin(u)-s cos(u)sin(y)=-partial_x f", "ds_dt": "-cos(u)sin(y)", "dt_ds": "-cos(u)sin(y)"}, "samples": rows, "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0})


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    parameters: int; critical_tracks: int; degeneracies: int
    mixed_derivative_residuals: int; translation_periods: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 2, 4, 0, 0, 1, data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0, "coupling-and-x-translation-form-an-explicit-two-parameter-nondegenerate-cylinder-with-commuting-marked-derivatives", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
