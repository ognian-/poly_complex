#!/usr/bin/env python3
"""Experiment 253: Work-238 real lazy-candidate extraction gate."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp253 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import lazy_coherence_extraction as work  # noqa: E402


PARENT = "4d7cb0a"
SOURCE_HASH = "dbb11455ad04c0f96d4411792c1a0adb884a3594726c7a510c225dc9679a43c4"
SCOPE = {"apoly/lazy_coherence_extraction.py",
         "experiments/exp253_lazy_coherence_extraction.py", "work-238.md"}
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
q = {row.identifier: row for row in r.queries}
e = {(row.query, row.cost_algebra): row for row in r.extractions}
print("\nA. The old empty interface is inhabited\n--------------------------------------")
check("source hash", sha("apoly/lazy_coherence_extraction.py") == SOURCE_HASH)
check("identifier/digest", r.identifier == work.WORK238_IDENTIFIER
      and r.digest == work.EXPECTED_REPORT_DIGEST)
check("verifies", work.verify_work238_report(r))
check("five pins", len(r.source_pins) == 5 and r.source_pins_ok)
c = r.closure
check("old gap frozen, not replayed", c.prior_admissible_candidate_count == 0
      and not c.prior_query_replayed)
check("six current lazy Q candidates", c.current_lazy_Q_candidate_count == 6)
check("two full Q/H candidates", c.current_full_QH_candidate_count == 2)
check("all evidence verified", c.factor_bundle_verified and c.eml_bundle_verified
      and c.factor_proof_verified and c.geometry_verified)
check("trillion virtual", c.maximum_ambient_size == 10**12
      and c.total_ambient_iterations == 0)
check("gap closed", c.exact_gap_closed)

print("\nB. Type filtering\n-----------------")
check("factor Q admits three", len(q["factor-lazy-Q"].admitted_candidates) == 3)
check("factor provenance admits two", len(q["factor-lazy-provenance"].admitted_candidates) == 2)
check("factor full admits one", q["factor-full-coherence"].admitted_candidates
      == ("factor-full-lazy",))
check("EML Q admits three", len(q["eml-lazy-Q"].admitted_candidates) == 3)
check("EML provenance admits two", len(q["eml-lazy-provenance"].admitted_candidates) == 2)
check("EML full admits one", q["eml-full-coherence"].admitted_candidates
      == ("eml-branch-full-lazy",))
attack("families never cost-compared", all(not row.cross_family_cost_comparison
       for row in r.queries))
check("typing first", all(row.type_filter_precedes_cost for row in r.queries))

print("\nC. Declared costs choose depth\n-----------------------------")
check("factor opposite winners", e[("factor-lazy-Q", "compact-local")].winner
      == "factor-direct-lazy" and e[("factor-lazy-Q", "reuse-diagnostic")].winner
      == "factor-full-lazy")
check("EML opposite winners", e[("eml-lazy-Q", "compact-local")].winner
      == "eml-branch-direct-lazy" and e[("eml-lazy-Q", "reuse-diagnostic")].winner
      == "eml-branch-full-lazy")
check("full interface forces full bundles", e[("factor-full-coherence", "compact-local")].winner
      == "factor-full-lazy" and e[("eml-full-coherence", "compact-local")].winner
      == "eml-branch-full-lazy")
check("no infeasible query", r.infeasible_query_count == 0)
attack("costs not canonical or measured", all(not row.canonical_from_semantics
       and not row.measured_hardware_cost for row in r.costs))
attack("winners not intrinsic", all(not row.winner_intrinsic_to_semantics
       for row in r.extractions))

print("\nD. Scope attacks\n----------------")
ctrl = r.controls
attack("type failure not penalty", not ctrl.type_failure_replaced_by_penalty)
attack("geometry not proof", not ctrl.geometry_replaced_proof_type)
attack("no global winner", not ctrl.one_winner_frozen_globally)
attack("no performance claim", not ctrl.hardware_performance_claimed)
attack("scalar not complex", not ctrl.scalar_term_called_corrected_complex)
attack("direct not provenance-complete", not ctrl.direct_candidate_called_provenance_complete)
attack("pasted not H-complete", not ctrl.pasted_candidate_called_H_complete)
attack("no predecessor replay", not ctrl.predecessor_report_replayed)

print("\nE. Commit scope\n---------------")
check("parent Work237", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("eleven attacks", ATTACKS == 11, ATTACKS)
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACKS} attacks rejected")
if FAIL: raise SystemExit(1)
