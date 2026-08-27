#!/usr/bin/env python3
"""Experiment 167: Work-152 coefficient-micro-adapter release gate."""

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
    raise SystemExit("exp167 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]

try:
    import sage.all  # noqa: F401
except ModuleNotFoundError:
    if os.environ.get("APOLY_EXP167_REEXEC") == "1":
        raise
    glibc_root = Path.home() / ".local/glibc-chroot"
    scientific_root = Path.home() / ".local/sage-10.9"
    loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
    python = scientific_root / "bin/python3.12"
    environment = dict(os.environ)
    environment["APOLY_EXP167_REEXEC"] = "1"
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    os.execve(
        loader,
        (str(loader), "--library-path", ":".join((
            str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
            str(scientific_root / "lib"),
        )), str(python), str(Path(__file__).resolve())),
        environment,
    )

sys.path.insert(0, str(ROOT))

from apoly import coefficient_micro_adapter as work  # noqa: E402
from apoly import coefficient_micro_adapter_review as review  # noqa: E402


EXPECTED_HASHES = {
    "apoly/coefficient_micro_adapter.py":
        "dacc30de8a8eb659033fcbd75c8303aaec75be9e4b8c68a8b95762579d7502a9",
    "apoly/coefficient_micro_adapter_review.py":
        "eaba360f6188f7ae542f46ba0a7a9ab840d7c363a38f4ff46b52a3eef01f00d4",
    "env-lean/EnvLean/CoefficientMicroAdapter.lean":
        "5e1e2de06b8b8787c86cd1101f4d2d0dce5e5b60f30fe400b227ba5bedf0685a",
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
    if condition is True:
        ATTACK_PASS += 1


def file_sha(relative: str) -> str:
    return hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()


section("A. Frozen Work-152 cut")

for relative, expected in EXPECTED_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", actual == expected, actual)
report = work.self_check(replay_sources=True, replay_frozen_sample=True)
check("A production report verifies",
      work.verify_work152_coefficient_micro_adapter_report(
          report, replay_sources=True, replay_frozen_sample=True))
check("A identifier is exact", report.identifier
      == "Coh_poly/work152-coefficient-micro-adapter/v1")
check("A report digest is frozen", report.digest
      == work.EXPECTED_REPORT_DIGEST
      == "da4d1deb0fed900734fedaafc21ae7972794f7ca9f10114d5518fb181b1983d0")
check("A proportional local pins replay",
      all(file_sha(row.path) == row.sha256 for row in report.source_pins))
check("A only one frozen sample blob is read",
      report.frozen_work2_sample.path == "work2-45.md"
      and not report.work2_bulk_replayed)


section("B. Frozen evidence and current fixture")

sample = report.frozen_work2_sample
check("B frozen Work2 commit is exact", sample.commit
      == "a06cdf89ddd4526251a034eedc9ba3c3e2e5bf5e")
check("B frozen blob oid is exact", sample.blob_oid
      == "4da39b306db13a26735732aebfa9fc1f09c916df")
check("B frozen blob hash is exact", sample.sha256
      == "76eafcd76db760e66dfd1c069aeaad9786c2519b1abe5d558f00b4b95ddf51bd")
check("B Work2 sample defect is 1011", sample.defect == (1, 0, 1, 1))
check("B Work2 pair is an exact reverse", sample.exact_reverse
      and sample.equal_defects)
check("B Work2 XOR total is zero", sample.xor_total == (0, 0, 0, 0))
check("B no Work2 code was executed", not sample.work2_executed)
check("B Work145 report digest is pinned", report.work145_report_digest
      == "3e4628e8cb47c85386a00143ae0ef921c1baa0785ac771771c98d1be1bc57817")

from apoly import guarded_history_adapter as w145  # noqa: E402

previous = w145.build_work145_guarded_history_adapter_report()
check("B Work145 current histories are literal",
      tuple(history.digest for history in previous.v4_histories)
      == report.work145_v4_history_digests)
check("B both paths use A then B", all(
      tuple(step.face_word_column for step in history.steps)
      == (work.CURRENT_A, work.CURRENT_B)
      for history in previous.v4_histories))
check("B both current totals are exact", all(
      history.total_face_word == work.CURRENT_TOTAL
      for history in previous.v4_histories))


section("C. Complete F2 projection atlas")

atlas = report.projection_atlas
check("C common target is F2", atlas.common_target == "F2/addition")
check("C all 16 Work2 functionals are enumerated",
      atlas.work2_homomorphism_count == 16)
check("C all 8 current parity functionals are enumerated",
      atlas.current_homomorphism_count == 8)
check("C eight Work2 maps see 1011", atlas.work2_sample_nonzero_count == 8)
check("C four current maps see both A and B",
      atlas.current_ab_both_nonzero_count == 4)
check("C exactly 32 pairs are admitted",
      atlas.admissible_pair_count == len(atlas.admissible_pairs) == 32)
check("C every admitted pair maps all samples to one", all(
      (row.work2_sample_image, row.current_a_image,
       row.current_b_image) == (1, 1, 1)
      and row.distinguishes_all_three_named_operations
      for row in atlas.admissible_pairs))
check("C selected Work2 functional is first coordinate",
      atlas.selected_work2_functional == (1, 0, 0, 0))
check("C selected current functional is first parity coordinate",
      atlas.selected_current_functional == (1, 0, 0))
check("C selected pair belongs to the atlas", atlas.selected_pair_admissible)
check("C selected pair is not called unique", not atlas.selected_pair_unique)


section("D. Homomorphism and reverse laws")

work2_hom = report.work2_homomorphism
current_hom = report.current_homomorphism
check("D source coefficient tags remain distinct",
      work2_hom.source == "F2^4/XOR"
      and current_hom.source == "Z^3/addition")
check("D both maps target F2",
      work2_hom.target == current_hom.target == "F2/addition")
check("D both zeros are preserved",
      work2_hom.zero_preserved and current_hom.zero_preserved)
check("D all 256 Work2 addition checks pass", (
      work2_hom.addition_checks, work2_hom.addition_failures,
      ) == (256, 0))
check("D all 15,625 bounded current addition checks pass", (
      current_hom.addition_checks, current_hom.addition_failures,
      ) == (15625, 0))
check("D all 16 Work2 reverse checks pass", (
      work2_hom.reverse_checks, work2_hom.reverse_failures,
      ) == (16, 0))
check("D all 125 bounded current reverse checks pass", (
      current_hom.reverse_checks, current_hom.reverse_failures,
      ) == (125, 0))
check("D Work2 residue kernel/image sizes are exact",
      (work2_hom.residue_kernel_size,
       work2_hom.residue_image_size) == (8, 2))
check("D current residue kernel/image sizes are exact",
      (current_hom.residue_kernel_size,
       current_hom.residue_image_size) == (4, 2))
check("D both homomorphisms are nonzero",
      work2_hom.nonzero and current_hom.nonzero)
check("D formulas are globally additive",
      work2_hom.global_homomorphism_formula
      and current_hom.global_homomorphism_formula)


section("E. Bounded history comparison")

comparison = report.history_comparison
check("E Work2 pair weights are both 1011",
      comparison.work2_pair_weights
      == ((1, 0, 1, 1), (1, 0, 1, 1)))
check("E Work2 pair maps to 1 plus 1",
      comparison.work2_pair_images == (1, 1))
check("E Work2 source and common totals vanish",
      comparison.work2_source_total == (0, 0, 0, 0)
      and comparison.work2_common_total == 0)
check("E current path weights are exact",
      comparison.current_path_weights
      == ((work.CURRENT_A, work.CURRENT_B),
          (work.CURRENT_A, work.CURRENT_B)))
check("E both current paths map to 1 plus 1",
      comparison.current_path_images == ((1, 1), (1, 1)))
check("E current source totals agree",
      comparison.current_source_totals
      == (work.CURRENT_TOTAL, work.CURRENT_TOTAL))
check("E current common totals vanish",
      comparison.current_common_totals == (0, 0))
check("E path-total equality is retained",
      comparison.current_path_totals_equal)
check("E every current step has a typed reverse",
      comparison.current_every_step_has_typed_reverse)
check("E reverse images equal forward images in F2",
      comparison.current_reverse_images_match_forward)
check("E composition is preserved", comparison.composition_preserved)
check("E reverse cancellation is preserved",
      comparison.reverse_cancellation_preserved)
check("E three named operation weights remain visible",
      comparison.distinguished_named_operation_count == 3)
check("E coefficient agreement does not identify operations",
      not comparison.operation_correspondence_declared)
check("E no carrier or history map is declared",
      not comparison.carrier_or_history_map_declared)
check("E no higher cell is inferred",
      comparison.supplied_higher_cell_count == 0)


section("F. Direct obstruction and zero control")

obstruction = report.direct_obstruction
check("F direct source and target are typed",
      (obstruction.proposed_source, obstruction.proposed_target)
      == ("F2^4/XOR", "Z^3/addition"))
check("F exponent-two/torsion-free hypotheses are explicit",
      obstruction.source_exponent == 2
      and obstruction.target_torsion_free)
check("F twelve basis-coordinate equations are checked",
      obstruction.torsion_equations_checked == 12)
check("F every coordinate is forced zero",
      obstruction.every_basis_coordinate_forced_zero)
check("F every direct additive map is zero",
      obstruction.every_additive_homomorphism_zero)
check("F no nonzero direct arrow exists",
      not obstruction.nonzero_direct_arrow_exists)
check("F common target resolves the obstruction",
      obstruction.common_target_needed_for_nonzero_bridge)
zero = report.zero_control
check("F zero maps still preserve addition and reverses",
      zero.addition_preserved and zero.reverse_cancellation_preserved)
check("F zero maps see no named operation",
      zero.named_operation_images == (0, 0, 0)
      and zero.distinguished_named_operation_count == 0)
check("F zero maps fail admission",
      zero.admission_requires_nonzero
      and not zero.accepted_as_micro_adapter)


section("G. Independent reconstruction")

clean = review.build_clean_room_review()
combined = review.review_public_artifacts(clean)
check("G clean reconstruction verifies", review.verify_clean_room_review(clean))
check("G clean phase did not import production", not clean.production_imported)
check("G clean digest is frozen", clean.digest
      == review.EXPECTED_CLEAN_DIGEST
      == "79e20f90fe2b36587aafae4b48bd8a732014e71f59d44de5896c3c89f96a2bbc")
check("G one frozen blob is independently pinned",
      clean.frozen_anchor_present and clean.frozen_blob_bytes == 17999
      and not clean.work2_executed)
check("G clean functional census matches", (
      clean.work2_hom_count, clean.current_hom_count,
      clean.work2_nonzero_count, clean.current_ab_nonzero_count,
      clean.admissible_pair_count,
      ) == (16, 8, 8, 4, 32))
check("G clean homomorphism checks match",
      (clean.work2_addition_failures, clean.current_addition_failures,
       clean.work2_reverse_failures, clean.current_reverse_failures)
      == (0, 0, 0, 0))
check("G clean history totals match", clean.common_totals == (0, 0, 0))
check("G clean direct obstruction and zero control match",
      clean.direct_nonzero_hom_impossible and clean.zero_control_rejected)
check("G combined review verifies",
      review.verify_coefficient_micro_adapter_review(combined))
check("G all twenty public comparisons pass",
      len(combined.public.comparison_rows) == 20
      and all(value for _name, value in combined.public.comparison_rows))
check("G public digest is frozen", combined.public.digest
      == review.EXPECTED_PUBLIC_COMPARISON_DIGEST
      == "e4e792cbf52707512c777581f0c15bf7e53a6d8579920873dccf725ca21a092e")
check("G combined digest is frozen", combined.digest
      == review.EXPECTED_COMBINED_DIGEST
      == "8b0e2f90cc5494b4a41225a95db760d3851cd8dadada5e40939b9329f471bf75")
check("G independent full self-check succeeds", bool(review.self_check()))


section("H. Focused attacks")

for label, result in work.focused_attacks(report):
    attack(f"H production rejects: {label}", result)
for label, result in review.focused_attacks(clean):
    attack(f"H reviewer rejects: {label}", result)

bad_comparison = work._seal(replace(
    comparison, distinguished_named_operation_count=0, digest="",
))
bad_report = work._seal(replace(
    report, history_comparison=bad_comparison, digest="",
))
attack("H gate rejects a nondistinguishing selected span",
       not work.verify_work152_coefficient_micro_adapter_report(
           bad_report, replay_sources=False, replay_frozen_sample=False,
           require_frozen_digest=False))


section("I. Focused formal compilation")

lean_path = ROOT / "env-lean/EnvLean/CoefficientMicroAdapter.lean"
lean_source = lean_path.read_text()
escape = re.compile(
    r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
    re.MULTILINE,
)
check("I Lean source contains no proof escape", not escape.search(lean_source))
check("I homomorphism, sample, reverse, and obstruction claims are present",
      all(name in lean_source for name in (
          "work2Projection_add", "currentProjection_add",
          "work2_sample_nonzero", "current_A_nonzero", "current_B_nonzero",
          "work2_inverse_pair_cancels", "current_path_total_cancels",
          "currentProjection_neg", "work2_to_current_addHom_zero",
      )))

lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob(
    "*/.lake/build/lib/lean"
))
with tempfile.TemporaryDirectory(prefix="work152-lean-") as temporary:
    temporary_path = Path(temporary)
    output = temporary_path / "EnvLean/CoefficientMicroAdapter.olean"
    output.parent.mkdir(parents=True, exist_ok=True)
    environment = {
        **os.environ,
        "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(item) for item in (
            temporary_path, ROOT / "env-lean/.lake/build/lib/lean",
            lean_root / "lib/lean", *package_paths,
        )),
    }
    command = [
        str(loader), "--library-path", ":".join((
            str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
            str(lean_root / "lib/lean"),
        )), str(lean_bin / "lean"), "-DwarningAsError=true",
        "-o", str(output), str(lean_path),
    ]
    compiled = subprocess.run(
        command, cwd=ROOT, env=environment, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
    )
    check("I Lean module compiles", compiled.returncode == 0 and output.is_file(),
          compiled.stdout)


section("J. Scope discipline")

check("J common target is constructed",
      report.common_coefficient_target_constructed)
check("J coefficient cospan is nonzero", report.coefficient_cospan_nonzero)
check("J coefficient tags are not merged", not report.coefficient_tags_merged)
check("J carrier ontologies are not merged", not report.carrier_ontologies_merged)
check("J four claims are promoted", len(report.promoted_claims) == 4)
check("J six nonclaims are retained", len(report.retained_nonclaims) == 6)
check("J every focused attack was rejected", ATTACK_PASS == 19, ATTACK_PASS)

print(f"\nSummary: {PASS} passed, {FAIL} failed; "
      f"{ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
