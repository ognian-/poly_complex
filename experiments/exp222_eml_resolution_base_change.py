#!/usr/bin/env python3
"""Experiment 222: Work-207 guarded EML resolution-square release gate."""
from __future__ import annotations

from dataclasses import asdict
import hashlib
from pathlib import Path
import subprocess
import sys

if len(sys.argv) != 1:
    raise SystemExit("exp222 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import eml_resolution_base_change as work  # noqa: E402

PARENT = "8035219174b16982b3a729f7303ef74c635eb3e6"
SOURCE_HASH = "fd1a4b8f9860276abb825944af6eaedfc8d23edc0c9d4655f2a73a97c2c54e52"
SCOPE = {"apoly/eml_resolution_base_change.py",
         "experiments/exp222_eml_resolution_base_change.py", "work-207.md"}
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


r = work.build_work207_eml_resolution_base_change_report()
section("A. Frozen exact panel")
check("A source hash", sha("apoly/eml_resolution_base_change.py") == SOURCE_HASH)
check("A identifier", r.identifier == work.WORK207_IDENTIFIER)
check("A verifies", work.verify_work207_eml_resolution_base_change_report(r))
check("A digest", r.digest == work.EXPECTED_REPORT_DIGEST)
check("A four source pins", len(r.source_pins) == 4)
for path, expected in r.source_pins:
    check("A pin " + path, sha(path) == expected)

section("B. Displayed and split resolutions")
check("B ranks", r.displayed_source.ranks == r.split_source.ranks == (5, 5, 1)
      and r.shared_target.ranks == (3, 2, 0))
check("B displayed tokens", r.displayed_source.bases[0]
      == ("source", "uL", "uR", "joined", "z")
      and r.displayed_source.bases[2] == ("diamond",))
check("B split tokens", r.split_source.bases[0]
      == ("P", "U", "Z", "k0", "k1")
      and r.split_source.bases[2] == ("q",))
check("B square zero", all(row.square_zero for row in (
    r.displayed_source, r.shared_target, r.split_source)))
check("B carriers connected", all(tuple((h.free_rank, h.torsion)
      for h in row.homology) == ((1, ()), (0, ()), (0, ()))
      for row in (r.displayed_source, r.split_source)))

section("C. Fold square and integral coordinates")
check("C folds are chain maps", r.displayed_fold.chain_failures
      == r.split_fold.chain_failures == 0)
check("C folds degreewise onto", r.displayed_fold.degreewise_surjective
      and r.split_fold.degreewise_surjective)
check("C integral assembly", r.split_resolution.assembly_determinants == (1, 1, 1))
check("C exact inverses", (r.split_resolution.inverse_checks,
      r.split_resolution.inverse_failures) == (3, 0))
check("C section is chain", r.split_resolution.section_chain_failures == 0)
check("C coordinates are chain", r.split_resolution.coordinate_chain_failures == 0)
check("C both directions are isomorphisms",
      r.split_resolution.displayed_to_split.degreewise_isomorphism
      and r.split_resolution.split_to_displayed.degreewise_isomorphism)
check("C forward square", (r.square_checks, r.square_failures) == (3, 0))
check("C inverse square", (r.inverse_square_checks,
      r.inverse_square_failures) == (3, 0))

section("D. Occurrence kernel")
k = r.kernel_isomorphism
check("D kernel ranks", k.displayed_kernel.ranks
      == k.split_kernel.ranks == (2, 3, 1))
check("D kernels acyclic", all(all(h.free_rank == 0 and not h.torsion
      for h in row.homology) for row in (k.displayed_kernel, k.split_kernel)))
check("D literal kernel coordinates", (k.identity_checks,
      k.identity_failures) == (3, 0))
check("D four contraction identities", (k.contraction_checks,
      k.contraction_failures) == (4, 0) and k.both_contractible)
check("D kernel keeps diamond", k.displayed_kernel.bases[2] == ("diamond",))

section("E. Cone transport")
c = r.cone_isomorphism
check("E cone ranks", c.displayed_cone.ranks
      == c.split_cone.ranks == (3, 7, 5, 1))
check("E induced map is chain", (c.chain_checks, c.chain_failures) == (3, 0))
check("E cone maps inverse", (c.inverse_checks, c.inverse_failures) == (4, 0))
check("E cone maps integral isomorphisms",
      c.determinant_absolute_values == (1, 1, 1, 1))
check("E both cones acyclic", c.both_acyclic)

section("F. Guarded EML semantics")
s = r.guarded_semantics
check("F positivity retained", s.domain == "u>0" and not s.zero_admitted)
check("F three symbolic identities", (s.symbolic_checks,
      s.symbolic_failures) == (3, 0))
check("F twenty-five tangent samples", (s.sampled_tangent_checks,
      s.sampled_tangent_failures) == (25, 0))
check("F shared tangent", s.tangent_formula == "dh_E=(exp(u)-1/u)du")
check("F occurrence tokens survive", s.occurrence_tokens_retained_in_split)
check("F diagonal kills difference", s.diagonal_kills_occurrence_difference)

section("G. Minimal twisted control")
b = r.broken_square
check("G twist is chain", b.automorphism_chain_failures == 0)
check("G twist is integral isomorphism",
      b.automorphism_determinant_absolute_values == (1, 1, 1)
      and b.bad_vertical_is_chain_isomorphism)
check("G target stays identity", b.target_vertical_is_identity)
check("G terminal output survives", b.terminal_output_coordinate_preserved)
check("G intermediate interface moves", not b.intermediate_shared_coordinate_preserved)
check("G exact square defects", b.square_defect_ranks == (1, 1, 0))
check("G square rejected", not b.square_commutes
      and "fold-square commutation" in b.exact_missing_hypothesis)

section("H. Controls, attacks, and scope")
check("H one positive and one negative", (r.exact_positive_square_count,
      r.exact_broken_square_count) == (1, 1))
check("H controls open", not any(asdict(r.controls).values()))
check("H eight nonclaims", len(r.nonclaims) == 8)
for label, rejected in work.focused_attacks(r): attack("H rejects " + label, rejected)
check("H fifteen attacks", ATTACK_PASS == 15)
check("H descends Work206", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("H exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("H report", (ROOT / "work-207.md").is_file())
check("H immutable", not {"theory-11.md", "theorem-ledger-11.json"} & changed)
check("H no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL: raise SystemExit(1)
