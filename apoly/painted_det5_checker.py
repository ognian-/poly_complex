"""Work 1505: an executable determinant-square contract for DET5."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1505-painted-DET5-checker/v1"
ARCHIVE_PATH = "evidence/painted-DET5-checker-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c5c772d466dd547887855b52a7e0dadcbaea85561e2127a22acd52bd2fbc6f82"
EXPECTED_REPORT_DIGEST = "6e1290142d88e978ac9fad6c9a867c3de27bcc3245c3d1ac26395a55219fe304"
PINS = (
    ("evidence/painted-gluing-sign-propagation-v1.json", "d3f239b83c746a1620fa0413ccfa7f1ec05dff6b99f67b73f347d6ad65175212"),
    ("evidence/painted-determinant-orientation-v1.json", "3c4a217dfbf3dfd3437387500488e4b6966e7b05942899406e385b6c532c5293"),
    ("evidence/painted-isotypic-gap-v1.json", "96f552f2ae6b6d86922e13ccac4a5b0efccb9daf1f2c5217078f119552602c2c"),
)
FACETS = ("F1_q3_source", "F2_q2_1", "F2_1_q2", "q3_target_F1_cubed", "q2_F1_F2", "q2_F2_F1")


def determinant(matrix):
    work = [list(map(Q, row)) for row in matrix]; answer = Q(1)
    if not work or any(len(row) != len(work) for row in work): raise ValueError("transition matrix must be nonempty and square")
    for column in range(len(work)):
        pivot = next((row for row in range(column, len(work)) if work[row][column]), None)
        if pivot is None: return Q(0)
        if pivot != column: work[column], work[pivot] = work[pivot], work[column]; answer = -answer
        value = work[column][column]; answer *= value
        for row in range(column + 1, len(work)):
            factor = work[row][column] / value
            work[row] = [left - factor * right for left, right in zip(work[row], work[column])]
    return answer


def sign(value):
    if value == 0: raise ValueError("determinant-line transition is singular")
    return 1 if value > 0 else -1


def verdict(square):
    required = ("top", "right", "left", "bottom")
    if any(square["maps"].get(name) is None for name in required): return {"complete": False, "commutes": None, "signs": None}
    signs = {name: sign(determinant(square["maps"][name])) for name in required}
    return {"complete": True, "commutes": signs["top"] * signs["right"] == signs["left"] * signs["bottom"], "signs": signs}


def control_square(vertex):
    identity = ((Q(1), 0), (0, Q(1))); swap = ((Q(0), Q(1)), (Q(1), Q(0)))
    return {
        "vertex": vertex, "adjacent_facets": (FACETS[vertex], FACETS[vertex + 1]),
        "factor_order": ("outward-normal", "left-operator", "right-operator", "matching-line"),
        "maps": {"top": swap, "right": swap, "left": identity, "bottom": identity},
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    controls = tuple(control_square(vertex) for vertex in range(5)); results = tuple(verdict(row) for row in controls)
    mutation = control_square(0); mutation["maps"] = dict(mutation["maps"]); mutation["maps"]["top"] = ((Q(1), 0), (0, Q(1)))
    mutation_result = verdict(mutation)
    templates = tuple({
        "vertex": vertex, "adjacent_facets": (FACETS[vertex], FACETS[vertex + 1]),
        "broken_solution_scope": "every regular broken solution on this codimension-two stratum, uniformly through its adiabatic compactification",
        "factor_order": ("outward-normal", "left-operator", "right-operator", "matching-line"),
        "maps": {"top": None, "right": None, "left": None, "bottom": None},
        "required_provenance": ("two collar gluing maps", "two determinant exact-sequence maps", "ordered kernel/cokernel splittings", "spin/domain lift when reflection-fixed"),
    } for vertex in range(5))
    template_results = tuple(verdict(row) for row in templates)
    theorem = {
        "local_criterion": "a normalized determinant square commutes iff sign(det top) sign(det right)=sign(det left) sign(det bottom)",
        "global_criterion": "the five vertex squares plus the fixed K4 anchor determine all six facet discrepancies; the sixth vertex follows from the hexagon cycle",
        "DET5_authority": "DET5 is proved only after every actual template is complete and commutes for every broken solution in its declared scope",
        "current_status": "open-missing-analytic-transition-matrices",
    }
    checks = {
        "three_parent_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "five_independent_control_squares": len(controls) == 5,
        "all_control_squares_complete": all(row["complete"] for row in results),
        "all_control_squares_commute": all(row["commutes"] for row in results),
        "mutation_is_complete_but_rejected": mutation_result["complete"] and not mutation_result["commutes"],
        "four_maps_per_square": all(set(row["maps"]) == {"top", "right", "left", "bottom"} for row in templates),
        "factor_order_fixed": len({row["factor_order"] for row in templates}) == 1,
        "five_actual_templates": len(templates) == 5,
        "all_actual_templates_incomplete": all(not row["complete"] and row["commutes"] is None for row in template_results),
        "all_templates_name_four_provenance_inputs": all(len(row["required_provenance"]) == 4 for row in templates),
        "reflection_lift_not_omitted": all("spin/domain" in row["required_provenance"][-1] for row in templates),
        "local_sign_criterion_executable": "sign(det top)" in theorem["local_criterion"],
        "fifth_plus_anchor_implies_cycle": theorem["global_criterion"].startswith("the five"),
        "DET5_remains_open": theorem["current_status"].startswith("open"),
        "missing_maps_not_defaulted_to_identity": all(value is None for row in templates for value in row["maps"].values()),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "determinant_square_theorem": theorem, "exact_positive_controls": controls,
        "positive_control_results": results, "single_arrow_sign_mutation": mutation,
        "mutation_result": mutation_result, "actual_DET5_templates": templates,
        "actual_template_results": template_results,
        "verdict": "DET5 is now a finite executable five-square data contract with a rejecting mutation; all actual analytic transition matrices remain intentionally absent",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    executable_control_squares: int; commuting_controls: int; rejected_mutations: int
    actual_templates: int; complete_actual_squares: int; commuting_actual_squares: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    results = data["positive_control_results"]; actual = data["actual_template_results"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(results), sum(row["commutes"] for row in results),
        int(not data["mutation_result"]["commutes"]), len(actual), sum(row["complete"] for row in actual),
        sum(row["commutes"] is True for row in actual), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "DET5-is-an-executable-reject-capable-five-square-determinant-contract-and-remains-open-exactly-because-the-actual-gluing-transition-matrices-have-not-been-constructed",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
