#!/usr/bin/env python3
"""Experiment 193: Work-178 cross-lineage route-transfer release gate."""

from __future__ import annotations

from dataclasses import replace
import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp193 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import cross_lineage_route_transfer as work
from apoly import cross_lineage_route_transfer_review as review


EXPECTED_HASHES = {
    "apoly/cross_lineage_route_transfer.py":
        "b7c0ef78cc9504fa2ad6971f0bc3c8d99b092565109cd8951ab72b5dd11f0d2f",
    "apoly/cross_lineage_route_transfer_review.py":
        "cd095b9a26140bc0853c58802a90d5df61b7414f6ce0447dbebce0f2ba83497b",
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


section("A. Frozen Work-178 cut")
for relative, expected in EXPECTED_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", actual == expected, actual)
report = work.self_check()
check("A production verifies",
      work.verify_work178_cross_lineage_route_transfer_report(report))
check("A identifier exact", report.identifier == work.WORK178_IDENTIFIER)
check("A digest frozen", report.digest == work.EXPECTED_REPORT_DIGEST)
check("A report exists", (ROOT / "work-178.md").is_file())
check("A HEAD descends from Work 177", git(
    "merge-base", "--is-ancestor", "28e837b", "HEAD",
) == 0)
check("A no predecessor experiment replay",
      report.predecessor_experiment_replay_count == 0)


section("B. Read-only papers and generic dependency atlas")
check("B three paper reads", report.paper_count == len(report.paper_reads) == 3)
check("B seven anchors", report.paper_anchor_check_count == 7)
check("B all anchors present", report.paper_anchor_failure_count == 0)
check("B papers unmodified", not any(row.source_modified for row in report.paper_reads))
check("B large paper enumerations not replayed",
      not any(row.large_enumeration_replayed for row in report.paper_reads))
atlas = report.generic_atlas
check("B dimensions zero through four", atlas.dimensions == (0, 1, 2, 3, 4))
check("B naturally labelled poset census",
      atlas.naturally_labelled_poset_counts == (1, 1, 2, 7, 40))
check("B 51 posets", atlas.total_poset_count == 51)
check("B 407 ideals", atlas.total_ideal_count == 407)
check("B 285 linear extensions", atlas.total_linear_extension_count == 285)
check("B 299 swap edges", atlas.total_route_graph_edge_count == 299)
check("B maximal-chain bijection", (atlas.maximal_chain_checks,
      atlas.maximal_chain_failures) == (285, 0))
check("B adjacent swaps have squares", (atlas.adjacent_swap_square_checks,
      atlas.adjacent_swap_square_failures) == (299, 0))
check("B every route graph connected", atlas.route_connectivity_failures == 0)
check("B Euler screens", atlas.euler_contractibility_screen_failures == 0)
check("B Boolean iff antichain", (atlas.boolean_iff_antichain_checks,
      atlas.boolean_iff_antichain_failures) == (51, 0))
check("B no arbitrary semantic commutation claim",
      not atlas.arbitrary_dag_semantic_commutation_claimed)


section("C. HDAG state, route-dual, and Cech layers")
hdag = report.hdag
check("C Q3 state profile", hdag.profile.cube_counts_by_dimension == (8, 12, 6, 1))
check("C six complete lineages", hdag.profile.route_count
      == hdag.complete_lineage_count == hdag.observed_complete_lineage_count == 6)
check("C route-dual hexagon", hdag.route_dual_edge_count == 6
      and hdag.route_dual_hexagon_count == 1)
check("C endpoint Cech is Delta5", (
      hdag.endpoint_cech_vertex_count, hdag.endpoint_cech_edge_count,
      hdag.endpoint_cech_dimension) == (6, 15, 5))
check("C state counts exact", (hdag.state_corner_count, hdag.state_edge_count,
      hdag.state_square_count, hdag.state_cube_count) == (8, 12, 6, 1))
check("C ideal bit states", (hdag.ideal_state_checks,
      hdag.ideal_state_failures) == (16, 0))
check("C incomplete control remains incomplete",
      hdag.incomplete_control_lineage_count == 5
      and not hdag.incomplete_control_complete)
check("C routes not state corners", not hdag.lineage_routes_identified_with_state_corners)
check("C Cech not dual", not hdag.cech_identified_with_route_dual)


section("D. EML occurrence tree to shared DAG")
eml = report.eml
check("D expanded V profile", eml.expanded_profile.cube_counts_by_dimension == (5, 5, 1))
check("D shared chain profile", eml.shared_profile.cube_counts_by_dimension == (3, 2))
check("D route counts collapse", (eml.expanded_profile.route_count,
      eml.shared_profile.route_count) == (2, 1))
check("D identity-sensitive node counts", (eml.expanded_unique_eml_nodes,
      eml.shared_unique_eml_nodes) == (3, 2))
check("D equal tree costs", (eml.expanded_tree_gate_cost,
      eml.shared_tree_gate_cost) == (3, 3))
check("D equal hash-consed structural roots", (eml.expanded_hash_consed_roots,
      eml.shared_hash_consed_roots) == (2, 2))
check("D safe-real evaluations", (eml.safe_real_evaluation_checks,
      eml.safe_real_evaluation_failures) == (5, 0))
check("D bad log domain rejected", eml.undefined_domain_control_rejected)
check("D ideal fold", eml.ideal_fold_surjective
      and eml.ideal_fold_failures == 0
      and eml.ideal_fold_fiber_sizes == (1, 1, 3))
check("D lineages fold two to one", (eml.lineage_fold_source_count,
      eml.lineage_fold_target_count) == (2, 1))
check("D one square collapsed", eml.expanded_square_cells_collapsed == 1)
check("D semantic values equal", eml.semantic_values_equal)
check("D no complex branch transfer", not eml.branch_aware_complex_semantics_transferred)


section("E. ETP and rank-skip boundaries")
etp = report.etp
check("E Peiffer fork/join profile", etp.profile.cube_counts_by_dimension == (6, 6, 1))
check("E two Peiffer routes", etp.peiffer_lineage_count == 2
      and etp.peiffer_routes_distinct)
check("E six term states", (etp.state_assignment_checks,
      etp.state_assignment_failures) == (6, 0))
check("E state square supplied", etp.independent_middle_square_supplied_as_state_cell)
check("E no Work126 proof cell", not etp.work126_proof_comparison_cell_supplied)
check("E direct path remains unconnected", etp.direct_path_present
      and not etp.direct_path_compared_to_peiffer_paths)
check("E implication graph separate", not etp.selected_implication_graph_identified_with_state_complex)
rank = report.rank_skip
check("E direct skip live", rank.direct_skip_nonzero)
check("E chain differential composite zero", rank.consecutive_differential_composite_zero)
check("E direct skip not differential composite",
      not rank.direct_skip_is_consecutive_differential_composite)
check("E one phantom rejected", rank.one_phantom_rejected)
check("E four inserted coordinates", rank.inserted_coordinate_count == 4)
check("E staged chain profile", rank.staged_profile.cube_counts_by_dimension == (4, 3))
check("E semantic triangle", (rank.semantic_triangle_checks,
      rank.semantic_triangle_failures) == (1, 0))
check("E readout remains external", not rank.semantic_readout_is_differential)
check("E no rank-repair Q2", rank.repaired_chain_route_q2_count == 0)
check("E no geometric rank", not rank.geometric_rank_supplied)


section("F. Factor plans and freshness")
factor = report.factor
check("F factored profile", factor.factored_profile.cube_counts_by_dimension == (3, 2))
check("F shared profile", factor.shared_profile.cube_counts_by_dimension == (5, 5, 1))
check("F fresh profile", factor.fresh_profile.cube_counts_by_dimension == (5, 5, 1))
check("F explicit COPY profile", factor.copy_profile.cube_counts_by_dimension == (6, 6, 1))
check("F distributivity boundary", (factor.exact_boundary_checks,
      factor.exact_boundary_failures) == (27, 0))
check("F two schedules", (factor.two_schedule_checks,
      factor.two_schedule_failures) == (54, 0))
check("F raw and diagonal counts", (factor.raw_fresh_checks,
      factor.diagonal_checks) == (81, 27))
check("F projection failures", (factor.left_projection_failures,
      factor.right_projection_failures) == (36, 36))
check("F raw graph has no schedule", not factor.raw_factor_graph_supplies_schedule)
check("F plan required", factor.contraction_plan_required)
check("F geometry does not imply semantics",
      not factor.same_dependency_geometry_implies_same_boundary_semantics)


section("G. Cross-representation geometry and transfer ledger")
check("G three geometric isomorphisms", report.geometric_isomorphism_count == 3
      and all(row.geometric_isomorphism for row in report.geometric_morphisms))
check("G only HDAG/Q3 is semantic", report.semantic_geometric_isomorphism_count == 1
      and tuple(row.semantic_adapter_supplied for row in report.geometric_morphisms)
      == (True, False, False))
check("G no proof-cell adapters",
      not any(row.proof_cell_adapter_supplied for row in report.geometric_morphisms))
check("G transfer totals", (report.instantiated_transfer_count,
      report.guarded_transfer_count, report.obstructed_transfer_count) == (10, 2, 1))
check("G thirteen transfer rows", len(report.transfers) == 13)
check("G no universal dependency ontology", not report.universal_dependency_ontology_claimed)
check("G no inferred proof cells", not report.proof_cells_inferred_from_commuting_schedules)
check("G no inferred semantic equivalence", not report.semantic_equivalence_inferred_from_geometry)


section("H. Independent reconstruction")
clean = review.build_clean_room_review()
combined = review.review_public_artifacts(clean)
check("H clean verifies", review.verify_clean_room_review(clean))
check("H clean avoids production import", not clean.production_imported)
check("H clean digest frozen", clean.digest == review.EXPECTED_CLEAN_DIGEST)
check("H combined verifies", review.verify_work178_route_transfer_review(combined))
check("H ten comparisons", combined.comparison_count == 10
      and combined.comparison_failures == 0)
check("H production attacks visible", combined.production_attack_count == 15
      and combined.production_attack_failures == 0)
check("H public digest frozen", combined.public_digest == review.EXPECTED_PUBLIC_DIGEST)
check("H combined digest frozen", combined.digest == review.EXPECTED_COMBINED_DIGEST)


section("I. Mutation rejection")
for index, rejected in enumerate(work.focused_attacks(report), 1):
    attack(f"I production rejects attack {index}", rejected)
for index, rejected in enumerate(review.focused_attacks(combined), 1):
    attack(f"I review rejects attack {index}", rejected)
attack("I corrupt seal rejected",
       not work.verify_work178_cross_lineage_route_transfer_report(
           replace(report, digest="0" * 64)))


section("J. Release summary")
check("J 994 new checks", report.total_new_check_count == 994)
check("J zero new failures", report.total_new_failure_count == 0)
check("J seven scoped promotions", len(report.promoted_claims) == 7)
check("J eleven retained nonclaims", len(report.retained_nonclaims) == 11)
check("J all attacks rejected", ATTACK_PASS == 24, ATTACK_PASS)


print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
