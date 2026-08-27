#!/usr/bin/env python3
"""Experiment 189: Work-174 witnessed-route/Cech release gate."""

from __future__ import annotations

from dataclasses import replace
import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp189 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import operation_fold as of  # noqa: E402
from apoly import witnessed_route_cech as work  # noqa: E402
from apoly import witnessed_route_cech_review as review  # noqa: E402


EXPECTED_HASHES = {
    "apoly/witnessed_route_cech.py":
        "f502f3597420027b78bae128a1770c69937627627b18db8bb3ed2e1e681146bf",
    "apoly/witnessed_route_cech_review.py":
        "5956d6b714e52a5eca85b03391752f4b69a7055305169a9c355a596edf5d791d",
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
    return subprocess.run(("git", *arguments), cwd=ROOT,
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                          check=False).returncode


section("A. Frozen Work-174 cut")
for relative, expected in EXPECTED_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", actual == expected, actual)
report = work.self_check()
check("A production verifies", work.verify_work174_witnessed_route_cech_report(report))
check("A identifier exact", report.identifier == work.WORK174_IDENTIFIER)
check("A digest frozen", report.digest == work.EXPECTED_REPORT_DIGEST)
check("A report exists", (ROOT / "work-174.md").is_file())
check("A HEAD descends from Work 173", git(
    "merge-base", "--is-ancestor",
    "1a2d46633ef6cdbf535614c6a32bdd308f491fd2", "HEAD",
) == 0)


section("B. Formal endpoint Cech complexes")
check("B five formal complexes", report.formal_cech_complex_count == 5)
check("B route counts exact", tuple(row.route_count for row in report.primary)
      == (24, 1, 3, 17, 208))
check("B endpoint counts exact", tuple(row.endpoint_count for row in report.primary)
      == (1, 1, 2, 5, 15))
check("B formal pair counts exact", tuple(row.formal.ordered_reflexive_pair_count
      for row in report.primary) == (576, 1, 5, 113, 20100))
check("B formal edge counts exact", tuple(row.formal.unordered_edge_count
      for row in report.primary) == (276, 0, 1, 48, 9946))
check("B formal total face counts exact", tuple(row.formal.total_nonempty_face_count
      for row in report.primary) == (
          16777215, 1, 4, 1033,
          1393796574908163946345982392040522594127979,
      ))
check("B all formal components are full simplices", all(
      row.formal.every_component_is_full_simplex for row in report.primary))
check("B all formal positive homology vanishes", all(
      row.formal.positive_homology_vanishes for row in report.primary))
check("B formal faces remain compressed", all(
      row.formal.materialized_positive_face_count == 0 for row in report.primary))
check("B only factor and P1 are globally contractible",
      tuple(row.full_cech_globally_contractible for row in report.primary)
      == (True, True, False, False, False))


section("C. Witnessed source complexes")
check("C five witnessed complexes", report.witnessed_cech_complex_count == 5)
check("C source counts exact", tuple(row.source_cell_count for row in report.primary)
      == (1, 1, 3, 14, 95))
check("C witnessed pair counts exact", tuple(
      row.witnessed.ordered_reflexive_pair_count for row in report.primary)
      == (576, 1, 3, 23, 754))
check("C witnessed edge counts exact", tuple(row.witnessed.unordered_edge_count
      for row in report.primary) == (276, 0, 0, 3, 273))
check("C witnessed total faces exact", tuple(row.witnessed.total_nonempty_face_count
      for row in report.primary) == (16777215, 1, 3, 20, 1153))
check("C same route vertices", all(row.witnessed_inclusion_vertex_bijection
      for row in report.primary))
check("C each source remains in one endpoint", all(
      row.witnessed_component_maps_to_one_formal_component for row in report.primary))
check("C cross-source edge gaps exact", tuple(row.formal_cross_source_edge_count
      for row in report.primary) == (0, 0, 1, 45, 9673))
check("C aggregate edge gap exact", report.formal_cross_source_edge_count == 9719)
check("C witnessed faces remain compressed", all(
      row.witnessed.materialized_positive_face_count == 0 for row in report.primary))


section("D. Forgetful and state maps")
check("D five witness-to-formal maps", report.witnessed_to_formal_map_count == 5)
check("D H0 map ranks are endpoint counts", tuple(row.h0_forgetful_rank
      for row in report.primary) == (1, 1, 2, 5, 15))
check("D H0 kernels exact", tuple(row.h0_forgetful_kernel_rank
      for row in report.primary) == (0, 0, 1, 9, 80))
check("D five endpoint-to-state chain maps", report.endpoint_to_state_map_count == 5)
check("D endpoint-state H0 rank one", all(row.endpoint_to_state_h0_rank == 1
      for row in report.primary))
check("D endpoint-state H0 kernels exact", tuple(row.endpoint_to_state_h0_kernel_rank
      for row in report.primary) == (0, 0, 1, 4, 14))
check("D P3 state H2 retained", report.primary[3].state_homology
      == ((1, ()), (0, ()), (1, ())))
check("D P4 state torsion retained", report.primary[4].state_homology
      == ((1, ()), (0, ()), (0, (2,)), (0, ())))
check("D P4 route Cech does not mimic torsion",
      report.primary[4].formal.positive_homology_vanishes
      and report.primary[4].witnessed.positive_homology_vanishes
      and report.primary[4].state_torsion == (2,))
check("D exactly two positive-topology mismatches",
      report.state_positive_topology_mismatch_count == 2)


section("E. Full-simplex contraction")
cone = report.cone_schema
check("E vertex sizes one through seven", cone.checked_vertex_counts
      == tuple(range(1, 8)))
check("E degrees zero through five", cone.checked_degrees == tuple(range(6)))
check("E 246 cone cases", cone.checked_simplex_cases == 246)
check("E no cone identity failure", cone.identity_failures == 0)
check("E both apex cases covered", cone.apex_present_case and cone.apex_absent_case)
check("E component contractibility proved",
      cone.proves_each_nonempty_full_simplex_contractible)
check("E disjoint-union H0 formula proved",
      cone.proves_disjoint_union_h0_rank_is_component_count)


section("F. Pairwise-not-joint controls")
control = report.pairwise_control
check("F parity nerves share vertices", control.same_vertices)
check("F parity nerves share pairwise edges", control.same_pairwise_edges)
check("F witnessed parity ranks exact", control.even.chain_ranks
      == control.odd.chain_ranks == (6, 12, 4))
check("F pairwise flag ranks exact",
      control.pairwise_flag_completion.chain_ranks == (6, 12, 8))
check("F complementary joint labels", (control.even_odd_joint_overlap,
      control.even_odd_joint_symmetric_difference) == (0, 8))
check("F four missing joint triangles each",
      control.missing_joint_triangle_count_each == 4)
check("F witnessed homology is H1 rank three", control.even.homology
      == control.odd.homology == ((1, ()), (3, ()), (0, ())))
check("F flag completion changes topology", control.pairwise_flag_completion.homology
      == ((1, ()), (0, ()), (1, ())))
check("F open route hexagon has H1", control.route_hexagon_homology
      == ((1, ()), (1, ())))
check("F inferred fill would kill H1", control.inferred_filled_hexagon_homology
      == ((1, ()), (0, ()), (0, ())))
check("F no hexagon filler supplied", control.supplied_hexagon_filler_count == 0)
check("F Work141 flag defect retained", control.work141_forward_three_flags_without_cube == 1)
check("F pairwise sufficiency rejected", not control.pairwise_witnesses_determine_joint_cells)
check("F no joint cell inferred", report.inferred_joint_cell_count == 0)


section("G. Independent reconstruction")
clean = review.build_clean_room_review()
combined = review.review_public_artifacts(clean)
check("G clean verifies", review.verify_clean_room_review(clean))
check("G clean did not import production", not clean.production_imported)
check("G clean digest frozen", clean.digest == review.EXPECTED_CLEAN_DIGEST)
check("G combined verifies", review.verify_work174_route_cech_review(combined))
check("G seventeen comparisons agree", combined.comparison_count == 17
      and combined.comparison_failures == 0)
check("G fifty structural checks pass", combined.public_structural_checks == 50
      and combined.public_structural_failures == 0)
check("G production attacks replay", combined.production_attack_count == 10
      and combined.production_attack_failures == 0)
check("G public digest frozen", combined.public_digest == review.EXPECTED_PUBLIC_DIGEST)
check("G combined digest frozen", combined.digest == review.EXPECTED_COMBINED_DIGEST)


section("H. Document and scope boundary")
production_source = (ROOT / "apoly/witnessed_route_cech.py").read_text()
review_source = (ROOT / "apoly/witnessed_route_cech_review.py").read_text()
document = (ROOT / "work-174.md").read_text()
check("H production imports no experiment", "experiments" not in production_source)
check("H production executes no subprocess", "subprocess" not in production_source)
check("H clean phase precedes production import",
      "from . import witnessed_route_cech as public"
      not in review_source.split("def review_public_artifacts", 1)[0])
check("H report names formal Cech", "formal Cech" in document)
check("H report names witnessed source", "witnessed source" in document)
check("H report names pairwise-not-joint", "pairwise-not-joint" in document)
check("H report points to Work 175", "Work 175" in document)
check("H no predecessor replay", report.predecessor_experiment_replay_count == 0)


section("I. Focused mutation rejection")
for index, rejected in enumerate(work.focused_attacks(report), start=1):
    attack(f"I production rejects attack {index}", rejected)
for index, rejected in enumerate(review.focused_attacks(combined), start=1):
    attack(f"I review rejects attack {index}", rejected)
attack("I rejects corrupted report seal",
       not work.verify_work174_witnessed_route_cech_report(
           of._seal(replace(report, inferred_joint_cell_count=1))))


section("J. Release summary")
check("J all focused attacks rejected", ATTACK_PASS == 19, ATTACK_PASS)
check("J no check failed before summary", FAIL == 0, FAIL)
print(f"\nRESULT: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
raise SystemExit(1 if FAIL else 0)
