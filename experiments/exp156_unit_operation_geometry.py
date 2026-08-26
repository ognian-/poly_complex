#!/usr/bin/env python3
"""Experiment 156: Work-141 unit operation geometry release gate."""

from __future__ import annotations

from dataclasses import replace
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


if len(sys.argv) != 1:
    raise SystemExit("exp156 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]

try:
    import sage.all  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP156_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP156_REEXEC"] = "1"
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    os.execve(
        loader,
        (
            str(loader), "--library-path",
            ":".join((
                str(glibc_root / "lib64"),
                str(glibc_root / "usr/lib64"),
                str(scientific_root / "lib"),
            )),
            str(python), str(Path(__file__).resolve()),
        ),
        environment,
    )

sys.path.insert(0, str(ROOT))

from apoly import operation_fold as core  # noqa: E402
from apoly import unit_operation_geometry as work  # noqa: E402
from apoly import unit_operation_geometry_review as review  # noqa: E402


EXPECTED_HASHES = {
    "apoly/unit_operation_geometry.py":
        "4f38302a70d6c3be8268cb8bfc7601210a93cc13995f141750398bf743bbfdf5",
    "apoly/unit_operation_geometry_review.py":
        "68970f4db2960bcba9b3b3cd901a7e53e0ec58b242affd4fc77195971bebe6e1",
    "env-lean/EnvLean/UnitOperationGeometry.lean":
        "beb0c26fac878c081e21d498863207124d804774f2e61713911afc5145bd8b76",
}

PASS = 0
FAIL = 0
ATTACK_PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: object, detail: object = "") -> None:
    global PASS, FAIL
    if condition is True:
        PASS += 1
        print(f"  [PASS] {label}", flush=True)
    else:
        FAIL += 1
        suffix = f" -- {detail}" if detail != "" else ""
        print(f"  [FAIL] {label}{suffix}", flush=True)


def attack(label: str, condition: object, detail: object = "") -> None:
    global ATTACK_PASS
    check(label, condition, detail)
    if condition is True:
        ATTACK_PASS += 1


def file_sha(relative: str) -> str:
    return hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()


section("A. Frozen Work-141 cut")

for relative, expected in EXPECTED_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", actual == expected, actual)

report = work.build_work141_unit_operation_geometry_report()
reviewed = review.build_unit_operation_geometry_review()
check("A production validates on the frozen record",
      work.verify_work141_unit_operation_geometry_report(
          report, replay_sources=False,
      ))
check("A direct changed-cone pins replay",
      work.verify_work141_unit_operation_geometry_report(
          report, replay_sources=True,
      ))
check("A production digest is frozen",
      report.digest == work.EXPECTED_REPORT_DIGEST
      == "912ae2e88f697697385c6d4c64fe5f0119a67f0586c6c25c57ffcd75c4639402",
      report.digest)
check("A clean reconstruction digest is frozen",
      reviewed.clean_room.digest == review.EXPECTED_REVIEW_DIGEST
      == "2b8edf32f58b5e1b5f2f80d2cd385c9ff3c503c5c42fee3e44f4db3a3cc35d63",
      reviewed.clean_room.digest)
check("A combined review digest is frozen",
      reviewed.digest
      == "2fa05c65f72806a51a924bda1ef0eb4dc852010974b0eca477a68cbf06c2fe5f",
      reviewed.digest)
check("A claims and boundaries remain scoped",
      len(report.promoted_claims) == 5
      and len(report.retained_nonclaims) == 6
      and not report.work2_imported)


section("B. Work-44 state metrics and cell shapes")

w44 = report.work44
check("B native inventory retains parallel operation tokens",
      (w44.vertex_count, w44.edge_token_count, w44.native_cell_count)
      == (50, 111, 83)
      and w44.directed_metric.edge_tokens_retained
      and w44.undirected_metric.edge_tokens_retained)
check("B directed distances and diameter are exact",
      w44.directed_metric.distance_census
      == ((1, 81), (2, 81), (3, 55), (4, 6))
      and w44.directed_metric.strict_pair_count == 223
      and w44.directed_metric.diameter == 4)
check("B directed geodesic edge-word multiplicities are exact",
      w44.directed_metric.geodesic_multiplicity_census
      == ((1, 92), (2, 78), (3, 13), (4, 20), (6, 20)))
