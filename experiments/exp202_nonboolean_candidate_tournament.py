#!/usr/bin/env python3
"""Experiment 202: Work-187 non-Boolean tournament release gate."""

from __future__ import annotations

from dataclasses import replace
from collections import Counter
import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp202 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import nonboolean_candidate_tournament as work  # noqa: E402
from apoly import polygraph as pg  # noqa: E402


ROOT_COMMIT = "2403f23"
EXPECTED_SOURCE_HASH = "cae7037967920b27be8d3bd7c5e4fa0383cdacc263137edecff7f06ed0fca746"
EXPECTED_SCOPE = {
    "apoly/nonboolean_candidate_tournament.py",
    "experiments/exp202_nonboolean_candidate_tournament.py",
    "work-187.md",
}
PASS = FAIL = ATTACK_PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}")


def check(label: str, condition: object, detail: object = "") -> None:
    global PASS, FAIL
    if condition is True:
        PASS += 1
        print(f"  [PASS] {label}")
    else:
        FAIL += 1
        print(f"  [FAIL] {label}: {detail}")


def attack(label: str, condition: object, detail: object = "") -> None:
    global ATTACK_PASS, FAIL
    if condition is True:
        ATTACK_PASS += 1
        print(f"  [PASS] {label}")
    else:
        FAIL += 1
        print(f"  [FAIL] {label}: {detail}")


def git(*args: str) -> str:
    return subprocess.run(("git", *args), cwd=ROOT, check=True,
                          capture_output=True, text=True).stdout.strip()


report = work.build_work187_nonboolean_tournament_report()

section("A. Frozen tournament surface")
source_hash = hashlib.sha256(
    (ROOT / "apoly/nonboolean_candidate_tournament.py").read_bytes()
).hexdigest()
check("A source hash", source_hash == EXPECTED_SOURCE_HASH, source_hash)
check("A report verifies", work.verify_work187_nonboolean_tournament_report(report))
check("A identifier exact", report.identifier == work.WORK187_IDENTIFIER)
check("A digest frozen", report.digest == work.EXPECTED_REPORT_DIGEST, report.digest)
check("A four narrow source pins", len(report.source_pins) == 4)

section("B. Fresh native inventory")
fiber = pg.build_x_fiber()
cells, unresolved = pg.build_branching_cells(fiber)
shape_census = tuple(sorted(Counter(
    (len(cell.left), len(cell.right)) for cell in cells
).items()))
check("B 50 vertices", len(fiber.vertices) == report.native_vertex_count == 50)
check("B 111 edge tokens", len(fiber.edges) == report.native_edge_token_count == 111)
check("B 83 literal two-cells", len(cells) == report.native_two_cell_count == 83)
check("B no unresolved branchings", unresolved == ())
check("B route census exact", shape_census == report.native_route_shape_census)
check("B 48 non-cubical cells", report.nonboolean_cell_count == 48)
check("B 35 square-shaped cells excluded", len(cells) - report.nonboolean_cell_count == 35)

section("C. Token and semantic fidelity")
fresh_witnesses = tuple(work.native_cell_witness(fiber, cell) for cell in cells)
nonboolean = tuple(row for row in fresh_witnesses if row.route_lengths != (2, 2))
check("C all paths composable", all(row.paths_composable for row in nonboolean))
check("C all endpoints exact", all(row.endpoint_exact for row in nonboolean))
check("C every boundary edge token distinct", all(row.edge_tokens_distinct
                                                     for row in nonboolean))
check("C every polygon vertex token distinct", all(row.boundary_vertices_distinct
                                                     for row in nonboolean))
check("C all boundary semantics exact", all(row.semantic_equal_on_boundary
                                              for row in nonboolean))
check("C all 48 fillers supplied", all(row.supplied_native_two_cell
                                        for row in nonboolean))
check("C all tokenized boundaries regular", all(row.regular_tokenized_cw_boundary
                                                  for row in nonboolean))
