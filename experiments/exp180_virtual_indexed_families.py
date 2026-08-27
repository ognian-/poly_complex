#!/usr/bin/env python3
"""Experiment 180: Work-165 virtual indexed-family release gate."""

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
    raise SystemExit("exp180 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import virtual_indexed_families as work
from apoly import virtual_indexed_families_review as review


EXPECTED_HASHES = {
    "apoly/virtual_indexed_families.py":
        "7955a934821ebb6b1f1b5bb1a58ec3205f8591bc8e743c8765d6313e67b6b3f1",
    "apoly/virtual_indexed_families_review.py":
        "82da53a2eacbf8567652df3455e2882852c61283eb9ec7cb4f39022126259681",
    "env-lean/EnvLean/VirtualIndexedFamilies.lean":
        "4bc7861d247cf2b030d26065e30f8bf654cd493e1887a8cda6a456b477d1e312",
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


section("A. Frozen Work-165 cut")
for path, expected in EXPECTED_HASHES.items():
    actual = file_sha(path)
    check(f"A hash {path}", actual == expected, actual)
report = work.self_check()
check("A production verifies", work.verify_work165_virtual_indexed_families_report(report))
check("A identifier exact", report.identifier
      == "Coh_poly/work165-virtual-indexed-families/v1")
check("A digest frozen", report.digest == work.EXPECTED_REPORT_DIGEST
      == "7bb31f5123c127eb84c5c91eb4e465abfafa37052542f9af35d0fb8e0e023bb7")
check("A two unbounded schemas", report.unbounded_schema_count == 2)
check("A no global materialization", report.globally_materialized_schema_count == 0)


section("B. Symbolic factor family and reindexing")
family = report.factor_family
check("B local coordinate checks", (family.local_coordinate_checks,
      family.local_coordinate_failures) == (81, 0))
check("B pointwise product split", family.pointwise_product_split)
check("B arbitrary families not enumerated", not family.arbitrary_family_enumerated)
expected_reindex = (
    ("identity", 5, 0, 16, 1296),
    ("reverse", 5, 0, 16, 1296),
    ("rotate-one", 4, 1, 16, 1296),
)
for row, expected in zip(report.reindex_replays, expected_reindex, strict=True):
    name, accepted, rejected, bijections, release_checks = expected
    check(f"B {name} identity", row.identifier.endswith(name))
    check(f"B {name} shapes", (row.accepted_shape_count, row.rejected_shape_count)
          == (accepted, rejected))
    check(f"B {name} bijections", (row.bijection_checks,
          row.bijection_failures) == (bijections, 0))
    check(f"B {name} release square", (row.release_square_checks,
          row.release_square_failures) == (release_checks, 0))
    check(f"B {name} symbolic", row.symbolic_for_all_sizes)
check("B reindex totals", (report.reindex_schema_count,
      report.reindex_release_checks, report.reindex_release_failures)
      == (3, 3888, 0))


section("C. Tiling and schedules")
tile = report.tiling
check("C tile formulas", tile.coordinate_formula == "i |-> (i//T,i%T)"
      and tile.inverse_formula == "(io,ii) |-> io*T+ii")
check("C tile checks", (tile.roundtrip_checks, tile.roundtrip_failures)
      == (64, 0))
check("C nine ragged cases", tile.ragged_tile_cases == 9)
check("C zero tile rejected", tile.invalid_zero_tile_rejected)
check("C tiling stays virtual", not tile.global_family_materialized)
expected_schedule = (
    (0, True), (0, True), (0, True), (0, True), (0, True), (74, False),
)
for row, (dependence_failures, legal) in zip(report.schedules,
                                            expected_schedule, strict=True):
    check(f"C {row.identifier} fixed instances", row.fixed_instance_family
          and row.instance_count_checks == 103 and row.instance_count_failures == 0)
    check(f"C {row.identifier} dependence", row.dependence_checks == 74
          and row.dependence_failures == dependence_failures)
    check(f"C {row.identifier} exact output", row.output_checks == 29
          and row.output_failures == 0 and row.exact_outputs_equal)
    check(f"C {row.identifier} legality", row.schedule_equivalence == legal)
check("C schedule totals", (report.schedule_count, report.legal_schedule_count,
      report.rejected_schedule_count, report.schedule_dependence_checks,
      report.schedule_dependence_failures, report.schedule_output_checks,
      report.schedule_output_failures) == (6, 5, 1, 444, 74, 174, 0))


section("D. Lazy materialization")
check("D seven descriptors", report.symbolic_descriptor_count == 7)
expected_materialization = (
    (10 ** 12, 8), (10 ** 18, 24),
)
for row, (global_count, requested) in zip(report.materializations,
                                          expected_materialization, strict=True):
    check(f"D {row.identifier} global count",
          row.symbolic_global_instance_count == global_count)
    check(f"D {row.identifier} requested", row.requested_instance_count
          == row.materialized_instance_count == requested)
    check(f"D {row.identifier} membership", row.membership_checks == requested
          and row.membership_failures == 0)
    check(f"D {row.identifier} stays lazy", not row.global_materialization_attempted
          and row.descriptor_count_unchanged)
check("D total virtual count", report.symbolic_global_instances
      == 1000001000000000000)
check("D only 32 materialized", report.requested_materialized_instances
      == report.actual_materialized_instances == 32)


section("E. Decomposition and guards")
decomposition = report.decomposition_control
check("E 8 versus 7 products", (decomposition.source_product_count,
      decomposition.target_product_count) == (8, 7))
check("E no base bijection", not decomposition.same_instance_cardinality
      and not decomposition.base_reindex_bijection_exists)
check("E exhaustive F3 screen", (decomposition.exact_ring_input_assignments,
      decomposition.exact_ring_output_checks, decomposition.exact_ring_failures)
      == (6561, 26244, 0))
check("E exact identity", decomposition.exact_ring_identity_holds)
check("E semiring rejected", not decomposition.subtraction_free_semiring_guard_passes)
check("E not schedule", not decomposition.classified_as_schedule_change
      and not decomposition.existing_schedule_reused
      and decomposition.schedule_transport_required)
check("E nine guards", report.guard_decision_count == len(report.guards) == 9)
check("E guard expectations", report.guard_mismatch_count == 0
      and all(row.matched_expectation for row in report.guards))
check("E no equivalence conflation", not report.schedule_equals_decomposition_claimed)
check("E no complete IR claim", not report.compiler_ir_complete_claimed)


section("F. Independent reconstruction")
clean = review.build_clean_room_review()
combined = review.review_public_artifacts(clean)
check("F clean verifies", review.verify_clean_room_review(clean))
check("F no production import", not clean.production_imported)
check("F clean digest frozen", clean.digest == review.EXPECTED_CLEAN_DIGEST)
check("F combined verifies", review.verify_work165_independent_review(combined))
check("F 28 public comparisons", len(combined.public.rows) == 28
      and all(value for _label, value in combined.public.rows))
check("F 10 production attacks", len(combined.public.production_attacks) == 10
      and all(combined.public.production_attacks))
check("F public digest frozen", combined.public.digest == review.EXPECTED_PUBLIC_DIGEST)
check("F combined digest frozen", combined.digest == review.EXPECTED_COMBINED_DIGEST)


section("G. Formal compilation")
lean_path = ROOT / "env-lean/EnvLean/VirtualIndexedFamilies.lean"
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
with tempfile.TemporaryDirectory(prefix="work165-lean-") as temporary:
    temporary_path = Path(temporary)
    output = temporary_path / "EnvLean/VirtualIndexedFamilies.olean"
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
attack("H corrupt seal rejected", not work.verify_work165_virtual_indexed_families_report(
    replace(report, digest="0" * 64), replay_sources=False))


section("I. Surface and summary")
surface = (ROOT / "work-165.md").read_text()
check("I schemas present", "## 2. Two symbolic schemas" in surface)
check("I schedules present", "## 5. Fixed-instance schedule geometry" in surface)
check("I decomposition present", "## 6. Strassen is a decomposition, not a schedule" in surface)
check("I materialization present", "## 7. Lazy materialization and guards" in surface)
check("I nonclaims retained", "## 10. Retained nonclaims" in surface)
check("I 17 attacks rejected", ATTACK_PASS == 17, ATTACK_PASS)
check("I no earlier failure", FAIL == 0, FAIL)

print(f"\nRESULT: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
