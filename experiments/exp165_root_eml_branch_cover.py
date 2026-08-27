#!/usr/bin/env python3
"""Experiment 165: Work-150 root/EML branch-cover release gate."""

from __future__ import annotations

from dataclasses import replace
import hashlib
import os
from pathlib import Path
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp165 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]

try:
    import sage.all  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP165_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP165_REEXEC"] = "1"
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    os.execve(
        loader,
        (str(loader), "--library-path", ":".join((
            str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
            str(scientific_root / "lib"),
        )), str(python), str(Path(__file__).resolve())),
        environment,
    )

sys.path.insert(0, str(ROOT))

from apoly import root_eml_branch_cover as work  # noqa: E402
from apoly import root_eml_branch_cover_review as review  # noqa: E402


EXPECTED_HASHES = {
    "apoly/root_eml_branch_cover.py":
        "a250546aed5dc6e47965ec0fe377e039d786d5b658c3d07acfe61670fff66fca",
    "apoly/root_eml_branch_cover_review.py":
        "b6812cc39bd0d42d1b3514cb1bff5b9c2d25dd756084cca6e7a87829f944d15e",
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


section("A. Frozen Work-150 cut")

for relative, expected in EXPECTED_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", actual == expected, actual)
report = work.self_check(replay_sources=True)
check("A production report verifies",
      work.verify_work150_root_eml_branch_cover_report(report))
check("A identifier is exact", report.identifier
      == "Coh_poly/work150-root-eml-branch-cover/v1")
check("A report digest is frozen", report.digest
      == work.EXPECTED_REPORT_DIGEST
      == "0610f42701a7e10f8820d260b942389325fc2605769a82c516726835a1e01f15")
check("A proportional source pins replay",
      all(file_sha(row.path) == row.sha256 for row in report.source_pins))
check("A external paper is orientation only",
      report.external_reference == "arXiv:2603.21852v2")


section("B. Algebraic relation and cover")

cover = report.cover
check("B relation is y squared equals x", cover.relation == "R={(x,y): y^2=x}")
check("B relation-to-cover map is explicit", cover.relation_to_cover_map == "alpha(x,y)=y")
check("B cover-to-relation map is explicit", cover.cover_to_relation_map == "beta(y)=(y^2,y)")
check("B deck map is explicit", cover.deck_map == "tau(y)=-y")
check("B deck is involutive", cover.deck_involutive_on_samples)
check("B deck is free away from zero", cover.deck_free_on_nonzero_samples)
check("B projection is deck invariant", cover.projection_invariant_under_deck)
check("B inverse census is exact",
      (cover.relation_cover_inverse_checks,
       cover.relation_cover_inverse_failures) == (36, 0))
check("B no global section is selected", not cover.global_section_selected)


section("C. Named patches and overlap transport")

check("C patch sample census is exact",
      tuple(len(row.samples) for row in report.patches) == (5, 4))
check("C both logarithm branches are named",
      all(row.logarithm_branch_named for row in report.patches))
check("C both patches trivialize two sheets",
      all(row.two_sheet_trivialization for row in report.patches))
check("C neither patch is called global",
      all(not row.global_domain_claimed for row in report.patches))
check("C every released root squares correctly",
      all(sample.branch_zero_squares_to_base
          and sample.branch_one_squares_to_base
          for patch in report.patches for sample in patch.samples))
check("C every released pair has distinct sheets",
      all(sample.branches_distinct
          for patch in report.patches for sample in patch.samples))
check("C upper transition is identity", (
      report.transitions[0].overlap_component,
      report.transitions[0].sheet_shift_mod2,
      report.transitions[0].transition_matches,
      ) == ("upper-half-plane", 0, True))
check("C lower transition is deck swap", (
      report.transitions[1].overlap_component,
      report.transitions[1].sheet_shift_mod2,
      report.transitions[1].transition_matches,
      ) == ("lower-half-plane", 1, True))
check("C two typed patch spans are explicit", len(report.patch_maps) == 2
      and all(row.relation_values_checked and row.two_sheet_bijection_checked
              and row.local_eml_macro_checked for row in report.patch_maps))
check("C no direct global relation-to-EML map is invented",
      all(not row.direct_relation_to_eml_global_map_claimed
          for row in report.patch_maps))


section("D. First jets and discriminant")

check("D eighteen sheet jets are released", len(report.jets) == 18)
check("D implicit and macro jets agree", all(row.jets_equal for row in report.jets))
check("D relation derivative is nonzero off zero",
      all(row.relation_derivative_nonzero for row in report.jets))
check("D deck transport negates jets",
      all(row.deck_jet_negates for row in report.jets))
discriminant = report.discriminant
check("D zero lies on the algebraic relation", discriminant.relation_holds)
check("D derivative vanishes at zero", discriminant.derivative_vanishes)
check("D cover excludes zero", discriminant.cover_excludes_point)
check("D logarithm and jet formulas exclude zero",
      discriminant.logarithm_macro_undefined
      and discriminant.jet_formula_undefined)
check("D ramification is detected without etale claim",
      discriminant.ramification_detected
      and not discriminant.etale_cover_claimed_at_discriminant)


section("E. Finite loop pilot")

loop = report.loop_pilot
check("E projection follows the base loop", loop.projection_matches_base)
check("E base loop closes", loop.base_loop_closed)
check("E one lifted turn reaches deck partner", loop.lift_endpoint_is_deck_swap)
check("E two lifted turns close", loop.two_turn_lift_closes)
check("E pilot detects finite monodromy", loop.pilot_monodromy_detected)
check("E no global monodromy theorem is claimed",
      not loop.global_monodromy_theorem_claimed)
check("E no global no-section theorem is claimed",
      not loop.global_no_section_theorem_claimed)
check("E no sheaf is constructed", not loop.sheaf_constructed)


section("F. Local strict-real EML macro")

macro = report.safe_real_macro
check("F source macro is explicit",
      macro.source_expression == "exp(inv(1+1)*log(x))")
check("F local domain is positive real", macro.domain == "x>0"
      and macro.certified_positive_domain)
check("F compiler certificate is frozen", macro.compiler_certificate_digest
      == "2b697ed61a67298b7517f9c28ca998d9ac709d975a9b54a6666dc053aade6bf1")
check("F target tree is frozen", macro.target_eml_digest
      == "090cf8df7ed06ae88b8883e78e67b61a9894546cae36818cdff83cee9f704735")
check("F pure-EML cost is exact", (
      macro.eml_gates, macro.rpn_tokens, macro.tree_depth,
      macro.hash_consed_roots, macro.simplified_guards,
      ) == (202388, 404777, 99, 194, 2))
check("F symbolic evaluator square commutes",
      macro.domains_exactly_equal and macro.values_exactly_equal)
check("F analytic root samples pass",
      all(passed for _value, _expected, passed
          in macro.analytic_positive_sample_checks))
check("F diagnostic evaluator overflow is exposed",
      macro.compiled_target_positive_statuses == ("numeric-overflow",) * 3
      and macro.compiled_target_negative_status == "numeric-overflow")
check("F no complex compiler is claimed",
      not macro.complex_branch_compiler_constructed)
check("F external lengths are scoped as orientation",
      (macro.paper_compiler_rpn_length,
       macro.paper_direct_search_rpn_length) == (139, 43)
      and "orientation only" in macro.paper_reference_role)


section("G. Independent reconstruction")

clean = review.build_clean_room_review()
combined = review.review_public_artifacts(clean)
check("G clean reconstruction verifies", review.verify_clean_room_review(clean))
check("G clean phase did not import production", not clean.production_imported)
check("G clean digest is frozen", clean.digest
      == review.EXPECTED_CLEAN_DIGEST
      == "c0ebb4f74f912ac4e6e66bde18eb267a18c27fab480565e39180ac30a134c897")
check("G clean cover census matches", (
      clean.patch_sizes, clean.square_checks, clean.square_failures,
      clean.cover_inverse_checks, clean.cover_inverse_failures,
      ) == ((5, 4), 18, 0, 36, 0))
check("G clean deck checks all pass", (
      clean.deck_involution_checks, clean.deck_free_checks,
      clean.projection_invariance_checks,
      ) == (18, 18, 18))
check("G clean jets all pass",
      clean.jet_equality_checks == clean.deck_jet_negation_checks == 18)
check("G clean compiler cost matches",
      clean.compiler_cost == (202388, 404777, 99, 194, 2))
check("G combined review verifies",
      review.verify_root_eml_branch_cover_review(combined))
check("G all twenty public comparisons pass",
      len(combined.public.comparison_rows) == 20
      and all(value for _name, value in combined.public.comparison_rows))
check("G public digest is frozen", combined.public.digest
      == review.EXPECTED_PUBLIC_COMPARISON_DIGEST
      == "216aa17a8f4ead2c48d71ef063d23f76ec86b3ee5d966074a58e7cad86057446")
check("G combined digest is frozen", combined.digest
      == review.EXPECTED_COMBINED_DIGEST
      == "154aa5b04354cfa4fb2e74a40390c2e382685c2c856a17f60a610035573b428e")
check("G independent full self-check succeeds", bool(review.self_check()))


section("H. Focused attacks")

for label, result in work.focused_attacks(report):
    attack(f"H production rejects: {label}", result)
for label, result in review.focused_attacks(clean):
    attack(f"H reviewer rejects: {label}", result)

bad_map = work._seal(replace(
    report.patch_maps[0], direct_relation_to_eml_global_map_claimed=True,
    digest="",
))
bad_report = work._seal(replace(
    report, patch_maps=(bad_map, report.patch_maps[1]), digest="",
))
attack("H gate rejects promoted global map",
       not work.verify_work150_root_eml_branch_cover_report(
           bad_report, replay_sources=False, require_frozen_digest=False,
       ))


section("I. Scope discipline")

check("I common branch cover is constructed", report.common_branch_cover_constructed)
check("I named patch span is constructed", report.named_patch_span_constructed)
check("I five claims are promoted", len(report.promoted_claims) == 5)
check("I six nonclaims are retained", len(report.retained_nonclaims) == 6)
check("I every focused attack was rejected", ATTACK_PASS == 19, ATTACK_PASS)

print(f"\nSummary: {PASS} passed, {FAIL} failed; "
      f"{ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
