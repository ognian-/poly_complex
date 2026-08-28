#!/usr/bin/env python3
"""Experiment 246: Work-231 homotopy-fiber transport gate."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp246 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import homotopy_fiber_transport as work  # noqa: E402


PARENT = "5683ab1"
SOURCE_HASH = "3e393c8870b85412a2296051a2f26e3b947368fd7f1e2e8221cb15439192459c"
SCOPE = {"apoly/homotopy_fiber_transport.py",
         "experiments/exp246_homotopy_fiber_transport.py", "work-231.md"}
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
print("\nA. Forced fiber map\n-------------------")
check("source hash", sha("apoly/homotopy_fiber_transport.py") == SOURCE_HASH)
check("identifier", r.identifier == work.WORK231_IDENTIFIER)
check("digest", r.digest == work.EXPECTED_REPORT_DIGEST)
check("verifies", work.verify_work231_report(r))
check("pins", len(r.source_pins) == 2 and r.source_pins_ok)
check("degree -1 retained", r.sign.retained_degree_minus_one)
check("fiber convention", r.sign.fiber_differential.startswith("Fib(F)_n"))
check("forced -Q", r.sign.forced_map == "N_Q=[[R,0],[-Q,S]]")
check("corrected chain law", r.sign.corrected_chain_map
      and not any(r.sign.corrected_residual_ranks))
attack("missing Q", any(r.sign.missing_residual_ranks))
attack("wrong sign", any(r.sign.wrong_sign_residual_ranks))

print("\nB. The failed kernel witness becomes a fiber cycle\n--------------------------------------------------")
k = r.kernel_repair
check("source kernel witness", k.source_kernel_witness == (1,))
attack("literal kernel transport still fails", not k.literal_kernel_transport
       and k.literal_G_R_image == (1,))
check("corrected image", k.corrected_fiber_image == (1, -1))
check("corrected image cycle", k.corrected_image_is_cycle
      and k.target_fiber_boundary == (0,))
attack("missing correction not cycle", not k.missing_image_is_cycle
       and k.missing_image_boundary == (-1,))
check("lower coordinate explains repair", "nullhomotopy" in k.lower_coordinate_role)

print("\nC. Separation attacks\n---------------------")
c = r.controls
attack("not literal kernel", not c.homotopy_fiber_called_literal_kernel)
attack("projection not called kernel", not c.fiber_cycle_projection_called_kernel_element)
attack("chain map not equivalence", not c.chain_map_called_equivalence)
attack("degree -1 not dropped", not c.degree_minus_one_dropped)
attack("Q not inferred", not c.Q_inferred_from_endpoints)
attack("meaning not inferred", not c.semantic_meaning_inferred)
check("strict specialization", c.strict_Q_zero_block_diagonal)
attack("malformed Q", c.malformed_correction_rejected)
check("not promoted yet", not r.theorem_claimed)

print("\nD. Commit scope\n---------------")
check("parent Work230", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("eleven attacks", ATTACKS == 11)
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACKS} attacks rejected")
if FAIL:
    raise SystemExit(1)
