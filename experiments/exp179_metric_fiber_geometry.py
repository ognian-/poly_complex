#!/usr/bin/env python3
"""Experiment 179: Work-164 metric fiber-geometry release gate."""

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
    raise SystemExit("exp179 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import metric_fiber_geometry as work
from apoly import metric_fiber_geometry_review as review


EXPECTED_HASHES = {
    "apoly/metric_fiber_geometry.py":
        "ac903c512f03d8db70e2d4585e8ddfa3045690cf64ff9bf77434489dca201a4c",
    "apoly/metric_fiber_geometry_review.py":
        "74cffca2cd25dfcb20118c09c51bff9c595a60dc6dacc8850e2c340f609e7cb7",
    "env-lean/EnvLean/MetricFiberGeometry.lean":
        "4170f4c2a335e3ee7d404717b37c3c1a4932e3615c788231b7a137c1252ddd7a",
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


section("A. Frozen Work-164 cut")
for path, expected in EXPECTED_HASHES.items():
    actual = file_sha(path)
    check(f"A hash {path}", actual == expected, actual)
report = work.self_check()
check("A production verifies", work.verify_work164_metric_fiber_geometry_report(report))
check("A identifier exact", report.identifier
      == "Coh_poly/work164-metric-fiber-geometry/v1")
check("A digest frozen", report.digest == work.EXPECTED_REPORT_DIGEST
      == "defd72359cfc17b7712e3a975009e8585269c74f56e637d98535f4a47b91aa00")
check("A five release lanes", report.release_lane_count == 5)
check("A six schemas", report.metric_schema_count == 6)


section("B. Quotient metrics")
expected = (
    ("root-erasure", 18, 14, ((0, 10), (1, 2), (2, 2))),
    ("path-sink", 8, 4, ((0, 2), (1, 1), (2, 1))),
    ("factor", 81, 27, ((1, 27),)),
    ("factor", 81, 27, ((1, 9), (3, 18))),
    ("coefficient-work2", 16, 2, ((3, 2),)),
    ("coefficient-current", 8, 2, ((2, 2),)),
)
for schema, row in zip(report.schemas, expected, strict=True):
    lane, source, target, diameter_profile = row
    check(f"B {schema.identifier} lane", schema.lane == lane)
    check(f"B {schema.identifier} sizes",
          (schema.source_count, schema.target_count) == (source, target))
    check(f"B {schema.identifier} diameters",
          schema.fiber_diameter_profile == diameter_profile)
    check(f"B {schema.identifier} raw triangle",
          schema.raw_separation_triangle_failures == 0)
    check(f"B {schema.identifier} no closure shortening",
          schema.closure_shortened_ordered_pairs == 0)
    check(f"B {schema.identifier} metric axioms",
          schema.quotient_is_metric and schema.quotient_metric_axiom_failures == 0)
    check(f"B {schema.identifier} nonexpanding",
          schema.release_nonexpanding_checks == source ** 2
          and schema.release_nonexpanding_failures == 0)
check("B every release nonexpanding", report.every_release_nonexpanding)


section("C. Section distortion")
expected_sections = (
    (16, (2, 1), 16, 18, 1, 0),
    (8, (1, 1), 1, 0, 1, 1),
    (3, (2, 1), 3, 243, 3, 0),
    (3, (4, 1), 3, 459, 1, 0),
    (8, (1, 1), 1, 0, 1, 1),
    (4, (1, 1), 1, 0, 1, 1),
)
for census, row in zip(report.section_censuses, expected_sections, strict=True):
    count, dilation, dilators, excess, joint, isometric = row
    check(f"C {census.schema_identifier} candidate count",
          census.candidate_count == len(census.candidates) == count)
    check(f"C {census.schema_identifier} dilation", census.minimum_dilation == dilation
          and len(census.dilation_minimizers) == dilators)
    check(f"C {census.schema_identifier} total excess",
          census.minimum_total_excess == excess)
    check(f"C {census.schema_identifier} joint optima",
          len(census.joint_minimizers) == joint)
    check(f"C {census.schema_identifier} isometric count",
          census.isometric_section_count == isometric)
    check(f"C {census.schema_identifier} qualified selection",
          census.metric_relative_selection_only
          and not census.unqualified_canonical_section_claimed)
check("C exact totals", (report.section_candidate_count, report.section_pair_checks,
      report.uniquely_selected_schema_count, report.isometric_section_count)
      == (42, 3622, 5, 3))
check("C factor generator ties", len(report.section_censuses[2].joint_minimizers) == 3)
check("C factor record selects COPY", report.section_censuses[3].selected_section
      == "factor/constant-defect-0")


section("D. Comparison-cell geometry")
expected_cells = (42, 74, 729, 729, 1024, 128)
for geometry, cells in zip(report.comparison_geometries, expected_cells, strict=True):
    check(f"D {geometry.schema_identifier} cell count",
          geometry.cell_count == geometry.supplied_cell_matches == cells)
    check(f"D {geometry.schema_identifier} triangle checks",
          geometry.triangle_checks == cells and geometry.triangle_failures == 0)
    check(f"D {geometry.schema_identifier} partition",
          geometry.geodesic_cell_count + geometry.bent_cell_count == cells)
    check(f"D {geometry.schema_identifier} no curvature overclaim",
          not geometry.angle_or_curvature_claimed)
check("D exact totals", (report.comparison_cell_metric_evaluations,
      report.comparison_triangle_failures, report.geodesic_comparison_cells,
      report.bent_comparison_cells, report.total_comparison_path_excess)
      == (2726, 0, 1388, 1338, 3376))


section("E. Transport and failed control")
expected_transport = (
    (6561, 0, 243, 0, True), (6561, 2916, 243, 0, False),
    (256, 128, 128, 0, False), (64, 32, 32, 0, False),
    (4, 0, 4, 0, True), (4, 0, 4, 0, True),
)
for transport, expected_row in zip(report.transports, expected_transport, strict=True):
    actual = (transport.global_pair_checks, transport.global_distance_changes,
              transport.fiber_pair_checks, transport.fiber_distance_changes,
              transport.globally_isometric)
    check(f"E {transport.identifier} exact", actual == expected_row)
    check(f"E {transport.identifier} fiberwise isometry",
          transport.fiberwise_isometric)
check("E transport totals", (report.transport_global_pair_checks,
      report.transport_global_distance_changes, report.transport_fiber_pair_checks,
      report.transport_fiber_distance_changes) == (13450, 3076, 654, 0))
control = report.raw_separation_control
check("E raw separation fails", control.raw_triangle_failures == 2
      and not control.raw_separation_is_metric)
check("E witness 10 > 1+1", control.witness[3:] == (10, 1, 1))
check("E path closure repairs", control.closure_shortened_ordered_pairs == 2
      and control.maximum_shortening == 8 and control.path_closure_is_metric)


section("F. Independent reconstruction")
clean = review.build_clean_room_review()
combined = review.review_public_artifacts(clean)
check("F clean verifies", review.verify_clean_room_review(clean))
check("F no production import", not clean.production_imported)
check("F clean digest frozen", clean.digest == review.EXPECTED_CLEAN_DIGEST)
check("F combined verifies", review.verify_work164_independent_review(combined))
check("F 28 public comparisons", len(combined.public.rows) == 28
      and all(value for _label, value in combined.public.rows))
check("F 10 production attacks", len(combined.public.production_attacks) == 10
      and all(combined.public.production_attacks))
check("F public digest frozen", combined.public.digest == review.EXPECTED_PUBLIC_DIGEST)
check("F combined digest frozen", combined.digest == review.EXPECTED_COMBINED_DIGEST)


section("G. Formal compilation")
lean_path = ROOT / "env-lean/EnvLean/MetricFiberGeometry.lean"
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
with tempfile.TemporaryDirectory(prefix="work164-lean-") as temporary:
    temporary_path = Path(temporary)
    output = temporary_path / "EnvLean/MetricFiberGeometry.olean"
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
attack("H corrupt seal rejected", not work.verify_work164_metric_fiber_geometry_report(
    replace(report, digest="0" * 64), replay_sources=False))


section("I. Surface and summary")
surface = (ROOT / "work-164.md").read_text()
check("I quotient construction present", "## 2. Derived quotient metric" in surface)
check("I factor fork present", "## 5. The factor metric fork" in surface)
check("I comparison geometry present", "## 6. Geometry on supplied comparison cells" in surface)
check("I transport present", "## 7. Metric transport" in surface)
check("I nonclaims retained", "## 10. Retained nonclaims" in surface)
check("I 17 attacks rejected", ATTACK_PASS == 17, ATTACK_PASS)
check("I no earlier failure", FAIL == 0, FAIL)

print(f"\nRESULT: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
