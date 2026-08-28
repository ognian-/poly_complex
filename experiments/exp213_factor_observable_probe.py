#!/usr/bin/env python3
"""Experiment 213: Work-198 factor-observable release gate."""
from __future__ import annotations
from dataclasses import asdict
import hashlib
from pathlib import Path
import subprocess
import sys

if len(sys.argv) != 1: raise SystemExit("exp213 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT))
from apoly import factor_observable_probe as work  # noqa: E402

PARENT = "57a8d25eb0482c81ce5ff0b4c91ae53316648eef"
SOURCE_HASH = "cb1c409fae4b1335b44fa7aca98af95da421aadfd5af903680d7181b28267c62"
SCOPE = {"apoly/factor_observable_probe.py",
         "experiments/exp213_factor_observable_probe.py", "work-198.md"}
PASS = FAIL = ATTACK_PASS = 0

def section(x): print("\n" + x + "\n" + "-" * len(x))
def check(x, c, d=""):
    global PASS, FAIL
    if c is True: PASS += 1; print("  [PASS] " + x)
    else: FAIL += 1; print("  [FAIL] " + x + ": " + str(d))
def attack(x, c):
    global ATTACK_PASS
    check(x, c); ATTACK_PASS += c is True
def git(*args):
    p = subprocess.run(("git", *args), cwd=ROOT, text=True,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return p.stdout.strip() if p.returncode == 0 else ""

r = work.build_work198_factor_observable_probe_report()
section("A. Frozen factor cut")
h = hashlib.sha256((ROOT / "apoly/factor_observable_probe.py").read_bytes()).hexdigest()
check("A source hash", h == SOURCE_HASH, h)
check("A identifier", r.identifier == work.WORK198_IDENTIFIER)
check("A report verifies", work.verify_work198_factor_observable_probe_report(r))
check("A digest", r.digest == work.EXPECTED_REPORT_DIGEST)
check("A four pins", len(r.source_pins) == 4)
for path, expected in r.source_pins:
    check("A pin " + path, hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == expected)

section("B. Polynomial observables")
check("B six polynomials", len(r.polynomials) == 6)
by = {row.identifier: row for row in r.polynomials}
p, q = by["p=x*(y+z)"], by["q=x*(y+3*z)"]
red, irr = by["r=(x+y)*(x+2*y)"], by["s=x^2+x*y+y^2"]
check("B p support segment", p.support == ((1, 0, 1), (1, 1, 0)))
check("B p valuations", p.selected_valuations == (1, 0, 0, 0))
check("B p factors", p.factor_signature == (("x", 1), ("y + z", 1)))
check("B q same coarse geometry", q.newton_vertices == p.newton_vertices
      and q.selected_valuations == p.selected_valuations)
check("B quadratic same Newton segment", red.newton_vertices == irr.newton_vertices
      == ((0, 2, 0), (2, 0, 0)))
check("B reducible contrast", red.reducible_over_zz and not irr.reducible_over_zz)
check("B content valuation sees two", by["t=2*x*(y+z)"].selected_valuations == (1, 0, 0, 1))
check("B native point", by["native=x"].newton_vertices == ((1, 0, 0),))

section("C. Collision and Minkowski evidence")
first, second = r.collisions
check("C first collision all coarse observables", first.same_newton_polytope
      and first.same_selected_valuations and first.same_trivial_tropical_profile
      and first.same_two_adic_tropical_profile)
check("C first factor signatures differ", not first.same_factor_signature
      and not first.exact_polynomials_equal)
check("C reducible/irreducible collision", second.same_newton_polytope
      and second.same_selected_valuations and second.same_trivial_tropical_profile
      and second.left_reducible and not second.right_reducible)
check("C two exact Minkowski certificates", len(r.minkowski) == 2
      and all(row.exact for row in r.minkowski))
check("C x factor detected", r.minkowski[0].detects_named_factor)
check("C no Minkowski completeness", all(not row.factorization_complete for row in r.minkowski))

section("D. Prime and native visibility")
prime = r.prime
check("D x prime in declared ring", prime.declared_ring == "ZZ[x,y,z]"
      and prime.quotient_ring == "ZZ[y,z]" and prime.quotient_is_integral_domain
      and prime.candidate_is_prime)
check("D support criterion exact", prime.polynomial_checks == 6
      and prime.criterion_failures == 0 and prime.criterion_matches_valuation)
check("D selected prime family incomplete", not prime.selected_prime_family_complete)
native = r.native
check("D Work195 pinned", native.work195_digest
      == "d173a835e52dd7f79d4195e36c007fd486e2f9a623f0430ba90eacaf06a07f29")
check("D native factor x", native.semantic_polynomial == "x"
      and native.factor_signature == (("x", 1),)
      and native.selected_valuations == (1, 0, 0, 0))
check("D native checks", (native.native_vertex_checks, native.native_edge_checks,
      native.native_face_checks, native.preservation_failures) == (5, 6, 2, 0))
check("D native tokens retained", native.native_tokens_retained and not native.factor_cell_inferred)

section("E. COPY defect factorization")
d = r.copy_defect
check("E two exact identities", d.left_identity_exact and d.right_identity_exact)
check("E defect fibers", d.defect_fiber_census == ((0, 27), (1, 27), (2, 27)))
check("E diagonal/off-diagonal", (d.zero_defect_count, d.off_diagonal_count) == (27, 54))
check("E projection failures", (d.left_projection_failures,
      d.right_projection_failures, d.diagonal_failures) == (36, 36, 0))
check("E failures imply defect", d.all_projection_failures_have_nonzero_defect)
check("E COPY kills error", d.error_vanishes_on_copy_diagonal)
check("E plan statuses", tuple(row.status for row in r.contraction_plans) == (
    "exact", "exact-after-guard", "exact-richer-type", "rejected", "rejected"))
check("E three exact typed plans", sum(row.exact for row in r.contraction_plans) == 3)

section("F. Representations, controls, attacks")
rep = r.representations
check("F Work151 pinned", rep.work151_digest
      == "a2822ab3e574e13a8aaa35cb83cae7920206f42113f09946010f40bc1b05bf83")
check("F exact view census", (rep.view_count, rep.common_interface_view_count,
      rep.common_boundary_support_size, rep.exact_common_tensor_comparisons)
      == (5, 4, 27, 3))
check("F syntax not factor invariant", not rep.syntax_determines_factorization)
check("F no raw fresh adapter", not rep.representation_equivalence_determines_raw_fresh_adapter)
check("F all completeness controls false", not any(asdict(r.controls).values()))
for label, rejected in work.focused_attacks(r): attack("F rejects " + label, rejected)

section("G. Lineage and scope")
check("G descends Work197", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("G exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("G report", (ROOT / "work-198.md").is_file())
check("G immutable", not {"theory-10.md", "theorem-ledger-10.json"} & changed)
check("G attacks", ATTACK_PASS == 11)
check("G no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL: raise SystemExit(1)
