#!/usr/bin/env python3
"""Experiment 187: Work-172 staircase-route chain release gate."""

from __future__ import annotations

from dataclasses import replace
import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp187 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import operation_fold as of  # noqa: E402
from apoly import staircase_route_chains as work  # noqa: E402
from apoly import staircase_route_chains_review as review  # noqa: E402


EXPECTED_HASHES = {
    "apoly/staircase_route_chains.py":
        "3a5f085654e1c23a791a6c0d1f29fa8ec35873b2bbfdbbd390808e80ed09f3c4",
    "apoly/staircase_route_chains_review.py":
        "810b9cbb9fb11326c6998c77e5124b621cab5e6a91101376b73aba0e77560a51",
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


section("A. Frozen Work-172 cut")
for relative, expected in EXPECTED_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", actual == expected, actual)
report = work.self_check()
check("A production verifies", work.verify_work172_staircase_route_chain_report(report))
check("A identifier exact", report.identifier == work.WORK172_IDENTIFIER)
check("A digest frozen", report.digest == work.EXPECTED_REPORT_DIGEST)
check("A report exists", (ROOT / "work-172.md").is_file())
check("A HEAD descends from Work 171", git(
    "merge-base", "--is-ancestor",
    "3bd7f6550999903543e6022eb1dd40ce37322c9f", "HEAD",
) == 0)


section("B. Local staircase identity")
check("B dimensions zero through four", tuple(row.dimension for row in report.local)
      == (0, 1, 2, 3, 4))
check("B factorial top simplices", tuple(row.top_simplex_count
      for row in report.local) == (1, 1, 2, 6, 24))
check("B raw boundary counts exact", tuple(row.raw_boundary_term_count
      for row in report.local) == (0, 2, 6, 24, 120))
check("B internal involution counts exact", tuple(row.internal_raw_face_count
      for row in report.local) == (0, 0, 2, 12, 72))
check("B all internal terms cancel", all(row.internal_residual_term_count == 0
      for row in report.local))
check("B external counts exact", tuple(row.external_nonzero_term_count
      for row in report.local) == (0, 2, 4, 12, 48))
check("B every local boundary identity holds", all(row.boundary_identity
      for row in report.local))
check("B all local coefficients are units", all(row.coefficients_are_unit
      for row in report.local))
check("B face tokens remain compatible", all(row.face_restriction_token_compatible
      for row in report.local))
check("B internal cancellation proof retained",
      report.local_internal_cancellation_proved_by_involution)
check("B external sign proof retained", report.local_external_face_sign_law_proved)


section("C. Global factor Q4")
factor = report.factor
check("C 81 factor face cells", factor.face_cell_count == 81)
check("C factor ranks exact", factor.chain_ranks == (16, 32, 24, 8, 1))
check("C 168 staircase simplices", factor.top_simplex_occurrence_count == 168)
check("C no factor display collision", factor.displayed_top_simplex_count == 168
      and factor.token_collision_excess == 0)
check("C all 81 factor chain checks", factor.cell_chain_checks == 81)
check("C no factor chain failure", factor.cell_chain_failures == 0)
check("C factor raw boundary exact", factor.raw_boundary_term_count == 520)
check("C factor nonzero boundary exact", factor.nonzero_boundary_term_count == 304)
check("C factor coefficients are units", factor.nonunit_boundary_coefficient_count == 0)
check("C all 81 support tokens canonical", factor.canonical_face_support_count == 81)
check("C factor supports typed", factor.all_face_supports_typed)
check("C factor gluing passes", factor.global_face_gluing_checked)


section("D. Global occurrence gluing")
check("D arities one through four", tuple(row.m for row in report.occurrence)
      == (1, 2, 3, 4))
check("D source cell counts exact", tuple(row.source_cell_count
      for row in report.occurrence) == (1, 3, 14, 95))
check("D top simplex counts exact", tuple(row.top_simplex_occurrence_count
      for row in report.occurrence) == (1, 3, 17, 208))
check("D displayed path counts exact", tuple(row.displayed_top_simplex_count
      for row in report.occurrence) == (1, 3, 14, 100))
check("D collision excess exact", tuple(row.token_collision_excess
      for row in report.occurrence) == (0, 0, 3, 108))
check("D raw boundary counts exact", tuple(row.raw_boundary_term_count
      for row in report.occurrence) == (0, 2, 30, 644))
check("D nonzero boundary counts exact", tuple(row.nonzero_boundary_term_count
      for row in report.occurrence) == (0, 2, 24, 386))
check("D seven P4 negative transports",
      report.occurrence[-1].executed_face_transport_negative_count == 7)
check("D all occurrence cell checks performed", all(row.cell_chain_checks
      == row.source_cell_count for row in report.occurrence))
check("D no occurrence chain failure", all(row.cell_chain_failures == 0
      for row in report.occurrence))
check("D all occurrence coefficients units", all(
      row.nonunit_boundary_coefficient_count == 0 for row in report.occurrence))
check("D every support is native", all(row.native_face_support_failures == 0
      for row in report.occurrence))
check("D every native boundary identity holds", all(
      row.native_boundary_staircase_identity for row in report.occurrence))
check("D collision aggregate exact", report.occurrence_token_collision_excess == 111)
check("D transport aggregate exact", report.nontrivial_orientation_transport_count == 7)


section("E. Promotion boundary")
check("E all bounded global gluings pass", report.all_bounded_global_face_gluings_pass)
check("E no staircase inverse", report.staircase_inverse_count == 0)
check("E no chain homotopy", report.chain_homotopy_count == 0)
check("E no homology transport", report.homology_transport_count == 0)
check("E no predecessor replay", report.predecessor_experiment_replay_count == 0)
check("E six promoted claims", len(report.promoted_claims) == 6)
check("E twelve retained nonclaims", len(report.retained_nonclaims) == 12)


section("F. Independent reconstruction")
clean = review.build_clean_room_review()
combined = review.review_public_artifacts(clean)
check("F clean verifies", review.verify_clean_room_review(clean))
check("F clean did not import production", not clean.production_imported)
check("F clean digest frozen", clean.digest == review.EXPECTED_CLEAN_DIGEST)
check("F combined verifies", review.verify_work172_staircase_review(combined))
check("F twenty comparisons agree", combined.comparison_count == 20
      and combined.comparison_failures == 0)
check("F all production attacks replay", combined.production_attack_count == 12
      and combined.production_attack_failures == 0)
check("F public digest frozen", combined.public_digest == review.EXPECTED_PUBLIC_DIGEST)
check("F combined digest frozen", combined.digest == review.EXPECTED_COMBINED_DIGEST)
check("F clean reconstruction has zero failures", clean.reconstruction_failures == 0)
check("F clean has no nonunit coefficient", clean.nonunit_coefficient_count == 0)
check("F clean does not invent inverse", not clean.inverse_constructed)
check("F clean does not promote homology", not clean.homology_transport_claimed)


section("G. Document and no-replay boundary")
production_source = (ROOT / "apoly/staircase_route_chains.py").read_text()
review_source = (ROOT / "apoly/staircase_route_chains_review.py").read_text()
document = (ROOT / "work-172.md").read_text()
check("G production imports no experiment", "experiments" not in production_source)
check("G production executes no subprocess", "subprocess" not in production_source)
check("G clean review has no production import before public phase",
      "from . import staircase_route_chains as work"
      not in review_source.split("def review_public_artifacts", 1)[0])
check("G report states local identity", "Proof of the local identity" in document)
check("G report states global factor", "Global factor" in document)
check("G report states occurrence gluing", "Global occurrence gluing" in document)
check("G report retains seven transports", "seven negative" in document)
check("G report points to Work 173", "Work 173" in document)


section("H. Focused mutation rejection")
for index, rejected in enumerate(work.focused_attacks(report), start=1):
    attack(f"H production rejects attack {index}", rejected)
for label, rejected in review.focused_attacks(combined):
    attack(f"H review rejects {label}", rejected)
attack("H rejects corrupted report seal",
       not work.verify_work172_staircase_route_chain_report(
           of._seal(replace(report, occurrence_token_collision_excess=0))))


section("I. Release summary")
check("I all focused attacks rejected", ATTACK_PASS == 21, ATTACK_PASS)
check("I no check failed before summary", FAIL == 0, FAIL)
print(f"\nRESULT: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
raise SystemExit(1 if FAIL else 0)
