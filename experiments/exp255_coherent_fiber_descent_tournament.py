#!/usr/bin/env python3
"""Experiment 255: Work-240 preregistered tournament gate."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp255 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import coherent_fiber_descent_tournament as work  # noqa: E402


PARENT = "0ba3fcf"
SOURCE_HASH = "e8cb6995f9c3b78a991be8ecddd8d8cb2c359c8008675f15576782323cbec5d9"
SCOPE = {"apoly/coherent_fiber_descent_tournament.py",
         "experiments/exp255_coherent_fiber_descent_tournament.py", "work-240.md"}
PASS = FAIL = ATTACKS = 0


def check(label, condition, detail=""):
    global PASS, FAIL
    if condition is True:
        PASS += 1; print("  [PASS] " + label)
    else:
        FAIL += 1; print("  [FAIL] " + label + ": " + str(detail))


def attack(label, condition):
    global ATTACKS
    check(label, condition); ATTACKS += condition is True


def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def git(*args):
    result = subprocess.run(("git", *args), cwd=ROOT, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.stdout.strip() if result.returncode == 0 else ""


r = work.self_check()
scores = {row.identifier: row for row in r.scores}
promotions = {row.identifier: row for row in r.promotions}
print("\nA. Frozen evidence only\n-----------------------")
check("source hash", sha("apoly/coherent_fiber_descent_tournament.py") == SOURCE_HASH)
check("identifier/digest", r.identifier == work.WORK240_IDENTIFIER
      and r.digest == work.EXPECTED_REPORT_DIGEST)
check("verifies", work.verify_work240_report(r))
check("charter and immutable pins", r.charter_pin_ok and r.immutable_pins_ok)
check("nine artifact pins", len(r.artifacts) == 9 and r.artifact_pins_ok)
attack("no predecessor replay", all(not row.predecessor_replayed for row in r.artifacts))
check("frozen 32 points", r.criterion_weight == 32
      and tuple(row.weight for row in r.criteria) == (6, 5, 5, 5, 4, 3, 2, 2))

print("\nB. Ranking\n----------")
check("nine candidates", len(scores) == 9)
check("fiber score", scores["fiber-transport"].total == 13)
check("coefficient score", scores["coefficient-fiber-interchange"].total == 17)
check("factor score", scores["lazy-factor-coherence"].total == 23)
check("EML score", scores["lazy-eml-branch-coherence"].total == 20)
check("HDAG score", scores["hdag-transition-resolution"].total == 18)
check("factor ETP score", scores["factor-etp-conormal"].total == 18)
check("geometry score", scores["support-geometry"].total == 12)
check("extraction runner-up", scores["typed-lazy-extraction"].total == 28
      and scores["typed-lazy-extraction"].rank == 2)
check("unique perfect winner", scores["coherent-fibered-descent"].total == 32
      and scores["coherent-fibered-descent"].rank == 1
      and scores["coherent-fibered-descent"].winner)
check("all criteria covered", all(row.winner_supports for row in r.coverage))
attack("loser reopening data retained", all(row.retained_reopening_data
       for row in r.scores if not row.winner))

print("\nC. Promotion boundary\n---------------------")
check("one selected", sum(row.selected for row in r.promotions) == 1)
check("selected exact intersection", promotions["coherent-fibered-descent"].selected
      and promotions["coherent-fibered-descent"].supported)
check("smaller fiber retained", promotions["homotopy-fiber-transport"].supported
      and not promotions["homotopy-fiber-transport"].selected)
attack("literal kernel stays failed", not promotions["literal-kernel-naturality"].supported)
attack("generic semantics stays failed", not promotions["generic-semantic-descent"].supported)
attack("meaning not inferred", not promotions["chain-data-infers-meaning"].supported)
attack("metrics do not classify", not promotions["metric-classifies-coherence"].supported)
attack("formal filler not history", not promotions["history-complete-cech-filler"].supported)
attack("no symmetric integral split", not promotions["symmetric-integral-conormal-split"].supported)
check("failed scopes reopen", all(row.first_failed_datum and row.reopening_datum
      for row in r.promotions if not row.supported))

print("\nD. Tournament attacks\n---------------------")
c = r.controls
attack("weights unchanged", not c.weights_changed_after_evidence)
attack("no fractional credit", not c.fractional_score_invented)
attack("selection after scoring", not c.theorem_selected_before_scoring)
attack("no candidate erased", not c.candidate_erased)
attack("no reopening erased", not c.reopening_data_erased)
attack("no predecessor import", not c.predecessor_builder_imported)
attack("no experiment replay", not c.predecessor_experiment_replayed)
attack("no narrative preference", not c.narrative_preference_used)
attack("no ontology frozen", not c.carrier_ontology_frozen)
attack("no semantic inference", not c.semantic_meaning_inferred)
attack("no generic descent inference", not c.generic_descent_inferred)
attack("no metric inference", not c.metric_semantics_inferred)
attack("kernel not rehabilitated", not c.literal_kernel_rehabilitated)

print("\nE. Commit scope\n---------------")
check("parent Work239", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("twenty-one attacks", ATTACKS == 21, ATTACKS)
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed; {ATTACKS} attacks rejected")
if FAIL: raise SystemExit(1)
