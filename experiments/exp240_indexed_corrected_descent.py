#!/usr/bin/env python3
"""Experiment 240: Work-225 indexed corrected-descent gate."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp240 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import indexed_corrected_descent as work  # noqa: E402


PARENT = "1c28a9d"
SOURCE_HASH = "8da61288bd6d0a1539a46a16730d5a747c9686408e6275ec08c1d2780c6f31be"
SCOPE = {
    "apoly/indexed_corrected_descent.py",
    "experiments/exp240_indexed_corrected_descent.py",
    "work-225.md",
}
THEORY12 = "9db35fa5e4930a03286c7f799ff136ec2465838601b23d584803559e6088ae92"
LEDGER12 = "ced7052131bbd44a4f24b03cacc1075d491e922770e9b003e0554e34566f6e4a"
PASS = FAIL = ATTACK_PASS = 0


def section(label): print("\n" + label + "\n" + "-" * len(label))
def check(label, condition, detail=""):
    global PASS, FAIL
    if condition is True:
        PASS += 1; print("  [PASS] " + label)
    else:
        FAIL += 1; print("  [FAIL] " + label + ": " + str(detail))
def attack(label, condition):
    global ATTACK_PASS
    check(label, condition); ATTACK_PASS += condition is True
def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
def git(*args):
    result = subprocess.run(("git", *args), cwd=ROOT, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.stdout.strip() if result.returncode == 0 else ""


report = work.self_check(); descent = report.descent; halo = report.halo_controls

section("A. Frozen lazy schema")
check("A source hash", sha("apoly/indexed_corrected_descent.py") == SOURCE_HASH)
check("A identifier", report.identifier == work.WORK225_IDENTIFIER)
check("A verifies", work.verify_work225_report(report))
check("A digest", report.digest == work.EXPECTED_REPORT_DIGEST)
check("A three pins", len(report.source_pins) == 3 and report.source_pins_ok)
for path, expected in report.source_pins:
    check("A pin " + path, sha(path) == expected)
check("A trillion ambient", report.ambient_size == 10**12)
check("A no ambient iterations", report.total_ambient_iterations == 0)

section("B. Four nonzero corrected observations")
check("B observation sets", tuple(row.requested_blocks for row in report.observations)
      == ((0, 1), (1, 2), (1,), (0, 1, 2)))
check("B halo sets", tuple(row.halo_blocks for row in report.observations)
      == ((0, 1, 2), (1, 2, 3), (1, 2), (0, 1, 2, 3)))
check("B nonzero Q", all(any(row.defect_ranks) and any(row.correction_ranks)
      for row in report.observations))
check("B equations", all(row.homotopy_square and row.corrected_cone_chain_map
      and not any(row.corrected_residual_ranks) for row in report.observations))
check("B Q load-bearing", all(any(row.missing_residual_ranks)
      for row in report.observations))
check("B bounded materialization", report.maximum_materialized_basis_cells == 80)

section("C. Exact overlap and union descent")
check("C block geometry", descent.intersection_blocks == (1,)
      and descent.union_blocks == (0, 1, 2))
check("C halo geometry", descent.intersection_halo == (1, 2)
      and descent.union_halo == (0, 1, 2, 3))
check("C eight basis roles", descent.basis_role_count == 8
      and descent.basis_intersection_failures == descent.basis_union_failures == 0)
check("C nine map roles", descent.map_role_count == 9
      and descent.map_intersection_failures == descent.map_union_failures == 0)
check("C Q restriction", descent.overlap_coefficients_agree
      and descent.correction_restricts_exactly)
check("C unique sparse gluing", descent.union_reconstructed_without_ambient_scan
      and descent.unique_sparse_gluing)

section("D. Interface and halo falsifiers")
check("D pointwise conflict", halo.local_bad_map_shared_vertex_conflicts == 1
      and not halo.local_bad_maps_glue_on_adjacent_blocks)
check("D coherent shift", halo.global_shift_shared_vertex_conflicts == 0
      and halo.global_shift_uses_formula == "s[i]->mt[i], t[i]->t1[i]+t0[i+1]")
check("D missing halo", not halo.missing_halo_map_defined
      and halo.missing_halo_tokens == (("mt", 2), ("t0", 2)))
check("D repaired by halo", halo.one_step_halo_repairs_map)
check("D disjoint rejected", halo.disjoint_copy_overlap_basis_cells == 0
      and halo.interacting_overlap_basis_cells == 32
      and not halo.disjoint_substitution_satisfies_descent)
for label, rejected in work.focused_attacks(report):
    attack("D rejects " + label, rejected)
check("D fourteen attacks", ATTACK_PASS == 14)

section("E. Descent and exact scope")
check("E parent Work224", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("E exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("E Theory12 immutable", sha("theory-12.md") == THEORY12)
check("E Ledger12 immutable", sha("theorem-ledger-12.json") == LEDGER12)
check("E summary", (report.nonzero_corrected_square_count,
      report.exact_overlap_descent_count) == (4, 1))
check("E seven nonclaims", len(report.nonclaims) == 7)
check("E no failures", FAIL == 0, FAIL)

print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL: raise SystemExit(1)
