#!/usr/bin/env python3
"""Experiment 226: Work-211 COPY conormal/factor release gate."""
from __future__ import annotations
from dataclasses import asdict
import hashlib
from pathlib import Path
import subprocess
import sys

if len(sys.argv) != 1: raise SystemExit("exp226 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import copy_conormal_factor_separator as work  # noqa: E402

PARENT = "a9b29ef7012970a1ce57b09ed74e1054bf905e80"
SOURCE_HASH = "882b0a546b7f828988f747f6630a20aafbab36b14d9d629192175bb8aa907052"
SCOPE = {"apoly/copy_conormal_factor_separator.py",
         "experiments/exp226_copy_conormal_factor_separator.py", "work-211.md"}
PASS = FAIL = ATTACK_PASS = 0


def section(x): print("\n" + x + "\n" + "-" * len(x))
def check(x, c, d=""):
    global PASS, FAIL
    if c is True: PASS += 1; print("  [PASS] " + x)
    else: FAIL += 1; print("  [FAIL] " + x + ": " + str(d))
def attack(x, c):
    global ATTACK_PASS
    check(x, c); ATTACK_PASS += c is True
def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
def git(*args):
    p = subprocess.run(("git", *args), cwd=ROOT, text=True,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return p.stdout.strip() if p.returncode == 0 else ""


r = work.build_work211_copy_conormal_factor_report()
section("A. Frozen factor panel")
check("A source hash", sha("apoly/copy_conormal_factor_separator.py") == SOURCE_HASH)
check("A identifier", r.identifier == work.WORK211_IDENTIFIER)
check("A verifies", work.verify_work211_copy_conormal_factor_report(r))
check("A digest", r.digest == work.EXPECTED_REPORT_DIGEST)
check("A four pins", len(r.source_pins) == 4)
for path, expected in r.source_pins: check("A pin " + path, sha(path) == expected)
check("A four polynomials", tuple(row.identifier for row in r.polynomials)
      == ("p", "q", "r", "s"))

section("B. Richer modular Newton observable")
m3, m35 = r.mod3_separator, r.mod3_mod5_separator
check("B mod3 origin", m3.moduli == (3,)
      and "ring reduction" in m3.algebraic_origin)
check("B mod3 separates both", m3.old_collision_one_separated
      and m3.old_collision_two_separated and m3.comparison_failures == 0)
check("B mod3 ring checks", m3.reduction_addition_failures
      == m3.reduction_multiplication_failures == 0)
check("B mod3 not complete", not m3.factorization_complete)
check("B mod3x5 separates both", m35.moduli == (3, 5)
      and m35.old_collision_one_separated and m35.old_collision_two_separated)
check("B mod3x5 ring checks", m35.reduction_addition_failures
      == m35.reduction_multiplication_failures == 0)
check("B mod3x5 not complete", not m35.factorization_complete)

section("C. Newly retained collisions")
c7, c31 = r.modular_collisions
check("C first mod3 collision seven", c7.collision_coefficient == 7
      and c7.first_positive_odd_collision)
check("C seven keeps mod3 only", c7.same_mod3_fingerprint
      and not c7.same_mod3_mod5_fingerprint)
check("C first combined collision thirty-one", c31.collision_coefficient == 31
      and c31.first_positive_odd_collision)
check("C thirty-one keeps both", c31.same_mod3_fingerprint
      and c31.same_mod3_mod5_fingerprint)
check("C factors differ", not c7.same_factor_signature
      and not c31.same_factor_signature)
check("C polynomials differ", not c7.exact_polynomials_equal
      and not c31.exact_polynomials_equal)
check("C both retained", c7.retained_as_falsifier and c31.retained_as_falsifier)

section("D. COPY prime and conormal")
c = r.copy_conormal
check("D coordinate prime", c.ambient_ring == "ZZ[x_L,x_R,y,z]"
      and c.ideal_is_prime and c.quotient_is_integral_domain)
check("D regular generator", c.generator_is_non_zero_divisor)
check("D conormal rank one", c.conormal_module == "I/I^2"
      and c.conormal_free_rank == 1 and c.conormal_generator == "[delta]")
check("D seven symbolic checks", (c.symbolic_checks, c.symbolic_failures) == (7, 0))
check("D exact normal coefficients", (c.left_conormal_coefficient,
      c.right_conormal_coefficient) == ("z", "-y"))
check("D linear normal errors", c.second_normal_residuals_zero)
check("D ideal transport", c.coarse_to_refined_ideal_map == "delta maps to delta")
check("D conormal transport", c.coarse_to_refined_conormal_map
      == "[delta] maps to [delta]" and c.resolution_transport_failures == 0)

section("E. Finite-field response geometry")
n = r.normal_census
check("E diagonal census", n.diagonal_assignment_count == 27)
check("E nine response vectors", n.distinct_joint_responses == 9
      and n.joint_response_fiber_sizes == (3,) * 9)
check("E coordinate blind loci", (n.left_zero_response_count,
      n.right_zero_response_count, n.joint_zero_response_count) == (9, 9, 3))
check("E recovers y,z not x", n.conormal_recovers_y_z
      and not n.conormal_recovers_shared_x and n.shared_value_fiber_size == 3)
check("E projection failures", (n.full_assignment_count,
      n.left_projection_failures, n.right_projection_failures) == (81, 36, 36))
check("E exact factor errors", n.error_factorization_failures == 0
      and n.all_errors_first_order_in_delta)

section("F. Controls, attacks, and scope")
check("F campaign census", (r.old_collisions_separated,
      r.new_collisions_retained, r.exact_transport_count) == (2, 2, 2))
check("F five discoveries/eight nonclaims", len(r.discoveries) == 5
      and len(r.nonclaims) == 8)
check("F controls open", not any(asdict(r.controls).values()))
for label, rejected in work.focused_attacks(r): attack("F rejects " + label, rejected)
check("F fifteen attacks", ATTACK_PASS == 15)
check("F descends Work210", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("F exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("F immutable", not {"theory-11.md", "theorem-ledger-11.json"} & changed)
check("F no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL: raise SystemExit(1)
