#!/usr/bin/env python3
"""Experiment 178: Work-163 Cech comparison-cell release gate."""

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
    raise SystemExit("exp178 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import cech_comparison_cells as work
from apoly import cech_comparison_cells_review as review


EXPECTED_HASHES = {
    "apoly/cech_comparison_cells.py":
        "0498d2fa58e0eff2510f5bba8bae3824fd4dc4564b7e631b7163b6faa7fb91b0",
    "apoly/cech_comparison_cells_review.py":
        "c350953dee1577490bef1cb497294fd645544e5a15ae3538a6e971f860993c8f",
    "env-lean/EnvLean/CechComparisonCells.lean":
        "5dcf1ac03748b64c328728713a35263e826d6561775d41bc6ca185d13edb283a",
}
PASS = FAIL = ATTACK_PASS = 0


def section(title):
    print(f"\n{title}\n{'-' * len(title)}")


def check(label, condition, detail=""):
    global PASS, FAIL
    if condition is True:
        PASS += 1
        print(f"  [PASS] {label}")
    else:
        FAIL += 1
        print(f"  [FAIL] {label}: {detail}")


def attack(label, condition):
    global ATTACK_PASS
    check(label, condition)
    ATTACK_PASS += int(condition is True)


def file_sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


section("A. Frozen Work-163 cut")
for path, expected in EXPECTED_HASHES.items():
    actual = file_sha(path)
    check(f"A hash {path}", actual == expected, actual)
report = work.self_check()
check("A production verifies", work.verify_work163_cech_comparison_cells_report(report))
check("A identifier exact", report.identifier
      == "Coh_poly/work163-cech-comparison-cells/v1")
check("A digest frozen", report.digest == work.EXPECTED_REPORT_DIGEST
      == "0a6572bd624de2995beb522930268bd728160f74091a1c3fb2fcce517fa10bd5")
check("A five panels", report.panel_count == 5)
check("A 1997 supplied cells", report.supplied_comparison_cell_count == 1997)
check("A no boundary failure", report.supplied_cell_boundary_failure_count == 0)


section("B. Exact Cech census")
expected = (
    ("root-erasure", 18, 14, ((1, 10), (2, 4)), 26, 42, 298),
    ("path-sink", 8, 4, ((1, 2), (2, 1), (4, 1)), 22, 74, 42),
    ("factor", 81, 27, ((3, 27),), 243, 729, 6318),
    ("coefficient-work2", 16, 2, ((8, 2),), 128, 1024, 128),
    ("coefficient-current", 8, 2, ((4, 2),), 32, 128, 32),
)
for panel, row in zip(report.panels, expected, strict=True):
    lane, source, target, profile, edges, cells, mismatched = row
    check(f"B {lane} source", panel.source_count == source)
    check(f"B {lane} target", panel.target_count == target)
    check(f"B {lane} profile", panel.fiber_profile == profile)
    check(f"B {lane} edges", panel.kernel_pair_count == len(panel.edges) == edges)
    check(f"B {lane} cells", panel.cech2_count == len(panel.cells) == cells)
    check(f"B {lane} mismatched controls", panel.mismatched_pair_count == mismatched)
    check(f"B {lane} quotient recovered", panel.quotient_recovers_target
          and panel.quotient_component_count == target)
check("B totals", (report.total_source_points, report.total_target_points,
      report.total_kernel_pair_edges, report.total_comparison_2cells)
      == (131, 49, 451, 1997))


section("C. Supplied cell boundaries")
for panel in report.panels:
    check(f"C {panel.lane} boundary checks", panel.boundary_checks
          == 3 * panel.cech2_count)
    check(f"C {panel.lane} boundary failures", panel.boundary_failures == 0)
    check(f"C {panel.lane} actual supplied cells", all(
        cell.supplied_cell and cell.boundary_edges_exist
        and cell.composite_endpoints_match_direct and cell.all_vertices_in_one_fiber
        for cell in panel.cells))
check("C 5991 total incidences", report.total_boundary_checks == 5991)
check("C new comparison complex", not report.cells_belong_to_original_complexes_claimed)


section("D. Three horn types")
for panel in report.panels:
    expected_cells = panel.cech2_count
    check(f"D {panel.lane} horn counts", panel.horn_count_by_missing_face
          == (expected_cells, expected_cells, expected_cells))
    check(f"D {panel.lane} horn rows", panel.horn_filler_count
          == len(panel.horns) == 3 * expected_cells)
    check(f"D {panel.lane} unique fillers", panel.every_horn_uniquely_filled
          and panel.horn_filler_failures == 0)
    check(f"D {panel.lane} reconstructed boundaries", all(
        horn.compatibility_checked and horn.filler_boundary_matches
        and horn.unique_filler for horn in panel.horns))
check("D 5991 fillers", report.total_horn_fillers == 5991)
check("D zero horn failures", report.total_horn_failures == 0)


section("E. Negative controls and promotion boundary")
check("E five malformed controls", len(report.malformed_controls) == 5)
check("E cross-fiber horns rejected", all(
    row.common_middle_vertex and not row.common_release_target
    and not row.compatible_horn and not row.filler_exists
    and not row.promoted_as_horn for row in report.malformed_controls))
cross = report.cross_nerve_control
check("E root vertex types differ", not cross.same_vertex_type)
check("E root edge types differ", not cross.same_edge_type)
check("E root section problems differ", not cross.same_section_problem)
check("E root nerves not identified", not cross.identification_claimed
      and not report.root_nerves_identified)
check("E no product coordinate needed", all(
    not panel.product_coordinate_required for panel in report.panels))
check("E no global ontology", not report.global_higher_groupoid_ontology_claimed)
check("E five promoted claims", len(report.promoted_claims) == 5)
check("E five retained nonclaims", len(report.retained_nonclaims) == 5)


section("F. Independent reconstruction")
clean = review.build_clean_room_review()
combined = review.review_public_artifacts(clean)
check("F clean verifies", review.verify_clean_room_review(clean))
check("F no production import", not clean.production_imported)
check("F clean digest frozen", clean.digest == review.EXPECTED_CLEAN_DIGEST)
check("F combined verifies", review.verify_work163_independent_review(combined))
check("F 24 public comparisons", len(combined.public.rows) == 24
      and all(value for _label, value in combined.public.rows))
check("F 8 production attacks", len(combined.public.production_attacks) == 8
      and all(combined.public.production_attacks))
check("F public digest frozen", combined.public.digest == review.EXPECTED_PUBLIC_DIGEST)
check("F combined digest frozen", combined.digest == review.EXPECTED_COMBINED_DIGEST)


section("G. Formal compilation")
lean_path = ROOT / "env-lean/EnvLean/CechComparisonCells.lean"
source = lean_path.read_text()
escape = re.compile(r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
                    re.MULTILINE)
check("G no proof escape", not escape.search(source))
check("G all anchors present", all(name.rsplit(".", 1)[-1] in source
                                     for name in report.formal_declarations))
lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
with tempfile.TemporaryDirectory(prefix="work163-lean-") as temporary:
    temporary_path = Path(temporary)
    output = temporary_path / "EnvLean/CechComparisonCells.olean"
    output.parent.mkdir(parents=True, exist_ok=True)
    environment = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(item) for item in (
            temporary_path, ROOT / "env-lean/.lake/build/lib/lean",
            lean_root / "lib/lean", *package_paths))}
    command = [str(loader), "--library-path", ":".join((
        str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
        str(lean_root / "lib/lean"))), str(lean_bin / "lean"),
        "-DwarningAsError=true", "-o", str(output), str(lean_path)]
    compiled = subprocess.run(command, cwd=ROOT, env=environment, text=True,
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    check("G Lean compiles", compiled.returncode == 0 and output.is_file(), compiled.stdout)


section("H. Mutation rejection")
for index, rejected in enumerate(work.focused_attacks(report), 1):
    attack(f"H production rejects attack {index}", rejected)
for label, rejected in review.focused_attacks(combined):
    attack(f"H review rejects {label}", rejected)
attack("H corrupt seal rejected", not work.verify_work163_cech_comparison_cells_report(
    replace(report, digest="0" * 64), replay_sources=False))


section("I. Surface and summary")
surface = (ROOT / "work-163.md").read_text()
check("I construction present", "## 2. Kernel-pair Čech construction" in surface)
check("I census present", "## 3. Exact five-panel census" in surface)
check("I horn controls present", "## 5. Horn fillers and controls" in surface)
check("I consequence present", "## 8. Consequence" in surface)
check("I nonclaims retained", "## 9. Retained nonclaims" in surface)
check("I 15 attacks rejected", ATTACK_PASS == 15, ATTACK_PASS)
check("I no earlier failure", FAIL == 0, FAIL)

print(f"\nRESULT: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
