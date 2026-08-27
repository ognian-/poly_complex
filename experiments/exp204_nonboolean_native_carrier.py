#!/usr/bin/env python3
"""Experiment 204: Work-189 non-Boolean native-carrier release gate."""

from __future__ import annotations

from dataclasses import replace
import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp204 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import integral_chain as ic  # noqa: E402
from apoly import nonboolean_native_carrier as work  # noqa: E402


ROOT_COMMIT = "985f487"
EXPECTED_SOURCE_HASH = "87a478a0b2fba8d9e5935a2c22660ab1512e31a4c192173de6e43f6f778c8391"
EXPECTED_SCOPE = {
    "apoly/nonboolean_native_carrier.py",
    "experiments/exp204_nonboolean_native_carrier.py",
    "work-189.md",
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


report = work.build_work189_nonboolean_native_carrier_report()

section("A. Frozen carrier surface")
source_hash = hashlib.sha256(
    (ROOT / "apoly/nonboolean_native_carrier.py").read_bytes()
).hexdigest()
check("A source hash", source_hash == EXPECTED_SOURCE_HASH, source_hash)
check("A report verifies", work.verify_work189_nonboolean_native_carrier_report(report))
check("A identifier exact", report.identifier == work.WORK189_IDENTIFIER)
check("A digest frozen", report.digest == work.EXPECTED_REPORT_DIGEST, report.digest)
check("A six narrow source pins", len(report.source_pins) == 6)

section("B. Full native assembly")
assembly = work.build_full_carrier_assembly()
check("B assembly reconstructs literally", assembly == report.assembly)
check("B selected cell 23", assembly.selected_native_cell_id == 23)
check("B selected boundary exact", assembly.selected_native_boundary == (
    ("e27", 1), ("e45", 1), ("e29", -1),
))
check("B native ranks", assembly.native_chain_ranks == (50, 111, 83))
check("B subdivided ranks", assembly.subdivided_chain_ranks == (51, 114, 85))
check("B 82 retained faces", len(assembly.retained_native_face_ids) == 82
      and 23 not in assembly.retained_native_face_ids)
check("B one new carrier vertex", assembly.new_vertex_tokens == ("b23",))
check("B three radial edges", assembly.new_edge_tokens == ("r11", "r20", "r10"))
check("B three replacement faces", assembly.new_face_tokens == ("t27", "t45", "t29"))
check("B all original tokens preserved", (
    assembly.original_vertex_tokens_preserved,
    assembly.original_edge_tokens_preserved,
) == (50, 111))
check("B selected boundary preserved", assembly.selected_boundary_preserved)

section("C. Integral carrier topology")
check("C native certificate valid", ic.integral_chain_certificate_valid(
    assembly.native_certificate))
check("C subdivided certificate valid", ic.integral_chain_certificate_valid(
    assembly.subdivided_certificate))
check("C native boundary ranks", assembly.native_certificate.boundary_ranks == (49, 62))
check("C subdivided boundary ranks",
      assembly.subdivided_certificate.boundary_ranks == (50, 64))
check("C native homology", assembly.native_homology == (
    (1, ()), (0, ()), (21, ()),
))
check("C subdivided homology", assembly.subdivided_homology
      == assembly.native_homology)
check("C subdivision-map ranks", assembly.subdivision_map_ranks == (50, 111, 83))
check("C both chain-map squares", assembly.subdivision_chain_map_checks == (True, True))
check("C H2 Smith diagonal unimodular",
      assembly.h2_coordinate_smith_diagonal == (1,) * 21)
check("C H2 determinant one", assembly.h2_coordinate_determinant == 1)
check("C integral homology isomorphism", assembly.integral_homology_isomorphism)
check("C no arbitrary subdivision theorem",
      not assembly.arbitrary_native_subdivision_theorem_claimed)

section("D. Local link topology")
links = work.build_local_links()
check("D links reconstruct literally", links == report.local_links)
check("D center link f-vector", links.center_link_f_vector == (3, 3))
check("D center degrees two", links.center_link_degree_census == ((2, 3),))
check("D center girth three", links.center_link_girth == 3)
check("D center link circle homology", links.center_link_homology
      == ((1, ()), (1, ())))
check("D three boundary links", links.boundary_link_count == 3)
check("D boundary-link f-vector", links.boundary_link_f_vector == (3, 2))
check("D boundary links interval homology", links.boundary_link_homology
      == ((1, ()), (0, ())))
check("D link certificates exact", ic.integral_chain_certificate_valid(
    links.center_link_certificate) and ic.integral_chain_certificate_valid(
    links.boundary_link_certificate))
check("D local subdivision regular", links.local_subdivision_regular)

section("E. Global regularity boundary")
regularity = report.global_regularity
check("E selected native cell regular", regularity.selected_native_cell_regular)
check("E selected subdivision regular", regularity.selected_subdivision_regular)
check("E 33 native bigons retained", regularity.native_bigons_retained == 33)
check("E full carrier not ordinary simplicial",
      not regularity.full_carrier_is_ordinary_simplicial_complex)
check("E square-corner excess retained",
      regularity.work141_square_corner_duplicate_excess == 33)
check("E 26 duplicate groups", regularity.work141_duplicate_corner_groups == 26)
check("E 12 missing link triangles", regularity.work141_missing_link_triangles == 12)
check("E not a regular cube complex", not regularity.global_regular_cube_complex)
check("E global CAT link test inapplicable",
      not regularity.global_cat0_link_criterion_applicable)
check("E local does not imply global", not regularity.local_regular_implies_global_regular)

section("F. Declared unit-chain Hodge data")
hodge = report.hodge
check("F native ranks", hodge.native_laplacian_ranks == (49, 111, 62))
check("F native nullities", hodge.native_laplacian_nullities == (1, 0, 21))
check("F native traces", hodge.native_laplacian_traces == (222, 479, 257))
check("F subdivided ranks", hodge.subdivided_laplacian_ranks == (50, 114, 64))
check("F subdivided nullities", hodge.subdivided_laplacian_nullities == (1, 0, 21))
check("F subdivided traces", hodge.subdivided_laplacian_traces == (228, 491, 263))
check("F nullities equal Betti", hodge.nullities_match_betti)
check("F top subdivision scales selected face by three",
      hodge.subdivision_gram_diagonal_census[-1] == ((1, 82), (3, 1)))
check("F top map nonisometric", hodge.top_map_nonisometric)
check("F unit spectra not invariant", not hodge.unit_hodge_spectra_equal)
check("F no weighted DEC or canonical Hodge", not hodge.weighted_dec_constructed
      and not hodge.canonical_hodge_claimed)

section("G. Metric declarations")
metrics = report.metrics
flat, cone = metrics.declarations
check("G same unit boundary", metrics.same_boundary_unit_lengths)
check("G flat radial square one-third", flat.radial_edge_squared_length == (1, 3))
check("G cone radial square one", cone.radial_edge_squared_length == (1, 1))
check("G center cosines differ", (flat.center_angle_cosine,
      cone.center_angle_cosine) == ((-1, 2), (1, 2)))
check("G flat total angle two pi", flat.center_total_angle_over_pi == (2, 1))
check("G cone total angle pi", cone.center_total_angle_over_pi == (1, 1))
check("G curvature differs", flat.center_curvature_over_pi == (0, 1)
      and cone.center_curvature_over_pi == (1, 1))
check("G local CAT behavior differs", flat.local_cat0_at_center
      and not cone.local_cat0_at_center and metrics.local_cat_behavior_differs)
check("G semantics and chains unchanged", all(not row.source_semantics_changed
      and not row.chain_complex_changed for row in (flat, cone)))
check("G no canonical metric", not metrics.canonical_metric_selected)
check("G no global CAT claim", not metrics.global_cat0_claimed)

section("H. Filler and torsion discipline")
boundary = report.boundary_discipline
check("H no declared three-cells", not boundary.full_carrier_has_declared_three_cells)
check("H 21 H2 generators persist", (boundary.native_h2_free_rank,
      boundary.subdivided_h2_free_rank) == (21, 21))
check("H no inferred filling", boundary.h2_classes_filled_by_inferred_three_cells == 0)
check("H this carrier torsion-free", boundary.this_carrier_integrally_torsion_free)
check("H no global torsion claim", not boundary.global_torsion_freeness_claimed)
check("H local dual source-supported", boundary.local_dual_filler_source_supported)
check("H Work-144 remains unfilled", not boundary.work144_joint_colored_filler_present)
check("H two Work-186 controls retained",
      boundary.work186_missing_higher_filler_controls == 2)
check("H closed boundary not enough", not boundary.closed_boundary_implies_filler_claimed)

section("I. Focused mutation rejection")
for label, rejected in work.focused_attacks(report):
    attack(f"I rejects {label}", rejected)
attack("I corrupt seal rejected", not work.verify_work189_nonboolean_native_carrier_report(
    replace(report, digest="0" * 64), check_files=False,
))

section("J. Lineage and scope")
check("J rooted at Work 188", subprocess.run(
    ("git", "merge-base", "--is-ancestor", ROOT_COMMIT, "HEAD"), cwd=ROOT,
).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", ROOT_COMMIT).splitlines()))
check("J exact Work-189 scope", changed == EXPECTED_SCOPE, sorted(changed))
check("J Work report present", (ROOT / "work-189.md").is_file())

print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