check("B undirected metric is a distinct six-diameter object",
      w44.undirected_metric.distance_census
      == ((1, 81), (2, 384), (3, 398), (4, 228), (5, 104), (6, 30))
      and w44.undirected_metric.diameter == 6)
check("B all 83 path-pair shapes are classified",
      w44.cell_shapes.route_shape_census
      == (((1, 1), 33), ((1, 3), 5), ((2, 1), 9),
          ((2, 2), 35), ((3, 1), 1)))
check("B only the 35 literal squares receive Q2 charts",
      w44.cell_shapes.literal_q2_count == 35
      and len(w44.cell_shapes.literal_q2_charts) == 35
      and all(row.gram_matrix == ((1, 0), (0, 1))
              and row.combinatorial_diameter == 2
              and row.euclidean_diameter_squared == 2
              for row in w44.cell_shapes.literal_q2_charts))
check("B square shape remains distinct from six disjoint cells",
      w44.cell_shapes.disjoint_independence_count == 6
      and w44.cell_shapes.overlap_square_count == 29
      and w44.cell_shapes.square_shape_distinct_from_disjoint_independence)


section("C. Work-44 links and Hodge sectors")

forward = w44.forward_link
corner = w44.corner_link
check("C forward inventory counts all directions, not only supported ones",
      forward.direction_count == 111
      and forward.supported_link_edge_count == 35)
check("C the unique forward K3 remains unfilled",
      len(forward.clique_defects) == 1
      and forward.distinguished_v4_defect.vertex == 4
      and forward.distinguished_v4_defect.direction_edge_tokens == (10, 11, 12)
      and forward.distinguished_v4_defect.supported_link_edges
          == ((10, 11, 8), (10, 12, 9), (11, 12, 10))
      and not forward.distinguished_v4_defect.native_cube_present)
check("C corner inventory counts all endpoint germs",
      (corner.germ_count, corner.square_corner_incidence_count,
       corner.supported_link_edge_count, corner.duplicate_incidence_excess)
      == (222, 140, 107, 33))
check("C full corner links are duplicate-aware and nonregular",
      corner.k3_clique_count == len(corner.missing_triangle_defects) == 12
      and len(corner.duplicate_groups) == 26
      and not corner.regular_cube_complex
      and not corner.cat0_link_criterion_applicable)
check("C full native unit Hodge data retains 21 top harmonics",
      w44.full_native_hodge.laplacian_ranks == (49, 111, 62)
      and w44.full_native_hodge.laplacian_nullities == (1, 0, 21))
check("C square and disjoint Hodge sectors differ sharply",
      w44.square_sector_hodge.laplacian_nullities == (1, 28, 1)
      and w44.disjoint_sector_hodge.laplacian_nullities == (1, 56, 0))
check("C formal Cech filler stays present but non-native",
      w44.missing_filler.simplex_vertices == (11, 20, 10)
      and w44.missing_filler.signed_boundary == (28, 47, -30)
      and w44.missing_filler.generated_cech_filler_present
      and not w44.missing_filler.native_filler_present
      and w44.missing_filler.matching_native_cell_ids == ())


section("D. Local Boolean occurrence geometry")

occurrence = report.occurrence
arities = occurrence.arities
check("D P1 through P4 chain ranks are exact",
      tuple(row.chain_ranks for row in arities)
      == ((1,), (2, 1), (5, 6, 3), (15, 31, 33, 16)))
check("D every admitted cell has its exact local cube chart",
      tuple(row.q2_chart_count for row in arities) == (0, 0, 3, 33)
      and tuple(row.q3_chart_count for row in arities) == (0, 0, 0, 16)
      and occurrence.admitted_cells_are_local_boolean_cubes
      and all(row.boolean_outcomes_distinct and row.admitted_occurrence_cell
              for arity in arities for row in arity.charts))
check("D directed occurrence distances are exact",
      tuple(row.directed_metric.distance_census for row in arities)
      == ((), ((1, 1),), ((1, 6), (2, 1)),
          ((1, 31), (2, 13), (3, 1))))
check("D P4 geodesic multiplicities expose quotient convergence",
      arities[3].directed_metric.geodesic_multiplicity_census
      == ((1, 31), (2, 3), (3, 10), (18, 1)))
check("D undirected occurrence metrics stay separate",
      arities[2].undirected_metric.distance_census == ((1, 6), (2, 4))
      and arities[3].undirected_metric.distance_census
          == ((1, 31), (2, 49), (3, 25)))


