#!/usr/bin/env python3
"""Experiment 206: Work-191 exact-first promotion release gate."""

from __future__ import annotations

from dataclasses import replace
import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp206 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import semantic_state_promotion as work  # noqa: E402
from apoly import semantic_state_promotion_review as review  # noqa: E402


ROOT_COMMIT = "8269d23"
EXPECTED_SOURCE_HASHES = {
    "apoly/semantic_state_promotion.py":
        "7884669654eb249c07ca60fbdeea750bfac6a7ee77bb878ef628c664cc7b19d5",
    "apoly/semantic_state_promotion_review.py":
        "c5a6f8031df315530fb2250fbd8a33d1f76ab5f648ec627f0f23d5e656f01fcb",
}
EXPECTED_SCOPE = {
    "apoly/semantic_state_promotion.py",
    "apoly/semantic_state_promotion_review.py",
    "experiments/exp206_semantic_state_promotion.py",
    "work-191.md",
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


def attack(label: str, condition: object, detail: object = "") -> None:
    global ATTACK_PASS, FAIL
    if condition is True:
        ATTACK_PASS += 1
        print(f"  [PASS] {label}")
    else:
        FAIL += 1
        print(f"  [FAIL] {label}: {detail}")


def git(*args: str) -> str:
    return subprocess.run(("git", *args), cwd=ROOT, check=True,
                          capture_output=True, text=True).stdout.strip()


report = work.build_work191_semantic_state_promotion_report()
clean = review.build_independent_promotion_review()

section("A. Frozen promotion surfaces")
for path, expected in EXPECTED_SOURCE_HASHES.items():
    measured = hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
    check(f"A hash {Path(path).name}", measured == expected, measured)
check("A public report verifies", work.verify_work191_semantic_state_promotion_report(report))
check("A public digest frozen", report.digest == work.EXPECTED_REPORT_DIGEST, report.digest)
check("A review verifies", review.verify_independent_promotion_review(clean))
check("A review digest frozen", clean.digest == review.EXPECTED_REVIEW_DIGEST, clean.digest)
check("A clean review matches public", review.verify_review_against_public(clean, report))
check("A seven public pins", len(report.source_pins) == 7)
check("A seven review pins", len(clean.source_pins) == 7)

section("B. Identical hypotheses only")
check("B eleven shared hypotheses", report.identical_hypothesis_count == 11)
check("B factor present for all", all(row.factor_present for row in report.hypotheses))
check("B EML present for all", all(row.eml_present for row in report.hypotheses))
check("B wording identical", all(row.wording_identical_across_sectors
                                   for row in report.hypotheses))
check("B no hidden sector parameter", not any(row.sector_specific_parameter_hidden
                                                for row in report.hypotheses))
check("B guards explicit", any(row.identifier == "H3-exact-guarded-covers"
                                for row in report.hypotheses))
check("B tokens explicit", any(row.identifier == "H5-route-token-retention"
                                for row in report.hypotheses))
check("B schedules explicit", any(row.identifier == "H11-dependency-legal-schedule"
                                   for row in report.hypotheses))

section("C. Four exact promotions")
check("C exact claim ids", tuple(row.identifier for row in report.claims) == (
    "P191.1", "P191.2", "P191.3", "P191.4",
))
check("C four claims", report.promoted_claim_count == 4)
check("C all exact", all(row.promotion_status == "promoted-exact"
                          for row in report.claims))
check("C all factor-instantiated", all(row.factor_instantiated for row in report.claims))
check("C all EML-instantiated", all(row.eml_instantiated for row in report.claims))
check("C every claim has boundary", all(row.converse_or_boundary for row in report.claims))
check("C review required per claim", all(row.independent_reconstruction_required
                                          for row in report.claims))
check("C ideal-functor promoted", report.claims[0].title
      == "guarded ideal-functor extension")
check("C morphism category promoted", report.claims[1].title
      == "category of typed semantic-state diagrams")
check("C lazy Map_N promoted", report.claims[2].title
      == "lazy pointwise Map_N naturality")
check("C legal schedules promoted", report.claims[3].title
      == "guarded legal-schedule independence")

section("D. Two positive instantiations")
factor_row, eml_row = report.sectors
check("D factor diagram counts", (factor_row.object_count, factor_row.cover_count,
      factor_row.diamond_count) == (16, 32, 24))
check("D factor 864 guarded square points", factor_row.guarded_diamond_points == 864)
check("D factor 168 route checks", factor_row.route_checks == 168)
check("D factor routes exact", factor_row.route_failures == 0)
check("D factor morphisms exact", (factor_row.representative_morphism_checks,
      factor_row.representative_morphism_failures) == (4, 0))
check("D factor Map_N exact", factor_row.map_n_schedule_failures
      == factor_row.map_n_reindex_failures == factor_row.finite_observation_failures == 0)
check("D EML diagram counts", (eml_row.object_count, eml_row.cover_count,
      eml_row.diamond_count) == (5, 5, 1))
check("D EML seven guarded square points", eml_row.guarded_diamond_points == 7)
check("D EML 16 route checks", eml_row.route_checks == 16)
check("D EML routes exact", eml_row.route_failures == 0)
check("D EML morphisms exact", (eml_row.representative_morphism_checks,
      eml_row.representative_morphism_failures) == (4, 0))
check("D EML Map_N exact", eml_row.map_n_schedule_failures
      == eml_row.map_n_reindex_failures == eml_row.finite_observation_failures == 0)
check("D sector features remain distinct",
      factor_row.sector_specific_features != eml_row.sector_specific_features)

section("E. Independent reconstruction")
check("E public not imported during reconstruction",
      not clean.primary_imported_during_reconstruction)
check("E reconstruction complete", clean.independent_reconstruction_complete)
check("E four independent claim checks", len(clean.claim_checks) == 4)
check("E claim ids match", tuple(row.claim_id for row in clean.claim_checks)
      == tuple(row.identifier for row in report.claims))
check("E route counts reconstructed", (clean.claim_checks[0].factor_checks,
      clean.claim_checks[0].eml_checks) == (168, 16))
check("E morphism checks reconstructed", (clean.claim_checks[1].factor_checks,
      clean.claim_checks[1].eml_checks) == (4, 4))
check("E pointwise checks reconstructed", (clean.claim_checks[2].factor_checks,
      clean.claim_checks[2].eml_checks) == (326, 326))
check("E schedule checks reconstructed", (clean.claim_checks[3].factor_checks,
      clean.claim_checks[3].eml_checks) == (2128, 727))
check("E zero independent failures", clean.claim_failure_count == 0)
check("E every promotion supported", all(row.promoted_exact_supported
                                           for row in clean.claim_checks))

section("F. Specializations not promoted")
check("F eight nonpromotions", len(report.non_promotions)
      == report.sector_specific_nonpromotion_count == 8)
check("F translated anchors retained", report.non_promotions[0].feature
      == "translated section anchors")
check("F sharing retained", report.non_promotions[2].feature
      == "noninjective expanded-to-shared fold")
check("F branches remain frontier", report.non_promotions[3].status == "open-frontier")
check("F triangle remains typed specialization", report.non_promotions[4].status
      == "typed-specialization")
check("F metric remains declared", report.non_promotions[5].status == "declared-structure")
check("F proof layer separate", report.non_promotions[6].status == "separate-layer")
check("F no forced cross-lineage identification", report.non_promotions[7].status
      == "not-promoted")

section("G. Adversarial boundaries")
check("G twelve public boundaries", len(report.attack_boundaries)
      == report.attacks_rejected == 12)
check("G twelve independent reconstructions", len(clean.attack_checks) == 12)
check("G attack ids match", tuple(row.attack_id for row in clean.attack_checks)
      == tuple(row.identifier for row in report.attack_boundaries))
check("G every public attack rejected", all(row.rejected
                                              for row in report.attack_boundaries))
check("G every attack independently reconstructed", all(row.rejected
      for row in clean.attack_checks))
check("G zero attack reconstruction failures",
      clean.attack_reconstruction_failure_count == 0)
check("G governing rule retained", report.governing_rule == "freeze evidence, not ontology")
check("G no universal target", not report.universal_target_claimed)
check("G ontology remains open", not report.ontology_frozen)

section("H. Focused mutation rejection")
for label, rejected in work.focused_attacks(report):
    attack(f"H public rejects {label}", rejected)
for label, rejected in review.focused_attacks(clean):
    attack(f"H review rejects {label}", rejected)
attack("H corrupt public seal rejected", not work.verify_work191_semantic_state_promotion_report(
    replace(report, digest="0" * 64), check_files=False,
))
attack("H corrupt review seal rejected", not review.verify_independent_promotion_review(
    replace(clean, digest="0" * 64), check_files=False,
))

section("I. Lineage and scope")
check("I rooted at Work 190", subprocess.run(
    ("git", "merge-base", "--is-ancestor", ROOT_COMMIT, "HEAD"), cwd=ROOT,
).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", ROOT_COMMIT).splitlines()))
check("I exact Work-191 scope", changed == EXPECTED_SCOPE, sorted(changed))
check("I Work report present", (ROOT / "work-191.md").is_file())

print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
