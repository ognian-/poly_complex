#!/usr/bin/env python3
"""Experiment 254: Work-239 cross-carrier integration gate."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp254 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import cross_carrier_fiber_descent as work  # noqa: E402


PARENT = "291fc0f"
SOURCE_HASH = "4b7ac680dd1ce14b1c9f94bcee0e0bc11743a06d2c843b17c66bc483100e4a27"
SCOPE = {"apoly/cross_carrier_fiber_descent.py",
         "experiments/exp254_cross_carrier_fiber_descent.py", "work-239.md"}
PASS = FAIL = ATTACKS = 0


def check(label, condition, detail=""):
    global PASS, FAIL
    if condition is True:
        PASS += 1; print("  [PASS] " + label)
    else:
        FAIL += 1; print("  [FAIL] " + label + ": " + str(detail))


def attack(label, condition):
    global ATTACKS
    check(label, condition); ATTACKS += condition is True


def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def git(*args):
    result = subprocess.run(("git", *args), cwd=ROOT, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.stdout.strip() if result.returncode == 0 else ""


r = work.self_check()
print("\nA. Two independent realizations\n-------------------------------")
check("source hash", sha("apoly/cross_carrier_fiber_descent.py") == SOURCE_HASH)
check("identifier/digest", r.identifier == work.WORK239_IDENTIFIER
      and r.digest == work.EXPECTED_REPORT_DIGEST)
check("verifies", work.verify_work239_report(r))
check("seven current pins", len(r.source_pins) == 7 and r.source_pins_ok)
check("two carriers", tuple(row.semantic_family for row in r.carrier_interchanges)
      == ("factor-resolution", "eml-branch"))
check("different ranks and constructions", r.intersection.distinct_chain_rank_profiles
      and len(set(r.intersection.independent_local_constructions)) == 2)
check("cross-carrier recurrence", r.intersection.recurrence_is_cross_carrier)

print("\nB. Coefficient/pasting interchange\n----------------------------------")
for row in r.carrier_interchanges:
    check(row.semantic_family + " rectangular", row.rectangular_first_noninvertible
          and (row.upper_coefficient_rank, row.intermediate_coefficient_rank,
               row.lower_coefficient_rank) == (1, 2, 1))
    check(row.semantic_family + " exact lifts", row.first_lift_exact
          and row.second_lift_exact and row.lifted_paste_exact
          and row.direct_composite_exact)
    check(row.semantic_family + " paste commutes", row.coefficient_paste_interchange_exact)
    check(row.semantic_family + " fiber composes", row.fiber_comparison_composes_strictly
          and row.pasted_fiber_map_exact and row.direct_fiber_map_exact)

print("\nC. Secondary H survives coefficient change\n------------------------------------------")
for row in r.secondary_interchanges:
    check(row.semantic_family + " nonzero H/Q/fiber", any(row.secondary_H_ranks)
          and any(row.direct_minus_paste_Q_ranks)
          and any(row.direct_minus_paste_fiber_ranks))
    check(row.semantic_family + " secondary commutes", row.coefficient_secondary_interchange_exact)
    check(row.semantic_family + " N_Q tensor formula", row.coefficient_fiber_block_formula_exact)
    check(row.semantic_family + " fiber H exact", row.lifted_fiber_homotopy_exact)
    attack(row.semantic_family + " H cannot be erased",
           not row.direct_and_pasted_equal_without_H)

print("\nD. Closed sparse descent commutes\n--------------------------------")
for row in r.closed_descents:
    check(row.semantic_family + " trillion virtual", row.ambient_size == 10**12
          and row.ambient_iterations == 0)
    check(row.semantic_family + " base meet/join", row.base_intersection_exact
          and row.base_union_exact)
    check(row.semantic_family + " coefficient meet/join", row.coefficient_intersection_exact
          and row.coefficient_union_exact)
    check(row.semantic_family + " both orders", row.restriction_then_coefficient_exact
          and row.coefficient_then_restriction_exact)
    check(row.semantic_family + " unique compatible union", row.compatible_union_unique)
    attack(row.semantic_family + " conflicting overlap rejected",
           row.conflicting_overlap_rejected)

print("\nE. Semantic boundaries remain visible\n-------------------------------------")
i = r.intersection
check("factor ETP boundary", i.factor_has_ETP_proof_boundary)
check("EML branch/domain boundary", i.eml_has_branch_domain_boundary)
attack("one-sided deck rejected", i.branch_one_sided_deck_rejected)
attack("discriminant excluded", i.branch_discriminant_excluded)
attack("factor thickening not canonical", i.factor_thickening_not_called_canonical)
attack("rank skip not ontology", i.eml_rank_skip_not_called_ontology)
attack("carriers not identified", not i.carriers_identified_semantically)
attack("not inferred from one carrier", not i.common_law_inferred_from_one_carrier)

print("\nF. Campaign scope attacks\n-------------------------")
c = r.controls
attack("no literal kernel claim", not c.literal_kernel_naturality_claimed)
attack("no semantic inference", not c.semantic_meaning_inferred_from_chain_data)
attack("four observations not generic", not c.four_observations_called_generic_descent)
attack("rectangular map not equivalence", not c.rectangular_map_called_equivalence)
attack("direct/paste not strict", not c.direct_and_pasted_called_strictly_equal)
attack("H not inferred", not c.H_inferred_from_Q)
attack("conflict not resolved", not c.conflict_silently_resolved)
attack("ambient not materialized", not c.ambient_family_materialized)
attack("geometry not proof", not c.metric_geometry_used_as_proof)
attack("no performance claim", not c.hardware_performance_claimed)
attack("no predecessor replay", not c.predecessor_experiments_replayed)
attack("theorem awaits tournament", not c.theorem_claimed and not r.theorem_promoted)

print("\nG. Commit scope\n---------------")
check("parent Work238", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("twenty-two attacks", ATTACKS == 22, ATTACKS)
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACKS} attacks rejected")
if FAIL: raise SystemExit(1)
