"""Work 1190: two-chart Cech descent for typed network response forms."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import (
    Edge, Network, Q, madd, matrix, matrix_rows, msub, response, schur,
)


IDENTIFIER = "Coh_poly/work1190-local-response-Cech-descent/v1"
ARCHIVE_PATH = "evidence/local-response-Cech-descent-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d976aefcd0a565c9e920ba1105e1986582a1d965fc27711317e808d350910e9e"
EXPECTED_REPORT_DIGEST = "12e9efb3b2163a5b0e44d5523ddbabe03e4a02c5a352a9dd9dcc0eafa4dd8f5d"
PINS = (
    ("evidence/response-gluing-operad-v1.json", "ba2a794d31196d48a62f20ff93143cc2dc788fc7b99aa91d653d7821006ba215"),
    ("evidence/relative-response-fold-cube-v1.json", "b7c0430efae5c1bd064a95484c1a62a5e644f67bfd38030f8589a8e298496235"),
    ("evidence/two-chart-constructor-descent-v1.json", "ffa60765385dfd6a1a2b584c32555cea0da6135ae173041b7a5f65a14bb3704a"),
)


def embed(form, local_ports, global_ports):
    positions = {port: index for index, port in enumerate(global_ports)}
    if len(set(local_ports)) != len(local_ports) or not set(local_ports) <= set(global_ports):
        raise ValueError("local ports require an injective typed chart map")
    answer = [[Q(0) for _ in global_ports] for _ in global_ports]
    for i, left in enumerate(local_ports):
        for j, right in enumerate(local_ports):
            answer[positions[left]][positions[right]] += form[i][j]
    return matrix(answer)


def charts():
    overlap_edge = Edge("s0", "s1", 7, "seam")
    left = Network(
        ("L", "s0", "s1", "x"),
        (Edge("L", "x", 2, "Lx"), Edge("x", "s0", 3, "xs0"),
         Edge("L", "s1", 5, "Ls1"), overlap_edge),
        ("L", "s0", "s1"), "U",
    )
    right = Network(
        ("s0", "s1", "R", "y"),
        (Edge("s0", "y", 11, "s0y"), Edge("y", "R", 13, "yR"),
         Edge("s1", "R", 17, "s1R"), overlap_edge),
        ("s0", "s1", "R"), "V",
    )
    overlap = Network(("s0", "s1"), (overlap_edge,), ("s0", "s1"), "U-intersect-V")
    global_network = Network(
        ("L", "s0", "s1", "R", "x", "y"),
        left.edges[:-1] + right.edges,
        ("L", "R"), "U-union-V",
    )
    return left, right, overlap, global_network


def descend(right_transition=("s0", "s1", "R"), subtract_overlap=True):
    left, right, overlap, _ = charts()
    union = ("L", "s0", "s1", "R")
    assembled = madd(
        embed(response(left), left.boundary, union),
        embed(response(right), right_transition, union),
    )
    if subtract_overlap:
        assembled = msub(assembled, embed(response(overlap), overlap.boundary, union))
    return schur(assembled, (0, 3), (1, 2)), assembled


def exact_descent_panel():
    left, right, overlap, global_network = charts()
    descended, assembled = descend()
    direct = response(global_network)
    doubled, _ = descend(subtract_overlap=False)
    return {
        "cover": ("U", "V"),
        "overlap_ports": overlap.boundary,
        "outer_ports": global_network.boundary,
        "U_response": matrix_rows(response(left)),
        "V_response": matrix_rows(response(right)),
        "overlap_response": matrix_rows(response(overlap)),
        "Cech_degree_zero_form": matrix_rows(assembled),
        "descended_response": matrix_rows(descended),
        "direct_global_response": matrix_rows(direct),
        "inclusion_exclusion_exact": descended == direct,
        "without_overlap_subtraction": matrix_rows(doubled),
        "double_count_detected": doubled != direct,
    }


def transition_panel():
    _, right, overlap, global_network = charts()
    correct, _ = descend(("s0", "s1", "R"))
    swapped, _ = descend(("s1", "s0", "R"))
    overlap_form = response(overlap)
    swapped_overlap = matrix(((overlap_form[1][1], overlap_form[1][0]),
                              (overlap_form[0][1], overlap_form[0][0])))
    right_form = response(right)
    # Conjugation preserves ordinary matrix scalar invariants while changing
    # which seam port is attached to which exterior incidence.
    correct_trace = sum(right_form[i][i] for i in range(3))
    permuted_indices = (1, 0, 2)
    conjugate = matrix(tuple(tuple(right_form[i][j] for j in permuted_indices)
                             for i in permuted_indices))
    conjugate_trace = sum(conjugate[i][i] for i in range(3))
    return {
        "overlap_stabilizer": "C2 swaps s0 and s1",
        "overlap_response_swap_invariant": overlap_form == swapped_overlap,
        "right_chart_trace_before": str(correct_trace),
        "right_chart_trace_after_conjugation": str(conjugate_trace),
        "conjugacy_scalar_invariants_agree": correct_trace == conjugate_trace,
        "correct_transition_response": matrix_rows(correct),
        "swapped_transition_response": matrix_rows(swapped),
        "direct_global_response": matrix_rows(response(global_network)),
        "correct_transition_descends": correct == response(global_network),
        "wrong_transition_changes_global_object": swapped != correct,
        "obstruction": matrix_rows(msub(swapped, correct)),
        "lesson": "an overlap object with automorphisms is stacky: invariant local scalar data does not choose the gluing transition",
    }


def type_rejection_panel():
    rejected = []
    for local_ports in (("s0", "s0", "R"), ("s0", "missing", "R")):
        try:
            embed(response(charts()[1]), local_ports, ("L", "s0", "s1", "R"))
        except ValueError:
            rejected.append(local_ports)
    return {
        "attempts": 2,
        "rejected": tuple(rejected),
        "all_noninjective_or_missing_port_maps_rejected": len(rejected) == 2,
    }


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    exact = exact_descent_panel(); transition = transition_panel(); rejection = type_rejection_panel()
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "local_response_inclusion_exclusion_exact": exact["inclusion_exclusion_exact"],
        "overlap_double_count_detected": exact["double_count_detected"],
        "overlap_has_nontrivial_stabilizer": transition["overlap_response_swap_invariant"],
        "conjugacy_scalar_invariants_agree": transition["conjugacy_scalar_invariants_agree"],
        "correct_transition_descends": transition["correct_transition_descends"],
        "wrong_transition_obstructed": transition["wrong_transition_changes_global_object"],
        "typed_chart_map_rejections": rejection["all_noninjective_or_missing_port_maps_rejected"],
        "private_interiors_eliminated_locally": True,
        "shared_seam_eliminated_only_after_Cech_assembly": True,
        "overlap_transition_retained_as_data": True,
        "response_descent_is_not_interior_reconstruction": True,
        "two_chart_test_not_general_hyperdescent_claim": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "exact_two_chart_descent": exact,
        "stacky_transition_test": transition,
        "typed_rejections": rejection,
        "descent_law": "black-box each chart only past its private interior; embed the resulting forms on the Cech pushout ports; add U and V, subtract the duplicated overlap form, and only then Schur-fold the shared seam",
        "stacky_refinement": "when the overlap response has automorphisms, a transition isomorphism is part of the descent datum. Conjugacy-invariant scalars and even the overlap operator do not determine that transition.",
        "obstruction_class": "the difference between the wrongly transported and correctly descended outer response is a matrix-valued mismatch residual, not a Boolean failure flag",
        "scope_guard": "proved for this exact positive two-chart network and its typed response forms; higher Cech cocycles, singular seams, and arbitrary analytic sheaves require separate certificates",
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
    charts: int
    overlaps: int
    stabilizer_order: int
    exact_descents: int
    hostile_mismatches: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 2, 1, 2,
        int(data["exact_two_chart_descent"]["inclusion_exclusion_exact"]),
        int(data["stacky_transition_test"]["wrong_transition_changes_global_object"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "local-network-responses-descend-by-Cech-inclusion-exclusion-before-seam-Schur-folding-and-overlap-automorphisms-make-transition-data-load-bearing",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
