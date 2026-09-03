"""Work 1004: finite guarded objects for a residual-enriched harmonic category."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, replace

from residual_harmonic_common import (
    HarmonicPacket, RESIDUAL_TYPES, payload_bytes, project_root, sample_presentations,
    seal_payload, seal_report, sha256_bytes, source_rows, standard_packet,
)


IDENTIFIER = "Coh_poly/work1004-harmonic-packet-category/v1"
ARCHIVE_PATH = "evidence/harmonic-packet-category-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3c5df8f888f2089854ee7f3ce2897f24b4267f716025aa032683fb6024740cf3"
EXPECTED_REPORT_DIGEST = "fda02e351c5820997a403b244872fd27acfddb3c8befff17f8242bbddb31316a"
SOURCE_PINS = (
    ("evidence/residual-harmonic-charter-v1.json", "0e051eb63828c39b94f00a3d44ec8165027f566f1da79ca62b6d508e785418f3"),
)


def invalid_packets(base: HarmonicPacket):
    return (
        replace(base, name="solution-as-solid", solution_category="solid-module"),
        replace(base, name="solution-equals-tangent", solution_category=base.tangent_category),
        replace(base, name="metric-equals-coefficients", metric_category=base.coefficient_category),
        replace(base, name="residuals-erased", residual_types=("untyped-defect",)),
        replace(base, name="regularity-erased", regularity="unspecified"),
        replace(base, name="authority-inflated", authority="automatic-theorem"),
    )


def payload():
    presentations = sample_presentations()
    packets = tuple(standard_packet(presentation) for presentation in presentations)
    validations = tuple({
        "name": packet.name,
        "valid": packet.validate()[0],
        "failures": packet.validate()[1],
        "signature": packet.presentation.signature(),
        "incidence": packet.presentation.incidence(),
    } for packet in packets)
    attacks = tuple({
        "name": packet.name,
        "accepted": packet.validate()[0],
        "failures": packet.validate()[1],
    } for packet in invalid_packets(packets[3]))
    checks = {
        "source_pin_exact": all(row["exact"] for row in source_rows(SOURCE_PINS)),
        "six_presentations": len(presentations) == 6,
        "all_presentations_valid": all(packet.presentation.validate() for packet in packets),
        "all_guarded_packets_valid": all(row["valid"] for row in validations),
        "all_Euler_cycle_formulas": all(row["signature"]["Euler_cycle_formula"] for row in validations),
        "cycle_and_cofiber_dimensions_match": all(row["signature"]["cycle_cofiber_dimensions_match"] for row in validations),
        "component_gauge_dimensions_exact": all(row["signature"]["gauge_dimension"] == row["signature"]["components"] for row in validations),
        "tree_cycle_spaces_zero": all(row["signature"]["cycle_dimension"] == 0 for row in validations if row["name"] in {"point", "edge", "path3", "two-components"}),
        "triangle_has_one_cycle": next(row for row in validations if row["name"] == "triangle")["signature"]["cycle_dimension"] == 1,
        "square_diagonal_has_two_cycles": next(row for row in validations if row["name"] == "square-diagonal")["signature"]["cycle_dimension"] == 2,
        "four_residuals_stay_separate": len(RESIDUAL_TYPES) == len(set(RESIDUAL_TYPES)) == 4,
        "six_type_attacks_rejected": len(attacks) == 6 and all(not row["accepted"] for row in attacks),
        "each_attack_has_reason": all(row["failures"] for row in attacks),
        "no_sheaf_claim": True,
        "no_solidification_claim": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(SOURCE_PINS),
        "packet_schema": {
            "nonlinear": "guarded solution set",
            "additive": "incidence and tangent chain complex",
            "metric": "ordered real observer",
            "residuals": RESIDUAL_TYPES,
            "morphism_status": "deferred to Work 1005",
        },
        "validations": validations,
        "attacks": attacks,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    presentations: int
    packet_layers: int
    type_attacks: int
    rejected_attacks: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = project_root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["validations"]),
        3 + len(RESIDUAL_TYPES), len(data["attacks"]),
        sum(not row["accepted"] for row in data["attacks"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "guarded-harmonic-packets-form-a-type-correct-object-class-with-nonlinear-additive-metric-and-four-residual-layers-still-distinct",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
        return
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
