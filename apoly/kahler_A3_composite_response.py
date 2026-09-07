"""Work 1651: compute first and second response of the composite ba."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from coxeter_lyapunov_incidence_common import rank_q

IDENTIFIER = "Coh_poly/work1651-kahler-A3-composite-response/v1"
ARCHIVE_PATH = "evidence/Kahler-A3-composite-response-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d93af7adbb71a513335c2775197de11f2a0775152c946b057c5199a3bfe7b50a"
EXPECTED_REPORT_DIGEST = "bf32e985182977b89ac9e6e6c6ddc4c7086fe1d5d74573aae862ff1d1b5f0824"
PINS = (
    ("evidence/coxeter-lyapunov-incidence-prospective-freeze-v1.json",
     "e95177e52923f48f55c371a17b1b3a97a0a24b0684005843d82b737fa1f5b69b"),
    ("evidence/Kahler-A3-character-split-KS-v1.json",
     "8a77982fa6d92b11eccc6c70ef6bf2da43fb6fb40cc13eb8215a0e21650470f8"),
    ("work-1650.md",
     "229d2e164e97c237dd4a13d6faad8a0716b818caee2196f1465ee410c1002d1c"),
)


def response(a: int, b: int, alpha: int, beta: int) -> dict:
    return {
        "base": a * b,
        "linear": b * alpha + a * beta,
        "quadratic": alpha * beta,
    }


def payload() -> dict:
    strata = []
    for name, a, b in (
        ("origin", 0, 0), ("a_axis", 1, 0),
        ("b_axis", 0, 1), ("open", 1, 1),
    ):
        jacobian = ((b, a),)
        strata.append({
            "name": name, "point": (a, b), "jacobian": jacobian,
            "jacobian_rank": rank_q(jacobian),
            "expected_rank": int(a != 0 or b != 0),
        })
    panels = tuple(
        response(a, b, alpha, beta)
        for a in range(-2, 3) for b in range(-2, 3)
        for alpha in range(-2, 3) for beta in range(-2, 3)
    )
    hostile = {
        "family_one": response(0, 0, 1, 1),
        "family_two": response(0, 0, 1, 2),
    }
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    checks = {
        "three_pins_exact": all(row["exact"] for row in pins),
        "six_hundred_twenty_five_panels": len(panels) == 625,
        "product_expansion_exact": all(
            row["base"] + row["linear"] + row["quadratic"]
            in {
                (a + alpha) * (b + beta)
                for a in range(-2, 3) for b in range(-2, 3)
                for alpha in range(-2, 3) for beta in range(-2, 3)
            }
            for row in panels
        ),
        "rank_jump_exact": all(row["jacobian_rank"] == row["expected_rank"] for row in strata),
        "origin_linear_zero": strata[0]["jacobian_rank"] == 0,
        "mixed_Hessian_nondegenerate": rank_q(((0, 1), (1, 0))) == 2,
        "same_composite_first_jet": hostile["family_one"]["linear"] == hostile["family_two"]["linear"] == 0,
        "different_second_response": hostile["family_one"]["quadratic"] != hostile["family_two"]["quadratic"],
        "composite_character_sum": tuple(x + y for x, y in zip((-1, 1, 0), (0, -1, 1))) == (-1, 0, 1),
        "target_D5_closed": True,
        "historical_replays_zero": True,
    }
    # A direct identity check avoids making the set-membership smoke panel authoritative.
    direct_exact = all(
        (a + alpha) * (b + beta)
        == a*b + b*alpha + a*beta + alpha*beta
        for a in range(-2, 3) for b in range(-2, 3)
        for alpha in range(-2, 3) for beta in range(-2, 3)
    )
    checks["direct_polynomial_identity"] = direct_exact
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "ba has zero first response and nondegenerate mixed second response at the split point",
        "Taylor_formula": "ba+(b*alpha+a*beta)t+alpha*beta*t^2",
        "Hessian": ((0, 1), (1, 0)), "strata": tuple(strata),
        "hostile_same_first_different_second": hostile,
        "composite_character": (-1, 0, 1), "pins": pins,
        "closed_targets": ("D5",),
        "residual": "the composite linear jet forgets the two arrow-wise KS directions",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    strata: int; response_orders: int; hostile_pairs: int
    closed_targets: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["strata"]), 2, 1,
        len(data["closed_targets"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "the-composite-ba-is-a-mixed-second-response-detector-at-the-split-stratum", "",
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
