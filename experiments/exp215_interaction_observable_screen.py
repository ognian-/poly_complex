#!/usr/bin/env python3
"""Experiment 215: Work-200 interaction-observable release gate."""
from __future__ import annotations
from dataclasses import asdict
from fractions import Fraction
import hashlib
from pathlib import Path
import subprocess
import sys

if len(sys.argv) != 1: raise SystemExit("exp215 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT))
from apoly import interaction_observable_screen as work  # noqa: E402

PARENT = "b06510c49f7dafb3dea90e9e51ceaf730ce2aed2"
SOURCE_HASH = "969f2fde79216739117dcd481adf01d31cc954e0dcbb9b0133c1a3a82b9e9a73"
SCOPE = {"apoly/interaction_observable_screen.py",
         "experiments/exp215_interaction_observable_screen.py", "work-200.md"}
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

r = work.build_work200_interaction_observable_screen_report()
section("A. Frozen observable cut")
h = hashlib.sha256((ROOT / "apoly/interaction_observable_screen.py").read_bytes()).hexdigest()
check("A source hash", h == SOURCE_HASH, h)
check("A identifier", r.identifier == work.WORK200_IDENTIFIER)
check("A report verifies", work.verify_work200_interaction_observable_screen_report(r))
check("A digest", r.digest == work.EXPECTED_REPORT_DIGEST)
check("A six pins", len(r.source_pins) == 6)
for path, expected in r.source_pins:
    check("A pin " + path, hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == expected)

section("B. Jacobians and stability")
j = r.jacobian_stability
check("B EML derivative agrees", j.eml_expanded_derivative
      == j.eml_shared_derivative == "e-1" and j.eml_chain_rule_exact)
check("B EML error correlation differs", (j.eml_expanded_independent_error_coefficient,
      j.eml_shared_correlated_error_coefficient, j.eml_shared_error_advantage)
      == ("e+2", "e", 2))
check("B COPY gradient exact", j.factor_named_gradient == (0, 2, 2)
      and j.factor_fresh_gradient == (1, 2, -1, 2)
      and j.copy_pullback_gradient == j.factor_named_gradient
      and j.copy_chain_rule_exact)
check("B COPY stability correlation", (j.factor_independent_error_coefficient,
      j.factor_copy_correlated_error_coefficient, j.factor_copy_error_advantage)
      == (6, 4, 2))
check("B no stability conflation", not j.equal_function_forces_equal_error_model)
b = r.branch_conditioning
check("B root derivative profile", b.derivative_magnitudes
      == (Fraction(1, 2), 1, 2, 4) and b.strictly_worsens_toward_discriminant)
check("B branch jets transport", b.work196_jet_transport_failures == 0
      and b.work196_deck_jet_partner)
check("B discriminant excluded", not b.derivative_defined_at_discriminant
      and not b.bounded_conditioning_near_discriminant_claimed)

section("C. Directed paths")
p = r.paths
check("C triangle excess", (p.triangle_cell, p.triangle_route_lengths,
      p.triangle_path_excess) == (23, (2, 1), 1))
check("C square geodesic tie", (p.square_cell, p.square_route_lengths,
      p.square_path_excess) == (31, (2, 2), 0))
check("C sharing reduces work not depth", (p.eml_expanded_primitive_count,
      p.eml_shared_primitive_count, p.eml_expanded_depth, p.eml_shared_depth)
      == (3, 2, 2, 2))
check("C HDAG shortest profile", p.hdag_minimum_length_profile
      == ((0, 1), (1, 3), (2, 2)))
check("C HDAG excess profile", p.hdag_excess_profile == ((0, 10), (2, 30))
      and (p.hdag_total_excess, p.hdag_maximum_excess) == (60, 2))
check("C endpoint not path cost", not p.equal_endpoints_force_equal_path_cost)

section("D. Fold distortion")
e, f = r.eml_distortion, r.factor_distortion
check("D EML distance profile", e.distance_decrease_profile
      == ((0, 21), (1, 42), (2, 7)) and e.release_nonexpanding_failures == 0)
check("D EML cone/distortion coexist", e.cone_acyclic
      and e.maximum_additive_distance_decrease == 2
      and e.identified_unordered_pairs == 21
      and not e.zero_distortion_forced_by_acyclic_cone)
check("D factor distance profile", f.distance_decrease_profile
      == ((0, 3), (2, 3)) and f.release_nonexpanding_failures == 0)
check("D factor cone/distortion coexist", f.cone_acyclic
      and f.maximum_additive_distance_decrease == 2
      and f.identified_unordered_pairs == 3
      and not f.zero_distortion_forced_by_acyclic_cone)

section("E. Hodge and curvature")
g = r.geometry
check("E native disk", g.chain_ranks == (5, 6, 2) and g.betti_numbers == (1, 0, 0))
check("E Hodge nullities", g.hodge_nullities_agree and tuple(
      tuple(row.nullity for row in declaration.degrees)
      for declaration in g.hodge_declarations) == ((1, 0, 0), (1, 0, 0)))
check("E Hodge traces differ", g.hodge_traces_differ and tuple(
      tuple(row.trace for row in declaration.degrees)
      for declaration in g.hodge_declarations)
      == ((12, 19, 7), (Fraction(21, 2), Fraction(47, 2), 13)))
check("E same unit edges", g.same_unit_edge_lengths)
check("E curvature moves", g.curvature_distributions_differ)
check("E Gauss--Bonnet retained", g.total_curvature_agrees and all(
      row.total_curvature_over_pi == 2 and row.gauss_bonnet_disk_exact
      for row in g.curvature_declarations))
check("E no canonical geometry", not g.incidence_selects_unique_hodge_metric
      and not g.unit_lengths_select_unique_face_angles)

section("F. Cost and affine controls")
c0, c1 = r.cost_models
check("F opposite cost winners", c0.winner == "eml-shared"
      and c1.winner == "eml-expanded")
check("F exact scores", tuple(tuple(row.score for row in cost.candidates)
      for cost in r.cost_models) == ((30, 21), (3, 6)))
check("F same semantics/Jacobian", all(cost.same_semantics_and_derivative
      and cost.cost_is_declared_not_intrinsic for cost in r.cost_models))
a = r.affine_comparison
check("F bounded domain/dependencies", len(a.iteration_domain) == 6
      and len(a.dependence_relation) == 4)
check("F two legal schedules", a.legal_schedule_count == 2
      and tuple(row.dependence_failures for row in a.schedules) == (0, 0, 4))
check("F schedules retain instances", a.legal_schedules_retain_instance_set)
check("F distributivity exact", a.exact_polynomial_equality
      and a.decomposition_changes_operation_instances)
check("F schedule differs from decomposition", not a.distributivity_is_affine_schedule_change
      and a.bounded_existing_technique_comparison)

section("G. Controls and attacks")
check("G controls remain open", not any(asdict(r.controls).values()))
check("G relation counts", (len(r.surviving_relations), len(r.counterexamples),
      len(r.nonclaims)) == (7, 7, 8))
for label, rejected in work.focused_attacks(r): attack("G rejects " + label, rejected)

section("H. Lineage and scope")
check("H descends Work199", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("H exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("H report", (ROOT / "work-200.md").is_file())
check("H immutable", not {"theory-10.md", "theorem-ledger-10.json"} & changed)
check("H attacks", ATTACK_PASS == 14)
check("H no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL: raise SystemExit(1)
