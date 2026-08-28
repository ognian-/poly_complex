#!/usr/bin/env python3
"""Experiment 270: Work-255 intrinsic cellular higher descent theorem."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp270 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import intrinsic_cellular_higher_descent_theorem as work  # noqa: E402


PARENT = "93c35dc"
SOURCE_HASH = "416dca1271c83d1861769b6debebccd1f492b1a24d007e142e958c45303a71c8"
SCOPE = {
    "apoly/intrinsic_cellular_higher_descent_theorem.py",
    "experiments/exp270_intrinsic_cellular_higher_descent_theorem.py",
    "work-255.md",
}
PASS = FAIL = 0


def check(label, condition, detail=""):
    global PASS, FAIL
    if condition is True:
        PASS += 1; print("  [PASS] " + label)
    else:
        FAIL += 1; print("  [FAIL] " + label + ": " + str(detail))


def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def git(*args):
    result = subprocess.run(("git", *args), cwd=ROOT, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.stdout.strip() if result.returncode == 0 else ""


r = work.self_check(); t, a, o, c = r.theorem, r.algebraic, r.obstruction, r.coefficient_lazy
print("\nA. Promotion boundary\n---------------------")
check("source hash", sha("apoly/intrinsic_cellular_higher_descent_theorem.py") == SOURCE_HASH)
check("report digest", r.digest == work.EXPECTED_REPORT_DIGEST)
check("verifies", work.verify_work255_report(r))
check("35-point tournament winner", r.tournament_pin
      == ("Coh_poly/work254-intrinsic-higher-descent-tournament/v1",
          "909b09cd43e879a29ca6344d24e57d7a9ef7f927e1da569043ccd360a2f96e0c",
          "bounded-intrinsic-cellular-higher-descent", 35))
check("source pins", r.source_pins_ok and len(r.source_pins) == 11)
check("Theory/Ledger 14 immutable", r.immutable_pins_ok)
check("theorem shape", (t.generic_clause_count, t.cellular_clause_count,
      t.bounded_corollary_count) == (5, 5, 4))
check("no semantic inflation", not t.semantic_fields_inferred
      and not t.automatic_filler_claimed and not t.generic_semantic_descent_claimed)
check("no reflection/ontology", not t.coefficient_reflection_claimed
      and not t.object_per_dimension_ontology_claimed)

print("\nB. Algebraic and intrinsic proof\n-------------------------------")
check("three squares", a.child_squares_exact and a.pasted_square_exact
      and a.direct_square_exact)
check("pasted/direct Q", a.paste_q0 == (1, 1, 0)
      and a.direct_q0 == (0, 0, 1))
check("native H equation", a.direct_minus_paste_q0 == a.d_h0
      == (-1, -1, 1) and a.h_coefficient == -1)
check("cone theorem", a.cone_maps_exact and a.cone_homotopy_exact)
check("fiber theorem", a.fiber_maps_exact and a.fiber_composition_exact
      and a.fiber_homotopy_exact)
check("H intrinsic and nonzero", a.h_nonzero and a.h_from_supplied_face)
check("no face no H", not a.missing_face_has_h)
check("wrong sign rejected", a.wrong_sign_rejected
      and a.wrong_sign_residual == (-2, -2, 2))
check("generic proof not example", a.generic_spine_inherited_from_work241
      and not a.example_used_as_general_proof)

print("\nC. Obstruction, coefficients, and laziness\n------------------------------------------")
check("obstruction groups", (o.missing_face_group, o.primitive_face_group,
      o.doubled_face_group) == ("Z", "0", "Z/2"))
check("fillable cases", not o.missing_cycle_fillable
      and o.primitive_cycle_fillable and not o.doubled_single_cycle_fillable
      and o.doubled_double_cycle_fillable)
check("formal/semantic split", not o.anonymous_formal_filler_semantically_admitted)
check("three rectangular shapes", c.rectangular_shapes == ((3, 2), (1, 2), (1, 1)))
check("transport and composition", c.all_transport_equations_exact
      and c.coefficient_composition_exact)
check("nonfaithful no reflection", c.nonfaithful_source_class_nonzero
      and c.nonfaithful_target_class_zero and not c.arbitrary_reflection)
check("trillion lazy carrier", c.ambient_size == 10**12
      and c.virtual_cell_count == 7 * 10**12 and c.ambient_iterations == 0)
check("closed lazy operations", c.restriction_exact and c.intersection_exact
      and c.compatible_union_exact and c.conflict_rejected)
check("Q/H provenance", c.q_h_provenance_retained)

print("\nD. Bounded reach and controls\n----------------------------")
check("four bounded corollaries", tuple(x.identifier for x in r.corollaries)
      == ("three-carrier-recurrence", "hdag-joint-history",
          "dynamic-geometry", "triple-aware-extraction"))
check("corollaries not inferred", all(not x.inferred_from_generic_spine
      for x in r.corollaries))
check("ten failures retained", len(r.failed_formulations) == 10
      and all(x.rejected and x.reopening_datum for x in r.failed_formulations))
check("controls all false", not any(work.asdict(r.controls).values()))
check("32 attacks", r.attack_count == 32 and r.attack_failures == 0)
check("six discoveries", len(r.discoveries) == 6)

print("\nE. Commit scope\n---------------")
check("parent Work254", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed")
if FAIL:
    raise SystemExit(1)
