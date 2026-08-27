#!/usr/bin/env python3
"""Experiment 200: Work-185 semantic-state morphism release gate."""

from __future__ import annotations

from dataclasses import replace
import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp200 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import eml_semantic_state as emlstate  # noqa: E402
from apoly import factor_semantic_state as factor  # noqa: E402
from apoly import semantic_state_morphisms as work  # noqa: E402


ROOT_COMMIT = "d236256"
EXPECTED_SOURCE_HASH = "4b69f2e263236dc47df7b6689fd4a47c30d54a2df94d6721ebc7b3099cd95a99"
EXPECTED_SCOPE = {
    "apoly/semantic_state_morphisms.py",
    "experiments/exp200_semantic_state_morphisms.py",
    "work-185.md",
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


report = work.build_work185_semantic_state_morphisms_report()

section("A. Frozen morphism surface")
source_hash = hashlib.sha256((ROOT / "apoly/semantic_state_morphisms.py").read_bytes()).hexdigest()
check("A source hash", source_hash == EXPECTED_SOURCE_HASH, source_hash)
check("A report verifies", work.verify_work185_semantic_state_morphisms_report(report))
check("A identifier exact", report.identifier == work.WORK185_IDENTIFIER)
check("A digest frozen", report.digest == work.EXPECTED_REPORT_DIGEST, report.digest)
check("A four narrow pins", len(report.source_pins) == 4)

section("B. Generic composition calculus")
generic = report.generic
check("B three identities", (generic.identity_morphisms,
      generic.identity_failures) == (3, 0))
check("B six nontrivial composites", (generic.nontrivial_composites,
      generic.composite_naturality_failures) == (6, 0))
check("B identity laws", (generic.identity_law_checks,
      generic.identity_law_failures) == (2, 0))
check("B associativity", (generic.associativity_component_checks,
      generic.associativity_failures) == (16, 0))

section("C. Factor composition")
factor_row = report.factor
check("C all translation pairs", factor_row.translation_vector_pairs == 6561)
check("C translation values", (factor_row.translation_value_checks,
      factor_row.translation_composition_failures) == (531441, 0))
check("C all reindex pairs", factor_row.reindex_permutation_pairs == 576)
check("C reindex values", (factor_row.reindex_value_checks,
      factor_row.reindex_composition_failures) == (46656, 0))
check("C semidirect interchange", (factor_row.translation_reindex_interchange_checks,
      factor_row.translation_reindex_interchange_failures) == (157464, 0))
check("C typed representative", (factor_row.representative_component_checks,
      factor_row.representative_component_failures) == (16, 0))

section("D. EML composition")
eml_row = report.eml
check("D swap naturality", (eml_row.swap_naturality_squares,
      eml_row.swap_failures) == (5, 0))
check("D swap involution", (eml_row.swap_involution_component_checks,
      eml_row.swap_involution_failures) == (5, 0))
check("D sharing absorbs swap", (eml_row.sharing_after_swap_component_checks,
      eml_row.sharing_after_swap_failures) == (5, 0))
check("D sharing identity", (eml_row.sharing_identity_checks,
      eml_row.sharing_identity_failures) == (1, 0))

section("E. Cross-sector stable restrictions")
restriction = report.restrictions
check("E factor levels", restriction.factor_restriction_levels == (0, 1, 2))
check("E factor state counts", restriction.factor_state_counts == (256, 128, 64))
check("E factor stable", restriction.factor_instability_count == 0)
check("E factor naturality", restriction.factor_naturality_squares == 64)
check("E factor nested composition", (restriction.factor_composition_checks,
      restriction.factor_composition_failures) == (16, 0))
check("E EML levels", restriction.eml_restriction_levels == (7, 5, 3))
check("E EML state counts", restriction.eml_state_counts == (35, 25, 15))
check("E EML stable", restriction.eml_instability_count == 0)
check("E EML naturality", restriction.eml_naturality_squares == 10)
check("E EML nested composition", (restriction.eml_composition_checks,
      restriction.eml_composition_failures) == (5, 0))
check("E identical shared hypothesis", "update-stable" in restriction.shared_hypothesis)

section("F. Typed boundaries")
check("F two boundary probes", len(report.typed_boundaries) == 2)
check("F base maps present", all(row.base_map_present for row in report.typed_boundaries))
check("F semantic components absent", all(
    not row.semantic_components_present for row in report.typed_boundaries
))
check("F neither admitted", all(not row.admitted_to_calculus
                                for row in report.typed_boundaries))
check("F reopening witnesses named", all(row.missing_witness
                                          for row in report.typed_boundaries))

section("G. Overstrong controls")
controls = report.controls
check("G fixed-anchor control", controls.fixed_anchor_translation_bad_vectors == 80
      and not controls.fixed_anchor_morphism_admitted)
check("G two sharing sections", controls.eml_base_section_choices == 2)
check("G no two-sided sharing inverse", not controls.eml_two_sided_inverse_exists)
check("G terminal agreement insufficient", not controls.terminal_agreement_implies_morphism)
check("G guard erasure rejected", not controls.guard_erasure_admitted)
check("G shared law cross-sector", "both factor and guarded EML sectors"
      in report.promoted_shared_law)
check("G no universal target", report.universal_target_claimed is False)
check("G not all pinned maps admitted", report.all_pinned_maps_admitted is False)

section("H. Fresh morphism checks")
factor_diagram = factor.build_factor_diagram(identifier="work185/gate/factor")
factor_identity = work.identity_morphism(factor_diagram)
check("H factor identity valid", work.verify_diagram_morphism(
    factor_diagram, factor_diagram, factor_identity,
))
expanded = emlstate.build_eml_fixture("expanded")
shared = emlstate.build_eml_fixture("shared")
swap = work.eml_swap_morphism(expanded)
sharing = work.eml_sharing_morphism(expanded, shared)
check("H EML swap valid", work.verify_diagram_morphism(
    expanded.diagram, expanded.diagram, swap,
))
check("H EML sharing valid", work.verify_diagram_morphism(
    expanded.diagram, shared.diagram, sharing,
))
composite = work.compose_morphisms(
    expanded.diagram, expanded.diagram, shared.diagram, swap, sharing,
    identifier="work185/gate/share-swap",
)
check("H composite valid", work.verify_diagram_morphism(
    expanded.diagram, shared.diagram, composite,
))

section("I. Mutation rejection")
for label, rejected in work.focused_attacks(report):
    attack(f"I rejects {label}", rejected)
attack("I corrupt seal rejected", not work.verify_work185_semantic_state_morphisms_report(
    replace(report, digest="0" * 64), check_files=False,
))

section("J. Lineage and scope")
check("J rooted at Work 184", subprocess.run(
    ("git", "merge-base", "--is-ancestor", ROOT_COMMIT, "HEAD"), cwd=ROOT,
).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", ROOT_COMMIT).splitlines()))
check("J exact Work-185 scope", changed == EXPECTED_SCOPE, sorted(changed))
check("J Work report present", (ROOT / "work-185.md").is_file())

print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