check("C no proof role inferred", not any(row.proof_role_claimed
                                           for row in nonboolean))

section("D. Candidate classes")
bigon, triangle, quadrilateral = report.candidates
check("D class counts", tuple(row.instance_count for row in report.candidates)
      == (33, 9, 6))
check("D boundary sizes", tuple(row.minimum_boundary_edges
                                 for row in report.candidates) == (2, 3, 4))
check("D bigons retain parallel-edge CW data", bigon.regular_tokenized_cw_count == 33)
check("D bigons are not ordinary simplices", bigon.ordinary_simplicial_count == 0)
check("D all triangles ordinary", triangle.ordinary_simplicial_count == 9)
check("D all asymmetric quadrilaterals ordinary",
      quadrilateral.ordinary_simplicial_count == 6)
check("D triangles and quadrilaterals eligible",
      tuple(row.eligible_for_ordinary_directed_probe for row in report.candidates)
      == (False, True, True))
check("D all cone preconditions", all(row.cone_subdivision_ready_count
                                       == row.instance_count for row in report.candidates))
check("D no metric demanded", all(row.canonical_metric_demands == 0
                                    for row in report.candidates))
check("D deferred candidates have reopening witnesses",
      bool(bigon.reopening_witness and quadrilateral.reopening_witness))

section("E. Evidence-led selection")
selected = report.selected_witness
decision = report.decision
check("E unique winning shape", decision.selection_unique)
check("E triangle selected", decision.selected_shape == "native triangle")
check("E least selected id", decision.selected_cell_id == min(triangle.cell_ids) == 23)
check("E two-versus-one route", selected.route_lengths == (2, 1))
check("E literal edge tokens", (selected.left_edge_tokens,
      selected.right_edge_tokens) == ((27, 45), (29,)))
check("E oriented signed boundary", selected.signed_boundary == (28, 46, -30))
check("E three literal state vertices", selected.polygon_vertices == (11, 20, 10))
check("E exact value x", selected.semantic_value == "x")
check("E construction target named", "integral local chain identity"
      in decision.construction_target)

section("F. Coupled-color negative control")
shell = report.open_shell
check("F colored ranks retained", shell.colored_chain_ranks == (5, 9, 3))
check("F colored homology retained", shell.colored_homology_free_ranks == (1, 2, 0))
check("F three supplied squares", shell.supplied_square_count == 3)
check("F eight subsets but five outcomes",
      (shell.subset_count, shell.distinct_outcome_count) == (8, 5))
check("F colored top boundary remains nonzero", shell.colored_top_boundary_nonzero)
check("F no joint three-cell", not shell.supplied_joint_three_cell
      and not shell.inferred_joint_three_cell)
check("F exact reopening witness", bool(shell.reopening_witness))

section("G. Discovery boundary")
check("G metric policy is noncanonical", "not inferred" in report.metric_policy)
check("G native cell role retained", "retained as such" in report.cell_role_policy)
check("G alternatives not killed", not decision.alternatives_permanently_rejected)
check("G selected cell not promoted to proof", not selected.proof_role_claimed)
check("G eight explicit nonclaims", len(report.nonclaims) == 8)

section("H. Focused mutation rejection")
for label, rejected in work.focused_attacks(report):
    attack(f"H rejects {label}", rejected)
attack("H corrupt seal rejected", not work.verify_work187_nonboolean_tournament_report(
    replace(report, digest="0" * 64), check_files=False,
))

section("I. Lineage and scope")
check("I rooted at Work 186", subprocess.run(
    ("git", "merge-base", "--is-ancestor", ROOT_COMMIT, "HEAD"), cwd=ROOT,
).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", ROOT_COMMIT).splitlines()))
check("I exact Work-187 scope", changed == EXPECTED_SCOPE, sorted(changed))
check("I Work report present", (ROOT / "work-187.md").is_file())

print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
