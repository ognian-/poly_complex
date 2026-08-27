#!/usr/bin/env python3
"""Experiment 191: Work-176 route-dual/Hodge geometry release gate."""

from __future__ import annotations

from dataclasses import replace
import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp191 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import operation_fold as of  # noqa: E402
from apoly import route_dual_hodge_geometry as work  # noqa: E402
from apoly import route_dual_hodge_geometry_review as review  # noqa: E402


EXPECTED_HASHES = {
    "apoly/route_dual_hodge_geometry.py":
        "4a1e4d064bd2ef4047f323c2518487a6f3282d3df9e410f2c1c27b9e13ddb192",
    "apoly/route_dual_hodge_geometry_review.py":
        "296235f809e26cf8c41314682491c1f9dff16f03cd83bb3f4ae7f4ba30032732",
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


section("A. Frozen Work-176 cut")
for relative, expected in EXPECTED_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", actual == expected, actual)
report = work.self_check()
check("A production verifies", work.verify_work176_route_dual_hodge_geometry_report(report))
check("A identifier exact", report.identifier == work.WORK176_IDENTIFIER)
check("A digest frozen", report.digest == work.EXPECTED_REPORT_DIGEST)
check("A report exists", (ROOT / "work-176.md").is_file())
check("A HEAD descends from Work 175", git(
    "merge-base", "--is-ancestor", "85fc218", "HEAD",
) == 0)


section("B. Orthoscheme and dual geometry")
profiles = report.orthoschemes
check("B dimensions zero through four", tuple(row.dimension for row in profiles)
      == (0, 1, 2, 3, 4))
check("B route counts are factorial", tuple(row.route_count for row in profiles)
      == (1, 1, 2, 6, 24))
check("B routes index top simplices", all(row.route_count == row.top_simplex_count
      for row in profiles))
check("B every prefix Gram determinant is one",
      all(row.gram_determinant == 1 for row in profiles))
check("B volumes tile one cube", all(row.total_normalized_cube_volume == 1
      for row in profiles))
check("B every simplex contains the long diagonal",
      all(row.long_diagonal_common_to_every_simplex for row in profiles))
check("B internal facet counts", tuple(row.internal_facet_count for row in profiles)
      == (0, 0, 1, 6, 36))
check("B boundary facet counts", tuple(row.boundary_facet_count for row in profiles)
      == (0, 2, 4, 12, 48))
check("B adjacent swap iff shared facet", all(
      row.shared_facet_iff_adjacent_swap_failures == 0 for row in profiles))
check("B internal facets flat in declared embedding", all(
      row.flat_internal_facet_failures == 0 for row in profiles))
check("B dual face vectors exact", tuple(row.dual_face_vector for row in profiles)
      == ((1,), (1,), (2, 1), (6, 6, 1), (24, 36, 14, 1)))
check("B P4 dual has six squares and eight hexagons",
      (profiles[4].dual_square_count, profiles[4].dual_hexagon_count) == (6, 8))
check("B Kendall diameters exact", tuple(row.kendall_diameter for row in profiles)
      == (0, 0, 1, 3, 6))
check("B S4 Kendall census exact", profiles[4].kendall_unordered_distance_census
      == ((1, 36), (2, 60), (3, 72), (4, 60), (5, 36), (6, 12)))


section("C. Typed path metrics and Cech completion")
check("C cubical route paths are graph geodesics",
      all(row.cubical_graph_path_excess == 0 for row in profiles))
check("C Euclidean chord squares equal dimension",
      tuple(row.euclidean_chord_squared for row in profiles) == (0, 1, 2, 3, 4))
check("C right-turn counts exact",
      tuple(row.orthogonal_turn_count for row in profiles) == (0, 0, 1, 2, 3))
check("C abstract simplex excess exact",
      tuple(row.abstract_unit_simplex_path_excess for row in profiles) == (0, 0, 1, 2, 3))
check("C Cech dimensions are route-count minus one",
      tuple(row.witnessed_cech_dimension for row in profiles) == (0, 0, 1, 5, 23))
check("C Cech edge excess exact", tuple(
      row.cech_extra_edge_count_over_dual_graph for row in profiles)
      == (0, 0, 0, 9, 240))
check("C routes are not corner vertices",
      not any(row.route_vertices_identified_with_corner_vertices for row in profiles))


section("D. Carrier and subdivision geometry")
check("D nine carriers", report.carrier_geometry_count == len(report.carriers) == 9)
check("D 1279 route/simplex occurrences", report.route_simplex_bijection_count == 1279)
check("D 31 Gram identities", report.subdivision_gram_check_count == 31)
check("D all Gram identities pass", report.subdivision_gram_failure_count == 0)
check("D factorial scales", report.carriers[0].subdivision_gram_scales
      == (1, 1, 2, 6, 24))
check("D unit isometry only degrees zero and one",
      report.carriers[0].unit_isometric_degrees == (0, 1))
check("D rational nullities survive subdivision", all(
      row.native_hodge_nullities == row.subdivision_hodge_nullities
      for row in report.carriers))
check("D 31 Hodge intertwining checks", report.hodge_intertwining_check_count == 31)
check("D 28 unit-Hodge failures", report.hodge_intertwining_failure_count == 28)
check("D factor native traces exact", report.carriers[0].native_laplacian_traces
      == (64, 160, 144, 56, 8))
check("D factor subdivision traces exact",
      report.carriers[0].subdivision_laplacian_traces
      == (130, 460, 666, 456, 120))
check("D P4 has sixteen dual hexagons", report.carriers[4].dual_hexagon_count == 16)


section("E. Hodge naturality")
naturality = report.hodge_naturality
check("E occurrence permutation Hodge squares", (
    naturality.occurrence_permutation_degree_checks,
    naturality.occurrence_native_hodge_failures,
    naturality.occurrence_subdivision_hodge_failures,
) == (119, 0, 0))
check("E factor permutation Hodge squares", (
    naturality.factor_permutation_degree_checks,
    naturality.factor_native_hodge_failures,
    naturality.factor_subdivision_hodge_failures,
) == (120, 0, 0))
check("E singleton Hodge squares all fail", (
    naturality.singleton_degree_checks,
    naturality.singleton_native_hodge_failures,
    naturality.singleton_subdivision_hodge_failures,
) == (6, 6, 6))
check("E signed permutations unit-isometric",
      naturality.signed_permutations_are_unit_isometries)
check("E singleton maps unit-isometric injections",
      naturality.singleton_basis_injections_are_unit_isometries)
check("E chain naturality does not imply Hodge naturality",
      not naturality.chain_naturality_implies_hodge_naturality)
check("E coface environment retained", naturality.coface_environment_matters)


section("F. Torsion visibility")
torsion = report.torsion
check("F P3 rational nullities", torsion.p3_native_rational_hodge_nullities
      == torsion.p3_subdivision_rational_hodge_nullities == (1, 0, 1))
check("F P3 mod2 Betti", torsion.p3_native_mod2_betti
      == torsion.p3_subdivision_mod2_betti == (1, 0, 1))
check("F P3 cycle energy doubles", (
    torsion.p3_native_cycle_norm_squared,
    torsion.p3_subdivision_cycle_norm_squared,
) == (3, 6))
check("F P3 free cycle harmonic", torsion.p3_cycle_rational_harmonic)
check("F P4 rational nullities", torsion.p4_native_rational_hodge_nullities
      == torsion.p4_subdivision_rational_hodge_nullities == (1, 0, 0, 0))
check("F P4 mod2 sees two degrees", torsion.p4_native_mod2_betti
      == torsion.p4_subdivision_mod2_betti == (1, 0, 1, 1))
check("F P4 cycle energy and order", (
    torsion.p4_native_cycle_norm_squared,
    torsion.p4_subdivision_cycle_norm_squared,
    torsion.p4_cycle_order,
) == (3, 6, 2))
check("F P4 rational class zero", torsion.p4_cycle_rational_class_zero
      and not torsion.p4_cycle_rational_harmonic)
check("F route Cech misses both positive classes",
      not torsion.p3_route_cech_positive_homology
      and not torsion.p4_route_cech_positive_homology)
check("F rational Hodge does not detect torsion",
      not torsion.rational_hodge_detects_integral_torsion)


section("G. Witness boundary")
boundary = report.witness_boundary
check("G Work171 vectors match dual construction", boundary.work171_face_vectors_match)
check("G factor Q4 has one dual P4", boundary.factor_q4_dual_cell_count == 1)
check("G factor dual versus Cech edges", (
    boundary.factor_dual_graph_edges, boundary.factor_witnessed_cech_edges,
    boundary.factor_cech_extra_edges,
) == (36, 276, 240))
check("G occurrence P4 has sixteen hexagons but no dual P4", (
    boundary.occurrence_p4_q3_dual_hexagon_count,
    boundary.occurrence_p4_q4_dual_cell_count,
) == (16, 0))
check("G occurrence P4 dual versus Cech edges", (
    boundary.occurrence_p4_dual_graph_edges,
    boundary.occurrence_p4_witnessed_cech_edges,
    boundary.occurrence_p4_cech_extra_edges,
) == (129, 273, 144))
check("G forward missing triangles retained",
      boundary.occurrence_forward_missing_triangles == (0, 0, 1, 10))
check("G three open four-shells retained", boundary.occurrence_p4_open_four_shells == 3)
check("G no-cube hexagon remains open", (
    boundary.no_cube_control_open_hexagon_cycle_rank,
    boundary.no_cube_control_filled_dual_cell_count,
) == (1, 0))
check("G supplied cell required", boundary.supplied_cell_required_for_dual_filler)
check("G no filler inferred", boundary.inferred_dual_filler_count == 0)
check("G Cech not identified with dual", not boundary.route_cech_identified_with_internal_dual)


section("H. Independent reconstruction")
clean = review.build_clean_room_review()
combined = review.review_public_artifacts(clean)
check("H clean verifies", review.verify_clean_room_review(clean))
check("H clean did not import production", not clean.production_imported)
check("H clean digest frozen", clean.digest == review.EXPECTED_CLEAN_DIGEST)
check("H combined verifies", review.verify_work176_geometry_review(combined))
check("H eight comparisons agree", combined.comparison_count == 8
      and combined.comparison_failures == 0)
check("H production attacks replay", combined.production_attack_count == 10
      and combined.production_attack_failures == 0)
check("H public digest frozen", combined.public_digest == review.EXPECTED_PUBLIC_DIGEST)
check("H combined digest frozen", combined.digest == review.EXPECTED_COMBINED_DIGEST)


section("I. Scope boundary")
production_source = (ROOT / "apoly/route_dual_hodge_geometry.py").read_text()
review_source = (ROOT / "apoly/route_dual_hodge_geometry_review.py").read_text()
document = (ROOT / "work-176.md").read_text()
check("I production imports no experiment", "experiments" not in production_source)
check("I production executes no subprocess", "subprocess" not in production_source)
check("I clean phase precedes production import",
      "from . import route_dual_hodge_geometry as public"
      not in review_source.split("def review_public_artifacts", 1)[0])
check("I document names internal dual cell", "internal dual cell" in document)
check("I document names Hodge dependence", "Hodge dependence" in document)
check("I document points to Work 177", "Work 177" in document)
check("I no predecessor experiment replay",
      report.predecessor_experiment_replay_count == 0)


section("J. Focused mutation rejection")
for index, rejected in enumerate(work.focused_attacks(report), start=1):
    attack(f"J production rejects attack {index}", rejected)
for index, rejected in enumerate(review.focused_attacks(combined), start=1):
    attack(f"J review rejects attack {index}", rejected)
attack("J rejects corrupted report seal",
       not work.verify_work176_route_dual_hodge_geometry_report(
           of._seal(replace(report, route_simplex_bijection_count=0))))


section("K. Release summary")
check("K all focused attacks rejected", ATTACK_PASS == 18, ATTACK_PASS)
check("K no check failed before summary", FAIL == 0, FAIL)
print(f"\nRESULT: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
raise SystemExit(1 if FAIL else 0)
