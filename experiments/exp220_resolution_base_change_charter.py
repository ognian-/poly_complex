#!/usr/bin/env python3
"""Experiment 220: Work-205 resolution-base-change charter gate."""
from __future__ import annotations

from dataclasses import asdict
import hashlib
from pathlib import Path
import subprocess
import sys

if len(sys.argv) != 1:
    raise SystemExit("exp220 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import resolution_base_change_charter as work  # noqa: E402

PARENT = "ad6c4157c2f5a8b9fadbddeedee33d8dc1ace339"
SOURCE_HASH = "dbc8cf1ab0ef6ddcb50f95fe99ce21ccb6147b35101c6bf896c82d040475574f"
SCOPE = {
    "apoly/resolution_base_change_charter.py",
    "experiments/exp220_resolution_base_change_charter.py",
    "work-205.md",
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
    completed = subprocess.run(
        ("git", *args), cwd=ROOT, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    return completed.stdout.strip() if completed.returncode == 0 else ""


r = work.build_work205_resolution_base_change_charter_report()
section("A. Frozen charter")
check("A source hash", sha("apoly/resolution_base_change_charter.py")
      == SOURCE_HASH, sha("apoly/resolution_base_change_charter.py"))
check("A identifier", r.identifier == work.WORK205_IDENTIFIER)
check("A report verifies", work.verify_work205_resolution_base_change_charter_report(r))
check("A frozen digest", r.digest == work.EXPECTED_REPORT_DIGEST)
check("A 13 narrow sources", len(r.source_pins) == 13)
check("A two immutable surfaces", len(r.immutable_pins) == 2)
for path, expected in (*r.source_pins, *r.immutable_pins):
    check("A pin " + path, sha(path) == expected, sha(path))

section("B. Evidence cut and no replay")
check("B thirteen evidence rows", r.evidence_count == len(r.evidence_cut) == 13)
check("B no predecessor replay", all(not row.report_replayed for row in r.evidence_cut))
check("B each use bounded", all(row.frozen_contribution and row.permitted_use
      for row in r.evidence_cut))
check("B HDAG and Work2 controls retained", any(row.identifier == "work166-hdag"
      and "pairwise-without-joint" in row.frozen_contribution for row in r.evidence_cut))
source = (ROOT / "apoly/resolution_base_change_charter.py").read_text()
check("B no predecessor imports", "from ." not in source)
check("B no experiment execution", "subprocess" not in source and "runpy" not in source)

section("C. Typed data and candidate panels")
check("C twenty-two fields", r.typed_field_count == len(r.typed_fields) == 22)
check("C no field inferred", all(not row.inferred_from_semantics
      and row.admission for row in r.typed_fields))
check("C key fields", {row.identifier for row in r.typed_fields} >= {
    "base-change-square", "kernel-complex", "mapping-cone", "contraction",
    "copy-ideal", "conormal-tangent", "branch-transport",
    "proof-constructor", "shared-incidence", "observation-closure",
    "metric-cost-algebra", "semantic-certificate"})
check("C two panels", r.panel_count == len(r.panels) == 2)
factor, eml = r.panels
check("C factor subdivision panel", factor.identifier == "factor-star-subdivision"
      and "(4,3)" in factor.first_resolution and "(7,6)" in factor.second_resolution_candidate)
check("C EML split panel", eml.identifier == "eml-diamond-split"
      and "(5,5,1)" in eml.first_resolution and "u>0" in eml.semantic_fold)
check("C positives and controls explicit", all(row.required_positive
      and row.required_negative and row.retained_tokens for row in r.panels))
check("C no theorem preclaimed", all(not row.theorem_preclaimed for row in r.panels))

section("D. Orthogonal probes")
check("D seven probes", r.probe_count == len(r.probes) == 7)
check("D Works206-212", tuple(row.work for row in r.probes) == tuple(range(206, 213)))
check("D all probes discovery-ready", all(row.question and row.mandatory_positive
      and row.mandatory_control and row.cheap_alternative for row in r.probes))
check("D interacting index is literal", "one real gluing"
      in next(row.mandatory_positive for row in r.probes
              if row.identifier == "interacting-index"))
check("D proof repair additive", "additive constructor"
      in next(row.mandatory_positive for row in r.probes
              if row.identifier == "proof-repair"))

section("E. Tournament and promotion")
check("E rubric totals 25", r.tournament_weight == 25
      and sum(row.weight for row in r.tournament) == 25)
check("E seven criteria", len(r.tournament) == 7)
check("E fourteen falsifiers", r.falsifier_count == len(r.falsifiers) == 14)
check("E every falsifier reopenable", all(row.required_counterevidence
      and row.reopening_datum for row in r.falsifiers))
check("E seven promotion rules", r.promotion_rule_count
      == len(r.promotion_rules) == 7)
check("E tournament before theorem", r.promotion_rules[0].identifier == "tournament-first")
check("E two-sector review", {row.identifier for row in r.promotion_rules} >= {
    "two-sectors", "independent-review", "positive-and-falsifier", "no-ontology"})

section("F. Campaign map and controls")
check("F twelve works", r.campaign_work_count == len(r.work_targets) == 12)
check("F Works205-216", tuple(row.work for row in r.work_targets) == tuple(range(205, 217)))
check("F theorem at 214", r.work_targets[9].work == 214
      and "exact base-change theorem" in r.work_targets[9].target)
check("F review then synthesis", r.work_targets[-2].work == 215
      and r.work_targets[-1].work == 216)
check("F controls open", not any(asdict(r.controls).values()))
check("F governing rule", r.governing_rule == "freeze evidence, not ontology")
check("F exact target", "typed base change" in r.theorem_target
      and "two interacting cellular resolutions" in r.theorem_target)
check("F twelve nonclaims", len(r.nonclaims) == 12)

section("G. Attacks and release scope")
for label, rejected in work.focused_attacks(r):
    attack("G rejects " + label, rejected)
check("G sixteen attacks", ATTACK_PASS == 16, ATTACK_PASS)
check("G descends Work204", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT,
    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("G exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("G report exists", (ROOT / "work-205.md").is_file())
check("G immutable Theory/Ledger11",
      not {"theory-11.md", "theorem-ledger-11.json"} & changed)
check("G no failures", FAIL == 0, FAIL)

print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
