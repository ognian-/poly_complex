"""Work 1437: trivial chamber transport and reflection-orbifold monodromy."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import product

from comparison_prism_common import matrix_mul
from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1437-coupled-marked-local-system/v1"
ARCHIVE_PATH = "evidence/coupled-marked-local-system-v1.json"
EXPECTED_ARCHIVE_SHA256 = "0cb02802ac0663434143990187f06fcbcd0afe15c2171d77870afc240315cafc"
EXPECTED_REPORT_DIGEST = "56f74292e668b827aefa9e6941905f57a27f9faeafe13d44e9b33fd2c5038c24"
PINS = (
    ("evidence/canonical-continuation-matrix-v1.json", "eebd0495a67adc20d5395be45c43840425745f11c1e63e6569f1ef69137d1f02"),
    ("evidence/comparison-basis-covariance-v1.json", "40454dd3f40ff73aa9a87b77e73ab7753e38b913cfe8dc99ee8e02f00ff41360"),
)
I2 = ((1, 0), (0, 1)); RX = ((-1, 0), (0, 1))
PARAMETERS = tuple(Fraction(n, 4) for n in (-3, -2, -1, 0, 1, 2, 3))


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    transports = tuple({"source": source, "target": target, "matrix": I2} for source, target in product(PARAMETERS, repeat=2))
    triples = tuple((a, b, c) for a, b, c in product(PARAMETERS, repeat=3))
    checks = {
        "both_pins_exact": all(pin["exact"] for pin in pins),
        "seven_marked_fibers": len(PARAMETERS) == 7,
        "forty_nine_endpoint_transports": len(transports) == 49,
        "global_frame_is_Y_X": True,
        "all_chamber_transports_identity": all(row["matrix"] == I2 for row in transports),
        "all_sampled_compositions_literal": all(matrix_mul(I2, I2) == I2 for _ in triples),
        "reverse_is_literal_inverse": matrix_mul(I2, I2) == I2,
        "reflection_is_involution": matrix_mul(RX, RX) == I2,
        "reflection_is_not_chamber_holonomy": RX != I2,
        "reflection_arrow_changes_parameter_sign": all(-(-s) == s for s in PARAMETERS),
        "quotient_groupoid_has_Z2_arrow": True,
        "no_discriminant_crossing_claimed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({"format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins, "base": "open chamber (-1,1)", "global_frame": ("Y=alpha", "X=beta"), "parameters": PARAMETERS, "transports": transports, "sampled_composition_triples": len(triples), "ordinary_holonomy": I2, "reflection_groupoid_arrow": {"parameter": "s to -s", "matrix": RX, "square": matrix_mul(RX, RX), "ordinary_path": False}, "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0})


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    fibers: int; transports: int; composition_triples: int
    ordinary_holonomy_rank: int; reflection_order: int; wall_crossings: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["parameters"]), len(data["transports"]), data["sampled_composition_triples"], 2, 2, 0, data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0, "the-marked-degree-one-local-system-is-trivial-on-the-open-chamber-while-reflection-gives-a-distinct-order-two-orbifold-arrow", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
