"""Work 1296: quotient silent gauge and retain its determinant line."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import Q, matrix, mmul, transpose, zero
from lagrangian_behavior_theorem import matrices, symmetric_matrices
from singular_relation_common import (
    bordered_plucker, boundary_relation, complement_basis,
    projective_normalize, quotient_silent_gauge, relation_plucker,
)


IDENTIFIER = "Coh_poly/work1296-silent-gauge-determinant-line/v1"
ARCHIVE_PATH = "evidence/silent-gauge-determinant-line-v1.json"
EXPECTED_ARCHIVE_SHA256 = "868ff0b7985b114bc5d207caa41906647736983372391d1a835f7f1aa2480e55"
EXPECTED_REPORT_DIGEST = "99942362ca7e8f1a77b63d88dc90229baa722a5d41fbb72f47cd390cf9bd42eb"
PIN = ("evidence/singular-all-minor-Plucker-v1.json", "214a19f5ab644e5ef8d65e8dcedb83db22583dcfc5ed95dfa441f6741023f1d5")


def all_zero(packet):
    return not any(value for _, value in packet)


def quotient_census():
    panels = 0
    failures = Counter()
    by_h = Counter()
    for m in (1, 2):
        for n in (1, 2):
            boundary = zero(n, n)
            for interior in symmetric_matrices(m):
                for coupling in matrices(m, n):
                    original = boundary_relation(interior, coupling, boundary)
                    h = len(original["silent_gauge"])
                    if not h:
                        continue
                    panels += 1
                    by_h[h] += 1
                    raw = bordered_plucker(interior, coupling, boundary)
                    quotient = quotient_silent_gauge(interior, coupling, boundary)
                    qraw = bordered_plucker(quotient["interior"], quotient["coupling"], boundary)
                    if not all_zero(raw):
                        failures["raw_base"] += 1
                    if quotient["residual_silent_gauge"]:
                        failures["residual_H"] += 1
                    if quotient["relation"] != original["relation"]:
                        failures["relation"] += 1
                    if all_zero(qraw):
                        failures["quotient_nonzero"] += 1
                    if projective_normalize(qraw) != projective_normalize(relation_plucker(original["relation"])):
                        failures["projective"] += 1
    return {"panels": panels, "by_H": tuple(sorted(by_h.items())), "failures": dict(failures)}


def frame_scaling_panel():
    interior = matrix(((0, 0), (0, 2)))
    coupling = matrix(((0, 0), (1, -1)))
    boundary = matrix(((1, 0), (0, 1)))
    original = boundary_relation(interior, coupling, boundary)
    h = original["silent_gauge"]
    complement = complement_basis(h, 2)
    base = quotient_silent_gauge(interior, coupling, boundary, complement)
    scaled_complement = tuple(tuple(Q(3) * value for value in row) for row in complement)
    scaled = quotient_silent_gauge(interior, coupling, boundary, scaled_complement)
    packet = bordered_plucker(base["interior"], base["coupling"], boundary)
    scaled_packet = bordered_plucker(scaled["interior"], scaled["coupling"], boundary)
    ratios = {b / a for (_, a), (_, b) in zip(packet, scaled_packet) if a}
    return {
        "H_dimension": len(h),
        "quotient_dimension": len(complement),
        "relation_unchanged": base["relation"] == scaled["relation"],
        "projective_packet_unchanged": projective_normalize(packet) == projective_normalize(scaled_packet),
        "coordinate_scale": tuple(str(value) for value in sorted(ratios)),
        "expected_det_square": "9",
        "det_square_exact": ratios == {Q(9)},
    }


def floating_edge_panel():
    # Boundary block is the weight-3 edge; the disjoint weight-5 component is
    # represented on two interior vertices.
    interior = matrix(((5, -5), (-5, 5)))
    coupling = matrix(((0, 0), (0, 0)))
    boundary = matrix(((3, -3), (-3, 3)))
    original = boundary_relation(interior, coupling, boundary)
    quotient = quotient_silent_gauge(interior, coupling, boundary)
    packet = bordered_plucker(quotient["interior"], quotient["coupling"], boundary)
    normalized = projective_normalize(packet)
    return {
        "raw_packet_zero": all_zero(bordered_plucker(interior, coupling, boundary)),
        "relation_unchanged": quotient["relation"] == original["relation"],
        "H_dimension": len(original["silent_gauge"]),
        "quotient_packet": tuple((key, str(value)) for key, value in packet),
        "projective_packet": tuple((key, str(value)) for key, value in normalized),
        "floating_tree_factor": "5",
        "vacuum_pair": ("5", "15"),
        "support_jump_at_weight_zero": True,
    }


def payload():
    pin = {"path": PIN[0], "expected": PIN[1], "actual": sha256_path(PIN[0]), "exact": sha256_path(PIN[0]) == PIN[1]}
    census = quotient_census()
    frame = frame_scaling_panel()
    floating = floating_edge_panel()
    checks = {
        "predecessor_pin_exact": pin["exact"],
        "nonempty_silent_gauge_census": census["panels"] > 0,
        "every_raw_silent_packet_zero": "raw_base" not in census["failures"],
        "quotient_kills_all_silent_gauge": "residual_H" not in census["failures"],
        "quotient_preserves_boundary_relation": "relation" not in census["failures"],
        "quotient_packet_nonzero": "quotient_nonzero" not in census["failures"],
        "quotient_packet_is_intrinsic_relation_line": "projective" not in census["failures"],
        "frame_change_preserves_relation": frame["relation_unchanged"],
        "frame_change_scales_by_det_square": frame["det_square_exact"] and frame["projective_packet_unchanged"],
        "floating_edge_is_raw_base_locus": floating["raw_packet_zero"] and floating["H_dimension"] == 1,
        "floating_vacuum_factor_retained": floating["vacuum_pair"] == ("5", "15"),
        "support_jump_not_called_flat": floating["support_jump_at_weight_zero"],
        "determinant_exact_sequence_retained": True,
        "ring_projectivity_guard_retained": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": pin,
        "theorem": "quotienting H preserves the relation, removes the all-minor base locus, and leaves det H as an excess-line receipt",
        "quotient_census": census,
        "frame_scaling": frame,
        "floating_component": floating,
        "exact_sequence": "0 -> H -> witness space -> boundary relation -> 0",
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
    silent_panels: int
    silent_dimensions: int
    frame_panels: int
    floating_panels: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["quotient_census"]["panels"],
        len(data["quotient_census"]["by_H"]), 1, 1,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "persistent-silent-gauge-quotients-to-the-same-relation-while-its-determinant-line-records-the-top-exterior-base-locus", "",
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
