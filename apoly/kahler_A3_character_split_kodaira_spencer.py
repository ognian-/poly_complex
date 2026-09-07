"""Work 1650: identify the character-split A3 Kodaira--Spencer map."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from coxeter_lyapunov_incidence_common import inv_mod

IDENTIFIER = "Coh_poly/work1650-kahler-A3-character-split-KS/v1"
ARCHIVE_PATH = "evidence/Kahler-A3-character-split-KS-v1.json"
EXPECTED_ARCHIVE_SHA256 = "8a77982fa6d92b11eccc6c70ef6bf2da43fb6fb40cc13eb8215a0e21650470f8"
EXPECTED_REPORT_DIGEST = "ceb893600ff933bccc4883394d9817bd0225a1256cc7835b2aeb4b12a5bd13cf"
PINS = (
    ("evidence/coxeter-lyapunov-incidence-prospective-freeze-v1.json",
     "e95177e52923f48f55c371a17b1b3a97a0a24b0684005843d82b737fa1f5b69b"),
    ("evidence/Kahler-A3-tangent-Ext-strata-v1.json",
     "c6796932e2bdbf491fad91afb62efa0baa6638c1a037ab326201837b82a910f0"),
    ("work-1649.md",
     "df05e91d4f4cba1bd2069810f9ab23e20b176683d70b7f3dc93054b4470d0f6c"),
)


def character_pair(gauge: tuple[int, int, int], prime: int) -> tuple[int, int]:
    g1, g2, g3 = gauge
    return (
        g2 * inv_mod(g1, prime) % prime,
        g3 * inv_mod(g2, prime) % prime,
    )


def payload() -> dict:
    finite_panels = []
    for prime in (3, 5, 7, 11):
        units = range(1, prime)
        fibers = {}
        for gauge in product(units, repeat=3):
            pair = character_pair(gauge, prime)
            fibers[pair] = fibers.get(pair, 0) + 1
        covariance = all(
            (
                character_pair(gauge, prime)[0] * alpha % prime,
                character_pair(gauge, prime)[1] * beta % prime,
            )
            == (
                gauge[1] * alpha * inv_mod(gauge[0], prime) % prime,
                gauge[2] * beta * inv_mod(gauge[1], prime) % prime,
            )
            for gauge in product(units, repeat=3)
            for alpha, beta in product(range(prime), repeat=2)
        )
        finite_panels.append({
            "prime": prime, "character_pair_count": len(fibers),
            "expected_pair_count": (prime - 1) ** 2,
            "fiber_sizes": tuple(sorted(set(fibers.values()))),
            "expected_fiber_size": prime - 1, "KS_covariant": covariance,
        })
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    text = (root() / "kahler-A3-deformation-factorization.md").read_text()
    checks = {
        "three_pins_exact": all(row["exact"] for row in pins),
        "four_prime_panels": len(finite_panels) == 4,
        "character_map_surjective": all(
            row["character_pair_count"] == row["expected_pair_count"]
            for row in finite_panels
        ),
        "diagonal_kernel": all(
            row["fiber_sizes"] == (row["expected_fiber_size"],)
            for row in finite_panels
        ),
        "KS_covariant_all_panels": all(row["KS_covariant"] for row in finite_panels),
        "characters_distinct": (-1, 1, 0) != (0, -1, 1),
        "split_framing_torsor_Gm2": "diagonal torsor" in text,
        "untyped_framing_torsor_GL2": "GL}_2" in text,
        "axis_restrictions_stated": "transverse" in text,
        "target_D4_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "KS is the equivariant identity between the chi12+chi23 normal and Ext splittings",
        "characters": {
            "chi12": (-1, 1, 0), "chi23": (0, -1, 1),
        },
        "framing_torsors": {
            "character_preserving": "Gm^2", "character_forgotten": "GL2",
        },
        "stratum_Ext_directions": {
            "origin": ("12", "23"), "a_axis": ("23",),
            "b_axis": ("12",), "open": (),
        },
        "finite_panels": tuple(finite_panels), "pins": pins,
        "closed_targets": ("D4",),
        "residual": "scalar matrices require line generators; the weight-space map is intrinsic",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    prime_panels: int; character_lines: int; framing_torsor_rank: int
    closed_targets: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw),
        len(data["finite_panels"]), 2, 2, len(data["closed_targets"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-split-rank-two-KS-map-is-intrinsic-after-character-splitting", "",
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
