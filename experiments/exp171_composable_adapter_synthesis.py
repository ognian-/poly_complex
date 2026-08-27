#!/usr/bin/env python3
"""Experiment 171: Work-156 composable-adapter synthesis release gate.

This gate verifies the frozen campaign manifest and successor surfaces.  It
does not execute the production or release gates of Works 147--155.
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
    raise SystemExit("exp171 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "apoly/composable_adapter_synthesis.py"
SPEC = importlib.util.spec_from_file_location(
    "work156_composable_adapter_synthesis", MODULE_PATH,
)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load Work-156 synthesis module")
work = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = work
SPEC.loader.exec_module(work)


WORK_SOURCE_SHA256 = "ff26ed9d8fd2083dcd775ca4c1b45e37feba5547bf31c54e7404a3c661109fca"
EXPECTED_DOCUMENT_HASHES = {
    "theory-6.md":
        "4a3144c44dc65fadf40604a685dab062ca3c175de059b4244a6275efd3376535",
    "theorem-ledger-6.json":
        "755df0228381f8afe6bc1ebc59fe89ca5e72133fa34e2ff7243355741db975e5",
    "composable-adapter-atlas.md":
        "0ddee98b0417b0bd78d2a06c5b01075f9f5b3edbb8bf93be5ca7843d464c5be0",
    "theory-7.md":
        "6261984c760fca6cd03a23ab823dfa738b33da153509a35d4e39702db5d17ccb",
    "theorem-ledger-7.json":
        "8aaa08679d3c32ce125c27b52465f58fdda5931b10f1a208fbd61bd87b018361",
    "typed-complex.md":
        "efa85a47c9b6d25841bb7c6bb985d651410aeca3d2e1846023a6cd9bec2001ec",
    "operation-fold-geometry.md":
        "2d41cc5444e9c4fb894d984e1ea392fa0a8ceff6e35c61ae0544ea8dc4cb689f",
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


section("A. Frozen Work-156 synthesis cut")

actual_source_hash = file_sha("apoly/composable_adapter_synthesis.py")
check("A synthesis source hash is frozen",
      actual_source_hash == WORK_SOURCE_SHA256, actual_source_hash)
for relative, expected in EXPECTED_DOCUMENT_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", actual == expected, actual)
check("A capstone report exists", (ROOT / "work-156.md").is_file())
check("A campaign charter exists", (ROOT / "composable-adapter-atlas.md").is_file())
check("A successor theory exists", (ROOT / "theory-7.md").is_file())
check("A successor ledger exists", (ROOT / "theorem-ledger-7.json").is_file())

report = work.self_check()
check("A production report verifies",
      work.verify_work156_composable_adapter_synthesis_report(report))
check("A identifier is exact", report.identifier
      == "Coh_poly/work156-composable-adapter-synthesis/v1")
check("A report digest is frozen", report.digest
      == work.EXPECTED_REPORT_DIGEST
      and work.EXPECTED_REPORT_DIGEST != "TO_FREEZE")
check("A campaign begins at Work 146", report.campaign_root_commit
      == "d3c6b176d25577343e81a66314f7c17a1dd0e2be")
check("A evidence ends at Work 155", report.completed_through_commit
      == "9b079d4db9f8d9dc7ac9a38439e26af7cb0f01a3")


section("B. Proportional evidence pins")

pins = report.work_pins
check("B nine prior work cuts are pinned", len(pins) == 9)
check("B works are contiguous", tuple(row.work for row in pins)
      == tuple(range(147, 156)))
check("B commits are unique", len({row.commit for row in pins}) == 9)
check("B production sources are unique", len({row.source_path for row in pins}) == 9)
check("B independent reviews are unique", len({row.review_path for row in pins}) == 9)
check("B release gates are unique", len({row.release_gate_path for row in pins}) == 9)
check("B every production source hash matches", all(
      file_sha(row.source_path) == row.source_sha256 for row in pins))
check("B every independent review hash matches", all(
      file_sha(row.review_path) == row.review_sha256 for row in pins))
check("B every release-gate hash matches", all(
      file_sha(row.release_gate_path) == row.release_gate_sha256 for row in pins))
check("B six formal modules are retained",
      sum(row.lean_path is not None for row in pins) == 6)
check("B every formal-module hash matches", all(
      row.lean_path is None or file_sha(row.lean_path) == row.lean_sha256
      for row in pins))
check("B every report identifier is distinct",
      len({row.report_identifier for row in pins}) == 9)
check("B every report digest is a SHA-256", all(
      re.fullmatch(r"[0-9a-f]{64}", row.report_digest) is not None
      for row in pins))
check("B production constants are frozen", report.report_constants_frozen)
check("B production sources are frozen", report.production_sources_frozen)
check("B reviews are frozen", report.independent_reviews_frozen)
check("B release gates are frozen", report.release_gates_present)
check("B formal modules are frozen", report.formal_modules_frozen)


section("C. Git lineage")

check("C declared lineage is linear", report.linear_commit_lineage)
check("C commit subjects are exact", report.commit_subjects_exact)
check("C first parent is Work 146", pins[0].parent_commit
      == report.campaign_root_commit)
check("C final evidence commit is Work 155", pins[-1].commit
      == report.completed_through_commit)
check("C every live commit subject matches", all(
      git("show", "-s", "--format=%s", row.commit) == f"Work {row.work}"
      for row in pins))
check("C every live parent matches", all(
      git("rev-parse", f"{row.commit}^") == row.parent_commit
      for row in pins))
check("C Work 147 descends from Work 146",
      git("merge-base", "--is-ancestor", report.campaign_root_commit,
          pins[0].commit) == "")
check("C Work 155 descends from every campaign commit", all(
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
check("D Theory 6 remains exact", file_sha("theory-6.md")
      == EXPECTED_DOCUMENT_HASHES["theory-6.md"])
check("D Ledger 6 remains exact", file_sha("theorem-ledger-6.json")
      == EXPECTED_DOCUMENT_HASHES["theorem-ledger-6.json"])


section("E. Versioned ledger")

ledger = report.ledger_summary
ledger_json = json.loads((ROOT / "theorem-ledger-7.json").read_text())
check("E schema version is seven", ledger.schema_version == 7)
check("E ledger closes after Work 156", ledger.updated_after_work == 156)
check("E campaign identifier is exact", ledger.campaign
      == "composable-adapter-atlas-faithful-interface/v1")
check("E eleven records are retained", ledger.record_count == 11)
check("E identifiers are unique", ledger.unique_identifiers)
check("E statuses are valid", ledger.statuses_valid)
check("E status census is exact", ledger.status_counts
      == (("computed", 3), ("definition", 2), ("proved", 6)))
check("E work census is exact", ledger.work_counts
      == ((147, 1), (148, 1), (149, 1), (150, 1), (151, 1),
          (152, 1), (153, 1), (154, 1), (155, 2), (156, 1)))
check("E dependencies resolve", ledger.dependencies_resolved_against_current_or_predecessor)
check("E every artifact path exists", ledger.artifact_paths_present)
check("E predecessor hashes match", ledger.predecessor_hashes_match)
check("E predecessor mutation is forbidden", not ledger.predecessor_mutation_permitted)
check("E successor theory is named", ledger.successor_theory == "theory-7.md")
check("E Work 156 has a single record", Counter(
      row["work"] for row in ledger_json["records"])[156] == 1)
final_record = next(row for row in ledger_json["records"] if row["work"] == 156)
check("E synthesis record remains a definition", final_record["status"] == "definition")
check("E synthesis record names the source module",
      "apoly/composable_adapter_synthesis.py" in final_record["artifacts"])
check("E synthesis record names the release gate",
      "experiments/exp171_composable_adapter_synthesis.py"
      in final_record["artifacts"])
check("E synthesis does not claim a factorization system",
      "not a global factorization system" in final_record["scope"])


section("F. Earned campaign synthesis")

check("F independent second bridge exists", report.second_bridge_found)
check("F six primitive composites are exact",
      report.exact_primitive_composition_count == 6)
check("F seven structural squares commute", report.commuting_square_count == 7)
check("F three faithful sectors instantiate one theorem",
      report.positive_faithful_sector_count == 3)
check("F twenty-seven canonical adapters are retained",
      report.canonical_adapter_count == 27)
check("F arrangement transport count is exact",
      report.arrangement_transport_check_count == 46773)
check("F no semantic comparison cell is invented",
      report.supplied_semantic_comparison_cell_count == 0)
check("F faithful-interface theorem is promoted",
      report.faithful_interface_theorem_promoted)
check("F no global adapter category is promoted",
      not report.global_adapter_category_claimed)
check("F no global ontology is promoted", not report.global_ontology_claimed)
check("F seven promoted claims are explicit", len(report.promoted_claims) == 7)
check("F eight retained nonclaims are explicit", len(report.retained_nonclaims) == 8)
check("F the next campaign is explicit",
      report.next_campaign.startswith("faithful-core / typed-defect-fiber"))
check("F a clean final handoff is required", report.final_clean_worktree_required)


section("G. Cross-document anchors")

charter = (ROOT / "composable-adapter-atlas.md").read_text()
theory = (ROOT / "theory-7.md").read_text()
typed = (ROOT / "typed-complex.md").read_text()
fold = (ROOT / "operation-fold-geometry.md").read_text()
capstone = (ROOT / "work-156.md").read_text()
check("G charter records the two regimes", "## 11. Two adapter regimes" in charter)
check("G charter records exact composition boundary",
      "## 12. Exact composition boundary" in charter)
check("G charter retains permanent distinctions",
      "## 14. Permanent distinctions" in charter)
check("G charter names the successor program",
      "## 15. Successor discovery program" in charter)
check("G Theory 7 names faithful interfaces", "Faithful Interfaces" in theory)
check("G Theory 7 names typed defects", "Typed Defects" in theory)
check("G Theory 7 preserves the predecessor boundary",
      "## 1. Immutable predecessor boundary" in theory)
check("G Theory 7 states the generic theorem",
      "## 4. Faithful common-interface reconstruction" in theory)
check("G Theory 7 retains lossy comparison",
      "## 6. Lossy comparison and typed defect" in theory)
check("G typed complex records the faithful chart",
      "## 21. Post–Work-156 faithful-interface and defect atlas" in typed)
check("G typed complex retains EML and ETP separately",
      "### 21.4 Consequences for EML and ETP" in typed)
check("G typed complex names virtual indexing",
      "### 21.5 Virtual indexed extension" in typed)
check("G operation-fold document records the continuation",
      "## 24. Post–Work-156 adapter continuation" in fold)
check("G operation-fold document asks transfer questions",
      "### 24.4 Next transfer questions" in fold)
check("G capstone records the independent second bridge",
      "## 3. The independent second bridge" in capstone)
check("G capstone records unified consequences",
      "## 7. Consequences for the unified direction" in capstone)
check("G capstone retains nonclaims", "## 9. Retained nonclaims" in capstone)
check("G capstone names the next campaign", "## 10. Next discovery campaign" in capstone)
check("G every synthesis surface retains the governing rule", all(
      "freeze evidence, not ontology" in text.lower()
      for text in (charter, theory, typed, capstone)))


section("H. Formal evidence and no replay")

lean_rows = tuple(row for row in pins if row.lean_path is not None)
check("H six Lean files are pinned", len(lean_rows) == 6)
check("H no Lean file contains sorry", all(
      re.search(r"\bsorry\b", (ROOT / row.lean_path).read_text()) is None
      for row in lean_rows))
check("H no Lean file contains admit", all(
      re.search(r"\badmit\b", (ROOT / row.lean_path).read_text()) is None
      for row in lean_rows))
check("H no Lean file introduces an axiom", all(
      re.search(r"(?m)^\s*axiom\b", (ROOT / row.lean_path).read_text()) is None
      for row in lean_rows))
check("H no Lean file uses native_decide", all(
      "native_decide" not in (ROOT / row.lean_path).read_text()
      for row in lean_rows))
source_text = MODULE_PATH.read_text()
check("H synthesis source documents no replay",
      "does not execute or replay Works 147--155" in source_text)
check("H synthesis source imports no prior work module",
      not any(f"import apoly.{Path(row.source_path).stem}" in source_text
              for row in pins))
check("H synthesis uses read-only Git queries",
      "subprocess.run" in source_text and "_git(" in source_text)
check("H synthesis contains no shell deletion", "rm -" not in source_text)
check("H synthesis contains no subprocess gate execution",
      not any(row.release_gate_path in source_text.split("subprocess.run", 1)[-1]
              for row in pins))


section("I. Focused mutation rejection")

for label, rejected in work.focused_attacks(report):
    attack(f"I reject {label}", rejected)
wrong_digest = replace(report, digest="0" * 64)
attack("I reject wrong report digest",
       not work.verify_work156_composable_adapter_synthesis_report(wrong_digest))


section("J. Release summary")

check("J all focused attacks were rejected", ATTACK_PASS == 11, ATTACK_PASS)
check("J no check failed before summary", FAIL == 0, FAIL)

print(f"\nRESULT: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
