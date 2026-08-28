#!/usr/bin/env python3
"""Experiment 224: Work-209 branch-diagonal release gate."""
from __future__ import annotations
from dataclasses import asdict
import hashlib
from pathlib import Path
import subprocess
import sys

if len(sys.argv) != 1: raise SystemExit("exp224 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import branch_diagonal_base_change as work  # noqa: E402

PARENT = "278003275e4b50ddcb2ea2e62a6cc7172cf634bb"
SOURCE_HASH = "41f0068113d1f85122d2292b833fc35632f29b247045e2a4a854a1edbc04141d"
SCOPE = {"apoly/branch_diagonal_base_change.py",
         "experiments/exp224_branch_diagonal_base_change.py", "work-209.md"}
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


r = work.build_work209_branch_diagonal_report()
section("A. Frozen branch panel")
check("A source hash", sha("apoly/branch_diagonal_base_change.py") == SOURCE_HASH)
check("A identifier", r.identifier == work.WORK209_IDENTIFIER)
check("A verifies", work.verify_work209_branch_diagonal_report(r))
check("A digest", r.digest == work.EXPECTED_REPORT_DIGEST)
check("A four pins", len(r.source_pins) == 4)
for path, expected in r.source_pins: check("A pin " + path, sha(path) == expected)
check("A sixteen states", len(r.states) == 16)
check("A deck negates roots", all(row.deck_root_is_negative for row in r.states))
check("A sheet shifts signed", {row.deck_log_shift_sign for row in r.states} == {-1, 1})

section("B. Deck/diagonal square")
d = r.diagonal_square
check("B state square", (d.state_checks, d.state_failures) == (16, 0))
check("B tangent square", (d.tangent_checks, d.tangent_failures) == (48, 0))
check("B simultaneous action", d.simultaneous_deck_preserves_diagonal)
check("B fiber product typed", d.occurrence_fiber == "B x_base B")

section("C. EML affine deck transport")
e = r.eml_transport
check("C thirty-two occurrence states", e.occurrence_state_count == 32)
check("C occurrence values", (e.occurrence_value_checks,
      e.occurrence_value_failures) == (32, 0))
check("C occurrence tangents", (e.occurrence_tangent_checks,
      e.occurrence_tangent_failures) == (96, 0))
check("C diagonal values", (e.diagonal_value_checks,
      e.diagonal_value_failures) == (16, 0))
check("C diagonal tangents", (e.diagonal_tangent_checks,
      e.diagonal_tangent_failures) == (48, 0))
check("C target action involutive", (e.target_involution_checks,
      e.target_involution_failures) == (16, 0))
check("C pi correction retained", "(1-2s)pi*i" in e.target_deck_formula)
check("C derivative retained", "-exp(-y)-exp(y)" in e.target_tangent_formula)
check("C numerical residual bounded", e.maximum_value_residual <= 1e-14
      and e.maximum_tangent_residual <= 1e-14)

section("D. Resolution decoration")
q = r.resolution_decoration
check("D displayed occurrence tokens", q.displayed_tokens
      == ("uL", "uR", "joined", "diamond"))
check("D split difference token", "uL-uR" in q.split_tokens)
check("D sixteen decorated squares", q.branch_decorated_square_count == 16
      and q.branch_decorated_square_failures == 0)
check("D occurrence difference", (q.occurrence_difference_checks,
      q.occurrence_difference_failures) == (32, 0))
check("D tangent difference", (q.tangent_difference_checks,
      q.tangent_difference_failures) == (96, 0))
check("D deck odd", q.difference_is_deck_odd)
check("D diagonal kills difference", q.diagonal_kills_difference_before_and_after_deck)
check("D no semantic basis inference", not q.chain_basis_called_branch_equivalence)

section("E. One-sided and erasure controls")
o = r.one_sided_control
check("E one-sided leaves diagonal", (o.diagonal_membership_checks,
      o.diagonal_membership_failures) == (16, 16))
check("E all values fail", (o.value_comparison_checks,
      o.value_comparison_failures) == (16, 16))
check("E exact pi magnitudes", set(o.value_defect_absolute_values) == {3.14159265359})
check("E signed split", (o.positive_pi_i_defects, o.negative_pi_i_defects) == (8, 8))
check("E tangents still agree", (o.tangent_comparison_checks,
      o.tangent_comparison_failures) == (48, 0))
check("E tangent cannot recover constant", not o.tangent_agreement_recovers_branch_constant)
erase = r.erasure_control
check("E erasure census", (erase.branch_aware_diagonal_states,
      erase.branch_erased_base_states, erase.erasure_collisions) == (16, 8, 8))
check("E squares survive", erase.square_values_retained)
check("E EML/holonomy lost", not erase.eml_values_retained
      and not erase.target_deck_correction_retained and not erase.monodromy_retained)

section("F. Discriminant and controls")
x = r.discriminant_control
check("F relation survives zero", x.algebraic_relation_defined)
check("F analytic fields fail zero", not any((x.root_cover_etale,
      x.lifted_log_defined, x.eml_diagonal_defined, x.first_tangent_defined,
      x.deck_correction_defined, x.equivariance_extended_over_point)))
check("F two positive/three falsifiers", (r.exact_positive_square_count,
      r.exact_falsifier_count) == (2, 3))
check("F four discoveries", len(r.discoveries) == 4)
check("F eight nonclaims", len(r.nonclaims) == 8)
check("F controls open", not any(asdict(r.controls).values()))
for label, rejected in work.focused_attacks(r): attack("F rejects " + label, rejected)
check("F fifteen attacks", ATTACK_PASS == 15)
check("F descends Work208", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("F exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("F immutable", not {"theory-11.md", "theorem-ledger-11.json"} & changed)
check("F no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL: raise SystemExit(1)
