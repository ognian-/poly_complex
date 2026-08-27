#!/usr/bin/env python3
"""Experiment 195: Work-180 witnessed-route synthesis release gate."""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
import hashlib
import json
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp195 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import witnessed_route_synthesis as cap


EXPECTED_HASHES = {
    "apoly/witnessed_route_synthesis.py":
        "4851e1e658e938d151c7012eb95642c0ddee97a4fa5bf247a30f363af3baf2ab",
    "theory-8.md":
        "b1a435764c06b718d41799791f8ac9947dd7f3b268a736c4ed8412df4d523e20",
    "theorem-ledger-8.json":
        "b821e504c6c073c488e8226394feb3c064acd3285c726c430ab79484ebe7f5c0",
    "theory-9.md":
        "a47ad4ab37652a0e6ec2fa013f9c9ef2a4ede4e7945ae94b4f46e59c6c38624b",
    "theorem-ledger-9.json":
        "4245d320e29f3d25f1e606b1f15d0c0aba54326c0cbca0a57530a2df9ba606fe",
    "typed-complex.md":
        "9dda2dad8f356ef398de97a218071089a65bb57992be8d7302574128d53876a4",
    "operation-fold-geometry.md":
        "53bd5791e3a0ae04df5427ecf9d141ce27db865aad1a936117f33379a29a211f",
    "route-cell-geometry.md":
        "9309b24d3ff69a50b5fe78c119f63447cf6d12dc492588a7a26c3380410f3f57",
}
PASS = FAIL = ATTACK_PASS = 0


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


def attack(label: str, condition: object) -> None:
    global ATTACK_PASS
    check(label, condition)
    ATTACK_PASS += condition is True


def file_sha(relative: str) -> str:
    return hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()


def git_output(*arguments: str) -> str:
    completed = subprocess.run(
        ("git", *arguments), cwd=ROOT, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
    )
    if completed.returncode:
        return ""
    return completed.stdout.strip()


section("A. Frozen synthesis cut")
for relative, expected in EXPECTED_HASHES.items():
    actual = file_sha(relative)
    check(f"A hash {relative}", actual == expected, actual)
report = cap.self_check()
check("A report verifies",
      cap.verify_work180_witnessed_route_synthesis_report(report))
check("A identifier exact", report.identifier == cap.WORK180_IDENTIFIER)
check("A digest frozen", report.digest == cap.EXPECTED_REPORT_DIGEST)
check("A Work-180 report surface exists", (ROOT / "work-180.md").is_file())
check("A HEAD descends from Work 179",
      git_output("merge-base", "1615145", "HEAD")
      == "16151459b6e5419a6ce2e4c1d5563516506b8f63")


section("B. Eleven frozen predecessor works")
check("B exact Work vector",
      tuple(pin.work for pin in report.work_pins) == tuple(range(169, 180)))
check("B eleven independent reviews", report.independent_review_count == 11)
check("B eleven release gates", report.release_gate_count == 11)
check("B two formal modules", report.formal_module_count == 2)
check("B eleven frozen work reports", report.frozen_work_report_count == 11)
check("B linear lineage", report.linear_commit_lineage)
check("B exact subjects", report.commit_subjects_exact)
for pin in report.work_pins:
    check(f"B Work {pin.work} source", file_sha(pin.source_path) == pin.source_sha256)
    check(f"B Work {pin.work} review", file_sha(pin.review_path) == pin.review_sha256)
    check(f"B Work {pin.work} gate",
          file_sha(pin.release_gate_path) == pin.release_gate_sha256)
    check(f"B Work {pin.work} report",
          file_sha(pin.work_report_path) == pin.work_report_sha256)
    if pin.lean_path is not None:
        check(f"B Work {pin.work} Lean",
              file_sha(pin.lean_path) == pin.lean_sha256)


section("C. Immutable predecessor and additive integration")
check("C Theory 8 immutable", report.predecessor_surfaces_immutable)
check("C successor surfaces frozen", report.successor_surfaces_frozen)
check("C three additive prefixes", report.additive_integration_verified)
for pin in report.integration_prefix_pins:
    check(f"C additive prefix {pin.path}", cap._integration_prefix_valid(pin))
    source = (ROOT / pin.path).read_text()
    check(f"C heading {pin.path}", pin.appended_heading in source)
check("C Theory 9 hash", report.theory_summary.sha256
      == EXPECTED_HASHES["theory-9.md"])


section("D. Theorem Ledger 9")
ledger = report.ledger_summary
payload = json.loads((ROOT / "theorem-ledger-9.json").read_text())
check("D ledger verifies", cap._seal_valid(ledger, cap.LedgerSummary))
check("D schema and campaign", (ledger.schema_version, ledger.updated_after_work,
      ledger.campaign) == (9, 180, "witnessed-route-cell-geometry/v1"))
check("D fifteen records", ledger.record_count == len(payload["records"]) == 15)
check("D status histogram", ledger.status_counts == (
    ("computed", 2), ("definition", 2), ("proved", 8), ("refuted", 3)))
