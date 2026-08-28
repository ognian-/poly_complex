#!/usr/bin/env python3
"""Experiment 256: Work-241 theorem gate."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp256 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import coherent_fibered_descent_theorem as work  # noqa: E402


PARENT = "f44abcc"
SOURCE_HASH = "d797151c1187c8edc9dcff8b8e94bd89f027b8fd25f59296c3c8f11eb0ad3347"
SCOPE = {"apoly/coherent_fibered_descent_theorem.py",
         "experiments/exp256_coherent_fibered_descent_theorem.py", "work-241.md"}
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
print("\nA. Selected theorem and scope\n-----------------------------")
check("source hash", sha("apoly/coherent_fibered_descent_theorem.py") == SOURCE_HASH)
check("identifier/digest", r.identifier == work.WORK241_IDENTIFIER
      and r.digest == work.EXPECTED_REPORT_DIGEST)
check("verifies", work.verify_work241_report(r))
check("eleven source pins", len(r.source_pins) == 11 and r.source_pins_ok)
check("immutable Theory/Ledger13", r.immutable_pins_ok)
check("tournament selection", r.tournament[2:] == (work.THEOREM_IDENTIFIER, 32))
check("eight generic plus two bounded", r.generic_clause_count == 8
      and r.bounded_carrier_count == 2)
attack("no semantic fields inferred", not r.theorem.semantic_fields_inferred)
attack("no equivalence claimed", not r.theorem.equivalence_claimed)
attack("no generic semantic descent", not r.theorem.generic_semantic_descent_claimed)

print("\nB. Homotopy-fiber theorem\n-------------------------")
f = r.fiber
check("degree -1 retained", f.degree_minus_one_retained and -1 in f.degrees)
check("fiber complexes exact", f.source_fiber_exact and f.target_fiber_exact)
check("forced N_Q exact", f.corrected_map_exact and not any(f.corrected_residual_ranks))
attack("missing Q fails", any(f.missing_residual_ranks))
attack("wrong Q sign fails", any(f.wrong_sign_residual_ranks))
attack("literal kernel still fails", not f.literal_kernel_transport)
check("fiber coordinate repairs witness", f.corrected_kernel_witness_is_fiber_cycle
      and not f.missing_kernel_witness_is_fiber_cycle)
attack("fiber not renamed kernel", not f.fiber_called_literal_kernel)

print("\nC. Pasting and secondary coherence\n---------------------------------")
p = r.pasting
check("three strict compositions", p.composition_checks == 3
      and p.composition_failures == 0)
check("associativity", p.associativity_exact)
check("two secondary comparisons", p.secondary_checks == 2
      and p.secondary_failures == 0 and p.secondary_H_nonzero)
attack("direct/paste not strict", not p.direct_equals_paste_without_H)
attack("H not inferred", not p.H_inferred_from_Q)

print("\nD. Coefficients and sparse support\n---------------------------------")
c = r.coefficient
check("three coefficient shapes", c.tested_shapes == ((2, 1), (2, 1), (3, 2))
      and c.lift_failures == 0)
check("zero and rectangular admitted", c.zero_map_allowed and c.rectangular_map_allowed)
attack("invertibility unnecessary", not c.invertibility_required)
check("pasting commutes twice", c.paste_fixture_count == 2
      and c.paste_failures == c.fiber_composition_failures == 0)
check("H commutes twice", c.secondary_fixture_count == 2
      and c.secondary_failures == 0)
attack("wrong tensor order rejected", not c.wrong_order_has_required_shape)
s = r.sparse
check("unique sparse union", s.base_intersection_exact and s.unique_compatible_union)
check("restriction/coefficient interchange", s.restriction_coefficient_interchange_exact
      and s.coefficient_union_exact)
attack("conflicting support rejected", s.conflicting_overlap_rejected)
attack("no converse under zero map", not s.converse_after_nonfaithful_coefficient_claimed)
attack("support not semantics", not s.semantic_compatibility_inferred)

print("\nE. Two bounded carriers\n----------------------")
check("factor and EML independent", tuple(row.semantic_family for row in r.carrier_corollaries)
      == ("factor-resolution", "eml-branch"))
for row in r.carrier_corollaries:
    check(row.semantic_family + " trillion virtual", row.ambient_size == 10**12
          and row.ambient_iterations == 0)
    check(row.semantic_family + " four observations", row.observation_count == 4)
    check(row.semantic_family + " Q/H exact", row.nonzero_Q_everywhere
          and row.nonzero_H_everywhere and row.fiber_H_exact_everywhere)
    check(row.semantic_family + " interchange", row.coefficient_paste_exact
          and row.coefficient_H_exact)
    check(row.semantic_family + " descent", row.closed_restriction_exact
          and row.compatible_gluing_exact)
    attack(row.semantic_family + " meanings not inferred", not row.meanings_inferred)
    attack(row.semantic_family + " not generic", not row.generic_carrier_descent_claimed)

print("\nF. Failed formulations remain\n-----------------------------")
check("seven failures", len(r.failed_formulations) == 7)
for row in r.failed_formulations:
    attack(row.identifier + " rejected", row.rejected
           and bool(row.failed_datum) and bool(row.reopening_datum))
check("first failed expansion", r.first_failed_expansion == "generic-semantic-descent")
check("four adjacent consequences", len(r.admitted_consequences) == 4)
attack("consequences separately admitted", all(not row.inferred_from_generic_spine
       for row in r.admitted_consequences))

print("\nG. Scope controls\n-----------------")
ctrl = r.controls
attack("no tournament replay", not ctrl.tournament_replayed)
attack("no predecessor replay", not ctrl.predecessor_experiments_replayed)
attack("degree -1 not dropped", not ctrl.degree_minus_one_dropped)
attack("Q sign unchanged", not ctrl.Q_sign_changed)
attack("kernel not claimed", not ctrl.literal_kernel_claimed)
attack("map not equivalence", not ctrl.chain_map_called_equivalence)
attack("coefficient not equivalence", not ctrl.coefficient_transport_called_equivalence)
attack("branch discriminant excluded", not ctrl.branch_discriminant_admitted)
attack("one-sided deck excluded", not ctrl.one_sided_deck_admitted)
attack("formal filler not history", not ctrl.formal_filler_called_history)
attack("metrics not semantic", not ctrl.metric_semantics_inferred)
attack("cost not canonical", not ctrl.cost_canonicalized)
attack("ontology not frozen", not ctrl.carrier_ontology_frozen)
attack("Theory13 unchanged", not ctrl.theory13_mutated)
attack("Ledger13 unchanged", not ctrl.ledger13_mutated)

print("\nH. Commit scope\n---------------")
check("parent Work240", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("forty-one attacks", ATTACKS == 41, ATTACKS)
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACKS} attacks rejected")
if FAIL: raise SystemExit(1)
