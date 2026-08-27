#!/usr/bin/env python3
"""Experiment 183: Work-168 faithful-core/fiber synthesis release gate.

The gate checks the frozen evidence manifest and successor surfaces.  It does
not execute the production, review, or release-gate programs of Works
157--167.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp183 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "apoly/faithful_core_fiber_synthesis.py"
SPEC = importlib.util.spec_from_file_location(
    "work168_faithful_core_fiber_synthesis", MODULE_PATH,
)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load Work-168 synthesis module")
work = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = work
SPEC.loader.exec_module(work)


WORK_SOURCE_SHA256 = "30b1ffa1f5c769ff5cab92f8393258b896e15ef4cf3b6c0cea0dbc982d276f77"
EXPECTED_DOCUMENT_HASHES = {
    "theory-7.md":
        "6261984c760fca6cd03a23ab823dfa738b33da153509a35d4e39702db5d17ccb",
    "theorem-ledger-7.json":
        "8aaa08679d3c32ce125c27b52465f58fdda5931b10f1a208fbd61bd87b018361",
    "faithful-core-defect-fiber.md":
        "a05ab46c2dddf5e65e4e6a7fd0516be1ea9e8d0b49f1a5e7677ed60b10e0536f",
    "theory-8.md":
        "b1a435764c06b718d41799791f8ac9947dd7f3b268a736c4ed8412df4d523e20",
    "theorem-ledger-8.json":
        "b821e504c6c073c488e8226394feb3c064acd3285c726c430ab79484ebe7f5c0",
    "typed-complex.md":
        "b9659d6d71599fda311bb90d247bbe91df8a0147b68c3434933a7891d97cda1f",
    "operation-fold-geometry.md":
        "0b3aa91a6cb009c6dab449a8336a552680d7ddf7e20908c170b6703fab2d55bc",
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


def git(*arguments: str) -> str:
    completed = subprocess.run(
        ("git", *arguments), cwd=ROOT, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
    )
    if completed.returncode != 0:
        raise AssertionError(completed.stderr.strip())
    return completed.stdout.strip()


section("A. Frozen Work-168 synthesis cut")

actual_source_hash = file_sha("apoly/faithful_core_fiber_synthesis.py")
check("A synthesis source hash is frozen",
      actual_source_hash == WORK_SOURCE_SHA256, actual_source_hash)
for relative, expected in EXPECTED_DOCUMENT_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", actual == expected, actual)
check("A capstone report exists", (ROOT / "work-168.md").is_file())
check("A completed campaign charter exists",
      (ROOT / "faithful-core-defect-fiber.md").is_file())
check("A successor theory exists", (ROOT / "theory-8.md").is_file())
check("A successor ledger exists", (ROOT / "theorem-ledger-8.json").is_file())

report = work.self_check()
check("A production report verifies",
      work.verify_work168_faithful_core_fiber_synthesis_report(report))
check("A identifier is exact", report.identifier
      == "Coh_poly/work168-faithful-core-fiber-synthesis/v1")
check("A report digest is frozen", report.digest
      == work.EXPECTED_REPORT_DIGEST
      and work.EXPECTED_REPORT_DIGEST != "TO_FREEZE")
check("A campaign begins at Work 156", report.campaign_root_commit
      == "d8123a68a4921a5b41d561ebba8033ff90ccfc75")
check("A evidence ends at Work 167", report.completed_through_commit
      == "9e233746b8689beb28fecb8a0b7e70816adf402f")


section("B. Proportional evidence pins")

pins = report.work_pins
check("B eleven prior work cuts are pinned", len(pins) == 11)
check("B works are contiguous", tuple(row.work for row in pins)
      == tuple(range(157, 168)))
check("B commits are unique", len({row.commit for row in pins}) == 11)
check("B production sources are unique", len({row.source_path for row in pins}) == 11)
check("B independent reviews are unique", len({row.review_path for row in pins}) == 11)
check("B release gates are unique", len({row.release_gate_path for row in pins}) == 11)
check("B work reports are unique", len({row.work_report_path for row in pins}) == 11)
check("B every production source hash matches", all(
      file_sha(row.source_path) == row.source_sha256 for row in pins))
check("B every independent review hash matches", all(
      file_sha(row.review_path) == row.review_sha256 for row in pins))
check("B every release-gate hash matches", all(
      file_sha(row.release_gate_path) == row.release_gate_sha256 for row in pins))
check("B every work-report hash matches", all(
      file_sha(row.work_report_path) == row.work_report_sha256 for row in pins))
check("B ten formal modules are retained",
      sum(row.lean_path is not None for row in pins) == 10)
check("B every formal-module hash matches", all(
      row.lean_path is None or file_sha(row.lean_path) == row.lean_sha256
      for row in pins))
check("B every report identifier is distinct",
      len({row.report_identifier for row in pins}) == 11)
check("B every report digest is a SHA-256", all(
      re.fullmatch(r"[0-9a-f]{64}", row.report_digest) is not None
      for row in pins))
check("B production constants are frozen", report.report_constants_frozen)
check("B production sources are frozen", report.production_sources_frozen)
check("B reviews are frozen", report.independent_reviews_frozen)
check("B release gates are frozen", report.release_gates_frozen)
check("B formal modules are frozen", report.formal_modules_frozen)
check("B work reports are frozen", report.work_reports_frozen)


section("C. Git lineage")

check("C declared lineage is linear", report.linear_commit_lineage)
check("C commit subjects are exact", report.commit_subjects_exact)
check("C first parent is Work 156", pins[0].parent_commit
      == report.campaign_root_commit)
check("C final evidence commit is Work 167", pins[-1].commit
      == report.completed_through_commit)
check("C every live subject matches", all(
      git("show", "-s", "--format=%s", row.commit) == f"Work {row.work}"
      for row in pins))
check("C every live parent matches", all(
      git("rev-parse", f"{row.commit}^") == row.parent_commit for row in pins))
check("C Work 157 descends from Work 156",
      git("merge-base", "--is-ancestor", report.campaign_root_commit,
          pins[0].commit) == "")
check("C Work 167 descends from every campaign commit", all(
      git("merge-base", "--is-ancestor", row.commit,
          report.completed_through_commit) == "" for row in pins))


section("D. Immutable predecessor and successor surfaces")

documents = report.document_pins
check("D seven document cuts are pinned", len(documents) == 7)
check("D document paths are unique", len({row.path for row in documents}) == 7)
check("D all document hashes match", all(
      file_sha(row.path) == row.sha256 for row in documents))
check("D exactly two predecessor surfaces are immutable",
      sum(row.immutable for row in documents) == 2)
check("D immutable predecessor hashes match",
      report.predecessor_surfaces_immutable)
check("D successor surfaces are frozen", report.successor_surfaces_frozen)
check("D Theory 7 remains exact", file_sha("theory-7.md")
      == EXPECTED_DOCUMENT_HASHES["theory-7.md"])
check("D Ledger 7 remains exact", file_sha("theorem-ledger-7.json")
      == EXPECTED_DOCUMENT_HASHES["theorem-ledger-7.json"])


section("E. Versioned theorem ledger")

ledger = report.ledger_summary
ledger_json = json.loads((ROOT / "theorem-ledger-8.json").read_text())
check("E schema version is eight", ledger.schema_version == 8)
check("E ledger closes after Work 168", ledger.updated_after_work == 168)
check("E campaign identifier is exact", ledger.campaign
      == "faithful-core-typed-defect-fiber/v1")
check("E thirteen records are retained", ledger.record_count == 13)
check("E identifiers are unique", ledger.unique_identifiers)
check("E statuses are valid", ledger.statuses_valid)
check("E status census is exact", ledger.status_counts == (
      ("computed", 1), ("definition", 2), ("proved", 9), ("refuted", 1)))
check("E work census is exact", ledger.work_counts == (
      (157, 1), (158, 1), (159, 1), (160, 1), (161, 1), (162, 1),
      (163, 1), (164, 1), (165, 1), (166, 1), (167, 2), (168, 1)))
check("E dependencies resolve", ledger.dependencies_resolved_against_current_or_predecessor)
check("E every artifact path exists", ledger.artifact_paths_present)
check("E predecessor hashes match", ledger.predecessor_hashes_match)
check("E predecessor mutation is forbidden", not ledger.predecessor_mutation_permitted)
check("E successor theory is named", ledger.successor_theory == "theory-8.md")
check("E Work 167 has positive and negative records", Counter(
      row["status"] for row in ledger_json["records"] if row["work"] == 167)
      == Counter(("proved", "refuted")))
final_record = next(row for row in ledger_json["records"] if row["work"] == 168)
check("E synthesis record is a definition", final_record["status"] == "definition")
check("E synthesis record names the source module",
      "apoly/faithful_core_fiber_synthesis.py" in final_record["artifacts"])
check("E synthesis record names the gate",
      "experiments/exp183_faithful_core_fiber_synthesis.py"
      in final_record["artifacts"])
check("E synthesis declines a global fibration",
      "not a global fibration" in final_record["scope"])


section("F. Earned campaign synthesis")

check("F three product coordinates are retained", report.product_coordinate_count == 3)
check("F one chain split is retained", report.chain_split_count == 1)
check("F two chain obstructions are retained", report.chain_obstruction_count == 2)
check("F four local root choices are retained", report.local_root_section_count == 4)
check("F no root choice descends globally", report.global_root_descent_count == 0)
check("F one nonzero root holonomy is retained", report.nonzero_root_holonomy_count == 1)
check("F six squares commute", report.commuting_square_count == 6)
check("F five squares are Cartesian", report.cartesian_square_count == 5)
check("F one commuting square is non-Cartesian", report.noncartesian_square_count == 1)
check("F supplied Cech cells total 5115", report.supplied_comparison_cell_count == 5115)
check("F horn and boundary checks total 15345", report.horn_boundary_check_count == 15345)
check("F six metric schemas are retained", report.metric_schema_count == 6)
check("F two unbounded indexed schemas are retained",
      report.virtual_unbounded_schema_count == 2)
check("F HDAG word census is exact", report.hdag_lineage_word_count == 40)
check("F HDAG semantic census is exact", report.hdag_semantic_morphism_count == 6)
check("F nine shortest HDAG cores exist", report.hdag_shortest_core_count == 9)
check("F no shortest HDAG core is symmetry fixed",
      report.hdag_symmetry_fixed_core_count == 0)
check("F seven positive schemas are promoted",
      report.promoted_positive_schema_count == 7)
check("F two negative boundaries are promoted",
      report.promoted_negative_boundary_count == 2)
check("F promotion evidence has 27 instances",
      report.promotion_evidence_instance_count == 27)
check("F promotion evidence spans ten sectors", report.promotion_sector_count == 10)
check("F 1030 fresh promotion checks pass", report.fresh_promotion_check_count == 1030)
check("F a prospective global record is defined", report.prospective_global_record_defined)
check("F no global ontology is claimed", not report.global_ontology_claimed)
check("F nine promoted synthesis claims are explicit", len(report.promoted_claims) == 9)
check("F eleven nonclaims are retained", len(report.retained_nonclaims) == 11)
check("F the next campaign is constructive",
      report.next_campaign.startswith("construct a two-sector"))
check("F clean final handoff is required", report.final_clean_worktree_required)


section("G. Cross-document synthesis anchors")

charter = (ROOT / "faithful-core-defect-fiber.md").read_text()
theory = (ROOT / "theory-8.md").read_text()
typed = (ROOT / "typed-complex.md").read_text()
fold = (ROOT / "operation-fold-geometry.md").read_text()
capstone = (ROOT / "work-168.md").read_text()
check("G charter records completed outcome",
      "## 10. Completed campaign outcome" in charter)
check("G charter retains the initial evidence boundary",
      "## 5. Initial evidence boundary" in charter)
check("G charter retains Work-159 correction",
      "Work-159 correction" in charter)
check("G Theory 8 preserves predecessor boundary",
      "## 1. Immutable predecessor boundary" in theory)
check("G Theory 8 defines the minimal release kernel",
      "## 3. The minimal release kernel" in theory)
check("G Theory 8 separates exactness",
      "## 10. Exactness is separate from quotient coherence" in theory)
check("G Theory 8 contains HDAG bridge",
      "## 13. Complete lineage and the HDAG bridge" in theory)
check("G Theory 8 contains exact-first promotion",
      "## 14. Exact-first promoted schemas" in theory)
check("G Theory 8 names prospective global object",
      "## 20. A prospective global object" in theory)
check("G Theory 8 retains nonclaims", "## 22. Retained nonclaims" in theory)
check("G typed complex records faithful-core calculus",
      "## 22. Post–Work-168 faithful-core and typed-fiber calculus" in typed)
check("G typed complex relates EML and ETP",
      "### 22.2 EML, ETP, and object-per-dimension" in typed)
check("G typed complex preserves Work2 topology",
      "### 22.3 Work2 and the topological line" in typed)
check("G typed complex records compiler interpretation",
      "### 22.4 Compiler interpretation" in typed)
check("G operation-fold records complete-lineage synthesis",
      "## 25. Post–Work-168 release fibers and complete-lineage synthesis" in fold)
check("G operation-fold distinguishes two higher structures",
      "### 25.1 Two higher structures over one release" in fold)
check("G operation-fold records exactness hierarchy",
      "### 25.2 Exactness hierarchy" in fold)
check("G operation-fold proposes joint experiment",
      "### 25.5 Next joint experiment" in fold)
check("G capstone records HDAG transfer",
      "## 5. HDAG transfer and the fold essence" in capstone)
check("G capstone records unified consequences",
      "## 6. Consequences for the unified lineages" in capstone)
check("G capstone records read-only manifest", "## 7. Read-only capstone" in capstone)
check("G capstone retains nonclaims", "## 8. Retained nonclaims" in capstone)
check("G capstone names next campaign", "## 9. Next discovery campaign" in capstone)
check("G synthesis surfaces retain governing rule", all(
      "freeze evidence, not ontology" in text.lower()
      for text in (charter, theory, typed, fold, capstone)))


section("H. Formal evidence and no replay")

lean_rows = tuple(row for row in pins if row.lean_path is not None)
check("H ten Lean files are pinned", len(lean_rows) == 10)
check("H no Lean file contains sorry", all(
      re.search(r"\bsorry\b", (ROOT / row.lean_path).read_text()) is None
      for row in lean_rows))
check("H no Lean file contains admit", all(
      re.search(r"(?m)^\s*admit\b", (ROOT / row.lean_path).read_text()) is None
      for row in lean_rows))
check("H no Lean file introduces an axiom", all(
      re.search(r"(?m)^\s*axiom\b", (ROOT / row.lean_path).read_text()) is None
      for row in lean_rows))
check("H no Lean file uses native_decide", all(
      "native_decide" not in (ROOT / row.lean_path).read_text()
      for row in lean_rows))
source_text = MODULE_PATH.read_text()
check("H synthesis source documents no replay",
      "does not execute or replay Works 157--167" in source_text)
check("H synthesis imports no predecessor work module", not any(
      f"import apoly.{Path(row.source_path).stem}" in source_text for row in pins))
check("H manifest reports zero predecessor replays",
      report.predecessor_full_replay_count == 0)
check("H synthesis uses read-only Git queries",
      "subprocess.run" in source_text and "_git(" in source_text)
check("H synthesis contains no shell deletion", "rm -" not in source_text)
check("H synthesis contains no subprocess gate execution", not any(
      row.release_gate_path in source_text.split("subprocess.run", 1)[-1]
      for row in pins))


section("I. Focused mutation rejection")

for label, rejected in work.focused_attacks(report):
    attack(f"I reject {label}", rejected)
wrong_digest = replace(report, digest="0" * 64)
attack("I reject wrong report digest",
       not work.verify_work168_faithful_core_fiber_synthesis_report(wrong_digest))


section("J. Release summary")

check("J all focused attacks were rejected", ATTACK_PASS == 15, ATTACK_PASS)
check("J no check failed before summary", FAIL == 0, FAIL)

print(f"\nRESULT: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
