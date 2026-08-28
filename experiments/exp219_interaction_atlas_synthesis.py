#!/usr/bin/env python3
"""Experiment 219: Work-204 read-only interaction-atlas capstone gate."""
from __future__ import annotations

from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import subprocess
import sys

if len(sys.argv) != 1:
    raise SystemExit("exp219 accepts no arguments")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import interaction_atlas_synthesis as work  # noqa: E402

PARENT = "28ba5c8dab9a2ceeba5006ca6d690c71f24e09de"
SOURCE_HASH = "4a4d45b0e168c236f941076f179b51e005308c1681784451352fb320b1fa8a0d"
WORK_REPORT_HASH = "7b665b38e18a8247c78e609b62fec01004fe781be70d26aedb1d03cec5bd7741"
SCOPE = {
    "apoly/interaction_atlas_synthesis.py",
    "experiments/exp219_interaction_atlas_synthesis.py",
    "interaction-atlas.md",
    "operation-fold-geometry.md",
    "theorem-ledger-11.json",
    "theory-11.md",
    "typed-complex.md",
    "work-204.md",
}
PASS = FAIL = ATTACK_PASS = 0


def section(label: str) -> None:
    print("\n" + label + "\n" + "-" * len(label))


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASS, FAIL
    if condition is True:
        PASS += 1
        print("  [PASS] " + label)
    else:
        FAIL += 1
        print("  [FAIL] " + label + ": " + str(detail))


def attack(label: str, condition: bool) -> None:
    global ATTACK_PASS
    check(label, condition)
    ATTACK_PASS += condition is True


def sha(path: str) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def git(*args: str) -> tuple[int, str]:
    completed = subprocess.run(
        ("git", *args), cwd=ROOT, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    )
    return completed.returncode, completed.stdout.strip()


section("A. Read-only capstone artifact")
r = work.build_work204_interaction_atlas_synthesis_report()
check("A source hash", sha("apoly/interaction_atlas_synthesis.py")
      == SOURCE_HASH, sha("apoly/interaction_atlas_synthesis.py"))
check("A identifier", r.identifier == work.WORK204_IDENTIFIER)
check("A report verifies",
      work.verify_work204_interaction_atlas_synthesis_report(r))
check("A frozen digest", r.digest == work.EXPECTED_REPORT_DIGEST)
check("A exact work-report hash", sha("work-204.md") == WORK_REPORT_HASH,
      sha("work-204.md"))
check("A predecessor counts", (
    len(r.campaign_commits), len(r.source_pins), len(r.gate_pins),
    len(r.report_pins), len(r.report_surfaces),
) == (11, 13, 11, 11, 11))

section("B. Frozen predecessor surfaces without replay")
for path, expected in r.source_pins:
    check("B source " + path, sha(path) == expected, sha(path))
for path, expected in r.gate_pins:
    check("B gate " + path, sha(path) == expected, sha(path))
for path, expected in r.report_pins:
    check("B report " + path, sha(path) == expected, sha(path))
for path, expected in r.document_pins:
    check("B document " + path, sha(path) == expected, sha(path))
source_text = (ROOT / "apoly/interaction_atlas_synthesis.py").read_text()
check("B no relative predecessor imports", "from ." not in source_text)
check("B no experiment execution machinery", "subprocess" not in source_text
      and "runpy" not in source_text)
check("B controls record no replay", not r.controls.predecessor_module_imported
      and not r.controls.predecessor_experiment_executed)

section("C. Linear Work-193--203 lineage")
previous = None
for number, commit in r.campaign_commits:
    code, subject = git("show", "-s", "--format=%s", commit)
    check(f"C Work {number} commit exists", code == 0 and subject == f"Work {number}",
          subject)
    if previous is not None:
        _code, parent = git("show", "-s", "--format=%P", commit)
        check(f"C Work {number} direct parent", parent == previous, parent)
    previous = commit
check("C frozen parent is Work203", previous == PARENT)
check("C HEAD descends Work203", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT,
    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
).returncode == 0)

section("D. Atlas charts and exact common kernel")
check("D ten charts", r.chart_count == 10 and len(r.charts) == 10)
check("D every chart has positive, boundary, reopening", all(
    row.positive_result and row.load_bearing_boundary and row.reopening_datum
    for row in r.charts))
check("D five promoted laws", r.promoted_law_count == 5
      and tuple(row.identifier for row in r.promoted_laws) == (
          "diagonal-value", "diagonal-tangent", "diagonal-norm",
          "contracted-kernel-fold", "lazy-pointwise-lift"))
check("D factor and EML independently present", all(
    row.factor_instance and row.eml_instance for row in r.promoted_laws))
