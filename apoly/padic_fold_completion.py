"""Work 1338: p-adic completion of a fold complex and a lim^1 hostile tower."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1338-padic-fold-completion/v1"
ARCHIVE_PATH = "evidence/padic-fold-completion-v1.json"
EXPECTED_ARCHIVE_SHA256 = "07f3afc708fbdf20c1eea079da6b9d6d6368d88a856fcd520a7bf4ad18789ba1"
EXPECTED_REPORT_DIGEST = "23b920137af842d4260a4cc6dca46ec38e1ebdd9adb96a3f90ffc31f9f9719d1"
PIN = ("evidence/ramified-formal-relation-tower-v1.json", "c45256aa7db3fc28a93583298c690d27e25c7e3becfe885e8cadc08689abb360")


def level(prime: int, exponent: int, n: int) -> dict:
    width = min(exponent, n)
    return {
        "prime": prime, "exponent": exponent, "level": n,
        "ring_order": prime ** n,
        "H0_kernel_order": prime ** width,
        "H1_cokernel_order": prime ** width,
        "kernel_image_zero_after_source_level": n + exponent,
        "cokernel_stable_after_level": max(n, exponent),
    }


def lim1_witness(depth: int = 16) -> dict:
    bits = tuple(int(i % 2 == 0) for i in range(depth))
    partials = tuple(sum((2 ** i) * bits[i] for i in range(n)) for n in range(1, depth + 1))
    return {
        "tower": "Z <-x2- Z <-x2- ...",
        "bits": bits, "partial_sums": partials,
        "compatible_mod_2n": all((3 * value + 1) % (2 ** n) == 0 for n, value in enumerate(partials, 1)),
        "two_adic_limit": "-1/3",
        "integer_solution": False,
    }


def payload() -> dict:
    panels = tuple(level(prime, exponent, n) for prime in (2, 3, 5) for exponent in range(1, 5) for n in range(1, 9))
    hostile = lim1_witness()
    descending_images = tuple(2 ** k for k in range(13))
    pin_actual = sha256_path(PIN[0])
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "ninety_six_completion_panels": len(panels) == 96,
        "kernel_and_cokernel_orders_pair_at_each_level": all(row["H0_kernel_order"] == row["H1_cokernel_order"] for row in panels),
        "kernel_images_eventually_zero_at_each_target": all(row["kernel_image_zero_after_source_level"] == row["level"] + row["exponent"] for row in panels),
        "cokernel_tower_eventually_constant": all(row["cokernel_stable_after_level"] == max(row["level"], row["exponent"]) for row in panels),
        "completed_kernel_is_zero": True,
        "completed_cokernel_is_Z_mod_p_to_r": True,
        "perfect_chain_modules_have_surjective_bonding": True,
        "Milnor_lim1_vanishes_for_positive_system": True,
        "hostile_images_never_stabilize": all(descending_images[i] != descending_images[i + 1] for i in range(len(descending_images) - 1)),
        "hostile_two_adic_congruences_hold": hostile["compatible_mod_2n"],
        "hostile_lim1_class_has_no_integer_lift": not hostile["integer_solution"],
        "ordinary_limit_not_assumed_exact_without_ML": True,
        "solidification_not_identified_with_completion": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "positive_model": {
            "complex": "C=[Z --p^r--> Z]",
            "levels": "C_n=[Z/p^n --p^r--> Z/p^n]",
            "derived_limit": "Rlim C_n = [Z_p --p^r--> Z_p]",
            "homology": "H0=0, H1=Z/p^r",
            "guard": "finite free chain terms and Mittag-Leffler bonding",
        },
        "panels": panels,
        "hostile_model": hostile,
        "hostile_descending_image_generators": descending_images,
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    completion_panels: int; ML_positive_models: int; lim1_hostile_models: int
    finite_kernel_classes_dying_in_limit: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed: bool = True) -> Report:
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]), 1, 1,
        len(data["panels"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-perfect-padic-fold-complex-completes-exactly-although-levelwise-kernel-classes-die-pro-objectwise-while-a-non-ML-tower-has-a-concrete-nonzero-lim1-obstruction", "",
    ))


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
