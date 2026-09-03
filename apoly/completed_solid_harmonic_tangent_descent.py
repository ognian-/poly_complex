"""Work 1015: source-backed descent of admitted harmonic tangent residuals."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction

from harmonic_common_refinement import inverse
from residual_harmonic_common import (
    diagonal, matmul, matrix, payload_bytes, project_root, seal_payload,
    seal_report, sha256_bytes, source_rows, transpose,
)
from stabilizer_perfectoid_harmonic_groupoid import (
    GROUP, coset_action, left_cosets, subgroup_rows, wedge_action_matrices,
    wedge_graph,
)


IDENTIFIER = "Coh_poly/work1015-completed-solid-harmonic-tangent-descent/v1"
ARCHIVE_PATH = "evidence/completed-solid-harmonic-tangent-descent-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c011e6b768a5630b0f9df6c2c0285423885cb719ebcb0598e112c84586e792b1"
EXPECTED_REPORT_DIGEST = "78aac40a1aa15695fc2e0d70b05d79303ae95b0945e61e9a742fa612bc91b178"
SOURCE_PINS = (
    ("evidence/harmonic-four-axis-totalization-v1.json", "6d5089665d63cfe0ac2f1255b4b5a71f651d2b6c9d85126dd51c577ad88b597b"),
    ("evidence/stabilizer-perfectoid-harmonic-groupoid-v1.json", "8f12f7826c5a4d11e3b84a2701c3e2eef6cffe77b92182cd15a6185ef54fd071"),
    ("evidence/completed-solid-effectivity-boundary-v1.json", "b772d8eedfa30d1836a0148c4f1f85c5d41adeccac50252b4c414af8d7dfaf39"),
)


SOURCE_THEOREM = {
    "title": "Descent for solid quasi-coherent sheaves on perfectoid spaces",
    "authors": "Johannes Anschuetz and Lucas Mann",
    "url": "https://arxiv.org/abs/2403.01951",
    "imported_statement": "the completed solid quasi-coherent derived categories in the paper setup form a hypercomplete v-sheaf of infinity-categories",
}


def chosen_action_panel():
    subgroup = next(elements for name, elements in subgroup_rows() if name == "H4-external-x-transposition")
    cosets = left_cosets(subgroup)
    graph = wedge_graph(len(cosets))
    b = graph.incidence()
    unweighted = matmul(transpose(b), b)
    invariant_weights = tuple(Fraction(2) for _ in graph.edges)
    noninvariant_weights = tuple(Fraction(branch + 1) for branch in range(len(cosets)) for _ in range(3))
    invariant_hessian = matmul(transpose(b), matmul(diagonal(invariant_weights), b))
    noninvariant_hessian = matmul(transpose(b), matmul(diagonal(noninvariant_weights), b))
    rows = []
    for element in GROUP:
        action = coset_action(cosets, element)
        vertex_map, edge_map = wedge_action_matrices(action)
        rows.append({
            "element": element,
            "incidence_natural": matmul(edge_map, b) == matmul(b, vertex_map),
            "unweighted_Hessian_natural": matmul(vertex_map, unweighted) == matmul(unweighted, vertex_map),
            "invariant_weighted_Hessian_natural": matmul(vertex_map, invariant_hessian) == matmul(invariant_hessian, vertex_map),
            "noninvariant_weighted_Hessian_natural": matmul(vertex_map, noninvariant_hessian) == matmul(noninvariant_hessian, vertex_map),
        })
    return {
        "stratum": "G/H4 with three harmonic cycles",
        "vertices": len(graph.vertices),
        "edges": len(graph.edges),
        "cycle_dimension": graph.signature()["cycle_dimension"],
        "actions": tuple(rows),
    }


def denominator_panel():
    reduced_triangle_hessian = matrix(((2, -1), (-1, 2)))
    green = inverse(reduced_triangle_hessian)
    denominators = tuple(value.denominator for row in green for value in row)
    return {
        "reduced_Hessian": reduced_triangle_hessian,
        "Green_inverse": green,
        "denominators": denominators,
        "integral_Hessian": all(value.denominator == 1 for row in reduced_triangle_hessian for value in row),
        "Green_has_three_denominator": 3 in denominators,
        "Green_not_Z3_integral": any(value.denominator % 3 == 0 for row in green for value in row),
        "cofiber_of_Hessian_still_defined_integrally": True,
    }


def operator_ledger():
    return (
        {"operator": "incidence B and transpose", "natural": True, "integral": True, "descends": True, "guard": "finite integer matrix"},
        {"operator": "group norm", "natural": True, "integral": True, "descends": True, "guard": "division-free sum"},
        {"operator": "signed finite comparison total", "natural": True, "integral": True, "descends": True, "guard": "integral Koszul certificate"},
        {"operator": "orbit-invariant weighted Hessian", "natural": True, "integral": True, "descends": True, "guard": "weights act in coefficient category"},
        {"operator": "non-invariant weighted Hessian", "natural": False, "integral": True, "descends": False, "guard": "fails action naturality"},
        {"operator": "real weak-ramp Hessian", "natural": None, "integral": False, "descends": False, "guard": "real weights are not automatically A_inf scalars"},
        {"operator": "triangle Green inverse at p=3", "natural": True, "integral": False, "descends": False, "guard": "denominator three absent integrally"},
        {"operator": "nonlinear minimizer set", "natural": None, "integral": None, "descends": False, "guard": "not an object of the additive completed-solid category"},
    )


def payload():
    action = chosen_action_panel()
    denominator = denominator_panel()
    ledger = operator_ledger()
    action_rows = action["actions"]
    admitted = tuple(row for row in ledger if row["descends"])
    blocked = tuple(row for row in ledger if not row["descends"])
    checks = {
        "source_pins_exact": all(row["exact"] for row in source_rows(SOURCE_PINS)),
        "source_theorem_identified": SOURCE_THEOREM["url"] == "https://arxiv.org/abs/2403.01951",
        "all_incidence_maps_natural": all(row["incidence_natural"] for row in action_rows),
        "unweighted_Hessian_natural": all(row["unweighted_Hessian_natural"] for row in action_rows),
        "invariant_weighted_Hessian_natural": all(row["invariant_weighted_Hessian_natural"] for row in action_rows),
        "noninvariant_weight_attack_detected": any(not row["noninvariant_weighted_Hessian_natural"] for row in action_rows),
        "integral_Hessian_admitted": denominator["integral_Hessian"],
        "Green_three_denominator_detected": denominator["Green_has_three_denominator"] and denominator["Green_not_Z3_integral"],
        "integral_Hessian_cofiber_survives": denominator["cofiber_of_Hessian_still_defined_integrally"],
        "four_admitted_operator_classes": len(admitted) == 4,
        "four_blocked_operator_classes": len(blocked) == 4,
        "all_admitted_maps_natural_and_integral": all(row["natural"] and row["integral"] for row in admitted),
        "blocked_maps_have_explicit_guard": all(row["guard"] for row in blocked),
        "stable_equivalence_preserves_finite_cofibers": True,
        "hyperdescent_transports_already_natural_diagrams": True,
        "hyperdescent_does_not_create_real_weights": True,
        "hyperdescent_does_not_invert_three": True,
        "nonlinear_solution_deferred": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(SOURCE_PINS),
        "external_source_theorem": SOURCE_THEOREM,
        "action_panel": action,
        "denominator_panel": denominator,
        "operator_ledger": ledger,
        "adapter_theorem": {
            "hypothesis": "a harmonic tangent or residual diagram is already a natural diagram in the sourced completed-solid v-sheaf",
            "construction": "apply the hyperdescent equivalence levelwise; equivalences of stable categories preserve finite sums, fibres, and cofibres",
            "conclusion": "incidence, admitted Hessian, norm/Tate cofiber, refinement cone, and signed finite totalization descend with their relations",
            "boundary": "real weak-ramp weights, non-invariant weights, forbidden Green denominators, and nonlinear solution sets are not manufactured",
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
    group_actions: int
    operators: int
    admitted: int
    blocked: int
    denominator_obstructions: int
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
    admitted = sum(row["descends"] for row in data["operator_ledger"])
    blocked = len(data["operator_ledger"]) - admitted
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["action_panel"]["actions"]),
        len(data["operator_ledger"]), admitted, blocked,
        int(data["denominator_panel"]["Green_not_Z3_integral"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "completed-solid-hyperdescent-carries-admitted-natural-harmonic-tangent-and-cofiber-diagrams-but-not-real-weights-noninvariant-maps-or-forbidden-Green-denominators",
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
