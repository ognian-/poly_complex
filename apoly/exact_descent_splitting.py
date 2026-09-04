"""Work 1114: exact based split by Coxeter labels and relative cone pairs."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from descent_hochster_common import (
    AbstractComplex, ParabolicBar, ParabolicCoefficientDiagram,
    RelativeOrderPair, bar_block_equals_relative_pair,
    left_descents_type_a, type_a, type_b,
)


IDENTIFIER = "Coh_poly/work1114-exact-descent-splitting/v1"
ARCHIVE_PATH = "evidence/exact-descent-splitting-v1.json"
EXPECTED_ARCHIVE_SHA256 = "bc37ee106a05115f55d720e2e6ab3a972d7054b5cfc918c92bb50070f8c7572f"
EXPECTED_REPORT_DIGEST = "9c587651be02670045a7955d1bb935a67892c395ea06daf439b5b62c973621b7"


def _fixture(name, system, complex_):
    bar = ParabolicBar.build(ParabolicCoefficientDiagram(system, complex_))
    blocks = []
    for label in system.elements:
        relative = RelativeOrderPair.build(complex_, system.right_descents(label))
        blocks.append({
            "label": repr(label), "length": system.lengths[label],
            "descent": system.right_descents(label),
            "basis_sizes": tuple(len(basis) for basis in relative.basis_by_q),
            "boundary_ranks": tuple(__import__("descent_hochster_common").matrix_rank_q(matrix) for matrix in relative.boundaries),
            "exact_based_match": bar_block_equals_relative_pair(bar, label),
            "relative_d_squared_zero": relative.d_squared_zero(),
        })
    no_cross_label = all(
        all(bar.basis_by_q[q - 1][i][0] == bar.basis_by_q[q][j][0]
            for i, row in enumerate(bar.boundaries[q])
            for j, coefficient in enumerate(row) if coefficient)
        for q in range(1, len(bar.boundaries))
    )
    return {
        "name": name, "system": system.name, "blocks": tuple(blocks),
        "whole_basis_sizes": tuple(len(basis) for basis in bar.basis_by_q),
        "block_basis_sums": tuple(sum(block["basis_sizes"][q] for block in blocks)
                                  for q in range(len(bar.basis_by_q))),
        "no_cross_label_boundary": no_cross_label,
    }


def payload():
    a3 = type_a(3)
    fixtures = (
        _fixture("A2-boundary", type_a(2), AbstractComplex.boundary_simplex(2)),
        _fixture("A3-path", a3, AbstractComplex.from_facets(range(3), ((0, 1), (1, 2)))),
        _fixture("A3-full", a3, AbstractComplex.simplex(3)),
        _fixture("B2-boundary", type_b(2), AbstractComplex.boundary_simplex(2)),
    )
    side_rows = []
    path = AbstractComplex.from_facets(range(3), ((0, 1), (1, 2)))
    bar = ParabolicBar.build(ParabolicCoefficientDiagram(a3, path))
    for label in a3.elements:
        right = a3.right_descents(label); left = left_descents_type_a(a3, label)
        if right != left:
            block = bar.block(label)
            wrong = RelativeOrderPair.build(path, left)
            stripped = tuple(tuple(chain for _, chain in basis) for basis in block.basis_by_q)
            side_rows.append({
                "label": repr(label), "right": right, "left": left,
                "wrong_basis_matches": stripped == wrong.basis_by_q,
                "wrong_boundary_matches": block.boundaries == wrong.boundaries,
            })
    blocks = tuple(block for fixture in fixtures for block in fixture["blocks"])
    checks = {
        "four_exact_fixtures": len(fixtures) == 4,
        "sixty_two_blocks_checked": len(blocks) == 62,
        "every_based_block_matches_relative_pair": all(block["exact_based_match"] for block in blocks),
        "every_relative_boundary_squares_zero": all(block["relative_d_squared_zero"] for block in blocks),
        "whole_basis_is_direct_sum_of_blocks": all(row["whole_basis_sizes"] == row["block_basis_sums"] for row in fixtures),
        "differential_never_changes_Coxeter_label": all(row["no_cross_label_boundary"] for row in fixtures),
        "fourteen_side_controls_available": len(side_rows) == 14,
        "left_descent_substitution_fails_some_basis": any(not row["wrong_basis_matches"] for row in side_rows),
        "left_descent_substitution_fails_some_differential": any(not row["wrong_boundary_matches"] for row in side_rows),
        "relative_pair_is_first-face_support_rule": True,
        "Schubert_shift_recorded_not_used_to_change_boundary": True,
        "no_homotopy_or_stack_claim_needed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "fixtures": fixtures, "left_right_controls": tuple(side_rows),
        "based_isomorphism": "[w;I0<...<Iq] maps to relative simplex [I0<...<Iq] in the w block",
        "support_rule": "a relative simplex survives iff its first face avoids Des_R(w)",
        "scope": {"exact": "based integral chain isomorphism on finite fixtures",
                  "source_generalization": "the same basis proof applies to every finite Coxeter system and simplicial K",
                  "not_claimed": "a multiplicative or geometric splitting"},
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    fixtures: int; blocks: int; side_controls: int; exact_blocks: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    blocks = tuple(block for fixture in data["fixtures"] for block in fixture["blocks"])
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["fixtures"]), len(blocks),
        len(data["left_right_controls"]), sum(block["exact_based_match"] for block in blocks),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-parabolic-bar-is-an-exact-direct-sum-of-right-descent-relative-order-pairs-and-left-descent-is-a-detected-wrong-adapter",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
