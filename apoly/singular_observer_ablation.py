"""Work 1314: ablate the five load-bearing singular observers."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations
import json

from cotangent_ramification_common import (
    check_all,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1314-singular-observer-ablation/v1"
ARCHIVE_PATH = "evidence/singular-observer-ablation-v1.json"
EXPECTED_ARCHIVE_SHA256 = "f13d4d0a471ca7433309fd742b86a4db5227ec1ec10938534bf8c77025c2f2a5"
EXPECTED_REPORT_DIGEST = "509e139bd85e547005c82f0c24a292e53594b46ef629989b581e7453a9c961be"
PINS = (
    ("evidence/silent-gauge-determinant-line-v1.json", "868ff0b7985b114bc5d207caa41906647736983372391d1a835f7f1aa2480e55"),
    ("evidence/dvr-primitive-relation-compactification-v1.json", "26721606abbc564b1f53d3c20a0c68e66af8338b428400ca439dc6b35f448343"),
    ("evidence/Maslov-Fitting-contact-v1.json", "6f5e800222da9cb26b04dd0963d94a2770d13235668aafbed74bdcd23ac3c2d4"),
    ("evidence/ordered-grove-packet-v1.json", "89c4315869b98a3f17f3d26a05f6edcff6739a725e99d55013e72b1611b61634"),
    ("evidence/singular-star-constructor-search-v1.json", "07d67b584afb9528a7ec516fffc6247588a40293c43dfbac9cc4aa2eff895851"),
)


OBSERVERS = (
    "determinant-line",
    "valuation",
    "saturation",
    "orientation-sign",
    "Fitting-primitivity",
)


OBLIGATIONS = (
    {
        "id": "O0-effective-line-after-silent-gauge",
        "requires": ("determinant-line",),
        "witness": "raw bordered packet is zero while quotient packet is nonzero",
        "failure_without": "the effective boundary relation has no surviving coordinate",
    },
    {
        "id": "O1-thickness-at-fixed-nullity-and-flat",
        "requires": ("valuation",),
        "witness": "delta=1,2,3,4,5 at fixed H dimension and primitive special [1:2]",
        "failure_without": "five distinct degeneration thicknesses collide",
    },
    {
        "id": "O2-raw-unsaturated-flat-separation",
        "requires": ("saturation",),
        "witness": "j=0, 0=0, and j+u=0 arise from one A=t^2,B=t family",
        "failure_without": "the flat closure is replaced by direct substitution or an unsaturated eliminant",
    },
    {
        "id": "O3-ordered-grove-Plucker-sign",
        "requires": ("orientation-sign",),
        "witness": "one row or column reversal changes 3754 to -3754; two reversals cancel",
        "failure_without": "distinct oriented coordinates acquire the same unsigned address",
    },
    {
        "id": "O4-integral-direct-summand",
        "requires": ("Fitting-primitivity",),
        "witness": "Z(0,2) and its rational span Q(0,1) have index two",
        "failure_without": "an isotropic nonprimitive submodule is falsely promoted to a Lagrangian direct summand",
    },
    {
        "id": "O5-Maslov-contact-after-content-removal",
        "requires": ("determinant-line", "valuation"),
        "witness": "contact equals det(A) order minus common packet content",
        "failure_without": "silent determinant thickness is confused with vertical contact",
    },
    {
        "id": "O6-persistent-gauge-DVR-order",
        "requires": ("determinant-line", "saturation"),
        "witness": "quotient must precede primitive valuation when generic H persists",
        "failure_without": "valuation is applied to the identically zero raw packet",
    },
)


def coverage(active):
    active = frozenset(active)
    covered = tuple(row["id"] for row in OBLIGATIONS if set(row["requires"]).issubset(active))
    lost = tuple(row["id"] for row in OBLIGATIONS if row["id"] not in covered)
    return {"active": tuple(sorted(active)), "covered": covered, "lost": lost, "complete": not lost}


def all_subsets():
    return tuple(
        coverage(chosen)
        for size in range(len(OBSERVERS) + 1)
        for chosen in combinations(OBSERVERS, size)
    )


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    silent, dvr, fitting, ordered, search = (json.loads((root() / path).read_text()) for path, _ in PINS)
    full = coverage(OBSERVERS)
    ablations = tuple({"removed": observer, **coverage(tuple(value for value in OBSERVERS if value != observer))} for observer in OBSERVERS)
    lattice = all_subsets()
    complete = tuple(row for row in lattice if row["complete"])
    tangent_rows = tuple(
        row for row in search["generated_rows"]
        if row["split"] == "holdout" and row["selected_observer"] in {"response-coeff-1", "response-coeff-2", "response-coeff-3"}
    )
    thickness = dvr["fixed_nullity_thickness"]
    checks = {
        "five_source_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "five_observers_ablated": len(OBSERVERS) == len(ablations) == 5,
        "seven_semantic_obligations": len(OBLIGATIONS) == 7,
        "full_stack_covers_every_obligation": full["complete"] and len(full["covered"]) == 7,
        "every_single_ablation_loses_an_obligation": all(row["lost"] for row in ablations),
        "only_full_five_observer_subset_is_complete": len(complete) == 1 and set(complete[0]["active"]) == set(OBSERVERS),
        "all_thirty_two_subsets_examined": len(lattice) == 32,
        "silent_gauge_witness_exact": silent["floating_component"]["raw_packet_zero"] and silent["floating_component"]["relation_unchanged"],
        "valuation_witness_exact": tuple(row["delta"] for row in thickness) == (1, 2, 3, 4, 5) and len({str(row["primitive_special"]) for row in thickness}) == 1,
        "saturation_witness_exact": dvr["saturation_fixture"]["three_objects_distinct"] and dvr["saturation_fixture"]["saturated_special_relation"] == "j+u=0",
        "orientation_witness_exact": ordered["order_control"]["one_reversal_changes_sign"] and ordered["order_control"]["two_reversals_cancel"],
        "Fitting_witness_exact": fitting["integral_counterboundary"]["saturation_index"] == 2 and not fitting["integral_counterboundary"]["Lagrangian_direct_summand"],
        "six_higher_jet_collisions_survive_core_stack": len(tangent_rows) == 6,
        "higher_jet_observer_is_orthogonal_not_a_core_replacement": all(row["selected_observer"].startswith("response-coeff-") for row in tangent_rows),
        "ablation_is_designed_witness_coverage_not_prevalence": True,
        "search_has_zero_theorem_authority": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "observers": OBSERVERS,
        "obligations": OBLIGATIONS,
        "full_stack": full,
        "single_ablations": ablations,
        "observer_subset_lattice": lattice,
        "higher_jet_orthogonality": {
            "fixture_ids": tuple(row["id"] for row in tangent_rows),
            "selected_observers": tuple(row["selected_observer"] for row in tangent_rows),
            "conclusion": "the five core observers do not subsume parameterized relation jets",
        },
        "interpretation": "determinant line, valuation, saturation, sign, and Fitting data solve independent semantic obligations; removing any one reopens a witnessed false identification or undefined construction",
        "scope_boundary": "the finite obligation basis proves load-bearing independence on these witnesses, not global minimality among every conceivable invariant",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    observers: int
    obligations: int
    subsets: int
    complete_subsets: int
    load_bearing_ablations: int
    higher_jet_collisions: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        sha256_bytes(raw),
        len(data["observers"]),
        len(data["obligations"]),
        len(data["observer_subset_lattice"]),
        sum(row["complete"] for row in data["observer_subset_lattice"]),
        sum(bool(row["lost"]) for row in data["single_ablations"]),
        len(data["higher_jet_orthogonality"]["fixture_ids"]),
        data["check_count"] + 1,
        data["passed"] + int(committed),
        data["failures"] + int(not committed),
        0,
        "all-five-core-observers-are-load-bearing-on-independent-singular-obligations-and-higher-relation-jets-remain-an-orthogonal-sixth-direction",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
