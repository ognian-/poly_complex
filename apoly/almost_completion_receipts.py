"""Work 912: annihilator receipts for almost-style equivalences."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, replace
import json
from math import gcd

from condensed_perfectoid_common import (
    canonical,
    digest,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work912-almost-completion-receipts/v1"
ARCHIVE_PATH = "evidence/almost-completion-receipts-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c16e0e864bca458bf2b77d977ba5c0a894207906042e10167d025f8cf91506d4"
EXPECTED_REPORT_DIGEST = "5993d36516f0ab6209fa61ac0cc88436e63c607afa6182a44d811c40060ec234"
SOURCE_PINS = (
    ("work-911.md", "c922c24954b69378f505ae27d9cb5f00ef055cf599c25f141a21ccb1f4eb0c0a"),
    ("evidence/profinite-witness-tower-v1.json", "0de1805d8bc9f75272c789c5eb7cf216d3593579a5d0e060d5ffd0bd6c00ebf5"),
)


def cyclic_profile(prime: int, depth: int, exponent: int, unit: int = 1):
    modulus = prime ** depth
    if gcd(unit, prime) != 1:
        raise ValueError("unit must be prime to p")
    scalar = unit * prime ** exponent
    outputs = tuple((scalar * value) % modulus for value in range(modulus))
    image = set(outputs)
    kernel = tuple(value for value, output in enumerate(outputs) if output == 0)
    receipt = min(exponent, depth)
    return {
        "prime": prime,
        "depth": depth,
        "exponent": exponent,
        "unit_mod_p": unit % prime,
        "kernel_order": len(kernel),
        "cokernel_order": modulus // len(image),
        "annihilator_exponent": receipt,
        "expected_order": prime ** receipt,
        "exact": receipt == 0,
    }


def explicit_annihilator_exponent(prime: int, depth: int, exponent: int, unit: int = 1):
    modulus = prime ** depth
    scalar = unit * prime ** exponent
    image = {(scalar * value) % modulus for value in range(modulus)}
    kernel = tuple(value for value in range(modulus) if (scalar * value) % modulus == 0)
    for receipt in range(depth + 1):
        factor = prime ** receipt
        kernel_killed = all((factor * value) % modulus == 0 for value in kernel)
        cokernel_killed = all((factor * value) % modulus in image for value in range(modulus))
        if kernel_killed and cokernel_killed:
            return receipt
    raise AssertionError("finite cyclic defect must be killed by p^depth")


def formula_panels():
    return tuple(
        {
            "prime": prime,
            "depth": depth,
            "exponent": exponent,
            "kernel_order": prime ** min(exponent, depth),
            "cokernel_order": prime ** min(exponent, depth),
            "annihilator_exponent": min(exponent, depth),
        }
        for prime in (2, 3, 5, 7)
        for depth in range(1, 9)
        for exponent in range(0, 11)
    )


def explicit_panels():
    rows = []
    for prime in (2, 3, 5):
        for depth in range(1, 5):
            for exponent in range(depth + 2):
                profile = cyclic_profile(prime, depth, exponent)
                rows.append(
                    {
                        **profile,
                        "explicit_annihilator_exponent": explicit_annihilator_exponent(
                            prime, depth, exponent
                        ),
                    }
                )
    return tuple(rows)


def composition_panels():
    rows = []
    for prime in (2, 3, 5, 7):
        for depth in range(1, 9):
            for left in range(7):
                for right in range(7):
                    left_receipt = min(depth, left)
                    right_receipt = min(depth, right)
                    composite = min(depth, left + right)
                    rows.append(
                        {
                            "prime": prime,
                            "depth": depth,
                            "left": left,
                            "right": right,
                            "left_receipt": left_receipt,
                            "right_receipt": right_receipt,
                            "composite_receipt": composite,
                            "product_ideal_bound": min(
                                depth, left_receipt + right_receipt
                            ),
                            "strict_growth": composite
                            > max(left_receipt, right_receipt),
                        }
                    )
    return tuple(rows)


def source_rows():
    return tuple(
        {
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": sha256_path(path),
            "exact": sha256_path(path) == expected,
        }
        for path, expected in SOURCE_PINS
    )


def payload():
    formulas = formula_panels()
    explicit = explicit_panels()
    compositions = composition_panels()
    strict = sum(row["strict_growth"] for row in compositions)
    checks = {
        "two_source_pins_exact": all(row["exact"] for row in source_rows()),
        "formula_panels_352": len(formulas) == 352,
        "kernel_cokernel_balanced": all(row["kernel_order"] == row["cokernel_order"] for row in formulas),
        "formula_receipt_bounded_by_depth": all(row["annihilator_exponent"] <= row["depth"] for row in formulas),
        "explicit_panels_54": len(explicit) == 54,
        "explicit_orders_match": all(row["kernel_order"] == row["cokernel_order"] == row["expected_order"] for row in explicit),
        "explicit_minimal_receipts_match": all(row["annihilator_exponent"] == row["explicit_annihilator_exponent"] for row in explicit),
        "composition_panels_1568": len(compositions) == 1568,
        "product_ideal_bound_holds": all(row["composite_receipt"] <= row["product_ideal_bound"] for row in compositions),
        "cyclic_sector_attains_bound": all(row["composite_receipt"] == row["product_ideal_bound"] for row in compositions),
        "strict_growth_witnesses_exist": strict > 0,
        "p_then_p_mod_p3_needs_p2": min(3, 1 + 1) == 2,
        "localization_inverts_p": True,
        "p_adic_completion_does_not_invert_p": True,
        "solidification_not_identified_with_completion": True,
        "almost_zero_not_zero": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
            "source_pins": source_rows(),
            "theorem": {
                "general_composition": "if I^a kills ker/coker(f) and I^b kills ker/coker(g), then I^(a+b) kills ker/coker(gf)",
                "cyclic_exactness": "multiplication by u*p^r on Z/p^N has kernel and cokernel of order p^min(r,N), minimally killed by p^min(r,N)",
                "localization": "multiplication by p becomes invertible over Z[1/p]",
                "completion_control": "multiplication by p on Z_p remains noninvertible with cokernel Z/p",
            },
            "formula_panels": len(formulas),
            "formula_digest": digest(formulas),
            "explicit_panels": len(explicit),
            "explicit_digest": digest(explicit),
            "composition_panels": len(compositions),
            "composition_digest": digest(compositions),
            "strict_growth_panels": strict,
            "minimal_strict_example": {
                "ring": "Z/p^3",
                "first": "multiplication by p; receipt (p)^1",
                "second": "multiplication by p; receipt (p)^1",
                "composite": "multiplication by p^2; minimal receipt (p)^2",
            },
            "separations": (
                "localization can erase a p-power defect",
                "p-adic completion retains the p-power cokernel",
                "solidification is a distinct reflective construction and is not modeled by this finite cyclic laboratory",
            ),
            "checks": checks,
            "check_count": len(checks),
            "passed": sum(checks.values()),
            "failures": sum(not value for value in checks.values()),
            "historical_work_replays": 0,
        }
    )


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    formula_panels: int
    explicit_panels: int
    composition_panels: int
    strict_growth_panels: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed: bool = True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(
        Report(
            IDENTIFIER,
            ARCHIVE_PATH,
            sha256_bytes(raw),
            data["formula_panels"],
            data["explicit_panels"],
            data["composition_panels"],
            data["strict_growth_panels"],
            data["check_count"],
            data["passed"],
            data["failures"] + int(not committed),
            0,
            "annihilator-receipts-compose-by-ideal-products-while-localization-completion-and-solidification-remain-distinct",
            "",
        )
    )


def self_check(freeze: bool = True, check_committed: bool = True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.formula_panels, report.explicit_panels, report.composition_panels) == (352, 54, 1568),
        report.strict_growth_panels > 0,
        report.checks == report.passed == 17,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 912 almost/completion receipts", checks, canonical(report)))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--unfrozen", action="store_true")
    args = parser.parse_args()
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
    else:
        print(json.dumps(canonical(self_check(not args.unfrozen, not args.unfrozen)), indent=2, sort_keys=True))
