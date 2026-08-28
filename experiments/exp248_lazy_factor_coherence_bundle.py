#!/usr/bin/env python3
"""Experiment 248: Work-233 lazy factor Q/H bundle gate."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp248 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import lazy_factor_coherence_bundle as work  # noqa: E402


PARENT = "980daae"
SOURCE_HASH = "69eb1d6e1e2f09999dc81fb7b3c6e5c310fd0afa607174d9379b723ff44e103c"
SCOPE = {"apoly/lazy_factor_coherence_bundle.py",
         "experiments/exp248_lazy_factor_coherence_bundle.py", "work-233.md"}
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
print("\nA. Actual lazy Q/H bundles\n--------------------------")
check("source hash", sha("apoly/lazy_factor_coherence_bundle.py") == SOURCE_HASH)
check("identifier/digest", r.identifier == work.WORK233_IDENTIFIER
      and r.digest == work.EXPECTED_REPORT_DIGEST)
check("verifies", work.verify_work233_report(r))
check("three pins", len(r.source_pins) == 3 and r.source_pins_ok)
check("trillion ambient", r.ambient_size == 10**12)
check("four closed observations", tuple(row.blocks for row in r.records)
      == ((0, 1), (1, 2), (1,), (0, 1, 2)))
for row in r.records:
    check("steps exact " + str(row.blocks), row.first_exact and row.second_exact)
    check("direct/pasted exact " + str(row.blocks), row.pasted_exact and row.direct_exact)
    check("Q nonzero " + str(row.blocks), any(row.first_Q_ranks)
          and any(row.second_Q_ranks) and any(row.direct_minus_paste_ranks))
    check("H nonzero " + str(row.blocks), any(row.H_ranks))
    check("fiber H identity " + str(row.blocks), row.pasted_fiber_exact
          and row.direct_fiber_exact and row.fiber_homotopy_exact)
    check("no ambient scan " + str(row.blocks), row.ambient_iterations == 0)

print("\nB. Q, H, and provenance glue\n-----------------------------")
d = r.descent
check("four support roles", set(d.support_roles)
      == {"H", "child-provenance", "graph-Q", "pasted-Q"})
check("intersection", d.role_intersection_failures == 0)
check("union", d.role_union_failures == 0)
check("H glues", d.H_glues_exactly)
check("child provenance glues", d.child_provenance_glues_exactly)
check("original graph Q glues", d.graph_Q_glues_exactly)
check("bounded materialization", d.maximum_requested_blocks == 3
      and d.maximum_materialized_rank_total < 200 and d.ambient_iterations == 0)

print("\nC. Necessity and scope attacks\n------------------------------")
c = r.controls
attack("unthickened has no H target", c.unthickened_chain_length == 2
       and c.unthickened_degree_two_target_rank == 0
       and not c.nonzero_H_possible_without_thickening)
attack("H not inferred", not c.H_inferred_from_Q)
attack("no factor completeness", not c.factor_completeness_claimed)
attack("no generic descent", not c.generic_indexed_descent_claimed)
attack("thickening not unique", not c.coherence_thickening_called_unique)
attack("ambient not materialized", not c.ambient_materialized)
attack("not promoted", not r.theorem_claimed)

print("\nD. Commit scope\n---------------")
check("parent Work232", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("seven attacks", ATTACKS == 7)
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACKS} attacks rejected")
if FAIL: raise SystemExit(1)
