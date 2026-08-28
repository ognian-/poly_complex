#!/usr/bin/env python3
"""Experiment 257: Work-242 independent review and publication capstone."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp257 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import coherent_fibered_descent_review as review  # noqa: E402
from apoly import coherent_fiber_descent_capstone as capstone  # noqa: E402


PARENT = "ec15398"
REVIEW_HASH = "48a3698a5cdae52b5383575c22f00864482a8422213f7bc62748437e4e740763"
CAPSTONE_HASH = "e6eba21179a5729126adb89ff87e79f92635bd7e64a29b13fb8bceb0dbf75fae"
THEORY13 = "1d4f56cae292964f465ea517ff5f2b6dd9e5a2fe03e26b8dfd3b26712c51b024"
LEDGER13 = "05308287bee7a05f3aed2c32e813d3177cd66069c8a1813f0112a865cf248759"
THEORY14 = "e37eafc0bee371c9e5a1511c1e0e7e3eec320c56078ba08f0474e1caaa2de50c"
LEDGER14 = "973eb52568fa115358e7817d206246239eb4432ab86c0e184456b0ab1d75e4ae"
ATLAS = "caca2a7567cc0b4d4b4808dc108947fcd937ebffe8b6234f0b16460f7bb04977"
SCOPE = {
    "apoly/coherent_fibered_descent_review.py",
    "apoly/coherent_fiber_descent_capstone.py",
    "experiments/exp257_coherent_fibered_descent_capstone.py",
    "theory-14.md", "theorem-ledger-14.json",
    "coherent-fiber-descent-atlas.md", "work-242.md",
}
PASS = FAIL = REVIEW_ATTACKS = CAPSTONE_ATTACKS = 0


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


print("\nA. Independent reconstruction before comparison\n-----------------------------------------------")
check("A review source hash", sha("apoly/coherent_fibered_descent_review.py")
      == REVIEW_HASH)
review_source = (ROOT / "apoly/coherent_fibered_descent_review.py").read_text()
check("A no campaign relative imports", "from . import" not in review_source)
reconstruction = review.independent_reconstruction()
check("A reconstruction sealed", reconstruction.reconstruction_check_count == 23
      and reconstruction.reconstruction_failure_count == 0
      and not reconstruction.promoted_module_imported_during_reconstruction)
review_report = review.build_work242_review_report()
check("A review identifier/digest", review_report.identifier
      == review.WORK242_REVIEW_IDENTIFIER
      and review_report.digest == review.EXPECTED_REVIEW_DIGEST)
check("A review verifies", review.verify_work242_review_report(review_report))
r = review_report.reconstruction
check("A fiber convention", r.degree_minus_one_retained
      and r.fiber_degrees == (-1, 0, 1))
check("A forced sign", r.corrected_sign == -1
      and not any(r.corrected_residual_ranks))
check("A sign falsifiers", any(r.missing_residual_ranks)
      and any(r.wrong_sign_residual_ranks))
check("A kernel boundary", not r.literal_kernel_transport
      and r.corrected_witness_is_cycle and not r.missing_witness_is_cycle)
check("A composition", r.composition_square_exact and r.fiber_composition_exact)
check("A secondary", r.secondary_exact and not r.obstructed_cycle_has_filler)
check("A rectangular coefficients", r.rectangular_shape == (2, 1)
      and r.rectangular_exact and r.coefficient_composition_exact
      and r.coefficient_fiber_composition_exact and r.coefficient_secondary_exact)
check("A sparse controls", r.sparse_union_exact
      and r.sparse_coefficient_interchange_exact and r.sparse_conflict_rejected)
c = review_report.comparison
check("A import order", c.import_order == ("independent reconstruction sealed",
      "Work 241 dynamically imported"))
check("A eleven comparisons", c.compared_field_count == 11
      and c.comparison_failure_count == 0)
for label, rejected in review.focused_attacks(review_report):
    review_attack("A rejects " + label, rejected)
check("A twenty attacks", REVIEW_ATTACKS == 20, REVIEW_ATTACKS)

print("\nB. Read-only no-replay capstone\n-------------------------------")
check("B capstone source hash", sha("apoly/coherent_fiber_descent_capstone.py")
      == CAPSTONE_HASH)
capstone_source = (ROOT / "apoly/coherent_fiber_descent_capstone.py").read_text()
check("B no campaign relative imports", "from . import" not in capstone_source)
check("B no dynamic imports", "importlib" not in capstone_source)
capstone_report = capstone.self_check()
check("B capstone identifier/digest", capstone_report.identifier
      == capstone.WORK242_IDENTIFIER
      and capstone_report.digest == capstone.EXPECTED_REPORT_DIGEST)
check("B capstone verifies", capstone.verify_work242_capstone_report(capstone_report))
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
check("B eighteen attacks", CAPSTONE_ATTACKS == 18, CAPSTONE_ATTACKS)

print("\nC. Theory, ledger, and atlas publication\n---------------------------------------")
check("C Theory13 immutable", sha("theory-13.md") == THEORY13)
check("C Ledger13 immutable", sha("theorem-ledger-13.json") == LEDGER13)
check("C Theory14 frozen", sha("theory-14.md") == THEORY14)
check("C Ledger14 frozen", sha("theorem-ledger-14.json") == LEDGER14)
check("C atlas frozen", sha("coherent-fiber-descent-atlas.md") == ATLAS)
p = capstone_report.publication
check("C publication pins", p.publication_pins_ok)
check("C theory anchors", p.theory_title_ok and p.theory_anchor_failures == 0)
check("C atlas anchors", p.atlas_title_ok and p.atlas_anchor_failures == 0)
check("C ledger shape", p.ledger_schema == 14 and p.ledger_record_count == 21)
ledger = json.loads((ROOT / "theorem-ledger-14.json").read_text())
ids = {row["id"] for row in ledger["records"]}
predecessor_ids = set()
for path in ROOT.glob("theorem-ledger-*.json"):
    if path.name == "theorem-ledger-14.json":
        continue
    predecessor_ids.update(row["id"]
                           for row in json.loads(path.read_text())["records"])
check("C unique record ids", len(ids) == len(ledger["records"]))
check("C dependencies resolve", all(dep in ids | predecessor_ids
      for row in ledger["records"] for dep in row["dependencies"]))
check("C statuses typed", {row["status"] for row in ledger["records"]}
      <= set(ledger["status_vocabulary"]))
check("C artifacts exist", all((ROOT / path).exists()
      for row in ledger["records"] for path in row["artifacts"]))
check("C status profile", p.ledger_status_profile
      == (("computed", 5), ("definition", 2), ("proved", 7), ("refuted", 7)))

print("\nD. Campaign scope and final discipline\n--------------------------------------")
check("D parent Work241", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("D exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("D seven synthesis points", len(capstone_report.synthesis) == 7)
check("D seven frontier probes", len(capstone_report.next_frontier) == 7)
check("D nine nonclaims", len(capstone_report.nonclaims) == 9)
check("D no failures", FAIL == 0, FAIL)

print(f"\nResult: {PASS} passed, {FAIL} failed; "
      f"{REVIEW_ATTACKS} review and {CAPSTONE_ATTACKS} capstone attacks rejected")
if FAIL: raise SystemExit(1)
