#!/usr/bin/env python3
"""Experiment 174: Work-159 structured-defect split release gate."""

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
    raise SystemExit("exp174 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import structured_defect_splits as work
from apoly import structured_defect_splits_review as review


EXPECTED_HASHES = {
    "apoly/structured_defect_splits.py":
        "f462ae08fde1fc23826cc2e989ace3e6bd4cd5e23e10972bf7c79f0ea5bcb494",
    "apoly/structured_defect_splits_review.py":
        "9210be8dc515a5e445a010620d019190aaa390e0f08f0a4710ee2fe283bbb89b",
    "env-lean/EnvLean/StructuredDefectSplits.lean":
        "1348055168865bdb167c57da2334e03517608d0f0f26fd06f69685eef22904cf",
}

PASS = 0
FAIL = 0
ATTACK_PASS = 0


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
    global ATTACK_PASS
    check(label, condition, detail)
    ATTACK_PASS += int(condition is True)


def file_sha(relative: str) -> str:
    return hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()


section("A. Frozen Work-159 cut")
for relative, expected in EXPECTED_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", actual == expected, actual)
report = work.self_check()
check("A production verifies", work.verify_work159_structured_defect_splits_report(report))
check("A identifier is exact", report.identifier
      == "Coh_poly/work159-structured-defect-splits/v1")
check("A digest is frozen", report.digest == work.EXPECTED_REPORT_DIGEST
      == "3aacf3aaaf7603b177b6e6287d4c69c4c494b6498b2d764fd8cea0262491480f")
check("A three structured splits", report.structured_product_split_count == 3)
check("A two additive splits", report.additive_product_split_count == 2)
check("A no global ontology", not report.global_defect_ontology_claimed)


section("B. Evidence correction")
correction = report.correction
check("B Work151 declared no raw adapter", not correction.work151_raw_adapter_declared)
check("B naive panel has 81 rows", correction.naive_rows_checked == 81)
check("B naive map lands on 45 rows", correction.naive_rows_in_named_support == 45)
check("B naive map misses on 36 rows", correction.naive_rows_outside_named_support == 36)
check("B naive map is not a map to named support",
      not correction.naive_map_to_named_support_exists)
check("B corrected release is new", correction.corrected_release_new_in_work159)
check("B initial literal count corrected to five",
      correction.initial_literal_release_leg_count == 5)
check("B corrected construction restores sixth leg",
      correction.corrected_literal_release_leg_count == 6)
check("B correction is explicitly promoted", report.work157_literal_factor_claim_corrected)


section("C. Factor product coordinate")
factor = report.factor
check("C source/base/defect sizes are 81/27/3",
      (factor.source_count, factor.base_count, factor.defect_count) == (81, 27, 3))
check("C product coordinate has 81 points", factor.coordinate_count == 81)
check("C every corrected base lands", factor.corrected_base_membership_failures == 0)
check("C forward-inverse covers 81", factor.forward_inverse_checks == 81)
check("C forward-inverse has no failure", factor.forward_inverse_failures == 0)
check("C inverse-forward covers 81", factor.inverse_forward_checks == 81)
check("C inverse-forward has no failure", factor.inverse_forward_failures == 0)
check("C coordinate image is full", factor.coordinate_image_size == 81)
check("C map is bijective", factor.bijective)
check("C profile is 27 triple fibers", factor.defect_fiber_profile == ((3, 27),))
check("C zero fiber has 27 points", factor.zero_defect_size == 27)
check("C zero fiber is COPY diagonal", factor.zero_defect_equals_diagonal)
check("C affine action covers 243 pairs", factor.translation_action_checks == 243)
check("C affine action has no failure", factor.translation_action_failures == 0)
check("C affine action preserves base", factor.translation_preserves_base)
check("C affine action adds defects", factor.translation_adds_defect)
check("C structured affine split promoted", factor.structured_affine_product_split)


section("D. Factor sections and controls")
check("D three constant sections", factor.constant_defect_section_count == 3)
check("D all constant sections have 27 rows", all(
      row.section_size == 27 for row in factor.sections))
check("D all constant sections are right inverses", all(
      row.right_inverse_failures == 0 for row in factor.sections))
check("D all sections satisfy raw relation", all(
      row.raw_relation_failures == 0 for row in factor.sections))
check("D only zero section equals COPY", tuple(
      row.equals_copy_diagonal for row in factor.sections) == (True, False, False))
check("D arbitrary section count is 3^27", factor.arbitrary_section_count == 3 ** 27)
check("D left anchor is retained", report.occurrence_order_anchor_retained)
check("D no anchor-free canonicity claimed", not factor.canonical_without_anchor_claimed)
controls = report.controls
check("D squared defect image has 54 points",
      controls.squared_factor_defect_coordinate_image_size == 54)
check("D squared defect is noninjective", not controls.squared_factor_coordinate_injective)
check("D plus defect remains bijective", controls.alternative_plus_defect_is_bijective)
check("D plus zero fiber has 27 points", controls.alternative_plus_zero_fiber_size == 27)
check("D plus zero fiber has only 9 diagonal points",
      controls.alternative_plus_zero_diagonal_points == 9)
check("D plus zero fiber is not COPY", not controls.alternative_plus_zero_equals_copy)


section("E. Additive coefficient splits")
for name, split, expected in (
    ("work2", report.coefficients.work2, (4, 16, 8, 8, 64)),
    ("current", report.coefficients.current, (3, 8, 4, 4, 16)),
):
    dimension, source_count, kernel_size, section_count, shear_checks = expected
    check(f"E {name} dimension", split.dimension == dimension)
    check(f"E {name} source size", split.source_count == source_count)
    check(f"E {name} kernel size", split.kernel_size == kernel_size)
    check(f"E {name} product inverses", split.forward_inverse_failures == 0
          and split.inverse_forward_failures == 0)
    check(f"E {name} forward addition", split.forward_addition_failures == 0)
    check(f"E {name} inverse addition", split.inverse_addition_failures == 0)
    check(f"E {name} all linear sections", split.linear_section_count == section_count)
    check(f"E {name} every section additive", all(
          row.additive and row.right_inverse for row in split.linear_sections))
    check(f"E {name} one zero-tail selection", sum(
          row.selected_zero_tail for row in split.linear_sections) == 1)
    check(f"E {name} shear checks", split.shear_action_checks == shear_checks)
    check(f"E {name} shear action exact", split.shear_action_failures == 0)
    check(f"E {name} shear action transitive", split.section_orbit_count == 1)
    check(f"E {name} no fixed section", split.globally_fixed_section_count == 0)
    check(f"E {name} no canonical section",
          not split.selected_section_canonical_under_full_shear_group)
    check(f"E {name} distinguished inputs survive", all(split.distinguished_images))
    check(f"E {name} additive product", split.split_additive_product)


section("F. Cospan typing and failed coordinates")
cospan = report.coefficients
check("F common base remains F2", cospan.common_base == "F2/addition")
check("F selected legs are first projections", cospan.selected_maps_are_first_projections)
check("F three named operations nonzero", cospan.distinguished_named_operation_count == 3
      and cospan.all_distinguished_images_nonzero)
check("F guards preserved", cospan.addition_and_reverse_guards_preserved)
check("F source coefficient types not identified", not cospan.source_coefficient_types_identified)
check("F kernels not identified", not cospan.shared_kernel_type_claimed)
check("F work2 dropped tail collides", (controls.work2_drop_tail_image_size,
      controls.work2_drop_tail_collision_excess) == (8, 8))
check("F current dropped tail collides", (controls.current_drop_tail_image_size,
      controls.current_drop_tail_collision_excess) == (4, 4))
check("F zero maps erase named operations",
      controls.zero_coefficient_distinguished_images == (0, 0, 0))
check("F zero maps do not split selected release",
      not controls.zero_coefficient_split_of_selected_release)
check("F factor and coefficient defects remain distinct",
      not report.factor_and_coefficient_defects_identified)


section("G. Independent reconstruction")
clean = review.build_clean_room_review()
combined = review.review_public_artifacts(clean)
check("G clean review verifies", review.verify_clean_room_review(clean))
check("G clean phase did not import production", not clean.production_imported)
check("G clean digest frozen", clean.digest == review.EXPECTED_CLEAN_DIGEST)
check("G combined review verifies", review.verify_work159_independent_review(combined))
check("G 25 comparisons agree", len(combined.public.comparison_rows) == 25
      and all(value for _label, value in combined.public.comparison_rows))
check("G 11 production attacks replay", len(combined.public.production_attacks) == 11
      and all(combined.public.production_attacks))
check("G public digest frozen", combined.public.digest == review.EXPECTED_PUBLIC_DIGEST)
check("G combined digest frozen", combined.digest == review.EXPECTED_COMBINED_DIGEST)


section("H. Focused formal compilation")
lean_path = ROOT / "env-lean/EnvLean/StructuredDefectSplits.lean"
lean_source = lean_path.read_text()
escape = re.compile(
    r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
    re.MULTILINE,
)
check("H Lean source has no proof escape", not escape.search(lean_source))
check("H all formal anchors present", all(
      name.rsplit(".", 1)[-1] in lean_source for name in report.formal_declarations))
lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
with tempfile.TemporaryDirectory(prefix="work159-lean-") as temporary:
    temporary_path = Path(temporary)
    output = temporary_path / "EnvLean/StructuredDefectSplits.olean"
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
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                              check=False)
    check("H Lean module compiles", compiled.returncode == 0 and output.is_file(),
          compiled.stdout)


section("I. Mutation rejection")
for index, rejected in enumerate(work.focused_attacks(report), start=1):
    attack(f"I production rejects attack {index}", rejected)
for label, rejected in review.focused_attacks(combined):
    attack(f"I review rejects {label}", rejected)
attack("I gate rejects corrupted seal", not work.verify_work159_structured_defect_splits_report(
    replace(report, digest="0" * 64), replay_sources=False))


section("J. Report surface and summary")
surface = (ROOT / "work-159.md").read_text()
check("J report leads with correction", "## 2. Evidence correction" in surface)
check("J report states affine factor split", "## 3. Affine factor split" in surface)
check("J report states coefficient splits", "## 5. Coefficient product splits" in surface)
check("J report retains nonclaims", "## 9. Retained nonclaims" in surface)
check("J all attacks rejected", ATTACK_PASS == 20, ATTACK_PASS)
check("J no earlier check failed", FAIL == 0, FAIL)

print(f"\nRESULT: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
