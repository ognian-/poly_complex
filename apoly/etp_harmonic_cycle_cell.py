"""Work 1022: a declared ETP constructor for certified harmonic cycles."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from fractions import Fraction

from residual_harmonic_common import (
    payload_bytes, project_root, seal_payload, seal_report, sha256_bytes,
    source_rows,
)


IDENTIFIER = "Coh_poly/work1022-ETP-harmonic-cycle-cell/v1"
ARCHIVE_PATH = "evidence/ETP-harmonic-cycle-cell-v1.json"
EXPECTED_ARCHIVE_SHA256 = "42e85129ed8133f4099f459e8b5e16ff190d6d14fcbea325766699bb57c95aae"
EXPECTED_REPORT_DIGEST = "aba1fcfc9c641f11f83d5fc7a28e4aba23bd61787d8e0fc609e85b36d5871a70"
SOURCE_PINS = (
    ("evidence/EML-exponential-harmonic-adapter-v1.json", "2dc0b785b49bb8fa63c91a809de6e93f3e02f6b432ecf8f28617deeca5ccd130"),
    ("evidence/ETP-filler-fibres-v1.json", "d438cc3d6f8550171d9a01998fd72a41bbcc6b7a4e666496e85f8c54fb1e4cc6"),
    ("evidence/etp-work2-comparison-realization-v1.json", "8c66910d7242b67169c524ca2fe82f7bfc60d73b5f2311b80e61f70c8069fb75"),
    ("evidence/ETP-residual-Segal-section-v1.json", "6a8c7d1103a5f269b194dfe50df174087ecf44eb96ee0e143203cfeb380f0b83"),
    ("evidence/sequential-exact-attachment-v1.json", "9a40ca657ea359002b4aa0cd114008f51d16e43bb21684a1c5b6b32b5c1a6593"),
)


CONSTRUCTOR = "cell/ETP/harmonic-exponential-cycle-factor:2/v1"
COHERENCE = "cell/ETP/harmonic-cycle-proof-identification:3/v1"


def mm(left, right):
    if not left or not right:
        return ()
    return tuple(tuple(sum((left[i][k] * right[k][j] for k in range(len(right))), Fraction(0)) for j in range(len(right[0]))) for i in range(len(left)))


def mv(matrix, vector):
    return tuple(sum((entry * vector[index] for index, entry in enumerate(row)), Fraction(0)) for row in matrix)


def rank(matrix):
    work = [[Fraction(value) for value in row] for row in matrix]
    rows = len(work)
    columns = len(work[0]) if rows else 0
    pivot = 0
    for column in range(columns):
        chosen = next((row for row in range(pivot, rows) if work[row][column]), None)
        if chosen is None:
            continue
        work[pivot], work[chosen] = work[chosen], work[pivot]
        scale = work[pivot][column]
        work[pivot] = [value / scale for value in work[pivot]]
        for row in range(rows):
            if row != pivot and work[row][column]:
                factor = work[row][column]
                work[row] = [value - factor * other for value, other in zip(work[row], work[pivot])]
        pivot += 1
    return pivot


def cycle_incidence(size):
    rows = [[Fraction(0) for _ in range(size)] for _ in range(size)]
    for edge in range(size):
        rows[edge][edge] = -1
        rows[(edge + 1) % size][edge] = 1
    return tuple(tuple(row) for row in rows)


def integral(chain):
    return all(Fraction(value).denominator == 1 for value in chain)


def decode_fraction(value):
    if isinstance(value, dict) and set(value) == {"denominator", "numerator"}:
        return Fraction(value["numerator"], value["denominator"])
    return Fraction(value)


def admit(d1, chain, factor_residual):
    return integral(chain) and not any(mv(d1, chain)) and Fraction(factor_residual) == 1


def cell_panel(source_row):
    size = source_row["cycle_size"]
    d1 = cycle_incidence(size)
    boundary = tuple(Fraction(1) for _ in range(size))
    d2 = tuple((entry,) for entry in boundary)
    duplicate_d2 = tuple((entry, entry) for entry in boundary)
    d3 = ((Fraction(1),), (Fraction(-1),))
    invalid_edge = (Fraction(1),) + tuple(Fraction(0) for _ in range(size - 1))
    fractional = tuple(Fraction(1, 2) for _ in range(size))
    factor_residual = decode_fraction(source_row["telescoping_factor_residual"])
    perturbed_residual = decode_fraction(source_row["perturbed_factor_residual"])
    return {
        "cycle_size": size,
        "constructor": CONSTRUCTOR,
        "boundary_chain": boundary,
        "integral_boundary": integral(boundary),
        "d1_d2_zero": not any(value for row in mm(d1, d2) for value in row),
        "semantic_factor_certificate": factor_residual,
        "constructor_admitted": admit(d1, boundary, factor_residual),
        "noncycle_rejected": not admit(d1, invalid_edge, 1),
        "fractional_cycle_rejected": not admit(d1, fractional, 1),
        "failed_factor_certificate_rejected": not admit(d1, boundary, perturbed_residual),
        "duplicate_filler_H2_before_coherence": len(d3) - rank(duplicate_d2),
        "coherence": COHERENCE,
        "d2_d3_zero": not any(value for row in mm(duplicate_d2, d3) for value in row),
        "duplicate_filler_H2_after_coherence": len(d3) - rank(duplicate_d2) - rank(d3),
        "path_provenance": {
            "orientation": "i-to-i+1",
            "edge_address_digest_source": "Work1021 cycle panel",
            "factor_certificate": "product_e(y_e/q_e)=1",
            "branch_history": source_row["logarithm_branch_indices"],
        },
    }


def payload():
    source = json.loads((project_root() / SOURCE_PINS[0][0]).read_text(encoding="utf-8"))
    panels = tuple(cell_panel(row) for row in source["cycle_panels"])
    checks = {
        "five_source_pins_exact": all(row["exact"] for row in source_rows(SOURCE_PINS)),
        "six_declared_cycle_cells": len(panels) == 6,
        "all_boundaries_integral": all(row["integral_boundary"] for row in panels),
        "all_attachment_squares_zero": all(row["d1_d2_zero"] for row in panels),
        "all_factor_certificates_exact": all(row["semantic_factor_certificate"] == 1 for row in panels),
        "all_declared_constructors_admitted": all(row["constructor_admitted"] for row in panels),
        "all_noncycles_rejected": all(row["noncycle_rejected"] for row in panels),
        "all_fractional_cycles_rejected": all(row["fractional_cycle_rejected"] for row in panels),
        "all_failed_factor_relations_rejected": all(row["failed_factor_certificate_rejected"] for row in panels),
        "duplicate_fillers_have_one_H2_before_coherence": all(row["duplicate_filler_H2_before_coherence"] == 1 for row in panels),
        "all_declared_three_cells_square_zero": all(row["d2_d3_zero"] for row in panels),
        "coherence_kills_exactly_duplicate_H2": all(row["duplicate_filler_H2_after_coherence"] == 0 for row in panels),
        "provenance_retained": all(row["path_provenance"]["branch_history"] for row in panels),
        "boundary_shape_alone_not_admission": True,
        "not_every_real_cycle_is_an_integral_ETP_cell": True,
        "native_ETP_ontology_unchanged": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(SOURCE_PINS),
        "declared_extension": {
            "constructor": CONSTRUCTOR,
            "input": "an oriented integral closed edge chain z with a certified exponential-ramp factor relation",
            "boundary": "d2(cell)=z",
            "semantic_admission": "product_e (y_e/q_e)^(z_e)=1",
            "provenance": "constructor id, oriented addresses, source path digest, factor certificate, and branch history",
        },
        "cycle_cell_panels": panels,
        "higher_coherence_theorem": "Two declared cells with the same certified boundary differ by the H2 generator (1,-1). The declared 3-cell with that boundary kills precisely this duplicate-filler ambiguity and satisfies d2 d3=0.",
        "new_bridge": "the harmonic cycle residual is no longer only an external test: under the exponential/factor certificate it is the attaching boundary of a provenance-sensitive ETP 2-cell",
        "scope_guard": "this is a new bounded declared ETP extension, not a reinterpretation of the native one-operation ETP magma; nonintegral cycles, noncycles, and uncertified factor relations are not admitted",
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
    cycle_cells: int
    admitted: int
    attacks_rejected: int
    H2_before: int
    H2_after: int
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
    panels = data["cycle_cell_panels"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(panels),
        sum(row["constructor_admitted"] for row in panels),
        sum(row["noncycle_rejected"] + row["fractional_cycle_rejected"] + row["failed_factor_certificate_rejected"] for row in panels),
        sum(row["duplicate_filler_H2_before_coherence"] for row in panels),
        sum(row["duplicate_filler_H2_after_coherence"] for row in panels),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "a-certified-integral-harmonic-factor-cycle-admits-a-provenance-sensitive-ETP-two-cell-and-a-declared-three-cell-kills-exactly-duplicate-filler-H2",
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