section("E. Matroid links, corner quotients, and open shells")

check("E forward links follow the bounded graphic-forest policy",
      tuple((row.vertex_count, row.edge_count, row.supported_triangle_count,
             row.k3_clique_count, len(row.missing_triangle_axes))
            for row in occurrence.forward_links_by_block_count)
      == ((0, 0, 0, 0, 0), (1, 0, 0, 0, 0),
          (3, 3, 0, 1, 1), (6, 15, 16, 20, 4)))
check("E global forward missing-triangle counts are exact",
      tuple(row.forward_missing_triangle_count for row in arities)
      == (0, 0, 1, 10))
p3_corner = arities[2].corner_link
p4_corner = arities[3].corner_link
check("E P3 full corner quotient is already nonregular",
      (p3_corner.germ_count, p3_corner.square_corner_incidence_count,
       p3_corner.supported_edge_count, p3_corner.duplicate_edge_excess,
       p3_corner.k3_clique_count, p3_corner.missing_triangle_count)
      == (12, 12, 9, 3, 2, 2))
check("E P4 full corner census is exact",
      (p4_corner.germ_count, p4_corner.square_corner_incidence_count,
       p4_corner.supported_edge_count, p4_corner.duplicate_edge_excess,
       p4_corner.cube_corner_incidence_count,
       p4_corner.supported_triangle_count,
       p4_corner.duplicate_triangle_excess, p4_corner.k3_clique_count,
       p4_corner.missing_triangle_count, p4_corner.k4_clique_count,
       p4_corner.open_tetrahedron_shell_count)
      == (62, 132, 102, 30, 128, 65, 63, 85, 20, 38, 4))
check("E three discrete P4 four-cycle shells have no Q4 fillers",
      len(arities[3].open_four_shells) == 3
      and all(row.subset_count == 16 and row.distinct_outcome_count == 12
              and row.all_merged_multiplicity == 5
              and row.all_four_q3_faces_present
              and not row.admitted_q4_cell_present
              for row in arities[3].open_four_shells))
check("E cyclic and duplicate-axis negatives collapse outcomes",
      occurrence.controls.triangle_subset_count == 8
      and occurrence.controls.triangle_distinct_outcomes == 5
      and not occurrence.controls.triangle_admitted
      and occurrence.controls.duplicate_subset_count == 4
      and occurrence.controls.duplicate_distinct_outcomes == 2
      and not occurrence.controls.duplicate_admitted)


section("F. Hodge, lineage, and non-native shadows")

check("F unit Hodge nullities distinguish P3 from P4",
      tuple(row.hodge.laplacian_nullities for row in arities)
      == ((1,), (1, 0), (1, 0, 1), (1, 0, 0, 0)))
check("F P3 cycle is harmonic with unit norm squared three",
      arities[2].hodge.distinguished_cycle_harmonic
      and arities[2].hodge.distinguished_cycle_norm_squared == 3
      and not arities[2].hodge.distinguished_rational_class_zero)
check("F P4 torsion chain has no rational harmonic class",
      arities[3].hodge.distinguished_cycle_norm_squared == 3
      and arities[3].hodge.distinguished_integral_torsion_order == 2
      and arities[3].hodge.distinguished_rational_class_zero
      and not arities[3].hodge.distinguished_cycle_harmonic)
arm = report.work137_arm
check("F arm-lineage metric has 47 exact pathwise lift failures",
      arm.metric.distance_census == ((1, 71), (2, 35), (3, 13), (4, 5))
      and arm.geodesics_unique
      and len(arm.geodesic_lift_failure_pairs) == 47
      and arm.geodesic_lift_failure_distance_census
          == ((2, 29), (3, 13), (4, 5))
      and not arm.exact_geodesic_lift_property)
parity = report.work136_parity
check("F parity is a candidate link shadow, not a cube metric",
      parity.graph_kind == "K2,2,2"
      and len(parity.candidate_edges) == 12
      and len(parity.triangle_cliques) == 8
      and parity.each_parity_lifted_count == parity.each_parity_missing_count == 4
      and not parity.native_operation_complex and not parity.native_cubical_metric)
colored = report.work132_colored
check("F static colored corners supply only four interval metrics",
      colored.static_corner_state_count == 16
      and colored.interval_metric_count == 4
      and (colored.absent_cross_axis_squares,
           colored.absent_cross_axis_cubes, colored.absent_four_cube)
          == (24, 8, 1)
      and not colored.cross_axis_cells_supplied
      and not colored.native_four_cube_metric)


