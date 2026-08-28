#!/usr/bin/env python3
"""Experiment 232: Work-217 coherent-base-change charter gate."""
from __future__ import annotations

from dataclasses import asdict
import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp232 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import coherent_base_change_charter as work  # noqa: E402


PARENT = "e13fed62ad108c0261ed2722eb58a704c5b72dd8"
SOURCE_HASH = "15ad3331aa41c042966868b3ad9fff4e6745cd15dd494a8265e5663fb4f37b8e"
SCOPE = {
    "apoly/coherent_base_change_charter.py",
    "experiments/exp232_coherent_base_change_charter.py",
    "work-217.md",
}
PASS = FAIL = ATTACK_PASS = 0


def section(label): print("\n" + label + "\n" + "-" * len(label))
def check(label, condition, detail=""):
    global PASS, FAIL
    if condition is True:
        PASS += 1; print("  [PASS] " + label)
    else:
        FAIL += 1; print("  [FAIL] " + label + ": " + str(detail))
def attack(label, condition):
    global ATTACK_PASS
    check(label, condition); ATTACK_PASS += condition is True
def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
def git(*args):
    result = subprocess.run(("git", *args), cwd=ROOT, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.stdout.strip() if result.returncode == 0 else ""


report = work.build_work217_charter_report()

section("A. Frozen no-replay charter")
check("A source hash", sha("apoly/coherent_base_change_charter.py") == SOURCE_HASH)
check("A identifier", report.identifier == work.WORK217_IDENTIFIER)
check("A verifies", work.verify_work217_charter_report(report))
check("A digest", report.digest == work.EXPECTED_REPORT_DIGEST)
check("A thirteen sources", len(report.source_pins) == 13)
check("A two immutable surfaces", len(report.immutable_pins) == 2)
for path, expected in (*report.source_pins, *report.immutable_pins):
    check("A pin " + path, sha(path) == expected)
source = (ROOT / "apoly/coherent_base_change_charter.py").read_text()
check("A no predecessor imports", "from ." not in source)
check("A no execution machinery", all(token not in source
      for token in ("subprocess", "runpy", "importlib")))
check("A no replay controls", not report.controls.predecessor_module_imported
      and not report.controls.predecessor_experiment_executed
      and not report.controls.predecessor_report_rebuilt)

section("B. Typed correction boundary")
check("B thirteen evidence cuts", report.evidence_count == 13
      and all(not row.report_replayed for row in report.evidence_cut))
check("B twenty-six fields", report.typed_field_count == 26)
check("B fields separately admitted", all(row.admission and not row.inferred_from_endpoints
      for row in report.typed_fields))
check("B Q and secondary fields", {"square-defect", "correction-Q",
      "corrected-cone-map", "secondary-defect", "coherence-cell"}
      <= {row.identifier for row in report.typed_fields})
check("B four panels", report.panel_count == 4
      and tuple(row.identifier for row in report.panels) == (
          "factor-broken-square", "eml-triangular-square",
          "strict-specialization", "hdag-work2-resolution"))
check("B no theorem preclaimed", all(not row.theorem_preclaimed for row in report.panels)
      and not report.controls.theorem_preclaimed)

section("C. Discovery campaign")
check("C nine probes", report.probe_count == 9
      and tuple(row.work for row in report.probes) == tuple(range(218, 227)))
check("C each probe positive/control/fallback", all(row.positive and row.falsifier
      and row.cheap_fallback for row in report.probes))
check("C eight criteria", len(report.tournament) == 8)
check("C weight thirty", report.tournament_weight == 30)
check("C sixteen falsifiers", report.falsifier_count == 16)
check("C every failure reopenable", all(row.required_failure and row.reopening_datum
      for row in report.falsifiers))
check("C eight promotion rules", report.promotion_rule_count == 8)
check("C thirteen works", report.campaign_work_count == 13
      and tuple(row.work for row in report.work_targets) == tuple(range(217, 230)))

section("D. Restraint and attacks")
check("D controls open", not any(asdict(report.controls).values()))
check("D twelve nonclaims", len(report.nonclaims) == 12)
check("D coherent target", report.theorem_target
      == "homotopy-coherent decorated base change with composable correction cells")
check("D governing rule", report.governing_rule == "freeze evidence, not ontology")
for label, rejected in work.focused_attacks(report):
    attack("D rejects " + label, rejected)
check("D eighteen attacks", ATTACK_PASS == 18)

section("E. Descent and exact scope")
check("E parent Work216", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("E exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("E Theory12 immutable", sha("theory-12.md")
      == "9db35fa5e4930a03286c7f799ff136ec2465838601b23d584803559e6088ae92")
check("E Ledger12 immutable", sha("theorem-ledger-12.json")
      == "ced7052131bbd44a4f24b03cacc1075d491e922770e9b003e0554e34566f6e4a")
check("E no failures", FAIL == 0, FAIL)

print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL: raise SystemExit(1)
