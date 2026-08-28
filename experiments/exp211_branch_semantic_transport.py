#!/usr/bin/env python3
"""Experiment 211: Work-196 branch-semantic-transport release gate."""

from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp211 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import branch_semantic_transport as work  # noqa: E402


PARENT_COMMIT = "b64085792e3b3e255981a0757410bb17fe5e32b0"
EXPECTED_SOURCE_HASH = "72449c80fd76e62f012f674f8be01112f146492064d113dbac3ba5a87311c1d2"
EXPECTED_SCOPE = {
    "apoly/branch_semantic_transport.py",
    "experiments/exp211_branch_semantic_transport.py",
    "work-196.md",
}
PASS = FAIL = ATTACK_PASS = 0


def section(title: str) -> None:
    print("\n" + title + "\n" + "-" * len(title))


def check(label: str, condition: object, detail: object = "") -> None:
    global PASS, FAIL
    if condition is True:
        PASS += 1
        print("  [PASS] " + label)
    else:
        FAIL += 1
        print("  [FAIL] " + label + ": " + str(detail))


def attack(label: str, condition: object) -> None:
    global ATTACK_PASS
    check(label, condition)
    ATTACK_PASS += condition is True


def git(*arguments: str) -> str:
    result = subprocess.run(("git", *arguments), cwd=ROOT, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.stdout.strip() if result.returncode == 0 else ""


report = work.build_work196_branch_semantic_transport_report()

section("A. Frozen branch cut")
actual_hash = hashlib.sha256((ROOT / "apoly/branch_semantic_transport.py").read_bytes()).hexdigest()
check("A source hash", actual_hash == EXPECTED_SOURCE_HASH, actual_hash)
check("A identifier", report.identifier == work.WORK196_IDENTIFIER)
check("A report verifies", work.verify_work196_branch_semantic_transport_report(report))
check("A digest", report.digest == work.EXPECTED_REPORT_DIGEST)
check("A four source pins", len(report.source_pins) == 4)
for path, expected in report.source_pins:
    check("A pin " + path,
          hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == expected)

section("B. Work-150 chart data retained")
charts = report.chart_source
check("B source digest", charts.work150_report_digest
      == "0610f42701a7e10f8820d260b942389325fc2605769a82c516726835a1e01f15")
check("B two patches eighteen sheets", (charts.named_patch_count,
      charts.named_sheet_sample_count) == (2, 18))
check("B overlap components", charts.overlap_components
      == ("upper-half-plane", "lower-half-plane"))
check("B transition shifts", charts.overlap_sheet_shifts == (0, 1))
check("B both transitions match", charts.transition_match_count == 2)
check("B seam alignment", charts.upper_identity_matches_cycle_nonsingular_edges
      and charts.lower_swap_matches_cycle_seam)
check("B patch maps exact", charts.patch_map_count == 2 and charts.patch_map_failures == 0)
check("B no global branch", not charts.global_branch_selected)
check("B no complex compiler", not charts.complex_eml_compiler_claimed)

section("C. Cellular local system")
local = report.local_system
check("C base circle", (local.base_vertex_count, local.base_edge_count,
      local.base_cycle_boundary_rank, local.base_homology_free_ranks)
      == (8, 8, 7, (1, 1)))
check("C two-sheet fiber", local.sheet_fiber == (0, 1))
check("C one seam cocycle", local.transition_cocycle == (0, 0, 0, 0, 0, 0, 0, 1))
check("C odd parity", local.transition_parity == 1)
check("C sixteen states and edges", (len(local.states), len(local.lifted_edges)) == (16, 16))
check("C unique lifts", local.unique_edge_lift_failures == 0)
check("C connected sixteen-cycle", (local.total_component_count,
      local.total_component_sizes, local.total_space_is_sixteen_cycle) == (1, (16,), True))
check("C two-to-one projection", local.projection_two_to_one)
check("C deck laws", local.deck_map_free and local.deck_map_involutive
      and local.deck_commutes_with_projection and local.deck_commutes_with_transport)
check("C one turn swaps", local.one_turn_sheet_permutation == (1, 0)
      and local.one_turn_is_deck_swap)
check("C two turns close", local.two_turn_sheet_permutation == (0, 1)
      and local.two_turn_closes)
check("C cellular monodromy computed", local.finite_cellular_monodromy_computed)
check("C no analytic overclaim", not local.analytic_monodromy_theorem_claimed)
check("C all states exact", all(row.all_views_equal and row.squares_to_base
                                  for row in local.states))
check("C every root lift increments", all(row.root_phase_increment_mod16 == 1
                                            for row in local.lifted_edges))

section("D. Four representations and jets")
views = report.representations
check("D four views", views.view_order == (
    "algebraic relation", "two-sheet cover", "EML root macro", "named local germ",
))
check("D three maps", len(views.adjacent_map_names) == 3)
check("D state comparisons", (views.adjacent_state_checks,
      views.adjacent_state_failures) == (48, 0))
check("D inverse comparisons", (views.adjacent_inverse_checks,
      views.adjacent_inverse_failures) == (48, 0))
check("D edge naturality", (views.edge_naturality_checks,
      views.edge_naturality_failures) == (48, 0))
check("D sheet labels retained", views.all_maps_sheet_preserving)
check("D no global function", not views.direct_global_single_valued_root_map_claimed)
check("D named germs not sheaf", not views.sheaf_of_analytic_germs_constructed)
jets = report.jets
check("D jet formula", jets.jet_formula == "dy/dx=1/(2y)")
check("D jet view agreement", (jets.relation_macro_checks,
      jets.relation_macro_failures, jets.macro_germ_checks,
      jets.macro_germ_failures) == (16, 0, 16, 0))
check("D jet edge transport", (jets.edge_transport_checks,
      jets.edge_transport_failures) == (16, 0))
check("D jet deck transport", (jets.deck_checks, jets.deck_failures) == (16, 0))
check("D loop sends jet to partner", jets.one_loop_jet_is_deck_partner)
check("D jet undefined at zero", not jets.discriminant_jet_defined)

section("E. Computable obstruction")
obstruction = report.obstruction
check("E nonzero H1 class", obstruction.cocycle_closed_on_graph
      and obstruction.h1_class_parity == 1 and obstruction.h1_class_nonzero)
check("E exhaustive section screen", (obstruction.zero_cochain_count,
      obstruction.compatible_section_count, obstruction.minimum_section_edge_failures)
      == (256, 0, 1))
check("E no cellular section", obstruction.no_cellular_section)
check("E erasure fibers", (obstruction.branch_erased_object_count,
      obstruction.branch_aware_object_count, obstruction.branch_erasure_collision_count,
      obstruction.maximum_erasure_fiber) == (8, 16, 8, 2))
check("E square values survive erasure", (obstruction.square_value_checks,
      obstruction.square_value_failures) == (16, 0))
check("E holonomy does not", obstruction.branch_erasure_forgets_holonomy)
check("E bounded no-section only", not obstruction.analytic_global_no_section_claimed)

section("F. Discriminant and attacks")
zero = report.discriminant
check("F relation contains zero", zero.relation_contains_point)
check("F derivative vanishes", zero.derivative_in_y == 0 and zero.derivative_vanishes)
check("F cover excludes zero", zero.nonzero_cover_excludes_point)
check("F macro/germ/jet absent", not zero.eml_log_macro_defined
      and not zero.local_germ_transport_defined and not zero.first_jet_defined)
check("F no extension or etale claim", not zero.local_system_extended_over_point
      and not zero.etale_claim_at_point)
for label, rejected in work.focused_attacks(report):
    attack("F rejects " + label, rejected)

section("G. Lineage and scope")
check("G descends from Work 195", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT_COMMIT, "HEAD"), cwd=ROOT,
).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT_COMMIT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("G exact scope", changed == EXPECTED_SCOPE, sorted(changed ^ EXPECTED_SCOPE))
check("G report exists", (ROOT / "work-196.md").is_file())
check("G predecessors immutable", not {"theory-10.md", "theorem-ledger-10.json"} & changed)
check("G eleven attacks", ATTACK_PASS == 11)
check("G no failures", FAIL == 0, FAIL)

print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
