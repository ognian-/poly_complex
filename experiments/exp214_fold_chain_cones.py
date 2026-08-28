#!/usr/bin/env python3
"""Experiment 214: Work-199 fold-chain/cone release gate."""
from __future__ import annotations
from dataclasses import asdict
import hashlib
from pathlib import Path
import subprocess
import sys

if len(sys.argv) != 1: raise SystemExit("exp214 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT))
from apoly import fold_chain_cones as work  # noqa: E402

PARENT = "e1f31475e9c2c85d024f3c0064dd2cea6acab088"
SOURCE_HASH = "d62aada1c16b1b44e59d65295117e59c1e026da5c27f312561653c89e7e8efd6"
SCOPE = {"apoly/fold_chain_cones.py", "experiments/exp214_fold_chain_cones.py",
         "work-199.md"}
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
def homology(row): return tuple((h.degree, h.free_rank, h.torsion) for h in row.homology)

r = work.build_work199_fold_chain_cones_report()
section("A. Frozen fold cut")
h = hashlib.sha256((ROOT / "apoly/fold_chain_cones.py").read_bytes()).hexdigest()
check("A source hash", h == SOURCE_HASH, h)
check("A identifier", r.identifier == work.WORK199_IDENTIFIER)
check("A report verifies", work.verify_work199_fold_chain_cones_report(r))
check("A digest", r.digest == work.EXPECTED_REPORT_DIGEST)
check("A six pins", len(r.source_pins) == 6)
for path, expected in r.source_pins:
    check("A pin " + path, hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == expected)

section("B. EML cellular fold")
e = r.eml
check("B source chain", e.source.chain_ranks == (35, 35, 7)
      and e.source.boundary_ranks == (28, 7))
check("B target chain", e.target.chain_ranks == (21, 14, 0)
      and e.target.boundary_ranks == (14, 0))
check("B both have H0 rank seven", homology(e.source) == ((0, 7, ()), (1, 0, ()), (2, 0, ()))
      and homology(e.target) == ((0, 7, ()), (1, 0, ()), (2, 0, ())))
check("B map and kernel ranks", e.map_ranks == (21, 14, 0)
      and e.degreewise_kernel_ranks == (14, 21, 7))
check("B kernel acyclic", homology(e.kernel) == ((0, 0, ()), (1, 0, ()), (2, 0, ())))
check("B cone acyclic", e.cone.chain_ranks == (21, 49, 35, 7)
      and homology(e.cone) == ((0, 0, ()), (1, 0, ()), (2, 0, ()), (3, 0, ())))
check("B occurrence fibers retained", e.object_fiber_profile == ((1, 14), (3, 7))
      and e.nonzero_one_cell_fiber_profile == ((1, 7), (2, 7)))
check("B fourteen edges collapse", (e.source_one_cells, e.target_one_cells,
      e.collapsed_one_cells) == (35, 14, 14))
check("B quasi-iso not faithful", e.quasi_isomorphism_on_presented_chains
      and not e.degreewise_injective and e.degreewise_surjective
      and not e.quotient_is_faithful)

section("C. Factor-coordinate release")
f = r.factor
check("C star to interval", f.source.chain_ranks == (4, 3)
      and f.target.chain_ranks == (2, 1))
check("C map and kernel ranks", f.map_ranks == (2, 1)
      and f.degreewise_kernel_ranks == (2, 2))
check("C F3 fiber", f.object_fiber_profile == ((1, 1), (3, 1))
      and f.nonzero_one_cell_fiber_profile == ((3, 1),))
check("C kernel acyclic", homology(f.kernel) == ((0, 0, ()), (1, 0, ())))
check("C cone acyclic", f.cone.chain_ranks == (2, 5, 3)
      and homology(f.cone) == ((0, 0, ()), (1, 0, ()), (2, 0, ())))
check("C two raw losses vanish homologically", f.raw_object_kernel_rank == 2
      and f.homological_history_loss_rank == 0)
check("C quasi-iso not faithful", f.quasi_isomorphism_on_presented_chains
      and not f.degreewise_injective and f.degreewise_surjective
      and not f.quotient_is_faithful)

section("D. HDAG realization")
d = r.hdag
check("D bounded discrete chain", d.source.chain_ranks == (40,)
      and d.target.chain_ranks == (6,))
check("D realization rank", d.map_ranks == (6,)
      and d.degreewise_kernel_ranks == (34,))
check("D exact fiber profile", d.object_fiber_profile == ((3, 2), (4, 1), (10, 3)))
check("D kernel H0 rank 34", homology(d.kernel) == ((0, 34, ()),))
check("D cone H1 rank 34", d.cone.chain_ranks == (6, 40)
      and homology(d.cone) == ((0, 0, ()), (1, 34, ())))
check("D not quasi-isomorphism", not d.cone_acyclic
      and not d.quasi_isomorphism_on_presented_chains
      and d.homological_history_loss_rank == 34)

section("E. Pairwise without joint")
j = r.joint_history
check("E exact histories", j.histories == (("x", "y'"), ("y'", "z'"), ("x", "z'")))
check("E pairs but no triple", j.realized_pair_count == 3 and not j.joint_realized)
check("E missing triangle is H1", homology(j.unfilled_nerve) == ((0, 1, ()), (1, 1, ())))
check("E formal triangle kills H1", homology(j.filled_comparison_nerve)
      == ((0, 1, ()), (1, 0, ()), (2, 0, ())) and j.formal_fill_kills_class)
check("E formal is not historical", not j.formal_fill_certifies_source_joint_history)

section("F. Boundaries and attacks")
check("F every chain/map check", all(row.chain_map_failures == 0
      and row.source.square_zero and row.target.square_zero
      and row.kernel.square_zero and row.cone.square_zero
      for row in (e, f, d)))
check("F controls remain open", not any(asdict(r.controls).values()))
check("F theorem/nonclaim counts", len(r.theorem_instances) == 5 and len(r.nonclaims) == 7)
for label, rejected in work.focused_attacks(r): attack("F rejects " + label, rejected)

section("G. Lineage and scope")
check("G descends Work198", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("G exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("G report", (ROOT / "work-199.md").is_file())
check("G immutable", not {"theory-10.md", "theorem-ledger-10.json"} & changed)
check("G attacks", ATTACK_PASS == 12)
check("G no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL: raise SystemExit(1)
