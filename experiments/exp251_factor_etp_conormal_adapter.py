#!/usr/bin/env python3
"""Experiment 251: Work-236 factor ETP/conormal adapter gate."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp251 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import factor_etp_conormal_adapter as work  # noqa: E402


PARENT = "2c119b3"
SOURCE_HASH = "bd03a2ebcbe8fda6a356dfd58b2d99467950a6f0f0e4c180a0ec7dc24d033bcb"
SCOPE = {"apoly/factor_etp_conormal_adapter.py",
         "experiments/exp251_factor_etp_conormal_adapter.py", "work-236.md"}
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
print("\nA. Missing factor adapter supplied\n----------------------------------")
check("source hash", sha("apoly/factor_etp_conormal_adapter.py") == SOURCE_HASH)
check("identifier/digest", r.identifier == work.WORK236_IDENTIFIER
      and r.digest == work.EXPECTED_REPORT_DIGEST)
check("verifies", work.verify_work236_report(r))
check("four pins", len(r.source_pins) == 4 and r.source_pins_ok)
a = r.adapter
check("factor-specific signature", a.identifier == "factor-incidence-to-dg-boundary/v1")
check("literal route pair", a.route_source_exact and a.route_target_exact
      and a.route_matrix_digests_exact)
check("three occurrence support", len(a.correction_support) == 3)
check("orientation and boundary", a.boundary_orientation == (-1, 1)
      and a.homotopy_boundary_exact)
check("declared constructor", a.constructor_declared)
attack("not native magma adapter", not a.native_magma_term_adapter)
check("base proof cell valid", r.transport.base_cell_valid)

print("\nB. Proof transport along COPY diagonal\n--------------------------------------")
t = r.transport
check("diagonal coefficient", t.coefficient_map == ((1,), (1,)))
check("Q and routes tensor", t.correction_tensor_exact
      and t.left_route_tensor_exact and t.right_route_tensor_exact)
check("child provenance", t.refined_child_digests == (t.base_cell_digest,))
check("orientation preserved", t.boundary_orientation_preserved)
check("cone and fiber", t.corrected_cone_exact and t.corrected_fiber_exact)
check("factor admission changed", not t.factor_proof_admitted_before
      and t.factor_proof_admitted_now)

print("\nC. Anti-diagonal relative proof class\n-------------------------------------")
c = r.relative
check("relative cokernel Z", c.matrix_rank == 1
      and c.relative_cokernel_free_rank == 1
      and c.smith_nonzero == (1,) and not c.relative_cokernel_torsion)
check("anti kills diagonal", c.anti_annihilates_diagonal)
check("proof and defect invisible", not any(c.anti_projection_Q_ranks)
      and not any(c.anti_projection_defect_ranks))
attack("anti direction not filled", not c.proof_cell_detects_anti_direction)
check("swap odd", c.swap_sends_anti_to_negative)
check("index-two lattice", c.diagonal_anti_determinant == -2
      and c.diagonal_plus_anti_index == 2)
attack("anti vector not primitive quotient generator",
       not c.anti_vector_is_primitive_quotient_generator)
attack("no symmetric integral complement", not c.swap_invariant_integral_complement_exists)
check("three reopeners", len(c.reopening_data) == 3)

print("\nD. Inventory and scope attacks\n------------------------------")
i = r.inventory
check("factor hole closed", i.previously_unfilled_count == 2
      and i.now_unfilled_count == 1 and i.factor_hole_closed)
attack("native triangle remains", not i.native_triangle_hole_closed)
attack("conormal relative hole remains", i.refined_relative_hole_count == 1
       and not i.conormal_relative_hole_closed)
ctrl = r.controls
attack("not inferred from Q", not ctrl.factor_cell_inferred_from_Q_alone)
attack("EML adapter not reused", not ctrl.EML_adapter_reused_as_factor_adapter)
attack("prime not constructor", not ctrl.coordinate_prime_called_proof_constructor)
attack("anti not erased", not ctrl.anti_direction_erased)
attack("half not integral", not ctrl.rational_half_admitted_over_ZZ)
attack("no factor completeness", not ctrl.factorization_completeness_claimed)
attack("no global ETP equivalence", not ctrl.global_ETP_equivalence_claimed)
check("not promoted", not r.theorem_claimed)

print("\nE. Commit scope\n---------------")
check("parent Work235", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("thirteen attacks", ATTACKS == 13, ATTACKS)
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACKS} attacks rejected")
if FAIL: raise SystemExit(1)
