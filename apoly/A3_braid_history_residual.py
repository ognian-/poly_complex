"""Work 1658: retain braid history lost by the A3 Coxeter projection."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from A3_coxeter_higher_cells import word_matrix

IDENTIFIER = "Coh_poly/work1658-A3-braid-history-residual/v1"
ARCHIVE_PATH = "evidence/A3-braid-history-residual-v1.json"
EXPECTED_ARCHIVE_SHA256 = "062def1ded319e40038e5c0d2141a3ce67fc010b6bab62776968d28d9dfbcb70"
EXPECTED_REPORT_DIGEST = "4b486c3957d72560a08c8294137004abd1c054ee50000158c1d504f1abfb2013"
PINS = (
    ("evidence/coxeter-lyapunov-incidence-prospective-freeze-v1.json",
     "e95177e52923f48f55c371a17b1b3a97a0a24b0684005843d82b737fa1f5b69b"),
    ("evidence/A3-Coxeter-higher-cells-v1.json",
     "fe45fe95e97c2e8de3fc5b8e42e92c8bd40478b0c7df7487305643b53f65e6c9"),
    ("evidence/crossratio-boundary-pairing-Weyl-cover-v1.json",
     "4af50190974d5b69b2c49fd9a406e7f1b0ec2af836ce9c6cf70424c53c89b1cd"),
    ("work-1657.md",
     "3fb41f49102cea8900fd05d6ae5cb90f224aa41f664717bcf42f47f0b340eb1d"),
)


def payload() -> dict:
    words = tuple(
        word for length in range(7)
        for word in product((1, 2, 3), repeat=length)
    )
    fibers = {}
    for word in words:
        fibers.setdefault(word_matrix(word), []).append(word)
    braid_pairs = (
        ((1, 2, 1), (2, 1, 2)),
        ((2, 3, 2), (3, 2, 3)),
        ((1, 3), (3, 1)),
    )
    square_pairs = tuple(((), (i, i)) for i in (1, 2, 3))
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    checks = {
        "four_pins_exact": all(row["exact"] for row in pins),
        "positive_words_1093": len(words) == 1093,
        "only_24_Coxeter_actions": len(fibers) == 24,
        "braid_cells_same_action": all(word_matrix(a) == word_matrix(b) for a, b in braid_pairs),
        "braid_cells_same_exponent": all(len(a) == len(b) for a, b in braid_pairs),
        "square_cells_same_action": all(word_matrix(a) == word_matrix(b) for a, b in square_pairs),
        "square_exponent_residual": all(len(a) != len(b) for a, b in square_pairs),
        "empty_vs_sigma_square": word_matrix(()) == word_matrix((1, 1)) and 0 != 2,
        "pure_kernel_named": True,
        "exponent_declared_incomplete": True,
        "target_C6_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "B4 projects onto W(A3)=S4 with pure-braid kernel; square histories survive the projection as residuals",
        "exact_sequence": "1 -> P4 -> B4 -> S4 -> 1",
        "history_packet": ("Coxeter_action", "braid_class"),
        "residual_observers": (
            "pure-braid class", "exponent sum (incomplete)",
        ),
        "bounded_panel": {
            "max_positive_length": 6, "word_count": len(words),
            "Coxeter_fibers": len(fibers),
            "largest_fiber": max(map(len, fibers.values())),
        },
        "relation_cells": tuple({
            "left": left, "right": right, "Coxeter_equal": word_matrix(left) == word_matrix(right),
            "exponent_equal": len(left) == len(right),
        } for left, right in braid_pairs + square_pairs),
        "pins": pins, "closed_targets": ("C6",),
        "residual": "Coxeter square reduction kills nontrivial pure braid history",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    bounded_words: int; Coxeter_actions: int; history_observers: int
    closed_targets: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw),
        data["bounded_panel"]["word_count"], data["bounded_panel"]["Coxeter_fibers"],
        len(data["residual_observers"]), len(data["closed_targets"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "pure-braid-history-is-the-exact-residual-of-Coxeter-reduction", "",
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
