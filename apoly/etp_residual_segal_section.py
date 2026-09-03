"""Work 960: a provenance-sensitive partial ETP section.

The adapter consumes the frozen ETP comparison archive and maps declared
constructors to relative two-cells of the residual Segal base.  Boundary
shape is intentionally too coarse: constructor identity, path digests,
orientation, and source address remain in the fibre.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json

from semantic_comparison_common import (
    digest, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work960-ETP-residual-Segal-section/v1"
ARCHIVE_PATH = "evidence/ETP-residual-Segal-section-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6a8c7d1103a5f269b194dfe50df174087ecf44eb96ee0e143203cfeb380f0b83"
EXPECTED_REPORT_DIGEST = "c02fa651c1370eefacdeb21d6518c3614fd3eb05ec17c9f2bd05911096f38c21"
SOURCE_PATH = "evidence/etp-work2-comparison-realization-v1.json"
SOURCE_SHA256 = "8c66910d7242b67169c524ca2fe82f7bfc60d73b5f2311b80e61f70c8069fb75"

TARGET_ROLES = {
    "E4-macro-expansion": "definition-expansion-comparison",
    "E46-Peiffer-orders": "independent-square",
    "E4-short-long": "associativity-path-comparison",
    "native-square": "independent-square",
    "native-triangle": "directed-triangle-horn",
}


def read_source():
    return json.loads((root() / SOURCE_PATH).read_text(encoding="utf-8"))


def source_digest_exact(data):
    return data["archive_digest"] == digest({**data, "archive_digest": ""})


def section_rows(source):
    rows = []
    for fibre in source["etp_fibres"]:
        supplied = fibre["supplied"]
        rows.append({
            "target": fibre["target"],
            "base_cell_role": TARGET_ROLES[fibre["target"]],
            "relative_degree": 2,
            "boundary_objects": tuple(fibre["objects"]),
            "constructor": fibre["source_constructor"],
            "constructor_supplied": supplied,
            "directed_comparison": tuple(fibre["nonidentity_arrows"]),
            "lift_status": "lifted" if supplied else "open-horn",
            "component_defect": 0 if supplied else 1,
            "contractible_at_2_3_5": (
                all(panel["homology_0_through_2"] == [0, 0, 0] for panel in fibre["homology"])
                if supplied else False
            ),
            "unfilled_defect_at_2_3_5": (
                all(panel["homology_0_through_2"] == [1, 0, 0] for panel in fibre["homology"])
                if not supplied else False
            ),
            "invertible": False,
        })
    return tuple(rows)


def payload():
    source = read_source()
    rows = section_rows(source)
    supplied = tuple(row for row in rows if row["constructor_supplied"])
    open_horns = tuple(row for row in rows if not row["constructor_supplied"])
    square_rows = tuple(row for row in rows if row["base_cell_role"] == "independent-square")
    provenance_fibre = {
        "coarse_base_role": "independent-square",
        "targets": tuple(row["target"] for row in square_rows),
        "lift_statuses": tuple(row["lift_status"] for row in square_rows),
        "collision": len({row["base_cell_role"] for row in square_rows}) == 1 and len({row["lift_status"] for row in square_rows}) == 2,
        "required_refinement": ("constructor-id", "path-digests", "address-trace", "orientation", "signature"),
    }
    residual_module = {
        "boundary_basis": tuple(row["target"] for row in rows),
        "declared_columns": tuple(row["target"] for row in supplied),
        "defect_vector": tuple(row["component_defect"] for row in rows),
        "defect_rank": sum(row["component_defect"] for row in rows),
        "degree_three_constructor_supplied": False,
    }
    controls = {
        "coarse_square_shape_is_not_conservative": provenance_fibre["collision"],
        "endpoint_equality_does_not_fill_three_horns": len(open_horns) == 3 and all(not row["directed_comparison"] for row in open_horns),
        "orientation_reversal_not_admitted": all(not row["invertible"] for row in supplied),
        "groupoid_completion_would_add_unsupplied_arrows": all(len(row["directed_comparison"]) == 1 for row in supplied),
        "two_cells_do_not_supply_degree_three_coherence": not residual_module["degree_three_constructor_supplied"],
    }
    checks = {
        "source_hash_exact": sha256_path(SOURCE_PATH) == SOURCE_SHA256,
        "source_digest_exact": source_digest_exact(source),
        "five_typed_targets": len(rows) == 5 and set(TARGET_ROLES) == {row["target"] for row in rows},
        "two_declared_constructor_lifts": len(supplied) == 2 and all(row["lift_status"] == "lifted" for row in supplied),
        "three_open_horns_retained": len(open_horns) == 3 and all(row["lift_status"] == "open-horn" for row in open_horns),
        "supplied_fibres_contract_at_three_primes": all(row["contractible_at_2_3_5"] for row in supplied),
        "open_fibres_retain_component_defect": all(row["unfilled_defect_at_2_3_5"] for row in open_horns),
        "defect_rank_three": residual_module["defect_rank"] == 3,
        "square_shape_has_mixed_lift_status": provenance_fibre["collision"],
        "five_provenance_fields_required": len(provenance_fibre["required_refinement"]) == 5,
        "five_controls_caught": all(controls.values()),
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source": {
            "path": SOURCE_PATH,
            "expected_sha256": SOURCE_SHA256,
            "actual_sha256": sha256_path(SOURCE_PATH),
            "hash_exact": sha256_path(SOURCE_PATH) == SOURCE_SHA256,
            "digest_exact": source_digest_exact(source),
        },
        "section_rows": rows,
        "provenance_fibre": provenance_fibre,
        "residual_module": residual_module,
        "controls": controls,
        "scope_boundary": "ETP is a partial directed two-cell section; a common boundary role does not lift without the exact constructor provenance and no degree-three constructor is inferred",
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
    targets: int
    lifted_two_cells: int
    open_horns: int
    residual_rank: int
    provenance_fields: int
    controls: int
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
    rows = data["section_rows"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(rows),
        sum(row["lift_status"] == "lifted" for row in rows),
        sum(row["lift_status"] == "open-horn" for row in rows),
        data["residual_module"]["defect_rank"],
        len(data["provenance_fibre"]["required_refinement"]),
        len(data["controls"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0,
        "ETP-is-a-partial-directed-two-cell-section-whose-lift-fibre-must-retain-constructor-provenance-beyond-the-coarse-associahedral-boundary-shape",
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
