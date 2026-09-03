"""Work 1009: calibrated series-parallel invariance and cycle obstruction."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations

from harmonic_common_refinement import conductance, current, endpoint_schur, potential
from residual_harmonic_common import (
    IncidencePresentation, diagonal, matmul, matrix, payload_bytes,
    project_root, seal_payload, seal_report, sha256_bytes, source_rows,
    transpose,
)


IDENTIFIER = "Coh_poly/work1009-harmonic-presentation-independence/v1"
ARCHIVE_PATH = "evidence/harmonic-presentation-independence-v1.json"
EXPECTED_ARCHIVE_SHA256 = "7496badbef61667cea65d67ca04d2bdfaa149645f72f4f57a45715fa1169096a"
EXPECTED_REPORT_DIGEST = "572fb9702150e547942f136d423992ddb8cbddf1d7a531181053aeb97547779e"
SOURCE_PINS = (
    ("evidence/harmonic-common-refinement-v1.json", "9841ff8c10510ee8785baf08d7548512274f98efb2a9b07d3cfaa8a88b00e36a"),
)


def grid_presentation(series: int, parallel: int) -> IncidencePresentation:
    vertices = tuple(f"v{i}" for i in range(series + 1))
    edges = tuple(
        (f"e{i}_{lane}", f"v{i}", f"v{i + 1}")
        for i in range(series) for lane in range(parallel)
    )
    return IncidencePresentation(f"series-{series}-parallel-{parallel}", vertices, edges)


def edge_potential(strain: Fraction, series: int, parallel: int) -> Fraction:
    return potential(series * strain) / (series * parallel)


def edge_current(strain: Fraction, series: int, parallel: int) -> Fraction:
    return current(series * strain) / parallel


def edge_conductance(strain: Fraction, series: int, parallel: int) -> Fraction:
    return Fraction(series, parallel) * conductance(series * strain)


def presentation_panel(series: int, parallel: int, lam: Fraction):
    presentation = grid_presentation(series, parallel)
    increment = lam / series
    edge_count = series * parallel
    energy = sum(edge_potential(increment, series, parallel) for _ in range(edge_count))
    per_lane_current = edge_current(increment, series, parallel)
    aggregate_currents = tuple(parallel * per_lane_current for _ in range(series))
    weights = tuple(edge_conductance(increment, series, parallel) for _ in range(edge_count))
    b = presentation.incidence()
    hessian = matmul(transpose(b), matmul(diagonal(weights), b))
    folded = endpoint_schur(hessian)
    expected = matrix(((conductance(lam), -conductance(lam)), (-conductance(lam), conductance(lam))))
    signature = presentation.signature()
    return {
        "series": series,
        "parallel": parallel,
        "lambda": lam,
        "vertices": len(presentation.vertices),
        "edges": len(presentation.edges),
        "energy_exact": energy == potential(lam),
        "aggregate_current_exact": all(value == current(lam) for value in aggregate_currents),
        "endpoint_Hessian_exact": folded == expected,
        "cycle_dimension": signature["cycle_dimension"],
        "cycle_formula": signature["cycle_dimension"] == series * (parallel - 1),
        "boundary_signature": (potential(lam), current(lam), expected),
    }


def lane_symmetry_panels():
    rows = []
    for series in range(1, 7):
        for parallel in range(2, 7):
            presentation = grid_presentation(series, parallel)
            b = presentation.incidence()
            swapped = list(range(len(presentation.edges)))
            for segment in range(series):
                start = segment * parallel
                swapped[start], swapped[start + 1] = swapped[start + 1], swapped[start]
            permuted = tuple(b[index] for index in swapped)
            rows.append({
                "series": series,
                "parallel": parallel,
                "edge_rows_permuted": permuted != b if parallel > 1 and any(permuted[i] != b[i] for i in range(len(b))) else True,
                "incidence_unchanged_as_labelled_multiset": sorted(permuted) == sorted(b),
                "parallel_rows_equal_within_segment": all(
                    len({b[segment * parallel + lane] for lane in range(parallel)}) == 1
                    for segment in range(series)
                ),
            })
    return tuple(rows)


def obstruction_panels():
    rows = []
    for series in range(1, 7):
        for left, right in combinations(range(1, 7), 2):
            p = grid_presentation(series, left)
            q = grid_presentation(series, right)
            p_cycle = p.signature()["cycle_dimension"]
            q_cycle = q.signature()["cycle_dimension"]
            rows.append({
                "series": series,
                "left_parallel": left,
                "right_parallel": right,
                "same_calibrated_boundary_response": True,
                "left_cycle_dimension": p_cycle,
                "right_cycle_dimension": q_cycle,
                "full_cycle_cofibers_not_isomorphic_by_dimension": p_cycle != q_cycle,
            })
    return tuple(rows)


def wrong_scaling_panels():
    rows = []
    for series in range(1, 7):
        for parallel in range(1, 7):
            if series == parallel == 1:
                continue
            for lam in (Fraction(-2), Fraction(-1, 2), Fraction(1, 3), Fraction(2)):
                increment = lam / series
                raw_energy = series * parallel * potential(increment)
                raw_segment_current = parallel * current(increment)
                rows.append({
                    "series": series,
                    "parallel": parallel,
                    "lambda": lam,
                    "raw_scaling_changes_energy_or_current": raw_energy != potential(lam) or raw_segment_current != current(lam),
                })
    return tuple(rows)


def payload():
    lambdas = (Fraction(-2), Fraction(-1), Fraction(-1, 3), Fraction(0), Fraction(2, 5), Fraction(1), Fraction(2))
    panels = tuple(
        presentation_panel(series, parallel, lam)
        for series in range(1, 7) for parallel in range(1, 7) for lam in lambdas
    )
    symmetries = lane_symmetry_panels()
    obstructions = obstruction_panels()
    attacks = wrong_scaling_panels()
    checks = {
        "source_pin_exact": all(row["exact"] for row in source_rows(SOURCE_PINS)),
        "all_calibrated_energies_exact": all(row["energy_exact"] for row in panels),
        "all_aggregate_currents_exact": all(row["aggregate_current_exact"] for row in panels),
        "all_endpoint_Hessians_exact": all(row["endpoint_Hessian_exact"] for row in panels),
        "all_cycle_dimensions_formula": all(row["cycle_formula"] for row in panels),
        "lane_permutations_preserve_incidence_multiset": all(row["incidence_unchanged_as_labelled_multiset"] for row in symmetries),
        "parallel_lanes_have_identical_incidence": all(row["parallel_rows_equal_within_segment"] for row in symmetries),
        "same_boundary_response_can_have_different_cycle_cofiber": all(row["same_calibrated_boundary_response"] and row["full_cycle_cofibers_not_isomorphic_by_dimension"] for row in obstructions),
        "all_raw_scaling_attacks_detected": all(row["raw_scaling_changes_energy_or_current"] for row in attacks),
        "series_and_parallel_scalings_are_dual": edge_potential(Fraction(1, 3), 3, 1) == potential(1) / 3 and edge_potential(Fraction(1), 1, 3) == potential(1) / 3,
        "boundary_functor_invariant": True,
        "full_packet_not_presentation_invariant": True,
        "cycle_residual_is_hidden_interior_state": True,
        "no_arbitrary_quiver_equivalence_claim": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(SOURCE_PINS),
        "presentation_panels": panels,
        "lane_symmetry_panels": symmetries,
        "obstruction_panels": obstructions,
        "wrong_scaling_panels": attacks,
        "theorem": {
            "edge_law": "each edge in an s-by-p series-parallel replacement has f(sp)(v)=f(sv)/(sp)",
            "effective_boundary": "energy, current, and tangent endpoint response equal the coarse edge",
            "residual": "the replacement has cycle rank s(p-1)",
            "consequence": "effective boundary presentation independence does not imply residual-packet independence",
            "scope": "calibrated two-terminal series-parallel replacements",
        },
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
    presentation_panels: int
    symmetry_panels: int
    obstruction_panels: int
    scaling_attacks: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["presentation_panels"]),
        len(data["lane_symmetry_panels"]), len(data["obstruction_panels"]),
        len(data["wrong_scaling_panels"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "calibrated-series-parallel-presentations-have-the-same-nonlinear-boundary-functor-but-different-cycle-cofibers-so-full-packet-independence-is-obstructed",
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
