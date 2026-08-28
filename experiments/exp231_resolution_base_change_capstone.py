#!/usr/bin/env python3
"""Experiment 231: Work-216 read-only resolution-base-change capstone gate."""
from __future__ import annotations

from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp231 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import resolution_base_change_capstone as work  # noqa: E402


PARENT = "5f882b938287bf7c42aa379cdece26ec1ca5d385"
SOURCE_HASH = "d2ce829feacecc7d1c6ae3ec3a2213ec71ae3d7c9764a77925b2ab06dd63b18e"
WORK_REPORT_HASH = "7ab9c74d5faa201f8d69e4da78925da4e5164cb200f7c900c56c73e021d720bf"
SCOPE = {
    "apoly/resolution_base_change_capstone.py",
    "experiments/exp231_resolution_base_change_capstone.py",
    "base-change-atlas.md",
    "theorem-ledger-12.json",
    "theory-12.md",
    "work-216.md",
}
PASS = FAIL = ATTACK_PASS = 0


def section(label):
    print("\n" + label + "\n" + "-" * len(label))


def check(label, condition, detail=""):
    global PASS, FAIL
    if condition is True:
        PASS += 1
        print("  [PASS] " + label)
    else:
        FAIL += 1
        print("  [FAIL] " + label + ": " + str(detail))


