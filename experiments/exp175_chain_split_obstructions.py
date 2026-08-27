#!/usr/bin/env python3
"""Experiment 175: Work-160 chain-split obstruction release gate."""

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
    raise SystemExit("exp175 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import chain_split_obstructions as work
from apoly import chain_split_obstructions_review as review


EXPECTED_HASHES = {
    "apoly/chain_split_obstructions.py":
        "4fe1e495a35fcc20eb68df45ddccbad6821e34a8b3317660582cb07af794aa75",
    "apoly/chain_split_obstructions_review.py":
        "32efcbaab3b6ab2e76a92c1862b4a2890b0f640cf1be069dec8cb22a53eda5e2",
    "env-lean/EnvLean/ChainSplitObstructions.lean":
        "32a0d83cd461e440b1a3eb9424965f7844c1e7e08b9c6db99a9462d78f598362",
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


section("A. Frozen Work-160 cut")
for path, expected in EXPECTED_HASHES.items():
    actual = file_sha(path)
    check(f"A hash {path}", actual == expected, actual)
report = work.self_check()
check("A production verifies", work.verify_work160_chain_split_obstructions_report(report))
check("A identifier exact", report.identifier
      == "Coh_poly/work160-chain-split-obstructions/v1")
check("A digest frozen", report.digest == work.EXPECTED_REPORT_DIGEST
      == "d05d0567e3528d74735baffa1b9ae5305edae1459767a0431bbd54c2a86ba7b1")
check("A three release arrows", report.release_arrow_count == 3)
check("A all split degreewise", report.degreewise_section_arrow_count == 3)
check("A one chain section arrow", report.chain_section_arrow_count == 1)
check("A two obstructed arrows", report.obstructed_chain_section_arrow_count == 2)
check("A no global ontology", not report.global_chain_fibration_ontology_claimed)


section("B. Two fine-to-coarse chain sections")
for name, record, lineage in (
    ("left", report.fine_to_coarse_left, "01a"),
    ("right", report.fine_to_coarse_right, "01b"),
):
    check(f"B {name} names lineage", lineage in record.selection_rule)
    check(f"B {name} has four degree maps", record.degree_count == 4)
    check(f"B {name} source/target ranks", tuple(
          (row.release_source_rank, row.release_target_rank) for row in record.degrees)
          == ((15, 15), (70, 60), (84, 63), (24, 16)))
    check(f"B {name} section nonzeros", tuple(
          row.section_nonzeros for row in record.degrees) == (15, 60, 63, 16))
    check(f"B {name} right inverse", record.degreewise_right_inverse)
    check(f"B {name} no right-inverse failure", all(
          row.right_inverse_failures == 0 for row in record.degrees))
    check(f"B {name} three chain squares", record.chain_square_checks == 3)
    check(f"B {name} residual ranks zero", record.chain_residual_ranks == (0, 0, 0))
    check(f"B {name} residual nonzeros zero",
          record.chain_residual_nonzeros == (0, 0, 0))
    check(f"B {name} is chain section", record.chain_section)


section("C. Integral chain product")
split = report.fine_to_coarse_product
check("C source ranks", split.source_ranks == (15, 70, 84, 24))
check("C base ranks", split.base_ranks == (15, 60, 63, 16))
check("C kernel ranks", split.kernel_ranks == (0, 10, 21, 8))
check("C ranks add", all(split.rank_additivity_checks))
check("C determinants exact", split.coordinate_determinants == (1, 1, -1, -1))
check("C all coordinates unimodular", all(split.coordinate_unimodular))
check("C four forward inverses", split.forward_inverse_checks == 4)
check("C four inverse forwards", split.inverse_forward_checks == 4)
check("C inverses integral", all(split.inverse_integral_checks))
check("C release becomes base projection", all(split.release_is_base_projection))
check("C kernel becomes zero-base fiber", all(split.kernel_is_zero_base_fiber))
check("C three boundary blocks", split.boundary_block_checks == 3)
check("C block residuals zero", split.boundary_block_residual_nonzeros == (0, 0, 0))
check("C chain direct sum promoted", split.chain_direct_sum)
check("C one chain product split", report.chain_product_split_count == 1)


section("D. Lineage symmetry")
swap = report.lineage_swap
check("D swaps axes 0 and 6", swap.axis_permutation == (6, 1, 2, 3, 4, 5, 0))
check("D signed swap covers every basis", swap.signed_basis_nonzeros
      == (15, 70, 84, 24))
check("D swap is typed", swap.typed_missing_counts == (0, 0, 0, 0))
check("D swap involutive", all(swap.involution_checks))
check("D swap preserves release", all(swap.release_preservation_checks))
check("D swap is chain map", all(swap.chain_square_checks))
check("D swap maps left to right", all(swap.left_section_maps_to_right_checks))
check("D sections differ in positive degrees", swap.section_difference_nonzeros
      == (0, 20, 42, 16))
check("D invariant-lift obstruction exact",
      swap.mod2_invariant_lift_obstruction_counts == (0, 10, 21, 8))
check("D no invariant integral section", not swap.invariant_section_exists)
check("D neither section canonical", not swap.left_section_canonical_under_swap
      and not swap.right_section_canonical_under_swap)
check("D noncanonical split counted", report.noncanonical_chain_split_count == 1)


section("E. Colored-to-neutral obstructions")
for name, obstruction, source, kernel in (
    ("coarse", report.coarse_to_neutral, (15, 60, 63, 16), (0, 29, 30, 0)),
    ("fine", report.fine_to_neutral, (15, 70, 84, 24), (0, 39, 51, 8)),
):
    degreewise = obstruction.degreewise_section
    check(f"E {name} source ranks", obstruction.source_ranks == source)
    check(f"E {name} neutral ranks", obstruction.target_ranks == (15, 31, 33, 16))
    check(f"E {name} kernel ranks", obstruction.kernel_ranks == kernel)
    check(f"E {name} degreewise right inverse", degreewise.degreewise_right_inverse)
    check(f"E {name} selected section fails chain", not degreewise.chain_section)
    check(f"E {name} residual ranks", degreewise.chain_residual_ranks == (0, 18, 15))
    check(f"E {name} residual nonzeros",
          degreewise.chain_residual_nonzeros == (0, 60, 60))
    check(f"E {name} selected lift matches", obstruction.selected_lift_equals_frozen_lift)
    check(f"E {name} boundary matches",
          obstruction.selected_lift_boundary_equals_frozen_defect)
    check(f"E {name} lift/defect support", (obstruction.selected_lift_nonzeros,
          obstruction.defect_boundary_nonzeros) == (3, 6))
    check(f"E {name} connecting order two", obstruction.connecting_class_order == 2)
    check(f"E {name} connecting class nonzero", obstruction.connecting_class_nonzero)
    check(f"E {name} all source cycles map trivially",
          obstruction.all_source_two_cycles_map_to_zero_target_homology)
    check(f"E {name} no homology lift", not obstruction.target_class_has_source_homology_lift)
    check(f"E {name} no closed lift", obstruction.no_closed_chain_level_lift)
    check(f"E {name} no chain section", not obstruction.chain_section_exists)
    check(f"E {name} residual not sole proof",
          not obstruction.residual_alone_used_as_nonsplitting_proof)
check("E two repeated obstructions", report.repeated_connecting_obstruction_count == 2)


section("F. Mixed-section logical control")
control = report.mixed_section_control
check("F selection switches after degree one",
      control.degree_selection == ("left", "left", "right", "right"))
check("F mixed selection is degreewise section", control.degreewise_right_inverse)
check("F mixed residual ranks", control.chain_residual_ranks == (0, 9, 0))
check("F mixed residual nonzeros", control.chain_residual_nonzeros == (0, 84, 0))
check("F mixed selection not chain map", not control.selected_section_is_chain_map)
check("F coherent chain section exists", control.coherent_chain_section_known_to_exist)
check("F failure does not imply nonsplit", not control.selected_failure_implies_nonsplitting)
check("F degreewise does not imply chain promoted",
      not report.degreewise_split_implies_chain_split_claimed)
check("F residual inference rejected", not report.selected_residual_implies_nonsplit_claimed)


section("G. Independent reconstruction")
clean = review.build_clean_room_review()
combined = review.review_public_artifacts(clean)
check("G clean verifies", review.verify_clean_room_review(clean))
check("G no Work160 import in clean phase", not clean.work160_production_imported)
check("G clean digest frozen", clean.digest == review.EXPECTED_CLEAN_DIGEST)
check("G combined verifies", review.verify_work160_independent_review(combined))
check("G 26 public comparisons", len(combined.public.comparison_rows) == 26
      and all(value for _label, value in combined.public.comparison_rows))
check("G 11 production attacks", len(combined.public.production_attacks) == 11
      and all(combined.public.production_attacks))
check("G public digest frozen", combined.public.digest == review.EXPECTED_PUBLIC_DIGEST)
check("G combined digest frozen", combined.digest == review.EXPECTED_COMBINED_DIGEST)


section("H. Formal compilation")
lean_path = ROOT / "env-lean/EnvLean/ChainSplitObstructions.lean"
source = lean_path.read_text()
escape = re.compile(r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
                    re.MULTILINE)
check("H no proof escape", not escape.search(source))
check("H all formal anchors", all(name.rsplit(".", 1)[-1] in source
                                    for name in report.formal_declarations))
lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
with tempfile.TemporaryDirectory(prefix="work160-lean-") as temporary:
    temporary_path = Path(temporary)
    output = temporary_path / "EnvLean/ChainSplitObstructions.olean"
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
    check("H Lean compiles", compiled.returncode == 0 and output.is_file(),
          compiled.stdout)


section("I. Mutation rejection")
for index, rejected in enumerate(work.focused_attacks(report), 1):
    attack(f"I production rejects attack {index}", rejected)
for label, rejected in review.focused_attacks(combined):
    attack(f"I review rejects {label}", rejected)
attack("I corrupt seal rejected", not work.verify_work160_chain_split_obstructions_report(
    replace(report, digest="0" * 64), replay_sources=False))


section("J. Surface and summary")
surface = (ROOT / "work-160.md").read_text()
check("J fine-to-coarse section present", "## 2. Fine-to-coarse chain split" in surface)
check("J connecting obstruction present", "## 4. Connecting obstruction" in surface)
check("J logical control present", "## 5. A sharp logical control" in surface)
check("J nonclaims retained", "## 9. Retained nonclaims" in surface)
check("J 19 attacks rejected", ATTACK_PASS == 19, ATTACK_PASS)
check("J no earlier failure", FAIL == 0, FAIL)

print(f"\nRESULT: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
