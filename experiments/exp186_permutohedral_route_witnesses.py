#!/usr/bin/env python3
"""Experiment 186: Work-171 permutohedral witness release gate."""

from __future__ import annotations

from dataclasses import replace
import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp186 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import operation_fold as of  # noqa: E402
from apoly import permutohedral_route_witnesses as work  # noqa: E402
from apoly import permutohedral_route_witnesses_review as review  # noqa: E402


EXPECTED_HASHES = {
    "apoly/permutohedral_route_witnesses.py":
        "ccfb0a10279b76770b6bb77f39966705bc2dd522d2e76520609aebb5002ef336",
    "apoly/permutohedral_route_witnesses_review.py":
        "c411891f8f5e407713470748efde8c7a494e75521ef9981027e1d3ca94a7a369",
}

PASS = 0
FAIL = 0
ATTACK_PASS = 0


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


def attack(label: str, condition: object, detail: object = "") -> None:
    global ATTACK_PASS
    check(label, condition, detail)
    if condition is True:
        ATTACK_PASS += 1


def file_sha(relative: str) -> str:
    return hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()


def git(*arguments: str) -> int:
    return subprocess.run(
        ("git", *arguments), cwd=ROOT, stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL, check=False,
    ).returncode


section("A. Frozen Work-171 cut")
for relative, expected in EXPECTED_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", actual == expected, actual)
report = work.self_check()
check("A production verifies",
      work.verify_work171_permutohedral_witness_report(report))
check("A identifier exact", report.identifier == work.WORK171_IDENTIFIER)
check("A digest frozen", report.digest == work.EXPECTED_REPORT_DIGEST)
check("A work report exists", (ROOT / "work-171.md").is_file())
check("A HEAD descends from Work 170", git(
    "merge-base", "--is-ancestor",
    "40ea4d2d97106bd369a36038cd03a2e8f72a3159", "HEAD",
) == 0)


section("B. Ordered-partition permutohedra")
check("B five generic fibers", len(report.generic_fibers) == 5)
check("B face vectors through q4", report.generic_face_vectors == (
      (1,), (1,), (2, 1), (6, 6, 1), (24, 36, 14, 1)))
check("B all generic route graphs connected", all(
      row.route_graph_connected for row in report.generic_fibers))
check("B all face vertex products exact", all(
      row.all_faces_have_expected_vertices for row in report.generic_fibers))
check("B q4 routes exact", report.generic_fibers[-1].route_count == 24)
check("B q4 edges exact", report.generic_fibers[-1].edge_count == 36)
check("B q4 two-faces exact", report.generic_fibers[-1].face_vector[2] == 14)
check("B q4 top cell exact", report.generic_fibers[-1].face_vector[3] == 1)


section("C. Factor Q4 witnesses")
factor = report.factor_fiber
check("C factor face vector exact", factor.face_vector == (24, 36, 14, 1))
check("C factor has six swap squares", factor.square_2face_count == 6)
check("C factor has eight braid hexagons", factor.hexagon_2face_count == 8)
check("C every factor edge has actual Q2", factor.actual_swap_square_count
      == factor.edge_count == 36)
check("C every square stores four corners", all(row.corner_count == 4
      for row in factor.swap_squares))
check("C every swap endpoint agrees", all(row.endpoint_equal
      for row in factor.swap_squares))
check("C fifteen higher faces", factor.higher_face_count == 15)
check("C fifteen higher joint witnesses", factor.higher_joint_witness_count == 15)
check("C six higher faces require root Q4", factor.joint_root_only_face_count == 6)
check("C factor graph connected", factor.route_graph_component_count == 1)
fp = report.factor_endpoint_pairs
check("C factor formal pairs exact", fp.formal_ordered_pair_count == 576)
check("C factor source pairs exact", fp.same_source_ordered_pair_count == 576)
check("C factor has no cross-source pair", fp.formal_cross_source_pair_count == 0)
check("C factor adjacent ordered pairs exact", fp.adjacent_swap_ordered_pair_count == 72)


section("D. Occurrence witnesses")
check("D arities one through four", tuple(row.m for row in report.occurrence)
      == (1, 2, 3, 4))
check("D route vertices exact", tuple(row.route_vertex_count
      for row in report.occurrence) == (1, 3, 17, 208))
check("D swap edges exact", tuple(row.swap_edge_count
      for row in report.occurrence) == (0, 0, 3, 129))
check("D two-faces exact", tuple(row.permutohedral_2face_count
      for row in report.occurrence) == (0, 0, 0, 16))
check("D no occurrence three-face", all(row.permutohedral_3face_count == 0
      for row in report.occurrence))
check("D all 132 edges have source squares",
      report.occurrence_actual_swap_squares == 132)
check("D all sixteen higher faces jointly witnessed",
      report.occurrence_higher_joint_witnesses == 16)
check("D every occurrence route graph connected", all(
      row.all_route_graphs_connected for row in report.occurrence))
check("D every occurrence face jointly witnessed", all(
      row.all_faces_jointly_witnessed for row in report.occurrence))
check("D P4 endpoint profile retained",
      report.occurrence[-1].endpoint_pairs.endpoint_fiber_profile
      == (1, 2, 2, 2, 2, 2, 2, 5, 5, 5, 10, 10, 10, 10, 140))
