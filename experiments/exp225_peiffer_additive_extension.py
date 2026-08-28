#!/usr/bin/env python3
"""Experiment 225: Work-210 additive Peiffer extension release gate."""
from __future__ import annotations
from dataclasses import asdict
import hashlib
from pathlib import Path
import subprocess
import sys

if len(sys.argv) != 1: raise SystemExit("exp225 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import peiffer_additive_extension as work  # noqa: E402

PARENT = "b9af7a5bdae5b3c490b476e033d1bdf553f73459"
SOURCE_HASH = "b0bfe6e34d95fd31b4ae1b20fe2afe55cf4881ad4f4434f56e01ddd6b0e3e284"
SCOPE = {"apoly/peiffer_additive_extension.py",
         "experiments/exp225_peiffer_additive_extension.py", "work-210.md"}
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


r = work.build_work210_peiffer_extension_report()
section("A. Frozen additive extension")
check("A source hash", sha("apoly/peiffer_additive_extension.py") == SOURCE_HASH)
check("A identifier", r.identifier == work.WORK210_IDENTIFIER)
check("A verifies", work.verify_work210_peiffer_extension_report(r))
check("A digest", r.digest == work.EXPECTED_REPORT_DIGEST)
check("A four pins", len(r.source_pins) == 4)
for path, expected in r.source_pins: check("A pin " + path, sha(path) == expected)
check("A two path digests", len(r.peiffer_path_digests) == 2
      and r.peiffer_path_digests[0] != r.peiffer_path_digests[1])

section("B. Exact constructor")
c = r.constructor
check("B declared identifier", c.identifier
      == "cell/E46-E4512/declared-Peiffer-interchange")
check("B exact paths", (c.left_path_identifier, c.right_path_identifier)
      == ("derive/E46/E4512/peiffer-left-first",
          "derive/E46/E4512/peiffer-right-first"))
check("B left trace", c.left_address_trace == ("root", "left", "right", "root"))
check("B right trace", c.right_address_trace == ("root", "right", "left", "root"))
check("B oriented boundary", c.boundary_orientation == (-1, 1))
check("B common endpoints", c.common_source_exact and c.common_target_exact)
check("B paths literal distinct", c.paths_literal_and_distinct)
check("B declared not inferred", not c.inferred_from_parallel_endpoints)
check("B not factory", not c.endpoint_factory and c.role == "rewrite:2")

section("C. Additive inventory")
i = r.inventory
check("C counts", (i.base_declared_cell_count, i.added_declared_cell_count,
      i.extended_declared_cell_count) == (1, 1, 2))
check("C base retained", i.base_declared_cell_identifiers
      == ("cell/macro-E4-assoc/definition-expansion",))
check("C new singleton", i.new_declared_cells == (c,))
check("C exact union", i.exact_additive_union)
check("C Work126 untouched", not i.work126_source_mutated)
check("C no factories", not i.base_endpoint_factory_exists
      and not i.extension_endpoint_factory_exists)

section("D. Boundary classification")
check("D four boundaries", tuple(row.identifier for row in r.boundaries)
      == ("work126-macro-expansion", "work126-peiffer",
          "native-square31", "native-triangle23"))
check("D only first two filled", tuple(row.admitted_after_extension
      for row in r.boundaries) == (True, True, False, False))
check("D Peiffer binds new cell", r.boundaries[1].constructor_identifier == c.identifier
      and r.boundaries[1].constructor_boundary_matches)
check("D square lacks signature", not r.boundaries[2].signature_adapter_present
      and len(r.boundaries[2].missing_witnesses) == 2)
check("D triangle lacks adapter", not r.boundaries[3].signature_adapter_present
      and len(r.boundaries[3].missing_witnesses) == 2)

section("E. Relative proof module")
m = r.relative_module
check("E boundary matrix", m.filler_to_boundary_matrix
      == ((1, 0), (0, 1), (0, 0), (0, 0)))
check("E rank/Smith", m.matrix_rank_over_z == 2 and m.smith_diagonal == (1, 1))
check("E filler kernel zero", m.kernel_free_rank == 0)
check("E cokernel drop", (m.cokernel_free_rank_before,
      m.cokernel_free_rank_after) == (3, 2))
check("E torsion free", not m.cokernel_torsion)
check("E Peiffer killed", m.peiffer_class_after == (0, 0))
check("E native bases survive", m.native_square_class_after == (1, 0)
      and m.native_triangle_class_after == (0, 1))
check("E patch class survives", m.native_patch_class_after == (-1, 1)
      and m.native_patch_class_nonzero)

section("F. Locality controls")
q = r.rejection_census
check("F one match/four rejects", (q.exact_match_count, q.rejected_count) == (1, 4))
check("F all mismatches rejected", all((q.swapped_peiffer_rejected,
      q.e4_short_long_rejected, q.e46_direct_peiffer_rejected,
      q.native_endpoint_tokens_rejected, q.no_endpoint_factory)))
check("F three higher holes", len(r.higher_controls) == 3)
check("F no higher fill", all(not row.supplied_constructor and not row.inferred_filler
      for row in r.higher_controls))
check("F exact campaign counts", (r.exact_added_constructor_count,
      r.exact_newly_filled_boundary_count, r.exact_remaining_boundary_count) == (1, 1, 2))
check("F controls open", not any(asdict(r.controls).values()))
check("F four discoveries/eight nonclaims", len(r.discoveries) == 4
      and len(r.nonclaims) == 8)
for label, rejected in work.focused_attacks(r): attack("F rejects " + label, rejected)
check("F fifteen attacks", ATTACK_PASS == 15)
check("F descends Work209", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("F exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("F immutable", not {"theory-11.md", "theorem-ledger-11.json",
      "apoly/proof_relevant_derivations.py"} & changed)
check("F no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL: raise SystemExit(1)
