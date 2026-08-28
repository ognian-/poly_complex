#!/usr/bin/env python3
"""Experiment 223: Work-208 interacting indexed-family release gate."""
from __future__ import annotations

from dataclasses import asdict
import hashlib
from pathlib import Path
import subprocess
import sys

if len(sys.argv) != 1: raise SystemExit("exp223 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import interacting_indexed_base_change as work  # noqa: E402

PARENT = "d59a5139c803c5b649ebdfe1f50c71f5be70e38a"
SOURCE_HASH = "d595d46e87c2d426f7830f9bcc1aac40361681c7e02069805a6993629125ecdf"
SCOPE = {"apoly/interacting_indexed_base_change.py",
         "experiments/exp223_interacting_indexed_base_change.py", "work-208.md"}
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


r = work.build_work208_interacting_indexed_report()
section("A. Frozen schema")
check("A source hash", sha("apoly/interacting_indexed_base_change.py") == SOURCE_HASH)
check("A identifier", r.identifier == work.WORK208_IDENTIFIER)
check("A verifies", work.verify_work208_interacting_indexed_report(r))
check("A digest", r.digest == work.EXPECTED_REPORT_DIGEST)
check("A four source pins", len(r.source_pins) == 4)
for path, expected in r.source_pins: check("A pin " + path, sha(path) == expected)
check("A cyclic domain", r.schema.block_domain == "i in Z/NZ")
check("A shared source", "block i+1 primary input" in r.schema.shared_source_interface)
check("A shared target", "block i+1 input" in r.schema.shared_target_interface)
check("A closure formula", "J union (J+1)" in r.schema.observation_closure_formula)
check("A constant schema", r.schema.stored_schema_records == 12
      and not r.schema.ambient_instances_materialized)
check("A not coproduct", not r.schema.disjoint_coproduct)

section("B. Ten finite observations")
check("B ten observations", len(r.observations) == 10)
check("B three trillion ambient", r.trillion_ambient_observations == 3)
check("B maximum request six", r.maximum_requested_blocks == 6)
check("B bounded materialization", r.maximum_materialized_cells == 164)
check("B zero ambient iterations", r.total_ambient_iterations == 0)
for index, row in enumerate(r.observations):
    check(f"B{index} boundary closed", row.boundary_closure_failures == 0)
    check(f"B{index} fold/subdivision squares", row.fold_chain_failures
          == row.subdivision_chain_failures == row.forward_square_failures
          == row.collapse_square_failures == 0)
    check(f"B{index} deformation retracts", row.retract_failures == 0)
    check(f"B{index} no ambient scan", row.ambient_iterations == 0)

section("C. Literal interaction")
a = r.observations[2]
check("C adjacent ranks", a.coarse_source.ranks == (7, 6)
      and a.coarse_target.ranks == (3, 2))
check("C one adjacent pair", a.adjacent_shared_pairs == 1)
check("C source interface literal", a.source_shared_interface_checks == 1
      and a.source_shared_interface_failures == 0)
check("C target interface literal", a.target_shared_interface_checks == 1
      and a.target_shared_interface_failures == 0)
full = r.observations[6]
check("C full three-cycle ranks", full.coarse_source.ranks == (9, 9)
      and full.coarse_target.ranks == (3, 3))
check("C source cycle H1", full.coarse_source.homology[1].free_rank == 1)
check("C target cycle H1", full.coarse_target.homology[1].free_rank == 1)

section("D. Incidence-preserving reindexing")
check("D three translations", len(r.reindexings) == 3)
for index, row in enumerate(r.reindexings):
    check(f"D{index} four chain maps", (row.complex_chain_checks,
          row.complex_chain_failures) == (4, 0))
    check(f"D{index} fold naturality", (row.fold_naturality_checks,
          row.fold_naturality_failures) == (4, 0))
    check(f"D{index} subdivision naturality", (row.subdivision_naturality_checks,
          row.subdivision_naturality_failures) == (4, 0))
    check(f"D{index} closure transports", row.closure_transport_exact)

section("E. Matched falsifiers")
d = r.disjoint_control
check("E local blocks still equal", d.local_block_semantics_equal)
check("E interacting H0", d.interacting_source_h0 == d.interacting_target_h0 == 1)
check("E disjoint H0", d.disjoint_source_h0 == d.disjoint_target_h0 == 2)
check("E disjoint rejected", not d.disjoint_family_is_interacting)
h = r.missing_halo_control
check("E missing endpoint exposed", h.missing_target_boundary_states
      == h.missing_source_boundary_states == (4,))
check("E no-halo rejected", not h.naive_observation_is_subcomplex)
check("E closure repairs", h.closure_repairs_observation)

section("F. Controls, attacks, and scope")
check("F one construction/two falsifiers", (r.exact_positive_family_count,
      r.exact_falsifier_count) == (1, 2))
check("F controls open", not any(asdict(r.controls).values()))
check("F eight nonclaims", len(r.nonclaims) == 8)
for label, rejected in work.focused_attacks(r): attack("F rejects " + label, rejected)
check("F fifteen attacks", ATTACK_PASS == 15)
check("F descends Work207", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("F exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("F immutable", not {"theory-11.md", "theorem-ledger-11.json"} & changed)
check("F no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL: raise SystemExit(1)
