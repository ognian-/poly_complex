#!/usr/bin/env python3
"""Experiment 188: Work-173 integral staircase-equivalence release gate."""

from __future__ import annotations

from dataclasses import replace
import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp188 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import operation_fold as of  # noqa: E402
from apoly import staircase_chain_equivalence as work  # noqa: E402
from apoly import staircase_chain_equivalence_review as review  # noqa: E402


EXPECTED_HASHES = {
    "apoly/staircase_chain_equivalence.py":
        "b89fb8f1c6c2a16879f23544fb808b2d44b53521424b55506b2dfb41bdb2521c",
    "apoly/staircase_chain_equivalence_review.py":
        "92dd1293d2a4014f5896e8455717f397d3e3b8eaf6de025dbb22de62915f5ade",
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


section("A. Frozen Work-173 cut")
for relative, expected in EXPECTED_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", actual == expected, actual)
report = work.self_check()
check("A production verifies", work.verify_work173_staircase_chain_equivalence_report(report))
check("A identifier exact", report.identifier == work.WORK173_IDENTIFIER)
check("A digest frozen", report.digest == work.EXPECTED_REPORT_DIGEST)
check("A report exists", (ROOT / "work-173.md").is_file())
check("A HEAD descends from Work 172", git(
    "merge-base", "--is-ancestor",
    "60f7231dd83d36ab0f14f4d6227b39b18e5a1c16", "HEAD",
) == 0)


section("B. Nine carrier subdivisions")
check("B nine comparisons", report.comparison_count == 9)
check("B native ranks exact", tuple(row.native_ranks for row in report.comparisons) == (
    (16, 32, 24, 8, 1), (1,), (2, 1), (5, 6, 3),
    (15, 31, 33, 16), (16, 32, 24, 8, 1), (5, 9, 3),
    (15, 60, 63, 16), (15, 70, 84, 24),
))
check("B subdivision ranks exact", tuple(row.subdivision_ranks
      for row in report.comparisons) == (
    (16, 65, 110, 84, 24), (1,), (2, 1), (5, 9, 6),
    (15, 80, 162, 96), (16, 65, 110, 84, 24), (5, 12, 6),
    (15, 139, 222, 96), (15, 178, 312, 144),
))
check("B top simplex counts exact", tuple(row.top_simplex_count
      for row in report.comparisons) == (168, 1, 3, 17, 208, 168, 20, 297, 397))
check("B full simplex counts exact", tuple(row.full_simplex_count
      for row in report.comparisons) == (299, 1, 3, 20, 353, 299, 23, 472, 649))
check("B subdivision maps have native rank", all(row.subdivision_map_ranks
      == row.native_ranks for row in report.comparisons))
check("B no carrier ambiguity", all(row.carrier_ambiguity_count == 0
      for row in report.comparisons))


section("C. Integral deformation retractions")
check("C every subdivision map is a chain map", all(row.subdivision_chain_map
      for row in report.comparisons))
check("C every carrier retraction is integral", all(row.integral_carrier_retraction
      for row in report.comparisons))
check("C every retraction is a strict left inverse", all(
      row.retraction_after_subdivision_is_identity for row in report.comparisons))
check("C every carrier homotopy is integral", all(row.integral_carrier_homotopy
      for row in report.comparisons))
check("C opposite composites are homotopic", all(
      row.subdivision_after_retraction_homotopic_to_identity
      for row in report.comparisons))
check("C all integral homology tables agree", all(row.homology_identical
      for row in report.comparisons))
check("C nine deformation retractions", report.integral_deformation_retraction_count == 9)
check("C nine homology matches", report.exact_homology_match_count == 9)
check("C neutral P4 homology retains torsion",
      report.comparisons[4].subdivision_homology
      == ((1, ()), (0, ()), (0, (2,)), (0, ())))
check("C coupled colors retain free H1",
      report.comparisons[6].subdivision_homology
      == ((1, ()), (2, ()), (0, ())))


section("D. Literal P4 torsion transport")
torsion = report.p4_torsion
check("D native support is 3 and 13",
      (torsion.native_cycle_nonzeros, torsion.native_filler_nonzeros) == (3, 13))
check("D subdivided support is 6 and 78",
      (torsion.subdivided_cycle_nonzeros, torsion.subdivided_filler_nonzeros) == (6, 78))
check("D subdivided cycle is closed", torsion.subdivided_cycle_closed)
check("D transported filler bounds twice the cycle", torsion.subdivided_double_is_boundary)
check("D retraction recovers cycle", torsion.retraction_recovers_native_cycle)
check("D retraction recovers filler", torsion.retraction_recovers_native_filler)
check("D nonboundary conclusion uses retraction", torsion.native_cycle_not_boundary
      and torsion.subdivided_cycle_not_boundary_by_retraction)
check("D exact order remains two", torsion.exact_order == 2
      and torsion.subdivision_h2_torsion == (2,))
check("D rational harmonic data do not see torsion", not torsion.rational_harmonic_visibility)


section("E. Typed colored releases")
check("E two colored releases", len(report.colored_releases) == 2)
check("E native maps are chain maps", all(row.native_chain_map
      for row in report.colored_releases))
check("E transported maps are chain maps", all(row.transported_chain_map
      for row in report.colored_releases))
check("E subdivision squares commute", all(row.subdivision_square_commutes
      for row in report.colored_releases))
check("E retraction squares commute", all(row.retraction_square_commutes
      for row in report.colored_releases))
check("E native releases are degreewise surjective", all(
      row.native_degreewise_surjective for row in report.colored_releases))
check("E transported maps only hit retract", all(
      not row.transported_onto_full_subdivision_groups for row in report.colored_releases))
check("E both connecting classes retain order two", all(
      row.connecting_class_order == 2 and row.connecting_class_nonzero
      for row in report.colored_releases))
check("E neither neutral class lifts", all(
      not row.target_class_has_source_homology_lift
      for row in report.colored_releases))
check("E neither colored release has chain section", all(
      not row.chain_section_exists for row in report.colored_releases))
check("E fine-to-coarse positive split remains distinct",
      report.fine_to_coarse_chain_split_retained)
check("E no direct simplicial release invented", report.direct_simplicial_release_count == 0)


section("F. Independent reconstruction")
clean = review.build_clean_room_review()
combined = review.review_public_artifacts(clean)
check("F clean verifies", review.verify_clean_room_review(clean))
check("F clean did not import production", not clean.production_imported)
check("F clean digest frozen", clean.digest == review.EXPECTED_CLEAN_DIGEST)
check("F combined verifies", review.verify_work173_chain_equivalence_review(combined))
check("F fourteen comparisons agree", combined.comparison_count == 14
      and combined.comparison_failures == 0)
check("F 106 deformation equations checked",
      combined.deformation_equation_checks == 106
      and combined.deformation_equation_failures == 0)
check("F all production attacks replay", combined.production_attack_count == 11
      and combined.production_attack_failures == 0)
check("F public digest frozen", combined.public_digest == review.EXPECTED_PUBLIC_DIGEST)
check("F combined digest frozen", combined.digest == review.EXPECTED_COMBINED_DIGEST)
check("F clean subdivision laws pass", clean.subdivision_chain_checks == 22
      and clean.subdivision_chain_failures == 0)
check("F clean colored maps pass", clean.native_colored_release_chain_checks == 6
      and clean.native_colored_release_chain_failures == 0)


section("G. Scope boundary")
production_source = (ROOT / "apoly/staircase_chain_equivalence.py").read_text()
review_source = (ROOT / "apoly/staircase_chain_equivalence_review.py").read_text()
document = (ROOT / "work-173.md").read_text()
check("G production imports no experiment", "experiments" not in production_source)
check("G production executes no subprocess", "subprocess" not in production_source)
check("G clean phase precedes production import",
      "from . import staircase_chain_equivalence as public"
      not in review_source.split("def review_public_artifacts", 1)[0])
check("G report names deformation retraction", "deformation retraction" in document)
check("G report names P4 torsion", "P4 torsion" in document)
check("G report preserves typed release boundary", "typed release" in document)
check("G report points to Work 174", "Work 174" in document)
check("G no predecessor replay", report.predecessor_experiment_replay_count == 0)


section("H. Focused mutation rejection")
for index, rejected in enumerate(work.focused_attacks(report), start=1):
    attack(f"H production rejects attack {index}", rejected)
for index, rejected in enumerate(review.focused_attacks(combined), start=1):
    attack(f"H review rejects attack {index}", rejected)
attack("H rejects corrupted report seal",
       not work.verify_work173_staircase_chain_equivalence_report(
           of._seal(replace(report, exact_homology_match_count=8))))


section("I. Release summary")
check("I all focused attacks rejected", ATTACK_PASS == 20, ATTACK_PASS)
check("I no check failed before summary", FAIL == 0, FAIL)
print(f"\nRESULT: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
raise SystemExit(1 if FAIL else 0)