check("D no carrier identification", all(
    not row.carrier_equivalence_required for row in r.promoted_laws))
check("D all five pointwise liftable", all(
    row.pointwise_lifted for row in r.promoted_laws))

section("E. Reopenable boundaries")
expected_boundaries = {
    "totalization-ontology", "branch-erasure", "proof-from-semantics",
    "valuation-completeness", "mapping-cone-conflation",
    "canonical-metric-cost", "ambient-enumeration", "forced-equivalence",
    "cost-law-lift",
}
check("E nine boundaries", r.boundary_count == 9
      and {row.identifier for row in r.boundaries} == expected_boundaries)
check("E all have exact witnesses and reopening", all(
    row.falsifying_witness and row.reopening_datum for row in r.boundaries))
check("E none frozen permanently", all(
    not row.frozen_as_permanent_impossibility for row in r.boundaries))
check("E synthesis controls open", not any(asdict(r.controls).values()))

section("F. Lineage synthesis")
check("F seven contributions", r.lineage_count == 7
      and tuple(row.identifier for row in r.lineages) == (
          "polynomial", "factor", "eml", "etp", "work2", "hdag",
          "object-per-dimension"))
check("F every lineage has adapter and frontier", all(
    row.contribution and row.current_adapter and row.unresolved_transport
    for row in r.lineages))
check("F next target is base change", "typed base change"
      in r.next_theorem_target and "interacting cellular resolutions"
      in r.next_theorem_target)
check("F discovery rule retained", r.governing_rule
      == "freeze evidence, not ontology")

section("G. Theory and ledger publication")
ledger = json.loads((ROOT / "theorem-ledger-11.json").read_text())
records = ledger["records"]
counts: dict[str, int] = {}
for row in records:
    counts[row["status"]] = counts.get(row["status"], 0) + 1
check("G schema/version", ledger["schema_version"] == 11
      and ledger["updated_after_work"] == 204
      and ledger["campaign"] == "interacting-semantic-carrier-atlas/v1")
check("G 21 records", len(records) == r.ledger_record_count == 21)
check("G status census", tuple(sorted(counts.items())) == r.ledger_status_counts
      == (("computed", 4), ("definition", 2), ("proved", 7), ("refuted", 8)))
check("G every record scoped", all(row.get("scope") and row.get("nonclaims")
      for row in records))
check("G capstone record", records[-1]["id"]
      == "integration.interacting-semantic-carrier-atlas-v1"
      and records[-1]["work"] == 204)
atlas = (ROOT / "interaction-atlas.md").read_text()
theory = (ROOT / "theory-11.md").read_text()
typed = (ROOT / "typed-complex.md").read_text()
fold = (ROOT / "operation-fold-geometry.md").read_text()
check("G atlas anchors", all(anchor in atlas for anchor in (
    "## 5. The common diagonal kernel", "## 12. Reopening register",
    "## 14. Highest-value next frontier")))
check("G Theory11 theorem", "Theorem 11.11.1 — typed diagonal occurrence fold"
      in theory)
check("G Theory11 HDAG transfer", "## 18. Transfer back to HDAG-fold work"
      in theory)
check("G additive typed-complex section",
      "## 25. Post–Work-204 interaction atlas" in typed)
check("G additive operation-fold section",
      "## 28. Post–Work-204 folds as typed transitions" in fold)

section("H. Immutable Theory/Ledger 10")
check("H Theory10 hash", sha("theory-10.md")
      == "581ddcf784a87011edd1aeaf1932fe76d0e0f709950281615778f2fae5d35653")
check("H Ledger10 hash", sha("theorem-ledger-10.json")
      == "d8c6335474474199482bd019ede18170733177ae4639696954298912e25785b8")
check("H successor declares immutability",
      ledger["immutable_predecessor"]["mutation_permitted"] is False)

section("I. Adversarial controls")
for label, rejected in work.focused_attacks(r):
    attack("I rejects " + label, rejected)
check("I sixteen attacks", ATTACK_PASS == 16, ATTACK_PASS)

section("J. Exact Work-204 scope")
_code, diff_names = git("diff", "--name-only", PARENT)
_code, untracked = git("ls-files", "--others", "--exclude-standard")
changed = set(filter(None, diff_names.splitlines()))
changed.update(filter(None, untracked.splitlines()))
check("J exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("J report present", (ROOT / "work-204.md").is_file())
check("J no immutable predecessor in scope",
      not {"theory-10.md", "theorem-ledger-10.json"} & changed)
check("J no failures", FAIL == 0, FAIL)

print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACK_PASS} attacks rejected")
if FAIL:
    raise SystemExit(1)
