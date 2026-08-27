#!/usr/bin/env python3
"""Experiment 181: Work-166 HDAG typed-transfer release gate."""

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
    raise SystemExit("exp181 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import hdag_typed_transfer as work
from apoly import hdag_typed_transfer_review as review


EXPECTED_HASHES = {
    "apoly/hdag_typed_transfer.py":
        "a029a69a80f2584e627729ead7aad4ee13c0b7d4ff2e12abae0c01df97fbeab0",
    "apoly/hdag_typed_transfer_review.py":
        "0024d05829856e6ce49ae3a7004a87dadd4950f2510ecc0190eeec451ac2430b",
    "env-lean/EnvLean/HdagTypedTransfer.lean":
        "cb7bfdd8f703d5ba31fcdd9357d1b831460f3b1f69c94d481154781aff017617",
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


section("A. Frozen Work-166 cut")
for path, expected in EXPECTED_HASHES.items():
    actual = file_sha(path)
    check(f"A hash {path}", actual == expected, actual)
report = work.self_check()
check("A production verifies", work.verify_work166_hdag_typed_transfer_report(report))
check("A identifier exact", report.identifier
      == "Coh_poly/work166-hdag-typed-transfer/v1")
check("A digest frozen", report.digest == work.EXPECTED_REPORT_DIGEST
      == "6411241cc7e868f045f2d3c635ab84ac789769d96a7c93edb57ded8de6bdb9a3")
check("A three external paper pins", report.paper_pin_count == 3)
check("A external sources untouched", not report.external_files_modified)
check("A no large replay", not report.full_hdag_enumeration_replayed)


section("B. Paper anchors and source boundary")
check("B nine anchors", report.paper_anchor_count == len(report.paper_anchors) == 9)
check("B anchors present", report.paper_anchor_failures == 0
      and all(row.present for row in report.paper_anchors))
check("B preview markers", sum(row.preview_status == "provisional"
                               for row in report.paper_anchors) == 1)
check("B all pins read-only", all(row.read_only for row in report.source_pins))
check("B three external scopes", sum(row.scope == "external-read-only"
                                     for row in report.source_pins) == 3)
check("B six internal sources", sum(row.scope == "internal"
                                    for row in report.source_pins) == 6)


section("C. Bounded complete lineage")
line = report.lineage
check("C 40-to-6 realization", (line.source_count, line.target_count) == (40, 6))
check("C lossy surjection", line.surjective and not line.injective)
check("C fiber profile", line.fiber_profile == ((3, 2), (4, 1), (10, 3)))
check("C dependent reconstruction", (line.dependent_sum_forward_checks,
      line.dependent_sum_backward_checks, line.dependent_sum_failures) == (40, 40, 0))
check("C 36000 total sections", line.all_section_count == 36000)
check("C nine shortest cores", line.shortest_section_count
      == len(line.shortest_sections) == 9)
for row in line.shortest_sections:
    check(f"C {row.identifier} right inverse", row.right_inverse_checks == 6
          and row.right_inverse_failures == 0)
    check(f"C {row.identifier} faithful core", row.core_size == 6
          and row.restricted_bijective)
    check(f"C {row.identifier} minimum cost", row.total_word_length == 7)
check("C symmetry action", (line.symmetry_group_order, line.symmetry_action_checks)
      == (6, 324))
check("C no fixed optimum", line.globally_equivariant_shortest_sections == 0
      and all(not row.equivariant_under_all_relabelings
              for row in line.shortest_sections))
check("C three size-three orbits", line.shortest_section_orbit_sizes == (3, 3, 3))
check("C faithful only after core", not line.global_faithful_adapter_applicable
      and line.faithful_core_adapter_applicable)


section("D. Cech, descent, and indexing")
check("D kernel-pair count", line.kernel_pair_edges == 334)
check("D actual comparison cells", line.cech_2cells == 3118
      and len(line.sample_comparison_cells) == 4)
check("D boundaries", (line.cech_boundary_checks, line.cech_boundary_failures)
      == (9354, 0))
check("D horns", (line.cech_horn_fillers, line.cech_horn_failures) == (9354, 0))
check("D semantic descent", (line.semantic_predicate_descent_checks,
      line.semantic_predicate_descent_failures) == (334, 0))
check("D provenance fails descent", (line.provenance_predicate_descent_checks,
      line.provenance_predicate_descent_failures) == (334, 142))
check("D collision witness", line.provenance_collision_witness == ((), ("a", "a")))
check("D pointwise indexed transfer", (line.indexed_release_checks,
      line.indexed_release_failures) == (600, 0))


section("E. Exactness and coherence")
exact = report.exactness
check("E four hierarchy cases", len(exact.cases) == 4)
check("E implication checks", (exact.multiset_implies_set_checks,
      exact.multiset_implies_set_failures, exact.set_implies_image_checks,
      exact.set_implies_image_failures) == (1, 0, 2, 0))
check("E strict witnesses", (exact.strict_multiset_to_set_witnesses,
      exact.strict_set_to_image_witnesses) == (1, 1))
check("E fingerprint retains multiplicity", exact.fingerprint_needed_for_multiplicity)
coherence = report.coherence
check("E three pairs realized", (coherence.realized_pair_checks,
      coherence.realized_pair_failures) == (3, 0))
check("E joint absent", not coherence.jointly_realized)
check("E no pairwise promotion", not coherence.pairwise_certificate_implies_joint_exactness
      and not coherence.cech_2cells_certify_source_joint_realizability)


section("F. P4 and transfer ledger")
p4 = report.p4_transfer
check("F P4 order two", p4.exact_order_two and p4.partition_forest_positive_torsion)
check("F same neutral target", p4.work160_target_is_same_neutral_complex)
check("F repeated obstruction", p4.repeated_nonzero_connecting_obstructions == 2)
check("F Cech/P4 separation", not p4.realization_cech_positive_homology_after_completion
      and not p4.fiber_types_identified)
check("F no new paper theorem", not p4.new_paper_theorem_claimed)
check("F six typed fiber boundaries", len(report.fiber_boundaries) == 6
      and all(not row.identified_with_other_fiber_types
              for row in report.fiber_boundaries))
check("F 16 transfer decisions", len(report.transfers) == 16)
check("F status census", (report.instantiated_transfer_count,
      report.guarded_transfer_count, report.excluded_preview_count) == (7, 7, 2))
check("F literal matches", report.literal_type_match_count == 8)
check("F no fiber conflation", not report.same_word_fiber_identification_claimed)


section("G. Independent reconstruction")
clean = review.build_clean_room_review()
combined = review.review_public_artifacts(clean)
check("G clean verifies", review.verify_clean_room_review(clean))
check("G no production import", not clean.production_imported)
check("G clean digest frozen", clean.digest == review.EXPECTED_CLEAN_DIGEST)
check("G combined verifies", review.verify_work166_independent_review(combined))
check("G 25 public comparisons", len(combined.public.rows) == 25
      and all(value for _label, value in combined.public.rows))
check("G 14 production attacks", len(combined.public.production_attacks) == 14
      and all(combined.public.production_attacks))
check("G public digest frozen", combined.public.digest == review.EXPECTED_PUBLIC_DIGEST)
check("G combined digest frozen", combined.digest == review.EXPECTED_COMBINED_DIGEST)


section("H. Formal compilation")
lean_path = ROOT / "env-lean/EnvLean/HdagTypedTransfer.lean"
source = lean_path.read_text()
escape = re.compile(r"^\s*(sorry|admit|unsafe|opaque|partial|axiom|native_decide)\b|sorryAx",
                    re.MULTILINE)
check("H no proof escape", not escape.search(source))
check("H all anchors present", all(name.rsplit(".", 1)[-1] in source
                                     for name in report.formal_declarations))
lean_bin = Path.home() / ".local/lean-4.33.0/bin"
lean_root = lean_bin.parent
glibc_root = Path.home() / ".local/glibc-chroot"
loader = glibc_root / "lib64/ld-linux-x86-64.so.2"
package_paths = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
with tempfile.TemporaryDirectory(prefix="work166-lean-") as temporary:
    temporary_path = Path(temporary)
    output = temporary_path / "EnvLean/HdagTypedTransfer.olean"
    output.parent.mkdir(parents=True, exist_ok=True)
    environment = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1",
        "LEAN_PATH": ":".join(str(item) for item in (
            temporary_path, ROOT / "env-lean/.lake/build/lib/lean",
            lean_root / "lib/lean", *package_paths))}
    command = [str(loader), "--library-path", ":".join((
        str(glibc_root / "lib64"), str(glibc_root / "usr/lib64"),
        str(lean_root / "lib/lean"))), str(lean_bin / "lean",
        ), "-DwarningAsError=true", "-o", str(output), str(lean_path)]
    compiled = subprocess.run(command, cwd=ROOT, env=environment, text=True,
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    check("H Lean compiles", compiled.returncode == 0 and output.is_file(), compiled.stdout)


section("I. Mutation rejection")
for index, rejected in enumerate(work.focused_attacks(report), 1):
    attack(f"I production rejects attack {index}", rejected)
for label, rejected in review.focused_attacks(combined):
    attack(f"I review rejects {label}", rejected)
attack("I corrupt seal rejected", not work.verify_work166_hdag_typed_transfer_report(
    replace(report, digest="0" * 64), replay_sources=False))


section("J. Surface and summary")
surface = (ROOT / "work-166.md").read_text()
check("J lineage present", "## 3. Bounded complete-lineage model" in surface)
check("J coherence present", "## 5. Čech coherence is formal, not historical exactness" in surface)
check("J hierarchy present", "## 6. Exactness is a strict typed hierarchy" in surface)
check("J P4 present", "## 7. P4 is the literal theorem bridge" in surface)
check("J transfers present", "## 9. Transfer ledger" in surface)
check("J nonclaims retained", "## 12. Retained nonclaims" in surface)
check("J 20 attacks rejected", ATTACK_PASS == 20, ATTACK_PASS)
check("J no earlier failure", FAIL == 0, FAIL)

print(f"\nRESULT: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
