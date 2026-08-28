#!/usr/bin/env python3
"""Experiment 284: Work-269 promoted tetrahedral-coherence theorem."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp284 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import native_tetrahedral_coherence_theorem as work  # noqa: E402


PARENT = "05406e2"
SOURCE_HASH = "028f14e763d07c252d16237e44f71c47c5eb9b58a960c9600c6d3f73c1a9897a"
SCOPE = {
    "apoly/native_tetrahedral_coherence_theorem.py",
    "experiments/exp284_native_tetrahedral_coherence_theorem.py",
    "work-269.md",
}
PASS = FAIL = 0


def check(label, condition, detail=""):
    global PASS, FAIL
    if condition is True:
        PASS += 1; print("  [PASS] " + label)
    else:
        FAIL += 1; print("  [FAIL] " + label + ": " + str(detail))


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def git(*args):
    result = subprocess.run(("git", *args), cwd=ROOT, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.stdout.strip() if result.returncode == 0 else ""


r = work.self_check(); g, c, o, t = r.graded, r.cellular, r.obstruction_coefficients, r.taylor
s, a, p = r.semantics, r.operations, r.promotion
print("\nA. Publication boundary\n-----------------------")
check("source hash", sha("apoly/native_tetrahedral_coherence_theorem.py") == SOURCE_HASH)
check("identifier/digest", r.identifier == work.WORK269_IDENTIFIER
      and r.digest == work.EXPECTED_REPORT_DIGEST)
check("named theorem", r.theorem_name == work.THEOREM_NAME)
check("report verifies", work.verify_work269_report(r))
check("eleven source pins", len(r.source_pins) == 11 and r.source_pins_ok)
check("eleven report pins", tuple(x for x, _ in r.report_pins) == tuple(range(258, 269)))
check("immutable predecessor", len(r.immutable_pins) == 2 and r.immutable_pins_ok)

print("\nB. Generic graded and cellular theorem\n--------------------------------------")
check("three formulas", (g.q_formula, g.h_formula, g.k_formula)
      == ("delta(Q)=dQ+Qd", "delta(H)=dH-Hd", "delta(K)=dK+Kd"))
check("symbolic cancellation", g.symbolic_cancellation_checks == 3
      and g.symbolic_cancellation_failures == 0)
check("fixture delta squared", g.fixture_delta_squared_checks == 3
      and g.fixture_delta_squared_failures == 0)
check("wrong parities rejected", g.every_wrong_parity_rejected
      and all(any(row) for row in g.wrong_parity_residual_ranks))
check("tetrahedral ranks", c.chain_ranks == (4, 6, 4, 1)
      and c.boundary_ranks == (3, 3, 1))
check("boundary squared", c.boundary_squared_zero)
check("four native H", c.face_count == 4 and c.every_h_native_and_exact)
check("native K", c.h_shell == c.d_k == (1, -1, 1, -1)
      and c.k_coordinate == -1 and c.k_native_nonzero_exact)
check("wrong K rejected", c.wrong_k_residual == (2, -2, 2, -2))
check("shell/fill homology", c.shell_h2_rank == 1
      and c.filled_homology_ranks == (1, 0, 0, 0))
check("four semantic degrees", tuple(x for x, _ in c.object_per_dimension) == (0, 1, 2, 3))

print("\nC. Obstruction and coefficients\n-------------------------------")
check("genuine fourfold model", o.cover_counts == (4, 6, 4, 1)
      and o.fourfold_core_present)
check("multiplicity groups", o.h2_groups == ("Z", "0", "Z/2", "Z/3", "Z/5"))
check("primitive shell", o.primitive_shell)
check("torsion probes", o.mod2_doubled_h2_h3 == (1, 1)
      and o.mod3_doubled_h2_h3 == (0, 0))
check("rectangular preservation", o.rectangular_preservation_checks == 6
      and o.rectangular_preservation_failures == 0)
check("nonreflection witness", o.killed_kernel_vector == (0, 1)
      and o.source_obstruction_nonzero and o.projected_obstruction_zero
      and not o.arbitrary_reflection)

print("\nD. Taylor recurrence\n--------------------")
check("Taylor ranks", t.augmented_ranks == (1, 4, 6, 4, 1))
check("Taylor exactness", t.square_zero_checks == 3 and t.square_zero_failures == 0)
check("weighted volume", t.weighted_volume == ("-x3", "x2", "-x1", "x0")
      and t.native_factor_faces and t.native_factor_volume)
check("unweighted rejected", t.unweighted_residual_nonzero_count > 0)
check("specialization preservation", t.specialization_comparisons == 3
      and t.specialization_failures == 0 and t.specialization_preserves)
check("specialization nonreflection", not t.specialization_reflects
      and t.killed_polynomial == "x0 - x1")

print("\nE. Bounded corollaries and promotion\n------------------------------------")
check("ETP bounded", not s.etp_generic_completeness)
check("EML obstruction", not s.eml_nonzero_native_h and not s.eml_nonzero_native_k
      and len(s.eml_reopening_paths) == 3)
check("HDAG supplied/nonreflective", s.hdag_native_k_when_supplied
      and not s.hdag_reflected_by_forgetful_map)
check("origins not identified", not s.semantic_origins_identified)
check("lazy scale", a.virtual_family_size == 15 * 10**12
      and a.stored_schema_count == 4 and a.ambient_iterations == 0)
check("metric nonclassification", not a.exact_boundary_geometry_classifies_k)
check("schedule typing", a.schedule_interchange_legal and not a.phase_reversal_legal)
check("cube and extraction", a.rewrite_cube_counts == (8, 12, 6, 1)
      and a.extraction_typing_before_cost and a.admitted_k_eligible == ("admitted-k",))
check("promotion score", p.promoted and p.score == p.maximum == 42)
check("ten exclusions", len(p.excluded_formulations) == 10)
check("all controls false", not any(getattr(r.controls, name)
      for name in r.controls.__dataclass_fields__ if name != "digest"))

print("\nF. Commit scope\n---------------")
check("parent Work268", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed")
if FAIL:
    raise SystemExit(1)
