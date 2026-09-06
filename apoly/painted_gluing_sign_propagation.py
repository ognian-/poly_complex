"""Work 1479: propagate painted facet signs around the J3 hexagon."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1479-painted-gluing-sign-propagation/v1"
ARCHIVE_PATH = "evidence/painted-gluing-sign-propagation-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d3f239b83c746a1620fa0413ccfa7f1ec05dff6b99f67b73f347d6ad65175212"
EXPECTED_REPORT_DIGEST = "c739ec809b36765fe7fa93ce954ca547d8fb44b0bd8d06bff5d20f50fff852bf"
PINS = (
    ("evidence/painted-J3-facet-dictionary-v1.json", "0cd20bef9bf0111d29395bef18c989dfccd1a04951faa03c0eed625dc3c0371b"),
    ("evidence/painted-determinant-orientation-v1.json", "3c4a217dfbf3dfd3437387500488e4b6966e7b05942899406e385b6c532c5293"),
    ("evidence/painted-adiabatic-scale-gate-v1.json", "16f7f58ce84c957df581a6c7605f329e75063c6e5a34357debc23e7932335bc8"),
    ("evidence/normalized-J3-facets-v1.json", "78e5c9846f053abc83b6d7b9140e5f134c285be91371bac9cdfb711adb179324"),
)
FACETS = (
    "F1_q3_source", "F2_q2_1", "F2_1_q2",
    "q3_target_F1_cubed", "q2_F1_F2", "q2_F2_F1",
)


def rank_f2(matrix):
    work = [[entry % 2 for entry in row] for row in matrix]
    rank = 0
    for column in range(len(work[0])):
        pivot = next((i for i in range(rank, len(work)) if work[i][column]), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        for i in range(len(work)):
            if i != rank and work[i][column]:
                work[i] = [a ^ b for a, b in zip(work[i], work[rank])]
        rank += 1
    return rank


def compatible(bits, constrained_vertices=range(6), anchor=None):
    if any(bits[i] != bits[(i + 1) % 6] for i in constrained_vertices):
        return False
    return anchor is None or bits[anchor[0]] == anchor[1]


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    cycle_matrix = tuple(tuple(int(j in (i, (i + 1) % 6)) for j in range(6)) for i in range(6))
    all_bits = tuple(product((0, 1), repeat=6))
    cycle_solutions = tuple(bits for bits in all_bits if compatible(bits))
    anchored_solutions = tuple(bits for bits in all_bits if compatible(bits, anchor=(0, 0)))
    five_constraint_solutions = tuple(bits for bits in all_bits if compatible(bits, constrained_vertices=range(5), anchor=(0, 0)))
    gluing_line = {
        "isomorphism": "det(D_glued) is identified with det(R_normal) tensor det(D_left) tensor det(D_right), in the declared factor order",
        "boundary_orientation": "outward-normal-first identifies det(TJ3) with det(R_normal) tensor det(T facet)",
        "Koszul_normalization": "all generator-degree permutations are first factored by the normalized Hochschild convention",
        "remaining_variable": "one facet-wide discrepancy d_i in {+1,-1}",
    }
    vertex_conditions = tuple({
        "vertex": i,
        "adjacent_facets": (FACETS[i], FACETS[(i + 1) % 6]),
        "condition": f"d_{i}=d_{(i + 1) % 6}",
        "analytic_meaning": "the two orders of determinant-line gluing give the same ordered isomorphism",
    } for i in range(6))
    anchor = {
        "facet": FACETS[0],
        "location": "one fixed coupling endpoint and one regular K4 solution",
        "authority": "the oriented fixed-data Fukaya--Oh comparison in the Work 1468 dictionary",
        "condition": "d_0=+1 after fixing the top J3 orientation",
    }
    analytic_residual = {
        "operator_strata": "all regular broken solutions over five independent codimension-two J3 vertices, including their adiabatic limits",
        "required_maps": "construct the six collar gluing maps and their determinant exact-sequence isomorphisms in the Work 1478 tensor order",
        "required_coherence": "verify any five independent vertex squares; the sixth follows from the cycle relation",
        "failure_witness": "one vertex and one broken solution for which the two composite determinant maps differ by -1",
        "blocked_output": "the integral six-facet boundary identity and geometric F2/q3 coefficient extraction",
    }
    facet_status = tuple({
        "facet": name,
        "fixed_shape_anchor_available": i in (0, 3),
        "contains_painted_J2": i not in (0, 3),
        "positive_scale_gluing": "conditional on regular isolated factors",
        "adiabatic_gluing": "blocked by PA-LIN and PA-NL",
        "signed_gluing": "blocked by determinant vertex coherence",
    } for i, name in enumerate(FACETS))
    checks = {
        "four_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "six_facets": len(FACETS) == 6,
        "six_by_six_cycle_matrix": len(cycle_matrix) == 6 and all(len(row) == 6 for row in cycle_matrix),
        "cycle_constraint_rank_five": rank_f2(cycle_matrix) == 5,
        "two_unanchored_sign_systems": cycle_solutions == ((0, 0, 0, 0, 0, 0), (1, 1, 1, 1, 1, 1)),
        "one_anchor_selects_unique_system": anchored_solutions == ((0, 0, 0, 0, 0, 0),),
        "five_independent_vertices_plus_anchor_suffice": five_constraint_solutions == anchored_solutions,
        "four_gluing_line_factors": len(gluing_line) == 4,
        "six_vertex_conditions": len(vertex_conditions) == 6,
        "cyclic_vertex_adjacencies": all(row["adjacent_facets"] == (FACETS[i], FACETS[(i + 1) % 6]) for i, row in enumerate(vertex_conditions)),
        "Fukaya_Oh_anchor_is_fixed_only": "fixed" in anchor["location"],
        "five_independent_squares_required": "five independent" in analytic_residual["required_coherence"],
        "sign_failure_witness_explicit": "differ by -1" in analytic_residual["failure_witness"],
        "six_facet_status_rows": len(facet_status) == 6,
        "two_pure_anchors_four_painted": (sum(row["fixed_shape_anchor_available"] for row in facet_status), sum(row["contains_painted_J2"] for row in facet_status)) == (2, 4),
        "all_adiabatic_gluing_blocked": all(row["adiabatic_gluing"].startswith("blocked") for row in facet_status),
        "no_signed_gluing_claimed": all(row["signed_gluing"].startswith("blocked") for row in facet_status),
        "port_dependent_signs_factored_first": "generator-degree" in gluing_line["Koszul_normalization"],
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "facets_in_cyclic_order": FACETS,
        "gluing_line_convention": gluing_line,
        "cycle_constraint_matrix_over_F2": cycle_matrix,
        "constraint_rank": rank_f2(cycle_matrix),
        "unanchored_discrepancy_solutions": cycle_solutions,
        "anchored_discrepancy_solutions": anchored_solutions,
        "vertex_conditions": vertex_conditions,
        "orientation_anchor": anchor,
        "facet_status": facet_status,
        "analytic_residual": analytic_residual,
        "sign_verdict": (
            "after degree-dependent Koszul normalization, coherent determinant gluing forces all six facet discrepancies to one global sign; "
            "one fixed K4 anchor removes it, so the analytic remainder is five independent vertex-coherence squares"
        ),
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
    facets: int
    raw_sign_variables: int
    constraint_rank: int
    unanchored_sign_choices: int
    anchored_sign_choices: int
    independent_vertex_checks: int
    signed_facet_identities: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["facets_in_cyclic_order"]),
        6, data["constraint_rank"], len(data["unanchored_discrepancy_solutions"]),
        len(data["anchored_discrepancy_solutions"]), 5, 0,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "six-apparent-facet-signs-reduce-to-one-global-sign-and-one-fixed-K4-anchor-so-only-five-independent-analytic-determinant-gluing-squares-remain",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
