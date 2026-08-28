#!/usr/bin/env python3
"""Experiment 221: Work-206 factor resolution-square release gate."""
from __future__ import annotations

from dataclasses import asdict
import hashlib
from pathlib import Path
import subprocess
import sys

if len(sys.argv) != 1:
    raise SystemExit("exp221 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import factor_resolution_base_change as work  # noqa: E402

PARENT = "d55506d"
SOURCE_HASH = "74be99a2fcc93c3125d7860cb6be42ee1deee98539226e3a669c64f8d697843f"
SCOPE = {"apoly/factor_resolution_base_change.py",
         "experiments/exp221_factor_resolution_base_change.py", "work-206.md"}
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


r = work.build_work206_factor_resolution_base_change_report()
section("A. Frozen exact panel")
check("A source hash", sha("apoly/factor_resolution_base_change.py") == SOURCE_HASH)
check("A identifier", r.identifier == work.WORK206_IDENTIFIER)
check("A verifies", work.verify_work206_factor_resolution_base_change_report(r))
check("A digest", r.digest == work.EXPECTED_REPORT_DIGEST)
check("A four source pins", len(r.source_pins) == 4)
for path, expected in r.source_pins:
    check("A pin " + path, sha(path) == expected)

section("B. Two integral resolutions")
check("B coarse ranks", r.coarse_source.chain_ranks == (4, 3)
      and r.coarse_target.chain_ranks == (2, 1))
check("B refined ranks", r.refined_source.chain_ranks == (7, 6)
      and r.refined_target.chain_ranks == (3, 2))
check("B source bases literal", r.coarse_source.basis_by_degree[0]
      == ("L0", "L1", "L2", "R")
      and r.refined_source.basis_by_degree[0]
      == ("L0", "L1", "L2", "M0", "M1", "M2", "R"))
check("B target bases literal", r.coarse_target.basis_by_degree
      == (("P", "R"), ("t",))
      and r.refined_target.basis_by_degree == (("P", "M", "R"), ("t0", "t1")))
check("B all square zero", all(row.square_zero for row in (
    r.coarse_source, r.coarse_target, r.refined_source, r.refined_target)))
check("B connected contractible carriers", all(
    tuple((h.free_rank, h.torsion) for h in row.homology)
    == ((1, ()), (0, ())) for row in (
        r.coarse_source, r.coarse_target, r.refined_source, r.refined_target)))

section("C. Folds and commuting square")
check("C coarse fold ranks", r.coarse_fold.matrix_ranks == (2, 1))
check("C refined fold ranks", r.refined_fold.matrix_ranks == (3, 2))
check("C folds are chain maps", r.coarse_fold.chain_map_failures
      == r.refined_fold.chain_map_failures == 0)
check("C folds degreewise onto", r.coarse_fold.degreewise_surjective
      and r.refined_fold.degreewise_surjective)
check("C subdivision square commutes", (r.square_commutation_checks,
      r.square_commutation_failures) == (2, 0))
check("C collapse square commutes", (r.collapse_square_checks,
      r.collapse_square_failures) == (2, 0))
check("C homotopies fold-compatible", (r.fold_homotopy_compatibility_checks,
      r.fold_homotopy_compatibility_failures) == (1, 0))

section("D. Vertical deformation retracts")
for label, retract in (("source", r.source_retract), ("target", r.target_retract)):
    check("D " + label + " inclusion chain", retract.inclusion_chain_failures == 0)
    check("D " + label + " collapse chain", retract.collapse_chain_failures == 0)
    check("D " + label + " left inverse", (retract.retract_identity_checks,
          retract.retract_identity_failures) == (2, 0))
    check("D " + label + " homotopy", (retract.homotopy_identity_checks,
          retract.homotopy_identity_failures) == (2, 0))

section("E. Kernel transport")
k = r.kernel_transport
check("E kernel ranks", k.coarse_kernel.chain_ranks == (2, 2)
      and k.refined_kernel.chain_ranks == (4, 4))
check("E kernel boundaries unimodular", k.coarse_kernel.boundary_ranks == (2,)
      and k.refined_kernel.boundary_ranks == (4,))
check("E both kernels acyclic", k.both_acyclic)
check("E ten basis compatibilities", (k.basis_compatibility_checks,
      k.basis_compatibility_failures) == (10, 0))
check("E kernel retract left inverse", k.retract.retract_identity_failures == 0)
check("E kernel retract homotopy", k.retract.homotopy_identity_failures == 0)
check("E coarse differential -I2", k.coarse_kernel.boundaries
      == (((-1, 0), (0, -1)),))

section("F. Induced cone comparison")
c = r.cone_transport
check("F cone ranks", c.coarse_cone.chain_ranks == (2, 5, 3)
      and c.refined_cone.chain_ranks == (3, 9, 6))
check("F both cones acyclic", c.homology_isomorphism)
check("F induced cone map", (c.induced_map_checks, c.induced_map_failures) == (2, 0))
check("F collapse cone map", (c.collapse_map_checks, c.collapse_map_failures) == (2, 0))
check("F cone left inverse", (c.left_inverse_checks, c.left_inverse_failures) == (3, 0))

section("G. COPY ideal and conormal")
p = r.copy_transport
check("G ring/generator", p.polynomial_ring == "ZZ[xL,xR,y,z]"
      and p.generator == "delta=xR-xL")
check("G five symbolic identities", (p.symbolic_checks, p.symbolic_failures) == (5, 0))
check("G F3 census", (p.finite_field_checks, p.finite_field_failures,
      p.left_projection_failures, p.right_projection_failures,
      p.diagonal_failures) == (81, 0, 36, 36, 0))
check("G exact ideal transport", p.ideal_transport_exact
      and p.ideal_generator_image == "delta maps to delta")
check("G exact conormal transport", p.conormal_transport_exact
      and "I/I^2" in p.conormal_generator_image)

section("H. Minimal noncommuting control")
b = r.broken_square
check("H bad vertical is chain map", b.bad_target_is_chain_map)
check("H bad vertical is quasi-isomorphism", b.bad_target_is_quasi_isomorphism)
check("H source vertical still retracts", b.source_vertical_is_deformation_retract_inclusion)
check("H terminal release preserved", b.released_endpoint_preserved)
check("H typed pending interface lost", not b.pending_interface_preserved)
check("H both square degrees fail rank one", b.degreewise_square_defect_ranks == (1, 1))
check("H square rejected", not b.square_commutes
      and "chain-square commutation" in b.exact_missing_hypothesis)

section("I. Controls, attacks, and scope")
check("I one positive and one negative", (r.exact_positive_square_count,
      r.exact_broken_square_count) == (1, 1))
check("I controls open", not any(asdict(r.controls).values()))
check("I eight nonclaims", len(r.nonclaims) == 8)
for label, rejected in work.focused_attacks(r): attack("I rejects " + label, rejected)
check("I fifteen attacks", ATTACK_PASS == 15)
check("I descends Work205", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("I exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("I report", (ROOT / "work-206.md").is_file())
check("I immutable", not {"theory-11.md", "theorem-ledger-11.json"} & changed)
check("I no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL: raise SystemExit(1)
