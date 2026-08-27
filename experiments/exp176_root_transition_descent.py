#!/usr/bin/env python3
"""Experiment 176: Work-161 root-transition descent release gate."""

from __future__ import annotations

from dataclasses import replace
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

if len(sys.argv) != 1:
    raise SystemExit("exp176 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import root_transition_descent as work
from apoly import root_transition_descent_review as review


EXPECTED_HASHES = {
    "apoly/root_transition_descent.py":
        "1ee278266c9475ac1af60b24b47c048957f0aeba28ed873dce1c5f132c901f8b",
    "apoly/root_transition_descent_review.py":
        "55c17269a1552cacdc5481f39291dfc91dd00660cde1ee061ad9094eef42f82f",
    "env-lean/EnvLean/RootTransitionDescent.lean":
        "96d67e9e04704bfb912ff0fdd3719d3d2f8a3d9a02798150ac8708d86a210d01",
}
PASS = FAIL = ATTACK_PASS = 0


def section(title):
    print(f"\n{title}\n{'-' * len(title)}")


def check(label, condition, detail=""):
    global PASS, FAIL
    if condition is True:
        PASS += 1
        print(f"  [PASS] {label}")
    else:
        FAIL += 1
        print(f"  [FAIL] {label}: {detail}")


def attack(label, condition):
    global ATTACK_PASS
    check(label, condition)
    ATTACK_PASS += int(condition is True)


def file_sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


section("A. Frozen Work-161 cut")
for path, expected in EXPECTED_HASHES.items():
    actual = file_sha(path)
    check(f"A hash {path}", actual == expected, actual)
report = work.self_check()
check("A production verifies", work.verify_work161_root_transition_descent_report(report))
check("A identifier exact", report.identifier
      == "Coh_poly/work161-root-transition-descent/v1")
check("A digest frozen", report.digest == work.EXPECTED_REPORT_DIGEST
      == "3f7b67a38f0ec2e27589d2fe9fb8f3e154b22f7db601c7f43c4f323d1e24aac9")
check("A exact graph obstruction promoted", report.exact_graph_descent_obstruction_promoted)
check("A analytic theorem not overpromoted",
      not report.global_analytic_no_section_theorem_claimed)
check("A no sheaf invented", not report.sheaf_constructed)
check("A no arbitrary path theorem", not report.arbitrary_path_monodromy_theorem_claimed)


section("B. Local chart sections")
atlas = report.atlas
check("B two charts", atlas.chart_count == 2)
check("B two overlap components", atlas.overlap_component_count == 2)
check("B charts carry connectedness guard", atlas.chart_connectedness_guard == (True, True))
check("B two sections per chart", atlas.local_section_count_per_chart == (2, 2))
check("B four local records", atlas.total_local_sections == len(atlas.sections) == 4)
check("B sheets are 0/1 on each chart", tuple(row.sheet for row in atlas.sections)
      == (0, 1, 0, 1))
check("B eighteen total relation checks", sum(
      row.relation_checks for row in atlas.sections) == 18)
check("B no relation failure", sum(row.relation_failures for row in atlas.sections) == 0)
check("B every local section valid", atlas.every_local_section_valid
      and all(row.local_section for row in atlas.sections))
check("B discriminant excluded", atlas.discriminant_excluded)
check("B no local choice called global", not atlas.global_section_selected_locally)


section("C. Cech graph cocycle")
cocycle = report.cocycle
check("C deck coefficients F2", cocycle.coefficient_group == "F2/deck group")
check("C two vertices/two edges", (cocycle.vertex_count, cocycle.edge_count) == (2, 2))
check("C graph connected", cocycle.graph_connected)
check("C H1 dimension one", cocycle.graph_h1_dimension == 1)
check("C transition word 01", cocycle.edge_labels == (0, 1))
check("C source transitions match", all(cocycle.source_transition_matches))
check("C coboundaries exact", cocycle.coboundary_words == ((0, 0), (1, 1)))
check("C actual word not coboundary", not cocycle.is_coboundary)
check("C cohomology class one", cocycle.cohomology_class == 1)
check("C cycle word records two edges", len(cocycle.cycle_edge_word) == 2)
check("C holonomy one", cocycle.cycle_holonomy == 1 and cocycle.holonomy_nonzero)
check("C no triangle conditions", (cocycle.cocycle_condition_checks,
      cocycle.cocycle_condition_failures) == (0, 0))
check("C no comparison cell supplied", not cocycle.comparison_two_cell_supplied)


section("D. Complete descent census")
descent = report.descent
check("D four chart choices", descent.local_choice_count == len(descent.choices) == 4)
check("D choice table ordered", tuple(
      (row.minus_sheet, row.plus_sheet) for row in descent.choices)
      == ((0, 0), (0, 1), (1, 0), (1, 1)))
check("D two upper-compatible", descent.upper_compatible_count == 2)
check("D two lower-compatible", descent.lower_compatible_count == 2)
check("D no global-compatible", descent.globally_compatible_count == 0)
check("D each fails exactly one", descent.every_choice_fails_exactly_one_component
      and all(row.satisfied_component_count == 1 for row in descent.choices))
check("D classification recorded", descent.section_exists_iff_transition_labels_equal)
check("D no graph global section", not descent.global_graph_section_exists)
check("D no-section theorem promoted", descent.no_global_graph_section_theorem_promoted)
check("D deck action checks all choices", descent.deck_action_checks == 4)
check("D deck action no failure", descent.deck_action_failures == 0)
check("D aggregate graph count zero", report.graph_global_section_count == 0)
check("D one nontrivial class", report.nontrivial_cech_class_count == 1)


section("E. Four cocycle controls")
controls = report.cocycle_controls
check("E all words ordered", tuple(row.edge_labels for row in controls)
      == ((0, 0), (0, 1), (1, 0), (1, 1)))
check("E holonomies exact", tuple(row.holonomy for row in controls) == (0, 1, 1, 0))
check("E coboundaries exact", tuple(row.coboundary for row in controls)
      == (True, False, False, True))
check("E section counts exact", tuple(row.global_section_count for row in controls)
      == (2, 0, 0, 2))
check("E existence iff coboundary", all(row.section_exists == row.coboundary
                                         for row in controls))
check("E constant swap is harmless", controls[3].edge_labels == (1, 1)
      and controls[3].global_section_count == 2)


section("F. Continuity and finite-section controls")
continuity = report.continuity_control
check("F four componentwise variables", continuity.componentwise_chart_variable_count == 4)
check("F four componentwise solutions", continuity.componentwise_solution_count == 4)
check("F all four violate chart constancy",
      continuity.componentwise_solutions_violating_chart_constancy == 4)
check("F no connected-chart solution", continuity.connected_chart_solution_count == 0)
check("F relaxing labels changes type",
      continuity.allowing_componentwise_labels_changes_problem_type)
check("F discontinuous solutions not promoted",
      not continuity.componentwise_solutions_promoted_as_global_sections)
finite = report.finite_comparison
check("F finite map is 18 to 14", (finite.finite_erasure_source_count,
      finite.finite_erasure_interface_count) == (18, 14))
check("F finite section count 16", finite.finite_set_section_count == 16)
check("F graph local choices 4", finite.graph_chart_local_choice_count == 4)
check("F graph descent sections 0", finite.descent_compatible_graph_section_count == 0)
check("F finite sections not transition-screened",
      not finite.finite_sections_checked_for_transition_compatibility)
check("F finite sections do not imply descent", not finite.finite_set_section_implies_graph_section)
check("F three missing structures", len(finite.missing_structure) == 3)
check("F notions remain typed", not finite.section_notions_identified)


section("G. Independent reconstruction")
clean = review.build_clean_room_review()
combined = review.review_public_artifacts(clean)
check("G clean verifies", review.verify_clean_room_review(clean))
check("G clean did not import production", not clean.production_imported)
check("G clean digest frozen", clean.digest == review.EXPECTED_CLEAN_DIGEST)
check("G combined verifies", review.verify_work161_independent_review(combined))
check("G 24 public comparisons", len(combined.public.rows) == 24
      and all(value for _label, value in combined.public.rows))
check("G 10 production attacks", len(combined.public.production_attacks) == 10
      and all(combined.public.production_attacks))
check("G public digest frozen", combined.public.digest == review.EXPECTED_PUBLIC_DIGEST)
check("G combined digest frozen", combined.digest == review.EXPECTED_COMBINED_DIGEST)


section("H. Formal compilation")
lean_path = ROOT / "env-lean/EnvLean/RootTransitionDescent.lean"
source = lean_path.read_text()
escape = re.compile(r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
                    re.MULTILINE)
check("H no proof escape", not escape.search(source))
check("H all anchors present", all(name.rsplit(".", 1)[-1] in source
                                     for name in report.formal_declarations))
lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
with tempfile.TemporaryDirectory(prefix="work161-lean-") as temporary:
    temporary_path = Path(temporary)
    output = temporary_path / "EnvLean/RootTransitionDescent.olean"
    output.parent.mkdir(parents=True, exist_ok=True)
    environment = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(item) for item in (
            temporary_path, ROOT / "env-lean/.lake/build/lib/lean",
            lean_root / "lib/lean", *package_paths))}
    command = [str(loader), "--library-path", ":".join((
        str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
        str(lean_root / "lib/lean"))), str(lean_bin / "lean"),
        "-DwarningAsError=true", "-o", str(output), str(lean_path)]
    compiled = subprocess.run(command, cwd=ROOT, env=environment, text=True,
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    check("H Lean compiles", compiled.returncode == 0 and output.is_file(), compiled.stdout)


section("I. Mutation rejection")
for index, rejected in enumerate(work.focused_attacks(report), 1):
    attack(f"I production rejects attack {index}", rejected)
for label, rejected in review.focused_attacks(combined):
    attack(f"I review rejects {label}", rejected)
attack("I corrupt seal rejected", not work.verify_work161_root_transition_descent_report(
    replace(report, digest="0" * 64), replay_sources=False))


section("J. Surface and summary")
surface = (ROOT / "work-161.md").read_text()
check("J local sections present", "## 2. Local sections" in surface)
check("J cocycle present", "## 3. Transition cocycle" in surface)
check("J descent census present", "## 4. Complete descent census" in surface)
check("J finite distinction present", "## 6. Finite sections versus descent sections" in surface)
check("J nonclaims retained", "## 9. Retained nonclaims" in surface)
check("J 17 attacks rejected", ATTACK_PASS == 17, ATTACK_PASS)
check("J no earlier failure", FAIL == 0, FAIL)

print(f"\nRESULT: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
