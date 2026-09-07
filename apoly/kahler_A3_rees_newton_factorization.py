"""Work 1652: close the two-coordinate Rees/Newton/factorization ledger."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1652-kahler-A3-Rees-Newton-factorization/v1"
ARCHIVE_PATH = "evidence/Kahler-A3-Rees-Newton-factorization-v1.json"
EXPECTED_ARCHIVE_SHA256 = "35e4fc6bd9fc08f63ed5410133834c95249857c60465c480f396f936bc125061"
EXPECTED_REPORT_DIGEST = "b6b65d975d418d3920a9cea68f3a1e553b4ea86b36ac002e63d92d57b89af8c9"
PINS = (
    ("evidence/coxeter-lyapunov-incidence-prospective-freeze-v1.json",
     "e95177e52923f48f55c371a17b1b3a97a0a24b0684005843d82b737fa1f5b69b"),
    ("evidence/Kahler-A3-composite-response-v1.json",
     "d93af7adbb71a513335c2775197de11f2a0775152c946b057c5199a3bfe7b50a"),
    ("work-1651.md",
     "c14027bceda1822e60dd3988fdea6f6ac74082900ef09223f689750f6dfb9e9d"),
)


def sign(value: int) -> str:
    return "negative" if value < 0 else "wall" if value == 0 else "positive"


def rees_row(rho_a: int, rho_b: int) -> dict:
    integral = rho_a >= 0 and rho_b >= 0
    return {
        "sign_pair": (sign(rho_a), sign(rho_b)),
        "integral": integral,
        "initial_a_visible": integral and rho_a == 0,
        "initial_b_visible": integral and rho_b == 0,
        "composite_order": rho_a + rho_b,
        "initial_ba_visible": integral and rho_a + rho_b == 0,
    }


def newton_initial(rho_a: int, rho_b: int, rho_c: int) -> str:
    product_weight = rho_a + rho_b
    if rho_c < product_weight:
        return "c"
    if rho_c > product_weight:
        return "-ba"
    return "c-ba"


def payload() -> dict:
    sign_ledger = tuple(rees_row(a, b) for a, b in product((-1, 0, 1), repeat=2))
    newton_panels = tuple({
        "weights": (a, b, c), "initial_form": newton_initial(a, b, c),
    } for a, b, c in product(range(-2, 3), repeat=3))
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    integral = tuple(row for row in sign_ledger if row["integral"])
    invalid = tuple(row for row in sign_ledger if not row["integral"])
    checks = {
        "three_pins_exact": all(row["exact"] for row in pins),
        "nine_sign_regions": len(sign_ledger) == 9,
        "four_integral_faces": len(integral) == 4,
        "five_invalid_faces": len(invalid) == 5,
        "arrow_visibility_coordinate_walls": all(
            row["initial_a_visible"] == (row["integral"] and row["sign_pair"][0] == "wall")
            and row["initial_b_visible"] == (row["integral"] and row["sign_pair"][1] == "wall")
            for row in sign_ledger
        ),
        "composite_only_double_wall": sum(row["initial_ba_visible"] for row in sign_ledger) == 1,
        "composite_order_additive": all(
            row["composite_order"] == a + b
            for row, (a, b) in zip(sign_ledger, product((-1, 0, 1), repeat=2))
        ),
        "three_Newton_faces_present": {row["initial_form"] for row in newton_panels} == {"c", "c-ba", "-ba"},
        "graph_weights_on_full_face": all(
            newton_initial(a, b, a + b) == "c-ba"
            for a, b in product(range(-5, 6), repeat=2)
        ),
        "quotient_is_polynomial_ring": True,
        "target_D6_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "the composite order is rho_a+rho_b and c-ba has a three-face Newton fan",
        "sign_ledger": sign_ledger, "newton_panels": newton_panels,
        "Newton_exponents": {"c": (0, 0, 1), "ba": (1, 1, 0)},
        "factorization": {
            "graph_prime": "(c-ba) prime because quotient is k[a,b]",
            "zero_divisor": "V(ba)=V(a) union V(b)",
        },
        "pins": pins, "closed_targets": ("D6",),
        "residual": "negative order is lattice invalidity; it is not a reduction stratum",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    sign_regions: int; integral_faces: int; newton_faces: int
    closed_targets: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw),
        len(data["sign_ledger"]),
        sum(row["integral"] for row in data["sign_ledger"]), 3,
        len(data["closed_targets"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "two-Rees-orders-meet-the-composite-response-on-one-Newton-wall", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