def attack(label, condition):
    global ATTACK_PASS
    check(label, condition)
    ATTACK_PASS += condition is True


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def git(*args):
    result = subprocess.run(("git", *args), cwd=ROOT, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.returncode, result.stdout.strip()


section("A. Read-only capstone artifact")
report = work.build_work216_capstone_report()
check("A source hash", sha("apoly/resolution_base_change_capstone.py") == SOURCE_HASH)
check("A identifier", report.identifier == work.WORK216_IDENTIFIER)
check("A verifies", work.verify_work216_capstone_report(report))
check("A digest", report.digest == work.EXPECTED_REPORT_DIGEST)
check("A work report hash", sha("work-216.md") == WORK_REPORT_HASH)
check("A eleven-by-eleven evidence", (len(report.campaign_commits),
      len(report.source_pins), len(report.gate_pins), len(report.report_pins),
      len(report.report_surfaces)) == (11, 11, 11, 11, 11))

section("B. Frozen evidence without replay")
for path, expected in report.source_pins:
    check("B source " + path, sha(path) == expected)
for path, expected in report.gate_pins:
    check("B gate " + path, sha(path) == expected)
for path, expected in report.report_pins:
    check("B report " + path, sha(path) == expected)
for path, expected in report.document_pins:
    check("B document " + path, sha(path) == expected)
source_text = (ROOT / "apoly/resolution_base_change_capstone.py").read_text()
check("B no relative predecessor imports", "from ." not in source_text)
check("B no execution/import machinery", all(token not in source_text
      for token in ("subprocess", "runpy", "importlib")))
check("B controls no replay", not report.controls.predecessor_module_imported
      and not report.controls.predecessor_experiment_executed
      and not report.controls.predecessor_report_rebuilt)

section("C. Linear Work-205--215 lineage")
previous = None
for number, commit in report.campaign_commits:
    code, subject = git("show", "-s", "--format=%s", commit)
    check(f"C Work {number} exists", code == 0 and subject == f"Work {number}", subject)
    if previous is not None:
        _code, parents = git("show", "-s", "--format=%P", commit)
        check(f"C Work {number} direct parent", parents == previous, parents)
    previous = commit
check("C frozen parent Work215", previous == PARENT)
check("C HEAD descends Work215", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)

section("D. Promoted theorem package")
check("D three resolution sectors", report.sector_count == len(report.sectors) == 3)
check("D exact sectors", tuple(row.identifier for row in report.sectors) == (
      "factor-subdivision", "guarded-eml-split", "interacting-indexed-factor"))
check("D every sector has result and control", all(row.kernel_result and row.cone_result
      and row.load_bearing_control for row in report.sectors))
check("D three promoted rows", len(report.promoted_laws) == 3)
check("D two generic laws", report.generic_law_count == 2
      and sum(row.generic_finite_free_z for row in report.promoted_laws) == 2)
check("D one indexed corollary", report.indexed_corollary_count == 1
      and not report.promoted_laws[-1].generic_finite_free_z)
check("D no carrier identity", all(not row.carrier_identity_required
      for row in report.promoted_laws))
check("D forced sign retained", "-H_rich" in report.promoted_laws[1].proof_anchor)

section("E. Orthogonal decorations")
check("E four decorations", report.decoration_count == len(report.decorations) == 4)
check("E exact decoration lanes", tuple(row.identifier for row in report.decorations) == (
      "branch-local-system", "proof-etp", "factor-conormal", "target-extraction"))
check("E every lane positive and obstructed", all(row.positive_result and row.obstruction
      and row.relation_to_base_change for row in report.decorations))
check("E none inferred by chain theorem", all(not row.inferred_by_chain_theorem
      for row in report.decorations))

section("F. Reopening and lineage atlas")
check("F ten boundaries", report.boundary_count == len(report.boundaries) == 10)
check("F every boundary reopenable", all(row.falsifier and row.reopening_datum
      and not row.permanent_impossibility for row in report.boundaries))
check("F seven lineages", report.lineage_count == len(report.lineages) == 7)
check("F exact lineage list", tuple(row.identifier for row in report.lineages) == (
      "polynomial", "factor", "eml", "etp", "work2", "hdag",
      "object-per-dimension"))
check("F every lineage bridge/frontier", all(row.new_strength and row.current_bridge
      and row.next_transport for row in report.lineages))
check("F controls open", not any(asdict(report.controls).values()))
check("F coherent next frontier", "homotopy-coherent" in report.next_frontier
      and "correction cells" in report.next_frontier)
check("F governing rule", report.governing_rule == "freeze evidence, not ontology")

section("G. Theory and ledger publication")
ledger = json.loads((ROOT / "theorem-ledger-12.json").read_text())
records = ledger["records"]
counts = {}
for row in records:
    counts[row["status"]] = counts.get(row["status"], 0) + 1
check("G schema", ledger["schema_version"] == 12
      and ledger["updated_after_work"] == 216
      and ledger["campaign"] == "interacting-resolution-base-change/v1")
check("G 22 records", len(records) == report.ledger_record_count == 22)
check("G status census", tuple(sorted(counts.items())) == report.ledger_status_counts
      == (("computed", 2), ("definition", 3), ("proved", 10), ("refuted", 7)))
check("G unique IDs", len({row["id"] for row in records}) == 22)
check("G every record scoped", all(row.get("scope") and row.get("nonclaims")
      for row in records))
check("G capstone record", records[-1]["id"]
      == "integration.typed-resolution-transport-atlas-v1"
      and records[-1]["work"] == 216)
atlas = (ROOT / "base-change-atlas.md").read_text()
theory = (ROOT / "theory-12.md").read_text()
check("G atlas anchors", all(anchor in atlas for anchor in (
      "## 1. What was promoted", "## 4. Seven-lane evidence table",
      "## 7. Reopening register", "## 8. Highest-value next frontier")))
check("G strict theorem anchor", "Theorem 12.6.1 — strict-isomorphism base change" in theory)
check("G retract theorem anchor", "Theorem 12.6.2 — compatible-deformation-retract base change"
      in theory)
check("G indexed theorem anchor", "Theorem 12.7.1 — bounded lazy indexed corollary" in theory)
check("G object-per-dimension anchor", "## 13. Object-per-dimension after base change"
      in theory)
check("G HDAG transfer anchor", "## 15. Transfer to Work2 and HDAG fold theory" in theory)

section("H. Immutable predecessor")
check("H Theory11 hash", sha("theory-11.md")
      == "6da62cedb068579afe5b2c9a9d4dfba0bb2e4edda795ce9b838e944ddd58941d")
check("H Ledger11 hash", sha("theorem-ledger-11.json")
      == "19ac483439f9be0cf812f0928dadd9e9684f016ba09c74f9beceacaa6a48e0bd")
check("H ledger declares immutability",
      ledger["immutable_predecessor"]["mutation_permitted"] is False)

section("I. Adversarial controls")
for label, rejected in work.focused_attacks(report):
    attack("I rejects " + label, rejected)
check("I eighteen attacks", ATTACK_PASS == 18, ATTACK_PASS)

section("J. Exact Work-216 scope")
_code, diff_names = git("diff", "--name-only", PARENT)
_code, untracked = git("ls-files", "--others", "--exclude-standard")
changed = set(filter(None, diff_names.splitlines()))
changed.update(filter(None, untracked.splitlines()))
check("J exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("J report present", (ROOT / "work-216.md").is_file())
check("J immutable predecessor absent", not {"theory-11.md", "theorem-ledger-11.json"}
      & changed)
check("J no failures", FAIL == 0, FAIL)

print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
