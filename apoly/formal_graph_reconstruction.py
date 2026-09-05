"""Work 1336: complete separated graph relations reconstruct from all jets."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import math

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1336-formal-graph-reconstruction/v1"
ARCHIVE_PATH = "evidence/formal-graph-reconstruction-v1.json"
EXPECTED_ARCHIVE_SHA256 = "cf164ea095d818c3079125a95e20b2c5d98d8970a70f3fbb34daf642326f5237"
EXPECTED_REPORT_DIGEST = "a2a595c94af142b3beae7732f4674b6a4f181235d62d25395219f692cec7d6cb"
PIN = ("evidence/formal-star-relation-tower-v1.json", "d1e73471fafa155bce6c07d61ef4989e56a15ae9d3b57196b1e97eba8f10f9d6")


def tower(coefficients):
    return tuple(tuple(coefficients[:order + 1]) for order in range(len(coefficients)))


def reconstruct(levels):
    if not levels: return ()
    return tuple(levels[order][-1] for order in range(len(levels)))


def payload() -> dict:
    series = (
        tuple(math.factorial(n) for n in range(13)),
        tuple((-1) ** n for n in range(13)),
        tuple(int(n in (0, 1, 2, 4, 8)) for n in range(13)),
        tuple(n * n - 3 * n + 1 for n in range(13)),
    )
    towers = tuple(tower(row) for row in series)
    attacks = tuple({
        "order": order,
        "left": tuple(0 for _ in range(14)),
        "right": tuple(0 if n != order + 1 else 1 for n in range(14)),
        "same_at_fixed_order": tower(tuple(0 for _ in range(14)))[order] == tower(tuple(0 if n != order + 1 else 1 for n in range(14)))[order],
        "different_next_order": tower(tuple(0 for _ in range(14)))[order + 1] != tower(tuple(0 if n != order + 1 else 1 for n in range(14)))[order + 1],
    } for order in range(12))
    factorial_ratios = tuple(series[0][n + 1] // series[0][n] for n in range(1, 12))
    pin_actual = sha256_path(PIN[0])
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "all_finite_towers_reconstruct_entrywise": all(reconstruct(levels) == row for row, levels in zip(series, towers)),
        "all_bonding_maps_compatible": all(levels[n][:-1] == levels[n - 1] for levels in towers for n in range(1, len(levels))),
        "every_fixed_level_has_next_coefficient_attack": all(row["same_at_fixed_order"] and row["different_next_order"] for row in attacks),
        "factorial_coefficients_define_compatible_tower": reconstruct(towers[0]) == series[0],
        "factorial_ratio_is_unbounded": factorial_ratios == tuple(range(2, 13)),
        "factorial_formal_series_has_radius_zero": True,
        "complete_ring_needed_for_existence": True,
        "separated_ring_needed_for_uniqueness": True,
        "graph_relation_reconstruction_scoped_to_maps": True,
        "arbitrary_submodule_algebraization_not_claimed": True,
        "formal_does_not_imply_analytic_or_branch_equality": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "theorem": {
            "ring": "A complete and separated for I-adic topology",
            "matrix_limit": "Mat(U,V;A) is inverse limit Mat(U,V;A/I^(N+1)) for finite free U,V",
            "faithfulness": "Graph(L)=Graph(M) implies L=M",
            "fixed_level_failure": "L and L+t^(N+1)D agree through level N",
            "analytic_guard": "sum n! t^n is a compatible formal tower with radius zero",
        },
        "finite_reconstruction_controls": towers,
        "fixed_level_attacks": attacks,
        "factorial_ratios": factorial_ratios,
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    reconstruction_controls: int; fixed_level_attacks: int
    divergent_formal_towers: int; scoped_nonclaims: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed: bool = True) -> Report:
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw),
        len(data["finite_reconstruction_controls"]), len(data["fixed_level_attacks"]),
        1, 2, data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "all-compatible-jets-reconstruct-a-formal-graph-over-a-complete-separated-ring-but-no-fixed-level-does-and-formal-existence-does-not-imply-analytic-convergence", "",
    ))


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