check("D P4 formal pairs exact",
      report.occurrence[-1].endpoint_pairs.formal_ordered_pair_count == 20100)
check("D P4 same-source pairs exact",
      report.occurrence[-1].endpoint_pairs.same_source_ordered_pair_count == 754)
check("D P4 cross-source gap exact",
      report.occurrence[-1].endpoint_pairs.formal_cross_source_pair_count == 19346)
check("D P4 adjacent pairs exact",
      report.occurrence[-1].endpoint_pairs.adjacent_swap_ordered_pair_count == 258)


section("E. Formal versus witnessed boundary")
check("E formal aggregate exact", report.formal_pair_count == 20795)
check("E same-source aggregate exact", report.same_source_pair_count == 1357)
check("E cross-source aggregate exact", report.formal_cross_source_pair_count == 19438)
check("E adjacent aggregate exact", report.adjacent_swap_ordered_pair_count == 336)
check("E all primary swap edges have literal squares",
      report.all_primary_swap_edges_have_actual_squares)
check("E all higher faces have joint sources",
      report.all_primary_higher_faces_have_joint_sources)
check("E comparison is pair-level only", report.formal_pair_level_only)
check("E full Cech remains unbuilt", report.full_cech_nerve_count == 0)
check("E no joint cell inferred", report.inferred_joint_cell_count == 0)
check("E no predecessor replay", report.predecessor_experiment_replay_count == 0)
check("E six promoted claims", len(report.promoted_claims) == 6)
check("E twelve retained nonclaims", len(report.retained_nonclaims) == 12)


section("F. Pairwise-squares/no-cube control")
control = report.no_cube_control
check("F six S3 routes", control.route_vertices == 6)
check("F six adjacent edges", control.adjacent_edges == 6)
check("F six separate square witnesses",
      control.separately_supplied_square_witnesses == 6)
check("F control graph connected", control.route_graph_components == 1)
check("F unfilled cycle rank one", control.route_graph_cycle_rank == 1)
check("F no source three-cell", control.joint_source_3cell_count == 0)
check("F no permutohedral two-cell", control.admitted_permutohedral_2cell_count == 0)
check("F Work136 pair support retained", control.checkerboard_pair_support == 12)
check("F Work136 missing joint triples retained",
      control.checkerboard_missing_joint_triples_per_ensemble == 4)
check("F Work141 flag-without-cube retained",
      control.work141_forward_three_flags_without_cube == 1)
check("F pairwise evidence is not promoted",
      not control.pairwise_data_sufficient_for_joint_cell)


section("G. Independent reconstruction")
clean = review.build_clean_room_review()
combined = review.review_public_artifacts(clean)
check("G clean verifies", review.verify_clean_room_review(clean))
check("G clean did not import production", not clean.production_imported)
check("G clean digest frozen", clean.digest == review.EXPECTED_CLEAN_DIGEST)
check("G combined verifies",
      review.verify_work171_permutohedral_review(combined))
check("G twenty comparisons agree", combined.comparison_count == 20
      and combined.comparison_failures == 0)
check("G all production attacks replay", combined.production_attack_count == 13
      and combined.production_attack_failures == 0)
check("G public digest frozen", combined.public_digest == review.EXPECTED_PUBLIC_DIGEST)
check("G combined digest frozen", combined.digest == review.EXPECTED_COMBINED_DIGEST)
check("G clean reconstruction has no failure", clean.reconstruction_failures == 0)
check("G clean infers no joint cell", not clean.joint_cell_inferred_from_pairs)


section("H. Document and no-replay boundary")
production_source = (ROOT / "apoly/permutohedral_route_witnesses.py").read_text()
review_source = (ROOT / "apoly/permutohedral_route_witnesses_review.py").read_text()
document = (ROOT / "work-171.md").read_text()
check("H production imports no predecessor experiment", "experiments" not in production_source)
check("H production executes no subprocess", "subprocess" not in production_source)
check("H clean review has no production import before public phase",
      "from . import permutohedral_route_witnesses as work"
      not in review_source.split("def review_public_artifacts", 1)[0])
check("H report names ordered partitions", "Ordered partitions" in document)
check("H report names literal swap squares", "Literal adjacent-swap squares" in document)
check("H report separates formal and witnessed",
      "Formal endpoint pairs versus source witnesses" in document)
check("H report retains no-cube control", "Pairwise squares without a cube" in document)
check("H report points to Work 172", "Work 172" in document)


section("I. Focused mutation rejection")
for index, rejected in enumerate(work.focused_attacks(report), start=1):
    attack(f"I production rejects attack {index}", rejected)
for label, rejected in review.focused_attacks(combined):
    attack(f"I review rejects {label}", rejected)
attack("I rejects corrupted report seal",
       not work.verify_work171_permutohedral_witness_report(
           of._seal(replace(report, formal_pair_count=0))))


section("J. Release summary")
check("J all focused attacks rejected", ATTACK_PASS == 22, ATTACK_PASS)
check("J no check failed before summary", FAIL == 0, FAIL)
print(f"\nRESULT: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
raise SystemExit(1 if FAIL else 0)
