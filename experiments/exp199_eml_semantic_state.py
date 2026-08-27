#!/usr/bin/env python3
"""Experiment 199: Work-184 guarded EML semantic-state release gate."""

from __future__ import annotations

from dataclasses import replace
import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp199 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import eml_semantic_state as work  # noqa: E402
from apoly import semantic_state_core as core  # noqa: E402


ROOT_COMMIT = "c4e285e"
EXPECTED_SOURCE_HASH = "8641195b076936457a580c3e36129f80465d402913685bd16e0620f069e63cdc"
EXPECTED_SCOPE = {
    "apoly/eml_semantic_state.py",
    "experiments/exp199_eml_semantic_state.py",
    "work-184.md",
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
    return subprocess.run(
        ("git", *args), cwd=ROOT, check=True, capture_output=True, text=True,
    ).stdout.strip()


report = work.build_work184_eml_semantic_state_report()

section("A. Frozen EML surface")
source_hash = hashlib.sha256((ROOT / "apoly/eml_semantic_state.py").read_bytes()).hexdigest()
check("A source hash", source_hash == EXPECTED_SOURCE_HASH, source_hash)
check("A report verifies", work.verify_work184_eml_semantic_state_report(report))
check("A identifier exact", report.identifier == work.WORK184_IDENTIFIER)
check("A digest frozen", report.digest == work.EXPECTED_REPORT_DIGEST, report.digest)
check("A three narrow pins", len(report.source_pins) == 3)

section("B. Expanded functor")
expanded = report.expanded
check("B five ideal objects", expanded.object_count == 5)
check("B 35 partial valuations", expanded.valuation_count == 35)
check("B five cover maps", expanded.cover_count == 5)
check("B one local diamond", expanded.local_diamond_count == 1
      and expanded.local_failure_count == 0)
check("B fourteen interval maps", expanded.interval_count == 14
      and expanded.extension_failure_count == 0)
check("B thirty composition triples", expanded.composition_triple_count == 30
      and expanded.functor_failure_count == 0)
check("B two complete routes", expanded.route_count == 2)

section("C. Shared functor")
shared = report.shared
check("C three ideal objects", shared.object_count == 3)
check("C 21 partial valuations", shared.valuation_count == 21)
check("C two cover maps", shared.cover_count == 2)
check("C no concurrency diamond", shared.local_diamond_count == 0)
check("C six interval maps", shared.interval_count == 6
      and shared.extension_failure_count == 0)
check("C ten composition triples", shared.composition_triple_count == 10
      and shared.functor_failure_count == 0)
check("C one complete route", shared.route_count == 1)

section("D. Guards and evaluation")
guards = report.guards
check("D seven exact rational tokens", guards.input_tokens_exact == (
    (-2, 1), (-1, 1), (-1, 2), (0, 1), (1, 2), (1, 1), (2, 1),
))
check("D 49 partial updates", (guards.partial_update_checks,
      guards.partial_update_failures) == (49, 0))
check("D 49 positive guards", (guards.positive_guard_checks,
      guards.positive_guard_failures) == (49, 0))
check("D symbolic terminal agreement", (guards.symbolic_terminal_checks,
      guards.symbolic_terminal_failures) == (7, 0))
check("D numeric terminal agreement", (guards.numeric_terminal_checks,
      guards.numeric_terminal_failures, guards.maximum_numeric_difference)
      == (7, 0, "0.000e+00"))
check("D compiler evaluator agreement", (guards.compiler_evaluation_checks,
      guards.compiler_evaluation_failures) == (14, 0))
check("D undefined right inputs rejected", (guards.undefined_right_controls,
      guards.undefined_right_rejections) == (2, 2))
check("D overflow separate", guards.overflow_control_rejected)

section("E. Sharing classification")
sharing = report.sharing
check("E base profile", (sharing.source_ideal_count, sharing.target_ideal_count,
      sharing.base_fiber_sizes) == (5, 3, (1, 1, 3)))
check("E surjective noninjective", sharing.base_surjective and not sharing.base_injective)
check("E order preserving", (sharing.order_checks, sharing.order_failures) == (14, 0))
check("E not full", sharing.full_as_thin_functor is False)
check("E five components", sharing.component_count == 5)
check("E semantic components", (sharing.component_value_checks,
      sharing.component_value_failures, sharing.component_bijection_failures)
      == (35, 0, 0))
check("E natural transformation", (sharing.naturality_squares,
      sharing.naturality_failures) == (5, 0))
check("E route fold", (sharing.source_route_count, sharing.target_route_count,
      sharing.folded_route_count) == (2, 1, 1))
check("E one square collapses", sharing.collapsed_square_count == 1)
check("E total-state quotient", (sharing.total_state_source_count,
      sharing.total_state_target_count, sharing.total_state_image_count)
      == (35, 21, 21))
check("E classification exact", sharing.classification.startswith("natural semantic fold"))

section("F. Retained boundaries")
check("F controls all false", not any((
    report.controls.sharing_is_geometric_isomorphism,
    report.controls.sharing_preserves_boolean_cells,
    report.controls.branch_aware_semantics_transferred,
    report.controls.monodromy_transferred,
    report.controls.unsafe_domain_totalized,
    report.controls.event_occurrences_quotiented,
)))
check("F four theorem instances", len(report.theorem_instances) == 4)
check("F no universal target", report.universal_target_claimed is False)
check("F no global equational theory", report.global_elementary_equivalence_claimed is False)
check("F eight nonclaims", len(report.nonclaims) == 8)

section("G. Fresh constructive checks")
expanded_fixture = work.build_eml_fixture("expanded")
shared_fixture = work.build_eml_fixture("shared")
check("G expanded valid", core.diagram_valid(expanded_fixture.diagram))
check("G shared valid", core.diagram_valid(shared_fixture.diagram))
check("G expanded route independent", core.extension_failures(expanded_fixture.diagram) == ())
check("G shared functor laws", core.functor_law_failures(shared_fixture.diagram) == ())
check("G fold images exact", tuple(work.fold_ideal(ideal) for ideal in
      core.order_ideals(expanded_fixture.diagram.dependency))
      == ((), (0,), (0,), (0,), (0, 1)))

section("H. Mutation rejection")
for label, rejected in work.focused_attacks(report):
    attack(f"H rejects {label}", rejected)
attack("H corrupt seal rejected", not work.verify_work184_eml_semantic_state_report(
    replace(report, digest="0" * 64), check_files=False,
))

section("I. Lineage and scope")
check("I rooted at Work 183", subprocess.run(
    ("git", "merge-base", "--is-ancestor", ROOT_COMMIT, "HEAD"), cwd=ROOT,
).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", ROOT_COMMIT).splitlines()))
check("I exact Work-184 scope", changed == EXPECTED_SCOPE, sorted(changed))
check("I Work report present", (ROOT / "work-184.md").is_file())

print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
