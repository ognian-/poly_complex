#!/usr/bin/env python3
"""Experiment 243: Work-228 theorem gate."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp243 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import coherent_decorated_base_change_theorem as work  # noqa: E402


PARENT = "84789ff"
SOURCE_HASH = "e589fd125ebbadba55c258b5733c2a4c5b3185564da7006efae4643ac1a64f95"
SCOPE = {
    "apoly/coherent_decorated_base_change_theorem.py",
    "experiments/exp243_coherent_decorated_base_change_theorem.py",
    "work-228.md",
}
THEORY12 = "9db35fa5e4930a03286c7f799ff136ec2465838601b23d584803559e6088ae92"
LEDGER12 = "ced7052131bbd44a4f24b03cacc1075d491e922770e9b003e0554e34566f6e4a"
PASS = FAIL = ATTACK_PASS = 0


def section(label): print("\n" + label + "\n" + "-" * len(label))
def check(label, condition, detail=""):
    global PASS, FAIL
    if condition is True:
        PASS += 1; print("  [PASS] " + label)
    else:
        FAIL += 1; print("  [FAIL] " + label + ": " + str(detail))
def attack(label, condition):
    global ATTACK_PASS
    check(label, condition); ATTACK_PASS += condition is True
def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
def git(*args):
    result = subprocess.run(("git", *args), cwd=ROOT, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.stdout.strip() if result.returncode == 0 else ""


report = work.self_check()
admission = {row.identifier: row for row in report.admissions}

section("A. Selected and frozen theorem")
check("A source hash", sha("apoly/coherent_decorated_base_change_theorem.py") == SOURCE_HASH)
check("A identifier", report.identifier == work.WORK228_IDENTIFIER)
check("A verifies", work.verify_work228_report(report))
check("A digest", report.digest == work.EXPECTED_REPORT_DIGEST)
check("A ten pins", len(report.source_pins) == 10 and report.source_pins_ok)
for path, expected in report.source_pins:
    check("A pin " + path, sha(path) == expected)
check("A tournament selection", report.tournament_selection
      == report.theorem.identifier == "coherent-decorated-base-change")
check("A six generic one bounded", (report.theorem.generic_chain_clause_count,
      report.theorem.bounded_schema_clause_count) == (6, 1))
check("A no semantic fields inferred", report.theorem.semantic_fields_inferred == ())

section("B. Corrected cone and equivalence boundary")
c = report.cone
check("B homotopy square", c.homotopy_square)
check("B forced -Q", c.forced_upper_right_block == "-Q")
check("B corrected cone", c.corrected_cone_chain_map)
check("B strict Q0", c.strict_specialization)
check("B explicit inverse", c.inverse_formula
      == "[[S^-1,S^-1 Q R^-1],[0,R^-1]]")
check("B inverse exact", c.inverse_checks == 6 and c.inverse_failures == 0)
check("B missing Q fails", any(c.missing_Q_residual_ranks))
check("B wrong sign fails", any(c.wrong_sign_residual_ranks))
check("B comparison not equivalence", c.weak_comparison_chain_map
      and not c.weak_comparison_isomorphism)
check("B kernel boundary", not c.literal_kernel_map_exists_on_nonstrict_fixture
      and "need not send ker(F)" in c.kernel_failure)

section("C. Composition and secondary coherence")
p = report.composition
check("C formula", p.formula == "Q_21=Q_2 R_1+S_2 Q_1")
check("C composite exact", p.composite_square_exact)
check("C cone composition", p.cone_composition_exact)
check("C associative", p.associativity_exact)
check("C secondary formula", p.direct_minus_paste_formula
      == "Q_direct-Q_paste=dH-Hd")
check("C secondary cycle", p.secondary_cycle_closed)
check("C cone H sign", p.cone_homotopy_formula == "L_H=[[0,-H],[0,0]]")
check("C cone H exact", p.cone_homotopy_exact)
check("C filler not inferred", not p.obstructed_cycle_has_filler)

section("D. Rectangular coefficient base change")
k = report.coefficient
check("D arbitrary integral map", k.arbitrary_integral_map_allowed)
check("D not invertibility", not k.invertibility_required)
check("D rectangular witness", k.rectangular_test_shape == (2, 1)
      and k.conormal_map == ((1,), (1,)))
check("D square exact", k.rectangular_square_exact)
check("D coefficient composition", k.coefficient_composition_exact)
check("D cone composition", k.cone_composition_exact)
check("D order typed", k.wrong_order_type_rejected)
check("D branch instance", k.branch_lift_is_generic_instance)
check("D conormal instance", k.conormal_lift_is_generic_instance)

section("E. Sparse indexed corollary")
i = report.indexed
check("E trillion ambient", i.ambient_size == 10**12)
check("E overlap geometry", (i.left_blocks, i.right_blocks,
      i.intersection_blocks, i.union_blocks) == ((0, 1), (1, 2), (1,), (0, 1, 2)))
check("E eight basis roles", i.basis_role_checks == 8 and i.basis_role_failures == 0)
check("E nine map roles", i.map_role_checks == 9 and i.map_role_failures == 0)
check("E Q glues", i.correction_glues_exactly)
check("E unique union", i.unique_sparse_gluing)
check("E conflict rejected", i.conflict_rejected)
check("E four corrected squares", i.corrected_square_count == 4)
check("E bounded", i.maximum_materialized_basis_cells == 80
      and i.ambient_iterations == 0)
check("E no generic descent", not i.generic_descent_claimed)

section("F. Separate decoration admission")
check("F seven admissions", len(admission) == 7)
for name in ("factor", "guarded-eml", "branch", "etp", "hdag-work2",
             "indexed", "extraction"):
    check("F positive " + name, admission[name].positive)
    check("F not inferred " + name, not admission[name].extra_meaning_inferred)
check("F factor boundary", "no ETP adapter" in admission["factor"].exact_boundary)
check("F branch boundary", "discriminant" in admission["branch"].exact_boundary)
check("F ETP boundary", "do not create" in admission["etp"].exact_boundary)
check("F HDAG boundary", "not a quasi-isomorphism" in admission["hdag-work2"].exact_boundary)
check("F indexed boundary", "not generic descent" in admission["indexed"].exact_boundary)
check("F extraction boundary", "infeasible" in admission["extraction"].exact_boundary)

section("G. Failed larger formulation and scope")
failed = report.failed_formulation
check("G universal rejected", failed.rejected)
check("G five failed data", len(failed.failed_data) == 5)
check("G first failure", failed.first_failed_datum
      == "the lazy-indexed-correction extraction query has no admissible candidate")
check("G reopening retained", len(failed.reopening_data) == 5)
for label, rejected in work.focused_attacks(report):
    attack("G rejects " + label, rejected)
check("G eighteen attacks", ATTACK_PASS == 18)
check("G theorem counts", (report.generic_clause_count,
      report.independent_positive_sector_count, report.admitted_decoration_count,
      report.indexed_schema_count) == (6, 2, 7, 1))
check("G five discoveries", len(report.discoveries) == 5)
check("G eleven nonclaims", len(report.nonclaims) == 11)

section("H. Exact scope")
check("H parent Work227", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("H exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("H Theory12 immutable", sha("theory-12.md") == THEORY12)
check("H Ledger12 immutable", sha("theorem-ledger-12.json") == LEDGER12)
check("H no failures", FAIL == 0, FAIL)

print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL: raise SystemExit(1)
