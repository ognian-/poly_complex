#!/usr/bin/env python3
"""Experiment 244: Work-229 independent review and read-only capstone gate."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp244 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import coherent_decorated_base_change_review as review  # noqa: E402
from apoly import coherent_base_change_capstone as capstone  # noqa: E402


PARENT = "c26b341"
REVIEW_HASH = "bed4485304e4ebe9816d1e105684cdde83eed62a9a06ac0c63e55e1f75f20f1d"
CAPSTONE_HASH = "539a4c1abce7c1beffb14e140d5667f1830ec8b7b87262b38aea3675cfa0e884"
SCOPE = {
    "apoly/coherent_decorated_base_change_review.py",
    "apoly/coherent_base_change_capstone.py",
    "experiments/exp244_coherent_base_change_capstone.py",
    "coherent-base-change-atlas.md",
    "theory-13.md",
    "theorem-ledger-13.json",
    "work-229.md",
}
THEORY12 = "9db35fa5e4930a03286c7f799ff136ec2465838601b23d584803559e6088ae92"
LEDGER12 = "ced7052131bbd44a4f24b03cacc1075d491e922770e9b003e0554e34566f6e4a"
THEORY13 = "1d4f56cae292964f465ea517ff5f2b6dd9e5a2fe03e26b8dfd3b26712c51b024"
LEDGER13 = "05308287bee7a05f3aed2c32e813d3177cd66069c8a1813f0112a865cf248759"
ATLAS = "98a904953fb52e0e19c9a44478b81438efe6c1dd82e86449fb303138afebd63d"
PASS = FAIL = REVIEW_ATTACKS = CAPSTONE_ATTACKS = 0


def section(label): print("\n" + label + "\n" + "-" * len(label))
def check(label, condition, detail=""):
    global PASS, FAIL
    if condition is True:
        PASS += 1; print("  [PASS] " + label)
    else:
        FAIL += 1; print("  [FAIL] " + label + ": " + str(detail))
def review_attack(label, condition):
    global REVIEW_ATTACKS
    check(label, condition); REVIEW_ATTACKS += condition is True
def capstone_attack(label, condition):
    global CAPSTONE_ATTACKS
    check(label, condition); CAPSTONE_ATTACKS += condition is True
def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
def git(*args):
    result = subprocess.run(("git", *args), cwd=ROOT, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.stdout.strip() if result.returncode == 0 else ""


section("A. Clean reconstruction before promoted import")
check("A review source hash", sha("apoly/coherent_decorated_base_change_review.py")
      == REVIEW_HASH)
review_report = review.self_check()
check("A review identifier", review_report.identifier == review.WORK229_REVIEW_IDENTIFIER)
check("A review verifies", review.verify_work229_review_report(review_report))
check("A review digest", review_report.digest == review.EXPECTED_REVIEW_DIGEST)
r = review_report.reconstruction
check("A no early promoted import", not r.promoted_module_imported_during_reconstruction)
check("A seventeen clean checks", r.reconstruction_check_count == 17
      and r.reconstruction_failure_count == 0)
check("A forced cone sign", r.corrected_sign == -1
      and not any(r.corrected_residual_ranks))
check("A sign falsifiers", any(r.missing_residual_ranks)
      and any(r.wrong_sign_residual_ranks))
check("A inverse", r.inverse_checks == 3 and r.inverse_failures == 0)
check("A kernel boundary", not r.kernel_transport_literal)
check("A composition", r.composition_square_exact and r.cone_composition_exact)
check("A secondary", r.secondary_exact and not r.obstructed_cycle_has_filler)
check("A rectangular coefficient", r.rectangular_shape == (2, 1)
      and r.rectangular_exact and r.coefficient_composition_exact
      and r.coefficient_cone_composition_exact)
check("A sparse controls", r.sparse_union_exact and r.sparse_conflict_rejected)
c = review_report.comparison
check("A import order", c.import_order == ("independent reconstruction sealed",
      "Work 228 dynamically imported"))
check("A eight comparisons", c.compared_field_count == 8
      and c.comparison_failure_count == 0)
for label, rejected in review.focused_attacks(review_report):
    review_attack("A rejects " + label, rejected)
check("A seventeen attacks", REVIEW_ATTACKS == 17)

section("B. Read-only no-replay capstone")
check("B capstone source hash", sha("apoly/coherent_base_change_capstone.py")
      == CAPSTONE_HASH)
capstone_source = (ROOT / "apoly/coherent_base_change_capstone.py").read_text()
check("B no campaign relative imports", "from . import" not in capstone_source)
check("B no dynamic imports", "importlib" not in capstone_source)
capstone_report = capstone.self_check()
check("B capstone identifier", capstone_report.identifier == capstone.WORK229_IDENTIFIER)
check("B capstone verifies", capstone.verify_work229_capstone_report(capstone_report))
check("B capstone digest", capstone_report.digest == capstone.EXPECTED_REPORT_DIGEST)
check("B twelve frozen works", capstone_report.frozen_work_count == 12)
check("B twelve sources", capstone_report.frozen_source_count == 12)
check("B twelve narratives", capstone_report.frozen_narrative_count == 12)
check("B twelve reports", capstone_report.report_identifier_count == 12)
check("B exact commit lineage", capstone_report.commit_lineage_exact)
check("B zero imports/replays", capstone_report.campaign_module_import_count == 0
      and capstone_report.predecessor_replay_count == 0)
check("B review frozen", capstone_report.review_digest == review_report.digest)
check("B theorem frozen", capstone_report.promoted_theorem_digest
      == review_report.comparison.promoted_digest)
for label, rejected in capstone.focused_attacks(capstone_report):
    capstone_attack("B rejects " + label, rejected)
check("B fifteen attacks", CAPSTONE_ATTACKS == 15)

section("C. Theory, ledger, and atlas publication")
check("C Theory12 immutable", sha("theory-12.md") == THEORY12)
check("C Ledger12 immutable", sha("theorem-ledger-12.json") == LEDGER12)
check("C Theory13 frozen", sha("theory-13.md") == THEORY13)
check("C Ledger13 frozen", sha("theorem-ledger-13.json") == LEDGER13)
check("C atlas frozen", sha("coherent-base-change-atlas.md") == ATLAS)
p = capstone_report.publication
check("C publication pins", p.publication_pins_ok)
check("C theory anchors", p.theory_title_ok and p.theorem_anchor_failures == 0)
check("C atlas anchors", p.atlas_title_ok and p.atlas_anchor_failures == 0)
check("C ledger shape", p.ledger_schema == 13 and p.ledger_record_count == 21)
ledger = json.loads((ROOT / "theorem-ledger-13.json").read_text())
ids = {row["id"] for row in ledger["records"]}
predecessor_ids = set()
for path in ROOT.glob("theorem-ledger-*.json"):
    if path.name == "theorem-ledger-13.json":
        continue
    predecessor_ids.update(row["id"] for row in json.loads(path.read_text())["records"])
check("C unique record ids", len(ids) == len(ledger["records"]))
check("C dependencies resolve", all(dep in ids | predecessor_ids
      for row in ledger["records"] for dep in row["dependencies"]))
check("C statuses typed", {row["status"] for row in ledger["records"]}
      <= set(ledger["status_vocabulary"]))
check("C artifacts exist", all((ROOT / path).exists()
      for row in ledger["records"] for path in row["artifacts"]))
check("C status profile", p.ledger_status_profile
      == (("computed", 2), ("definition", 3), ("proved", 10), ("refuted", 6)))

section("D. Campaign scope and final discipline")
check("D parent Work228", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("D exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("D five synthesis points", len(capstone_report.synthesis) == 5)
check("D five frontier probes", len(capstone_report.next_frontier) == 5)
check("D seven nonclaims", len(capstone_report.nonclaims) == 7)
check("D no failures", FAIL == 0, FAIL)

print(f"\nResult: {PASS} passed, {FAIL} failed; "
      f"{REVIEW_ATTACKS} review and {CAPSTONE_ATTACKS} capstone attacks rejected")
if FAIL: raise SystemExit(1)
