#!/usr/bin/env python3
"""Experiment 192: Work-177 symbolic indexed route-family release gate."""

from __future__ import annotations

from dataclasses import replace
import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp192 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import indexed_route_families as work
from apoly import indexed_route_families_review as review


EXPECTED_HASHES = {
    "apoly/indexed_route_families.py":
        "d3e1b98d34c20d3b5afe33cffe06e25ce7c10703e44910107416072bc5fe6027",
    "apoly/indexed_route_families_review.py":
        "3165436887bd763a8a72d38c818ccf7578730f7ac403187bf73b37a8ccbc3c93",
}
PASS = FAIL = ATTACK_PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}")


def check(label: str, condition: object, detail: object = "") -> None:
    global PASS, FAIL
    if condition is True:
        PASS += 1
        print(f"  [PASS] {label}")
    else:
        FAIL += 1
        print(f"  [FAIL] {label}: {detail}")


def attack(label: str, condition: object) -> None:
    global ATTACK_PASS
    check(label, condition)
    ATTACK_PASS += condition is True


def file_sha(relative: str) -> str:
    return hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()


def git(*arguments: str) -> int:
    return subprocess.run(
        ("git", *arguments), cwd=ROOT, stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL, check=False,
    ).returncode


section("A. Frozen Work-177 cut")
for relative, expected in EXPECTED_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", actual == expected, actual)
report = work.self_check()
check("A production verifies",
      work.verify_work177_indexed_route_families_report(report))
check("A identifier exact", report.identifier == work.WORK177_IDENTIFIER)
check("A digest frozen", report.digest == work.EXPECTED_REPORT_DIGEST)
check("A report exists", (ROOT / "work-177.md").is_file())
check("A HEAD descends from Work 176", git(
    "merge-base", "--is-ancestor", "3db461a", "HEAD",
) == 0)
check("A predecessor experiments not replayed",
      report.predecessor_experiment_replay_count == 0)


section("B. Five symbolic route fibers")
check("B dimensions zero through four",
      tuple(row.dimension for row in report.fibers) == (0, 1, 2, 3, 4))
check("B corner counts", tuple(row.corner_count_per_fiber for row in report.fibers)
      == (1, 2, 4, 8, 16))
check("B route counts", tuple(row.route_count_per_fiber for row in report.fibers)
      == (1, 1, 2, 6, 24))
check("B route/top-simplex bijections", all(
      row.route_count_per_fiber == row.top_simplex_count_per_fiber
      for row in report.fibers))
check("B internal dual edges", tuple(
      row.internal_dual_edge_count_per_fiber for row in report.fibers)
      == (0, 0, 1, 6, 36))
check("B witnessed Cech edges", tuple(
      row.witnessed_cech_edge_count_per_fiber for row in report.fibers)
      == (0, 0, 1, 15, 276))
check("B energy scales", tuple(row.subdivision_energy_scale for row in report.fibers)
      == (1, 1, 2, 6, 24))
check("B no global fiber materialization",
      not any(row.global_family_materialized for row in report.fibers))


section("C. Face and reindex laws")
face = report.face_law
check("C route face census", (face.route_face_checks, face.route_face_failures)
      == (443, 0))
check("C axis/face equivariance", (face.axis_equivariance_checks,
      face.axis_equivariance_failures) == (9523, 0))
check("C base/face squares", (face.base_reindex_face_checks,
      face.base_reindex_face_failures) == (3544, 0))
check("C face lift pointwise", face.face_restriction_is_pointwise)
check("C no missing face inferred", not face.missing_face_inferred)
reindex = report.reindex_law
check("C base schema guards", (reindex.accepted_shape_count,
      reindex.rejected_shape_count) == (14, 1))
check("C base route nodes", (reindex.base_route_node_checks,
      reindex.base_route_node_failures) == (1632, 0))
check("C source tokens", (reindex.source_token_checks,
      reindex.source_token_failures) == (1632, 0))
check("C local action round trips", (reindex.axis_route_roundtrip_checks,
      reindex.axis_route_roundtrip_failures) == (618, 0))
check("C Kendall isometries", (reindex.kendall_isometry_checks,
      reindex.kendall_isometry_failures) == (6716, 0))
check("C base/local squares", (reindex.base_local_commuting_checks,
      reindex.base_local_commuting_failures) == (1584, 0))
check("C naive varying gauge fails", (reindex.varying_gauge_naive_checks,
      reindex.varying_gauge_naive_failures) == (4, 4))
check("C transported gauge succeeds", (reindex.varying_gauge_transport_checks,
      reindex.varying_gauge_transport_failures) == (4, 0))


section("D. Tiling and lazy observation")
tiling = report.tiling_law
check("D base tiling round trips", (tiling.base_roundtrip_checks,
      tiling.base_roundtrip_failures) == (64, 0))
check("D lifted route-node round trips", (tiling.route_node_roundtrip_checks,
      tiling.route_node_roundtrip_failures) == (2176, 0))
check("D ragged tiles guarded", tiling.ragged_tile_cases == 9
      and tiling.zero_tile_rejected)
check("D local fiber unchanged", not tiling.local_fiber_changed_by_tiling)
lazy = report.lazy_observation
check("D trillion base fibers", lazy.base_size == 10 ** 12)
check("D symbolic Q4 counts", (
      lazy.symbolic_corner_occurrences, lazy.symbolic_route_occurrences,
      lazy.symbolic_dual_edges, lazy.symbolic_dual_two_faces,
      lazy.symbolic_witnessed_cech_edges) == (
          16 * 10 ** 12, 24 * 10 ** 12, 36 * 10 ** 12,
          14 * 10 ** 12, 276 * 10 ** 12))
