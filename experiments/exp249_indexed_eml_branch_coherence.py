#!/usr/bin/env python3
"""Experiment 249: Work-234 indexed EML/branch coherence gate."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp249 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import indexed_eml_branch_coherence as work  # noqa: E402


PARENT = "59fb85c"
SOURCE_HASH = "58b56bfe6bd36069de5d849437ab97c21e87d81d9c2b6c371124a255116a83cf"
SCOPE = {"apoly/indexed_eml_branch_coherence.py",
         "experiments/exp249_indexed_eml_branch_coherence.py", "work-234.md"}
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
print("\nA. Independent EML/branch Q/H carrier\n--------------------------------------")
check("source hash", sha("apoly/indexed_eml_branch_coherence.py") == SOURCE_HASH)
check("identifier/digest", r.identifier == work.WORK234_IDENTIFIER
      and r.digest == work.EXPECTED_REPORT_DIGEST)
check("verifies", work.verify_work234_report(r))
check("four pins", len(r.source_pins) == 4 and r.source_pins_ok)
check("trillion ambient", r.ambient_size == 10**12)
for row in r.records:
    check("steps exact " + str(row.blocks), row.first_exact and row.deck_step_exact)
    check("direct/pasted exact " + str(row.blocks), row.pasted_exact and row.direct_exact)
    check("Q/H nonzero " + str(row.blocks), any(row.first_Q_ranks)
          and any(row.deck_Q_ranks) and any(row.H_ranks)
          and any(row.direct_minus_paste_ranks))
    check("fiber H exact " + str(row.blocks), row.pasted_fiber_exact
          and row.direct_fiber_exact and row.fiber_H_exact)
    check("lazy " + str(row.blocks), row.ambient_iterations == 0)

print("\nB. Branch and domain evidence\n-----------------------------")
b = r.branch
check("EML operator", b.operator == "E(x,y)=exp(x)-Log(y)")
check("two-sheet deck", b.sheet_module_rank == 2 and b.deck_involution)
check("cocycle", b.two_transition_cocycle)
check("simultaneous deck", b.simultaneous_deck_intertwines_Q
      and not any(b.simultaneous_deck_Q_residual_ranks))
attack("one-sided deck", not b.one_sided_deck_intertwines_Q
       and any(b.one_sided_deck_Q_residual_ranks))
check("values and derivatives see sheets", b.sheet_values_distinct
      and b.sheet_derivatives_distinct)
attack("discriminant excluded", not b.discriminant_admitted
       and b.discriminant == "y=0")
check("real/complex domains separate", "y>0" in b.positive_real_guard
      and "C^times" in b.complex_domain)

print("\nC. Interacting overlap\n----------------------")
d = r.descent
check("eight roles", len(d.roles) == 8)
check("intersection/union exact", d.intersection_failures == 0
      and d.union_failures == 0)
check("genuine shared interfaces", d.shared_interface_count > 0
      and d.shared_transition_count > 0)
check("Q/H/guards/provenance glue", d.Q_glues and d.H_glues
      and d.guards_glue and d.provenance_glues)
attack("disjoint renaming loses interaction", not d.disjoint_renaming_preserves_interaction)
check("bounded", d.maximum_materialized_rank_total < 400
      and d.ambient_iterations == 0)

print("\nD. Scope attacks\n----------------")
c = r.controls
attack("factor module not imported", not c.factor_bundle_imported)
attack("factor geometry not reused", not c.factor_geometry_reused)
attack("branch not inferred", not c.branch_data_inferred_from_chain_Q)
attack("no discriminant crossing", not c.discriminant_crossed)
attack("no one-sided admission", not c.one_sided_deck_accepted)
attack("guard retained", not c.positivity_guard_erased)
attack("no global continuation", not c.global_analytic_continuation_claimed)
attack("no generic descent", not c.generic_descent_claimed)
attack("no EML completeness claim", not c.EML_completeness_claimed)
attack("rank skip not ontology", not c.rank_skip_declared_ontology)
check("not promoted", not r.theorem_claimed)

print("\nE. Commit scope\n---------------")
check("parent Work233", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("thirteen attacks", ATTACKS == 13)
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACKS} attacks rejected")
if FAIL: raise SystemExit(1)