check("D unique identifiers", ledger.unique_identifiers)
check("D statuses valid", ledger.statuses_valid)
check("D dependencies resolved", ledger.dependencies_resolved)
check("D artifact paths present", ledger.artifact_paths_present)
check("D predecessor hashes match", ledger.predecessor_hashes_match)
check("D predecessor mutation forbidden", not ledger.predecessor_mutation_permitted)
check("D successor names Theory 9", ledger.successor_theory == "theory-9.md")
check("D work histogram", Counter(row["work"] for row in payload["records"]) == Counter({
    169: 1, 170: 1, 171: 2, 172: 1, 173: 1, 174: 1, 175: 1,
    176: 1, 177: 1, 178: 2, 179: 2, 180: 1,
}))


section("E. Theory 9 surface")
theory = report.theory_summary
source = (ROOT / "theory-9.md").read_text()
check("E theory summary verifies", cap._seal_valid(theory, cap.TheorySummary))
check("E thirteen required fragments", len(theory.required_fragments) == 13)
check("E no missing fragment", theory.required_fragment_failures == 0)
check("E 36 numbered equations", theory.equation_tag_count == 36)
check("E 21 retained nonclaims", theory.retained_nonclaim_count == 21)
check("E no complete-global-theory claim", not theory.global_theory_complete_claimed)
check("E next campaign named", theory.next_campaign_named)
check("E governing motto", "Freeze evidence, not ontology" in source)
check("E global significance scoped",
      "reusable local-to-global substrate" in source
      and "not yet a complete global theory" in source)


section("F. Campaign totals")
check("F two positive sectors", report.primary_positive_sector_count == 2)
check("F route dimensions through four", report.route_dimension_bound == 4)
check("F factorial routes", report.route_counts == (1, 1, 2, 6, 24))
check("F Boolean corners", report.corner_counts == (1, 2, 4, 8, 16))
check("F dual edges", report.dual_edge_counts == (0, 0, 1, 6, 36))
check("F global chain panels", (report.factor_face_chain_count,
      report.occurrence_face_chain_count) == (81, 113))
check("F P4 torsion retained", report.p4_torsion_order == 2)
check("F dependency census", (
    report.dependency_poset_count, report.dependency_ideal_count,
    report.dependency_linear_extension_count, report.dependency_swap_edge_count,
) == (51, 407, 285, 299))
check("F five cross-lineage fixtures", report.cross_lineage_fixture_count == 5)
check("F geometry isomorphisms scoped", (
    report.geometric_isomorphism_count,
    report.semantic_geometric_isomorphism_count,
) == (3, 1))
check("F promotion totals", (
    report.promoted_theorem_count, report.promoted_negative_boundary_count,
    report.promotion_evidence_instance_count, report.promotion_sector_count,
    report.fresh_promotion_check_count, report.adversarial_collapse_count,
) == (8, 2, 27, 14, 2387, 9))


section("G. Read-only capstone boundary")
check("G no report-builder calls", report.predecessor_report_builder_call_count == 0)
check("G no experiment replay", report.predecessor_experiment_replay_count == 0)
check("G prospective record defined", report.prospective_global_record_defined)
check("G no global ontology", not report.global_ontology_claimed)
check("G clean handoff required", report.final_clean_worktree_required)
check("G next campaign exact", report.next_campaign
      == "semantic-state-functor with one non-Boolean extension")
check("G twelve promoted claims", len(report.promoted_claims) == 12)
check("G twelve retained nonclaims", len(report.retained_nonclaims) == 12)


section("H. Adversarial closure")
for index, rejected in enumerate(cap.focused_attacks(report), 1):
    attack(f"H capstone rejects mutation {index}", rejected)
attack("H corrupt capstone seal rejected",
       not cap.verify_work180_witnessed_route_synthesis_report(
           replace(report, digest="0" * 64)))
attack("H forged predecessor theory pin rejected",
       not cap.verify_work180_witnessed_route_synthesis_report(cap._seal(replace(
           report, document_pins=(replace(report.document_pins[0],
                                          sha256="0" * 64),)
           + report.document_pins[1:]))))


section("I. Surface, scope, and handoff")
work_surface = (ROOT / "work-180.md").read_text()
check("I outcome present", "## 1. Outcome" in work_surface)
check("I route theorem present", "## 3. Route/state theorem" in work_surface)
check("I global consequence present", "## 8. Global-theory consequence" in work_surface)
check("I successor present", "## 10. Next discovery campaign" in work_surface)
check("I nonclaims present", "## 11. Retained nonclaims" in work_surface)
changed = set(git_output("diff", "--name-only", "1615145").splitlines())
changed.update(git_output(
    "ls-files", "--others", "--exclude-standard",
).splitlines())
expected_changed = {
    "apoly/witnessed_route_synthesis.py",
    "experiments/exp195_witnessed_route_synthesis.py",
    "operation-fold-geometry.md", "route-cell-geometry.md",
    "theorem-ledger-9.json", "theory-9.md", "typed-complex.md", "work-180.md",
}
check("I exact Work-180 change scope", changed == expected_changed,
      sorted(changed ^ expected_changed))
check("I immutable files absent from diff",
      not {"theory-8.md", "theorem-ledger-8.json"} & changed)
check("I seventeen adversarial rejections", ATTACK_PASS == 17, ATTACK_PASS)
check("I no earlier failure", FAIL == 0, FAIL)


print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