check("D sixteen route nodes materialized", lazy.requested_route_nodes
      == lazy.materialized_route_nodes == lazy.membership_checks == 16)
check("D observation valid", lazy.membership_failures == 0)
check("D eleven descriptors unchanged", lazy.descriptor_count_before
      == lazy.descriptor_count_after == 11)
check("D no global or full-fiber expansion", not lazy.global_base_materialized
      and not lazy.all_routes_materialized_per_requested_fiber)


section("E. Disjoint fibers versus global choices")
choice = report.symbolic_choice_space
check("E local Q4 fiber", choice.local_fiber_formula
      == "Perm_4 with face vector (24,36,14,1)")
check("E simultaneous choices symbolic", choice.simultaneous_choice_formula
      == "24^N" and not choice.simultaneous_choice_space_enumerated)
check("E occurrence and choice formulas differ",
      choice.disjoint_route_occurrence_formula == "N*24"
      and choice.simultaneous_choice_formula == "24^N")
check("E coherence fixtures", tuple((row.dimension,
      row.global_choice_vertices, row.independently_indexed_square_count)
      for row in report.product_coherences) == (
          (2, 4, 1), (3, 36, 36), (4, 576, 1296)))
check("E lifted local Q4 faces", (
      report.product_coherences[2].lifted_local_square_count,
      report.product_coherences[2].lifted_local_hexagon_count) == (288, 384))
check("E all coherence formulas match",
      all(row.count_failures == 0 for row in report.product_coherences))
check("E disjoint family not choice product", not any(
      row.local_disjoint_family_identified_with_choice_product
      for row in report.product_coherences))


section("F. Schedule, decomposition, and approximation guards")
check("F thirteen guards", len(report.schedule_guards) == report.guard_count == 13)
check("F guard expectations", report.guard_mismatch_count == 0
      and all(row.matched_expectation for row in report.schedule_guards))
accepted = tuple(row.identifier.rsplit("/", 1)[-1]
                 for row in report.schedule_guards if row.actual_accept)
check("F six accepted cases", accepted == (
    "independent-base-reverse", "independent-base-tile",
    "constant-axis-relabel", "adjacent-route-swap",
    "kendall-route-path", "ragged-live-tile",
))
rejected = tuple(row.identifier.rsplit("/", 1)[-1]
                 for row in report.schedule_guards if not row.actual_accept)
check("F seven rejected cases", rejected == (
    "cech-edge-as-dual-edge", "missing-cell-filler", "matmul-reverse-k",
    "strassen-as-schedule", "nonbijective-base-collapse", "zero-tile",
    "ieee-reassociation",
))
check("F decomposition remains separate", not report.decomposition_identified_with_schedule)
check("F approximation remains certified", not report.approximation_admitted_without_certificate)
check("F Cech remains separate", not report.cech_identified_with_internal_dual)
check("F no inferred arbitrary cell", not report.arbitrary_cell_inferred_from_axes)
check("F no complete IR claim", not report.complete_compiler_ir_claimed)


section("G. Indexed chain energy")
energy = report.energy_law
check("G block transfer formula", energy.transfer_formula == "I_D tensor T_q")
check("G Gram formula names factorial scale", "q!*I_D" in energy.gram_formula)
check("G 150 Gram entries", (energy.gram_entry_checks,
      energy.gram_entry_failures) == (150, 0))
check("G exact scales", energy.energy_scales == (1, 1, 2, 6, 24))
check("G disjoint support tokens", energy.block_support_tokens_disjoint)
check("G arbitrary finite base symbolic", energy.symbolic_for_arbitrary_finite_base)
check("G no Hodge overclaim", not energy.unit_hodge_naturality_claimed)


section("H. Independent reconstruction")
clean = review.build_clean_room_review()
combined = review.review_public_artifacts(clean)
check("H clean verifies", review.verify_clean_room_review(clean))
check("H clean avoids production import", not clean.production_imported)
check("H clean digest frozen", clean.digest == review.EXPECTED_CLEAN_DIGEST)
check("H combined verifies", review.verify_work177_indexed_route_review(combined))
check("H twelve public comparisons", combined.comparison_count == 12
      and combined.comparison_failures == 0)
check("H production attacks visible", combined.production_attack_count == 16
      and combined.production_attack_failures == 0)
check("H public digest frozen", combined.public_digest == review.EXPECTED_PUBLIC_DIGEST)
check("H combined digest frozen", combined.digest == review.EXPECTED_COMBINED_DIGEST)


section("I. Mutation rejection")
for index, rejected_attack in enumerate(work.focused_attacks(report), 1):
    attack(f"I production rejects attack {index}", rejected_attack)
for index, rejected_attack in enumerate(review.focused_attacks(combined), 1):
    attack(f"I review rejects attack {index}", rejected_attack)
attack("I corrupt seal rejected", not work.verify_work177_indexed_route_families_report(
    replace(report, digest="0" * 64)))


section("J. Release summary")
check("J 28,122 finite checks", report.total_finite_check_count == 28122)
check("J zero finite failures", report.total_finite_failure_count == 0)
check("J seven scoped promotions", len(report.promoted_claims) == 7)
check("J ten retained nonclaims", len(report.retained_nonclaims) == 10)
check("J all focused attacks rejected", ATTACK_PASS == 25, ATTACK_PASS)


print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
