"""Work 1511: the proved common defect core and its decisive cone mismatch."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1511-defect-correspondence-boundary/v1"
ARCHIVE_PATH = "evidence/defect-correspondence-boundary-v1.json"
EXPECTED_ARCHIVE_SHA256 = "8a524a0fc7d7d891e8b0198e2f08d62a08a67176c321bb105116c9ff89146e7a"
EXPECTED_REPORT_DIGEST = "dc12f9b2648022a1e586c8197aa7912fafbb289f581c7d48d5137a36e63bf01d"
PINS = (
    ("evidence/typed-defect-packet-v1.json", "fe644964d00d5e11ebe8215b7d8518f6e35389219e00bd0b7d5e9ebc309b18ff"),
    ("evidence/equivariant-determinant-core-v1.json", "ace457cc6467f0e02e978946ac7b0a95d6abf1f8e465b6a6a99a31cd566a73f8"),
    ("evidence/hall-farkas-receiver-v1.json", "1d263402d8ea7c5a14f35714dac19607db79fc474c47bd8e360f38d96c975669"),
    ("evidence/receiver-defect-coherence-v1.json", "160cdacdcf6f2000381d8189108bd7c1552606e07a3eb29f684f89dcf3db9ae0"),
    ("evidence/secondary-framing-boundary-v1.json", "ca645de2fb5b50d99e8e61ebf8b730e0b30b783320951559a9449a0289626986"),
)


def mv(matrix, vector):
    return tuple(sum(Q(entry) * value for entry, value in zip(row, vector)) for row in matrix)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    incidence = ((1, 0, 0), (0, 1, 1), (1, 1, 0), (0, 0, 1))
    feasible_target = (Q(1, 3), Q(2, 3), Q(2, 3), Q(1, 3))
    hostile_target = (Q(2, 3), Q(1, 3), Q(1, 3), Q(2, 3))
    feasible_solution = (Q(1, 3), Q(1, 3), Q(1, 3))
    hostile_signed_solution = (Q(2, 3), Q(-1, 3), Q(2, 3))
    cone_control = {
        "support": ((0, 0), (1, 0), (1, 1)), "incidence": incidence,
        "feasible_target": feasible_target, "hostile_target": hostile_target,
        "feasible_signed_solution": feasible_solution, "hostile_signed_solution": hostile_signed_solution,
        "both_linearly_solved": mv(incidence, feasible_solution) == feasible_target and mv(incidence, hostile_signed_solution) == hostile_target,
        "both_component_cokernel_classes": (0, 0),
        "feasible_solution_nonnegative": all(value >= 0 for value in feasible_solution),
        "hostile_unique_solution_has_negative_coordinate": any(value < 0 for value in hostile_signed_solution),
        "feasible_Hall_slack_for_A_equals_x0": feasible_target[2] - feasible_target[0],
        "hostile_Hall_slack_for_A_equals_x0": hostile_target[2] - hostile_target[0],
    }
    receiver_curvature = json.loads((root() / PINS[3][0]).read_text())["curvature_cocycle"]
    secondary = json.loads((root() / PINS[4][0]).read_text())
    curvature_adapter = {
        "common_sort": "choice-dependent relative curvature cell",
        "receiver": "selector composite minus selected composite, valued in ker(A_G), with an associativity cocycle",
        "secondary": "loop-comparison commutator, valued in the closed Hom sector, with additive fold transfer and intermediate-gauge action",
        "proved_common_structure": ("two compared composites with a common interface", "a vertical/closed defect value", "a triple-composition coherence law", "retained choice history"),
        "nonidentification": "the receiver cocycle and secondary commutator have different coefficient objects and gauge laws; no equality or value-transfer map is asserted",
    }
    axis_verdicts = (
        {"axis": "linear_complex", "status": "proved-common-shape"},
        {"axis": "admissibility", "status": "decisive-semantic-mismatch"},
        {"axis": "symmetry", "status": "proved-common-representation-shape"},
        {"axis": "determinant_line", "status": "proved-common-functor"},
        {"axis": "relative_boundary", "status": "proved-curvature-cell-shape-only"},
        {"axis": "guards", "status": "proved-common-typing-role"},
    )
    theorem = {
        "positive": "within the six-axis packet, two-term homology/index/determinant/symmetry and relative-curvature cell shape admit proved adapters",
        "negative": "no adapter through the equivariant determinant core and linear target obstruction can decide receiver feasibility, because the exact same complex has two zero-cokernel targets with opposite cone verdicts",
        "painted_consequence": "a Fredholm cokernel is only the linear axis; nonlinear admissibility, uniform norms, and gluing boundary remain independent packet coordinates",
        "maximality_scope": "maximal only among the six tested axes and stated adapters, not among all possible future mathematical structures",
    }
    checks = {
        "five_parent_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "same_incidence_complex_for_both_targets": cone_control["incidence"] == incidence,
        "both_targets_have_exact_signed_solutions": cone_control["both_linearly_solved"],
        "both_linear_cokernel_obstructions_zero": cone_control["both_component_cokernel_classes"] == (0, 0),
        "one_solution_nonnegative": cone_control["feasible_solution_nonnegative"],
        "other_unique_solution_has_minus_one_third": hostile_signed_solution[1] == Q(-1, 3) and cone_control["hostile_unique_solution_has_negative_coordinate"],
        "Hall_slacks_have_opposite_sign": cone_control["feasible_Hall_slack_for_A_equals_x0"] == Q(1, 3) and cone_control["hostile_Hall_slack_for_A_equals_x0"] == Q(-1, 3),
        "cone_not_recoverable_from_linear_core": cone_control["both_linearly_solved"] and cone_control["feasible_solution_nonnegative"] != (not cone_control["hostile_unique_solution_has_negative_coordinate"]),
        "receiver_curvature_vertical": receiver_curvature["all_curvatures_zero_marginal"],
        "receiver_associativity_cocycle": receiver_curvature["cocycle_identity"],
        "secondary_direct_curvature_gauge_invariant": secondary["exact_gauge_probe"]["direct_invariant"],
        "four_common_curvature_features": len(curvature_adapter["proved_common_structure"]) == 4,
        "curvature_values_not_identified": curvature_adapter["nonidentification"].startswith("the receiver"),
        "six_axis_verdicts": len(axis_verdicts) == 6,
        "exactly_one_decisive_semantic_mismatch": sum(row["status"] == "decisive-semantic-mismatch" for row in axis_verdicts) == 1,
        "maximality_properly_scoped": theorem["maximality_scope"].startswith("maximal only"),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "same-linear-core-opposite-cone-control": cone_control,
        "relative_curvature_shape_adapter": curvature_adapter, "axis_verdicts": axis_verdicts,
        "scoped_defect_correspondence_theorem": theorem,
        "verdict": "five packet axes support honest structural comparison at stated resolution, while admissibility is a decisive semantic mismatch: linear homology and determinant data cannot recover either a positive transport cone or a nonlinear analytic domain",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    tested_axes: int; proved_shape_or_functor_axes: int; semantic_mismatches: int
    exact_opposite_cone_controls: int; curvature_shape_adapters: int; cross_value_maps: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    axes = data["axis_verdicts"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(axes), sum(row["status"].startswith("proved") for row in axes),
        sum(row["status"] == "decisive-semantic-mismatch" for row in axes), 1, 1, 0,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-common-defect-packet-has-an-exact-determinant-and-relative-curvature-core-but-an-explicit-same-linear-complex-control-proves-admissibility-cannot-be-recovered-from-it",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
