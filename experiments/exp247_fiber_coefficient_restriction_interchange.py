#!/usr/bin/env python3
"""Experiment 247: Work-232 coefficient/restriction interchange gate."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp247 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import fiber_coefficient_restriction_interchange as work  # noqa: E402


PARENT = "16c52f1"
SOURCE_HASH = "5176d6fc84cde711689359a4b33f4f6a812308d81cfce20c7b5fbc85742cd5cc"
SCOPE = {"apoly/fiber_coefficient_restriction_interchange.py",
         "experiments/exp247_fiber_coefficient_restriction_interchange.py",
         "work-232.md"}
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
print("\nA. Rectangular coefficients and fibers\n--------------------------------------")
check("source hash", sha("apoly/fiber_coefficient_restriction_interchange.py") == SOURCE_HASH)
check("identifier/digest", r.identifier == work.WORK232_IDENTIFIER
      and r.digest == work.EXPECTED_REPORT_DIGEST)
check("verifies", work.verify_work232_report(r))
check("four pins", len(r.source_pins) == 4 and r.source_pins_ok)
c = r.coefficient
check("rectangular map", c.coefficient_shape == (2, 1)
      and c.coefficient_entries == ((1,), (1,)))
check("lifted square/fiber", c.lifted_square_exact and c.lifted_fiber_exact)
check("block tensor identity", c.block_tensor_formula_exact)
check("composition identity", c.direct_composite_exact)
attack("no invertibility", not c.coefficient_invertible and not c.invertibility_required)
attack("wrong tensor order", not c.wrong_order_has_required_shape)

print("\nB. Restriction and compatible union\n-----------------------------------")
d = r.restriction
check("trillion ambient is virtual", d.ambient_size == 10**12
      and d.ambient_iterations == 0)
check("closed overlap geometry", (d.left_blocks, d.right_blocks,
      d.intersection_blocks, d.union_blocks) == ((0, 1), (1, 2), (1,), (0, 1, 2)))
check("both interchange orders", d.restriction_then_coefficient_exact
      and d.coefficient_then_restriction_exact)
check("overlap and union", d.overlap_exact and d.union_exact)
check("unique compatible union", d.compatible_union_unique)
attack("conflicting overlap", d.conflicting_overlap_rejected)
attack("not generic descent", not d.generic_descent_claimed)

print("\nC. Meaning and strength controls\n--------------------------------")
for name, value in vars(r.controls).items() if hasattr(r.controls, "__dict__") else ():
    if name != "digest": attack(name, not value)
# slots have no __dict__; spell out the six evidence-bearing fields.
attack("not equivalence", not r.controls.coefficient_change_called_equivalence)
attack("not semantics", not r.controls.sparse_support_called_semantics)
attack("no branch/factor inference", not r.controls.branch_or_factor_meaning_inferred)
attack("no silent conflict", not r.controls.conflict_silently_resolved)
attack("no ambient enumeration", not r.controls.ambient_enumerated)
check("no promotion yet", not r.theorem_claimed)

print("\nD. Commit scope\n---------------")
check("parent Work231", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("nine attacks", ATTACKS == 9, ATTACKS)
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACKS} attacks rejected")
if FAIL: raise SystemExit(1)
