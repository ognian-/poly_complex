#!/usr/bin/env python3
"""Experiment 182: Work-167 exact-first promotion release gate."""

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
    raise SystemExit("exp182 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import exact_first_promotion as work
from apoly import exact_first_promotion_review as review


EXPECTED_HASHES = {
    "apoly/exact_first_promotion.py":
        "038eecda124e914ac6d08fff4a805794de9cd2cd462b311027d09db5ec53220a",
    "apoly/exact_first_promotion_review.py":
        "56a491acba9508f77010df2c68af240c58d51dc230ee8a09d822733bee95b096",
    "env-lean/EnvLean/ExactFirstPromotion.lean":
        "c0baf68b692465641fbe916e5041cbdd9647217b00d140fcc4a416cbdf95cf06",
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


section("A. Frozen Work-167 cut")
for path, expected in EXPECTED_HASHES.items():
    actual = file_sha(path)
    check(f"A hash {path}", actual == expected, actual)
report = work.self_check()
check("A production verifies", work.verify_work167_exact_first_promotion_report(report))
check("A identifier exact", report.identifier
      == "Coh_poly/work167-exact-first-promotion/v1")
check("A digest frozen", report.digest == work.EXPECTED_REPORT_DIGEST
      == "9b6da91f5ba49c443fd0e87fac68b7d380a9fd34b95bc1ead17fd61a098eb666")
check("A source cut", len(report.source_pins) == 10)
check("A no predecessor replay", report.predecessor_full_replay_count == 0)


section("B. Exact-first promotion rule")
check("B nine promotions", report.promotion_count == len(report.promotions) == 9)
check("B seven plus two", (report.theorem_promotion_count,
      report.negative_boundary_promotion_count) == (7, 2))
check("B 27 evidence instances", report.evidence_instance_count == 27)
check("B ten sectors", report.distinct_sector_mentions == 10)
check("B no hypothesis mismatch", report.promotion_hypothesis_mismatches == 0)
check("B no sector shortfall", report.promotion_sector_shortfalls == 0)
for row in report.promotions:
    check(f"B {row.name} identical hypotheses",
          row.identical_hypotheses_across_evidence)
    check(f"B {row.name} two sectors", row.minimum_two_sectors_met
          and row.distinct_sector_count >= 2)
    check(f"B {row.name} evidence exact", all(
        item.hypothesis_signature == row.hypothesis_signature
        and item.failure_count == 0 and item.conclusion_observed
        for item in row.evidence))
    check(f"B {row.name} formal", bool(row.formal_declarations))


section("C. Fresh constructive probes")
expected = (
    ("dependent", 32, 3, 0), ("core", 12, 3, 0),
    ("split", 106, 3, 0), ("transport", 38, 3, 0),
    ("cech", 450, 150, 0), ("metric", 348, 3, 0),
    ("indexed", 30, 2, 0), ("symmetry", 6, 3, 3),
    ("joint", 8, 2, 2),
)
for row, (suffix, checks, positives, negatives) in zip(report.probes,
                                                        expected, strict=True):
    check(f"C {suffix} identity", row.identifier.endswith(suffix))
    check(f"C {suffix} checks", row.check_count == checks)
    check(f"C {suffix} passes", row.failure_count == 0)
    check(f"C {suffix} witnesses", (row.positive_witness_count,
          row.negative_control_count) == (positives, negatives))
    check(f"C {suffix} finite", not row.materialized_global_family)
check("C total checks", (report.constructive_check_count,
      report.constructive_failure_count) == (1030, 0))


section("D. Promoted kernel")
kernel = report.kernel
check("D one required release", kernel.required_field == "typed total release q:R->S")
check("D nine optional fields", len(kernel.optional_fields) == 9)
check("D nine theorem layers", len(kernel.theorem_layers) == 9)
check("D semantic exactness separate", kernel.semantic_exactness_layer_separate)
check("D state topology separate", kernel.state_chain_complex_layer_separate)
check("D metric declared", kernel.metric_is_declared_data)
check("D no global ontology", not kernel.global_ontology_claimed)


section("E. Boundary retention")
check("E eleven boundaries", report.boundary_count == len(report.boundaries) == 11)
check("E none falsely promoted", report.falsely_promoted_boundary_count == 0
      and all(not row.promoted for row in report.boundaries))
for row in report.boundaries:
    check(f"E {row.identifier} missing hypothesis", bool(row.failed_or_missing_hypothesis))
    check(f"E {row.identifier} exact witness", bool(row.exact_witness))
    check(f"E {row.identifier} discovery value", bool(row.discovery_value))
check("E no canonical section", not report.canonical_section_claimed)
check("E no global split", not report.global_product_split_claimed)
check("E no local-global collapse", not report.local_sections_imply_global_claimed)
check("E no Cartesian collapse", not report.commuting_implies_cartesian_claimed)
check("E no semantic cell inference", not report.comparison_cells_semantic_claimed)
check("E no metric independence", not report.metric_independence_claimed)
check("E no HDAG fiber conflation", not report.hdag_fiber_types_conflated)


section("F. Independent reconstruction")
clean = review.build_clean_room_review()
combined = review.review_public_artifacts(clean)
check("F clean verifies", review.verify_clean_room_review(clean))
check("F no production import", not clean.production_imported)
check("F no predecessor replay", clean.predecessor_replays == 0)
check("F clean digest frozen", clean.digest == review.EXPECTED_CLEAN_DIGEST)
check("F combined verifies", review.verify_work167_independent_review(combined))
check("F 33 public comparisons", len(combined.public.rows) == 33
      and all(value for _label, value in combined.public.rows))
check("F 14 production attacks", len(combined.public.production_attacks) == 14
      and all(combined.public.production_attacks))
check("F public digest frozen", combined.public.digest == review.EXPECTED_PUBLIC_DIGEST)
check("F combined digest frozen", combined.digest == review.EXPECTED_COMBINED_DIGEST)


section("G. Formal compilation")
lean_path = ROOT / "env-lean/EnvLean/ExactFirstPromotion.lean"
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
with tempfile.TemporaryDirectory(prefix="work167-lean-") as temporary:
    temporary_path = Path(temporary)
    output = temporary_path / "EnvLean/ExactFirstPromotion.olean"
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
attack("H corrupt seal rejected", not work.verify_work167_exact_first_promotion_report(
    replace(report, digest="0" * 64), replay_sources=False))


section("I. Surface and summary")
surface = (ROOT / "work-167.md").read_text()
check("I rule present", "## 2. Promotion rule" in surface)
check("I positive theorems present", "## 3. The seven positive theorems" in surface)
check("I negative boundaries present", "## 4. Two promoted negative boundaries" in surface)
check("I kernel present", "## 5. The promoted kernel" in surface)
check("I retained boundaries present", "## 6. Eleven retained boundaries" in surface)
check("I nonclaims retained", "## 11. Retained nonclaims" in surface)
check("I 20 attacks rejected", ATTACK_PASS == 20, ATTACK_PASS)
check("I no earlier failure", FAIL == 0, FAIL)

print(f"\nRESULT: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