section("G. Independent reconstruction and attacks")

comparison = reviewed.public_comparison
check("G clean phase does not import production",
      not reviewed.clean_room.production_module_imported_by_clean_phase)
check("G public comparison matches every typed layer",
      comparison.all_public_artifacts_match
      and comparison.production_source_exact
      and comparison.production_report_digest_exact
      and comparison.work44_exact and comparison.occurrence_exact
      and comparison.arm_lineage_exact and comparison.parity_shadow_exact
      and comparison.static_corner_exact and comparison.formal_surface_exact
      and comparison.work2_scope_exact)
check("G independent review validates",
      review.verify_unit_operation_geometry_review(reviewed))

production_attacks = work.focused_attacks(report)
for index, rejected in enumerate(production_attacks):
    attack(f"G production mutation {index + 1:02d} rejects", rejected)
review_attacks = review.focused_attack_check()
for label, rejected in review_attacks:
    attack(f"G reviewer rejects: {label}", rejected)

forged_missing = core._seal(replace(
    w44.missing_filler, native_filler_present=True, digest="",
))
forged_w44 = core._seal(replace(
    w44, missing_filler=forged_missing, digest="",
))
forged_report = core._seal(replace(report, work44=forged_w44, digest=""))
attack("G formal Cech filler cannot be promoted native",
       not work.verify_work141_unit_operation_geometry_report(
           forged_report, replay_sources=False,
       ))


section("H. Focused formal compilation")

lean_path = ROOT / "env-lean/EnvLean/UnitOperationGeometry.lean"
lean_source = lean_path.read_text()
escape = re.compile(
    r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
    re.MULTILINE,
)
check("H Lean source contains no proof escape", not escape.search(lean_source))
check("H generic metric, link, boundary, and Hodge surfaces are present",
      all(name in lean_source for name in (
          "weakEndpoint_of_strongPathwise", "cubeAxes_rightAngle",
          "MissingTriangle.not_threeFlag", "RepeatedLinkEdge.not_linkRegular",
          "closedBoundary_without_filler", "unitLaplacian_mulVec_eq_zero_iff",
          "torsion_harmonic_chain_eq_zero",
      )))
axiom_targets = re.findall(
    r"^#print axioms\s+([A-Za-z0-9_.]+)", lean_source, re.MULTILINE,
)
check("H six axiom queries are retained", len(axiom_targets) == 6,
      axiom_targets)

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob(
    "*/.lake/build/lib/lean"
))
with tempfile.TemporaryDirectory(prefix="work141-lean-") as temporary:
    output = Path(temporary) / "UnitOperationGeometry.olean"
    environment = {
        **os.environ,
        "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(item) for item in (
            ROOT / "env-lean/.lake/build/lib/lean",
            lean_root / "lib/lean", *package_paths,
        )),
    }
    command = [
        str(loader), "--library-path",
        ":".join((
            str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
            str(lean_root / "lib/lean"),
        )),
        str(lean_bin / "lean"), "-DwarningAsError=true",
        "-o", str(output), str(lean_path),
    ]
    compiled = subprocess.run(
        command, cwd=ROOT, env=environment, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
    )
    compile_succeeded = compiled.returncode == 0 and output.is_file()
check("H focused Lean compilation succeeds",
      compile_succeeded, compiled.stdout[-2500:])
check("H formal footprint has no custom proof axiom",
      "sorryAx" not in compiled.stdout
      and "declaration uses 'sorry'" not in compiled.stdout,
      compiled.stdout[-1500:])


section("I. Gate")

check("I exact negative outcomes remain discoveries",
      len(forward.clique_defects) == 1
      and corner.duplicate_incidence_excess == 33
      and p4_corner.missing_triangle_count == 20
      and len(arities[3].open_four_shells) == 3
      and len(arm.geodesic_lift_failure_pairs) == 47)
check("I no unsupported global geometry is imported",
      not corner.regular_cube_complex
      and not corner.cat0_link_criterion_applicable
      and not parity.native_cubical_metric
      and not colored.native_four_cube_metric
      and not report.work2_imported)
check("I all named adversarial attacks reject",
      ATTACK_PASS == len(production_attacks) + len(review_attacks) + 1,
      ATTACK_PASS)

print(f"\nSummary: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
