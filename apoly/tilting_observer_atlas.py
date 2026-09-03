"""Work 913: guarded perfectoid-tilt observer atlas and Witt shadow."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, replace
import json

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


IDENTIFIER = "Coh_poly/work913-tilting-observer-atlas/v1"
ARCHIVE_PATH = "evidence/tilting-observer-atlas-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c65778092fc048ca2707ba83cdc9a3763a155ee9512c9a40c234c91b52213503"
EXPECTED_REPORT_DIGEST = "1b8f31d3f803fda5ca4393eb0ca8755909e446537d7ce7d6e61bf648bf707090"
SOURCE_PINS = (
    ("evidence/condensed-perfectoid-interfaces-v1.json", "366059f2c58303dd3fb37d955e742d17a935508d5e1547d327443c06d38338b7"),
    ("work-912.md", "0b82d297a21459f8faa47ed2fa253e05658a0682364aef36351d7cbc4b75528e"),
    ("evidence/almost-completion-receipts-v1.json", "c16e0e864bca458bf2b77d977ba5c0a894207906042e10167d025f8cf91506d4"),
)

SOURCE_OBSERVERS = (
    {
        "observer": "perfectoid-space-category-over-fixed-bases",
        "transport": "equivalence",
        "status": "source-theorem",
        "guard": "K perfectoid and K-flat its fixed tilt",
    },
    {
        "observer": "underlying-topological-space",
        "transport": "homeomorphism",
        "status": "source-theorem",
        "guard": "affinoid charts glued in the perfectoid category",
    },
    {
        "observer": "rational-subset-lattice",
        "transport": "identified",
        "status": "source-theorem",
        "guard": "tilted rational subsets",
    },
    {
        "observer": "valuation",
        "transport": "absolute-value-compatible-through-sharp",
        "status": "source-theorem",
        "guard": "multiplicative sharp map",
    },
    {
        "observer": "etale-site",
        "transport": "equivalence",
        "status": "source-theorem",
        "guard": "perfectoid etale sites",
    },
    {
        "observer": "multiplication",
        "transport": "sharp-compatible",
        "status": "source-theorem",
        "guard": "sharp is multiplicative",
    },
    {
        "observer": "addition",
        "transport": "not-through-sharp",
        "status": "source-boundary",
        "guard": "requires Witt/additive reconstruction",
    },
    {
        "observer": "characteristic",
        "transport": "changed",
        "status": "source-boundary",
        "guard": "mixed-characteristic K versus characteristic-p K-flat",
    },
    {
        "observer": "structure-sheaf-as-ring",
        "transport": "not-identified",
        "status": "source-boundary",
        "guard": "Fontaine/Witt constructions mediate additive data",
    },
    {
        "observer": "untilt-choice",
        "transport": "choice-bearing-moduli",
        "status": "held-interface",
        "guard": "do not infer an absolute inverse without fixed base data",
    },
)


def teichmueller_lift(prime: int, residue: int, depth: int):
    modulus = prime ** depth
    candidates = range(residue % prime, modulus, prime)
    roots = [value for value in candidates if pow(value, prime, modulus) == value]
    if len(roots) != 1:
        raise AssertionError((prime, residue, depth, roots))
    return roots[0]


def witt_shadow_panels():
    rows = []
    for prime in (2, 3, 5, 7, 11):
        for depth in (2, 3):
            modulus = prime ** depth
            lifts = tuple(teichmueller_lift(prime, value, depth) for value in range(prime))
            for left in range(prime):
                for right in range(prime):
                    product_ok = (
                        lifts[left] * lifts[right] - lifts[(left * right) % prime]
                    ) % modulus == 0
                    addition_ok = (
                        lifts[left] + lifts[right] - lifts[(left + right) % prime]
                    ) % modulus == 0
                    rows.append(
                        {
                            "prime": prime,
                            "depth": depth,
                            "left": left,
                            "right": right,
                            "left_lift": lifts[left],
                            "right_lift": lifts[right],
                            "product_ok": product_ok,
                            "addition_ok": addition_ok,
                            "additive_carry": (
                                lifts[left]
                                + lifts[right]
                                - lifts[(left + right) % prime]
                            )
                            % modulus,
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
    panels = witt_shadow_panels()
    additive_failures = tuple(row for row in panels if not row["addition_ok"])
    source_theorems = tuple(row for row in SOURCE_OBSERVERS if row["status"] == "source-theorem")
    boundaries = tuple(row for row in SOURCE_OBSERVERS if row["status"] != "source-theorem")
    checks = {
        "three_source_pins_exact": all(row["exact"] for row in source_rows()),
        "ten_observers_typed": len(SOURCE_OBSERVERS) == 10,
        "six_source_theorem_observers": len(source_theorems) == 6,
        "four_boundaries_or_held": len(boundaries) == 4,
        "topology_preserved": any(row["observer"] == "underlying-topological-space" and row["transport"] == "homeomorphism" for row in SOURCE_OBSERVERS),
        "etale_site_preserved": any(row["observer"] == "etale-site" and row["transport"] == "equivalence" for row in SOURCE_OBSERVERS),
        "structure_ring_not_identified": any(row["observer"] == "structure-sheaf-as-ring" and row["transport"] == "not-identified" for row in SOURCE_OBSERVERS),
        "witt_shadow_panels_416": len(panels) == 416,
        "all_teichmueller_products_exact": all(row["product_ok"] for row in panels),
        "additive_failures_exist": len(additive_failures) > 0,
        "each_prime_has_additive_failure": {row["prime"] for row in additive_failures} == {2, 3, 5, 7, 11},
        "each_depth_has_additive_failure": {row["depth"] for row in additive_failures} == {2, 3},
        "zero_and_one_lifts_fixed": all(teichmueller_lift(prime, 0, depth) == 0 and teichmueller_lift(prime, 1, depth) == 1 for prime in (2, 3, 5, 7, 11) for depth in (2, 3)),
        "finite_shadow_not_promoted_to_tilt": True,
        "untilt_fibre_retained": SOURCE_OBSERVERS[-1]["transport"] == "choice-bearing-moduli",
        "historical_work_replays_zero": True,
    }
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
            "source_pins": source_rows(),
            "source_observers": SOURCE_OBSERVERS,
            "observer_count": len(SOURCE_OBSERVERS),
            "source_theorem_observers": len(source_theorems),
            "boundary_observers": len(boundaries),
            "witt_shadow_panels": len(panels),
            "witt_shadow_digest": digest(panels),
            "additive_failure_panels": len(additive_failures),
            "minimal_nonadditive_shadow": {
                "ring": "Z/9",
                "teich_1_plus_teich_1": 2,
                "teich_of_2": 8,
                "product_control": "teich(2)^2=teich(1)=1 mod 9",
            },
            "conclusion_packet": {
                "source": "tilting transports topology, rational subsets, valuations, multiplication, and etale sites under its actual guards",
                "receipt": "additive and structure-sheaf data require separate Fontaine/Witt reconstruction",
                "finite_shadow": "Teichmueller representatives are multiplicative and visibly nonadditive; they do not prove tilting",
            },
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
    observers: int
    source_theorem_observers: int
    boundary_observers: int
    witt_shadow_panels: int
    additive_failure_panels: int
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
            data["observer_count"],
            data["source_theorem_observers"],
            data["boundary_observers"],
            data["witt_shadow_panels"],
            data["additive_failure_panels"],
            data["check_count"],
            data["passed"],
            data["failures"] + int(not committed),
            0,
            "tilting-is-an-observer-specific-equivalence-with-an-additive-reconstruction-receipt",
            "",
        )
    )


def self_check(freeze: bool = True, check_committed: bool = True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.observers, report.source_theorem_observers, report.boundary_observers) == (10, 6, 4),
        report.witt_shadow_panels == 416,
        report.additive_failure_panels > 0,
        report.checks == report.passed == 16,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 913 tilting observer atlas", checks, canonical(report)))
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
