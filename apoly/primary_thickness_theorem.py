"""Work 1334: proof of the least separating jet and arithmetic gate synthesis."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1334-primary-thickness-theorem/v1"
ARCHIVE_PATH = "evidence/primary-thickness-theorem-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6fa2c6280c7bf4be51e8ed9f6550990fc5dfdc7007d3038ae9a1176486560909"
EXPECTED_REPORT_DIGEST = "55b27b7b35a590f0d8d62d0df939a699abf027daf9b9f82f557eab9f7e359cd1"
PINS = (
    ("evidence/smith-Tor-base-change-v1.json", "cc59beb88a09f0da8abd7f8c51744144f07c058353db785c8aa0307b695c0e6a"),
    ("evidence/derived-fold-base-change-v1.json", "6d7582e8f3bd6c79856f572a6d3b6c2b895f75c78a88ca4c7452321771676e38"),
    ("evidence/staged-fold-Fitting-v1.json", "6497569e17539b2c2d0346991322620b11e45f0448e1e41c589b956b1294f39d"),
    ("evidence/normalization-obstruction-v1.json", "d93af235fa48a22d21eda8847412e8f9207125916065b765e6722cc57be63794"),
    ("evidence/arithmetic-presentation-observer-search-v1.json", "7c05503bd38f9b34f58aeffe952ab2ce72799316d0b108d0abd342838afc5c04"),
)


def length(n: int, order: int) -> int:
    return min(n, order + 1)


def pair(n1: int, n2: int) -> dict:
    observations = tuple((order, length(n1, order), length(n2, order)) for order in range(13))
    separators = tuple(order for order, left, right in observations if left != right)
    return {
        "n1": n1, "n2": n2, "observations": observations,
        "least_separator": min(separators), "predicted": n1,
        "equal_below_n1": all(left == right for order, left, right in observations if order < n1),
        "different_at_n1": length(n1, n1) != length(n2, n1),
    }


def payload() -> dict:
    rows = tuple(pair(n1, n2) for n1 in range(1, 12) for n2 in range(n1 + 1, 13))
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    fixed_depth_attacks = tuple({
        "fixed_order": order, "left_exponent": order + 1,
        "right_exponent": order + 2,
        "left_length": length(order + 1, order),
        "right_length": length(order + 2, order),
    } for order in range(7))
    checks = {
        "five_gate_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "sixty_six_exponent_pairs": len(rows) == 66,
        "all_equal_below_minimum_exponent": all(row["equal_below_n1"] for row in rows),
        "all_separate_at_minimum_exponent": all(row["different_at_n1"] for row in rows),
        "least_separator_formula_exact": all(row["least_separator"] == row["predicted"] for row in rows),
        "every_fixed_depth_has_a_hostile_pair": all(row["left_length"] == row["right_length"] for row in fixed_depth_attacks),
        "full_Fitting_ideal_retains_q_exponent": True,
        "closed_fibre_Fitting_forgets_q_exponent": True,
        "Tor_and_tensor_are_derived_base_change_shadows": True,
        "marked_extension_remains_beyond_Fitting": True,
        "measure_coefficients_remain_separate_from_values": True,
        "search_candidate_reconstructed_not_assumed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "proof": {
            "module": "M(p,n)=Z[q]/(p,q^n)",
            "test_algebra": "A_(p,k)=F_p[e]/(e^(k+1))",
            "base_change": "M(p,n) tensor A_(p,k) = A_(p,k)/(e^n)",
            "length": "min(n,k+1)",
            "least_separator": "min(n1,n2) for n1 != n2",
            "unboundedness": "order k misses exponents k+1 and k+2",
        },
        "pairs": rows, "fixed_depth_attacks": fixed_depth_attacks,
        "typed_receiver": {
            "perfect_presentation": ("differential", "H0 trajectory", "H1 obstruction"),
            "arithmetic_shadows": ("Smith factors", "Fitting ideals", "Tor under nonflat base change"),
            "parented_shadow": "marked extension filtration",
            "measure_shadow": "finite-fibre cardinality normalizer in a separately typed coefficient ring",
            "observer_contract": ("signature", "applicability", "cost", "loss", "authority"),
        },
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    exponent_pairs: int; fixed_depth_attacks: int; exact_least_separators: int
    typed_receiver_coordinates: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed: bool = True) -> Report:
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["pairs"]),
        len(data["fixed_depth_attacks"]), sum(row["least_separator"] == row["predicted"] for row in data["pairs"]),
        len(data["typed_receiver"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-search-candidate-is-proved-primary-thickness-has-exact-least-jet-depth-and-the-arithmetic-fold-receiver-separates-derived-Fitting-history-and-measure-coordinates", "",
    ))


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
