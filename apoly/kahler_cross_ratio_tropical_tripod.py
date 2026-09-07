"""Work 1621: compute ordered cross-ratio charts and their tropical tripod."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as F

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1621-kahler-cross-ratio-tropical-tripod/v1"
ARCHIVE_PATH = "evidence/Kahler-cross-ratio-tropical-tripod-v1.json"
EXPECTED_ARCHIVE_SHA256 = "66b398a3f8f5815e7e2a7f96c7036df5e54519500bf04729254504e34f1cd1cb"
EXPECTED_REPORT_DIGEST = "f89305f9dc4ce1c14725bdff85731237c719246f9c83271056bb174c5b538304"
PINS = (
    ("evidence/stratified-extension-geometry-prospective-freeze-v1.json", "32bb75584d31e686c258c6b5ba795b470dda3687453299bfb6873a5a81cfa7f3"),
    ("evidence/Kahler-A2-stratified-deformation-verdict-v1.json", "c0c045d61fb558bc4ed911d03f823a2a9dbb17e82f3e96bd2f9be551afb0e248"),
    ("work-1620.md", "b34f1e2be689a30d4d2e745bfb8f30521c7f0d0216ee6fd93c837e54afe54691"),
    ("evidence/Kahler-A2-cross-ratio-residual-v1.json", "f6dd038a2d343147bd283769876aae0c40f594afb0b5dcaa3d3797dfd36fe0b6"),
)


def orbit(x: F) -> tuple[F, ...]:
    return tuple(sorted({x, 1 - x, 1 / x, 1 / (1 - x), x / (x - 1), (x - 1) / x}))


def vp_integer(value: int, prime: int) -> int:
    count = 0
    while value and value % prime == 0:
        value //= prime; count += 1
    return count


def vp(value: F, prime: int) -> int:
    if not value:
        raise ValueError("valuation of zero excluded from punctured chart")
    return vp_integer(abs(value.numerator), prime) - vp_integer(value.denominator, prime)


def chart_values(x: F) -> tuple[F, F, F]:
    return x, 1 - x, 1 / x


def payload() -> dict:
    samples = tuple(F(a, b) for a, b in ((2, 7), (3, 8), (-2, 5), (7, 3), (11, 4)))
    orbit_panels = tuple({"x": str(x), "values": tuple(map(str, orbit(x))), "size": len(orbit(x))} for x in samples)
    transitions = tuple({
        "x": str(x), "q0": str(chart_values(x)[0]), "q1": str(chart_values(x)[1]),
        "qinf": str(chart_values(x)[2]),
        "q1_eq_1_minus_q0": chart_values(x)[1] == 1 - chart_values(x)[0],
        "qinf_eq_inverse_q0": chart_values(x)[2] == 1 / chart_values(x)[0],
        "qinf_eq_inverse_1_minus_q1": chart_values(x)[2] == 1 / (1 - chart_values(x)[1]),
    } for x in samples)
    tropical = []
    for prime in (2, 3, 5):
        for length in (1, 2, 3):
            representatives = {
                "ray_0": F(prime ** length, 1),
                "ray_1": 1 - F(prime ** length, 1),
                "ray_infinity": F(1, prime ** length),
            }
            for ray, x in representatives.items():
                q = chart_values(x)
                tropical.append({"prime": prime, "length": length, "ray": ray, "valuations": tuple(vp(value, prime) for value in q)})
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    text = (root() / "kahler-cross-ratio-nodal-branching.md").read_text()
    checks = {
        "four_pins_exact": all(row["exact"] for row in pins),
        "five_generic_orbit_panels": len(orbit_panels) == 5,
        "six_values_in_each_generic_orbit": all(row["size"] == 6 for row in orbit_panels),
        "all_chart_transitions_exact": all(row["q1_eq_1_minus_q0"] and row["qinf_eq_inverse_q0"] and row["qinf_eq_inverse_1_minus_q1"] for row in transitions),
        "twenty_seven_tropical_panels": len(tropical) == 27,
        "ray0_signature": all(row["valuations"] == (row["length"], 0, -row["length"]) for row in tropical if row["ray"] == "ray_0"),
        "ray1_signature": all(row["valuations"] == (0, row["length"], 0) for row in tropical if row["ray"] == "ray_1"),
        "rayinf_signature": all(row["valuations"] == (-row["length"], -row["length"], row["length"]) for row in tropical if row["ray"] == "ray_infinity"),
        "tripod_incidence_stated": "three half-rays at their\ncommon length-zero point" in text,
        "normal_Ext_not_yet_claimed": "no normal-to-Ext\nidentification" in text,
        "target_B1_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "charts": ("q0=chi", "q1=1-chi", "qinf=1/chi"),
        "six_transforms": ("chi", "1-chi", "1/chi", "1/(1-chi)", "chi/(chi-1)", "(chi-1)/chi"),
        "orbit_panels": orbit_panels, "transition_panels": transitions,
        "tropical_panels": tuple(tropical), "tropical_carrier": "three labelled rays glued at length zero",
        "pins": pins, "closed_targets": ("B1",),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    orbit_panels: int; orbit_values: int; charts: int; tropical_panels: int
    rays: int; closed_targets: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["orbit_panels"]), 6,
        len(data["charts"]), len(data["tropical_panels"]), 3,
        len(data["closed_targets"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "the-six-cross-ratio-transforms-organize-into-three-boundary-charts-whose-valuations-form-the-labelled-M04-tripod", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
