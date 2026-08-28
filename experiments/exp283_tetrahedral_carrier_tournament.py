#!/usr/bin/env python3
"""Experiment 283: Work-268 carrier comparison and frozen tournament."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp283 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import tetrahedral_carrier_tournament as work  # noqa: E402


PARENT = "577d6df"
SOURCE_HASH = "562f09ebe593878ee97b75dbb26c75665a0ee65c0c7c892dbf7764e79b74ee8e"
SCOPE = {
    "apoly/tetrahedral_carrier_tournament.py",
    "experiments/exp283_tetrahedral_carrier_tournament.py",
    "work-268.md",
}
PASS = FAIL = 0


def check(label, condition, detail=""):
    global PASS, FAIL
    if condition is True:
        PASS += 1; print("  [PASS] " + label)
    else:
        FAIL += 1; print("  [FAIL] " + label + ": " + str(detail))


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def git(*args):
    result = subprocess.run(("git", *args), cwd=ROOT, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.stdout.strip() if result.returncode == 0 else ""


r = work.self_check(); carriers, tournament = r.carriers, r.tournament
print("\nA. Frozen evidence boundary\n---------------------------")
check("source hash", sha("apoly/tetrahedral_carrier_tournament.py") == SOURCE_HASH)
check("identifier/digest", r.identifier == work.WORK268_IDENTIFIER
      and r.digest == work.EXPECTED_REPORT_DIGEST)
check("report verifies", work.verify_work268_report(r))
check("ten source pins", len(r.source_pins) == 10 and r.source_pins_ok)
check("ten report pins", tuple(x for x, _ in r.report_pins) == tuple(range(258, 268)))
check("immutable predecessor", len(r.immutable_pins) == 2 and r.immutable_pins_ok)

print("\nB. Carrier comparison\n---------------------")
check("five paths", len(carriers) == 5)
check("four bounded nonzero K paths", sum(x.nonzero_native_k for x in carriers) == 4)
check("three independent nonzero K carriers", sum(
      x.nonzero_native_k and x.independent_carrier for x in carriers) == 3)
check("cellular succeeds", carriers[0].status == "successful"
      and carriers[0].nonzero_native_k)
check("factor bounded", carriers[1].status == "successful-bounded"
      and "weighted" in carriers[1].k_source)
check("ETP remains adapter", carriers[2].nonzero_native_k
      and not carriers[2].independent_carrier)
check("EML obstruction retained", not carriers[3].nonzero_native_k
      and carriers[3].status == "obstruction-only"
      and "winding" in carriers[3].obstruction_or_control)
check("HDAG supplied", carriers[4].status == "successful-supplied"
      and carriers[4].nonzero_native_k)
check("origins distinct", r.recurrence.origins_pairwise_distinct
      and not r.recurrence.carrier_identification_claimed)

print("\nC. Tournament\n-------------")
check("frozen 42 points", r.criterion_weight == 42 and len(r.criteria) == 9)
check("seven formulations", len(tournament) == 7)
check("one winner", sum(x.promoted for x in tournament) == 1)
winner = next(x for x in tournament if x.promoted)
check("bounded winner", winner.identifier == r.winner
      == "bounded-native-tetrahedral-coherence")
check("perfect eligible score", winner.score == winner.maximum == 42 and winner.eligible)
check("all broad claims vetoed", all(not x.eligible and not x.promoted
      for x in tournament[1:]))
check("high-score veto active", tournament[2].score == 38
      and not tournament[2].eligible and bool(tournament[2].fatal_veto))
check("EML claim vetoed", tournament[5].identifier
      == "ordinary-eml-local-system-has-native-K" and not tournament[5].eligible)
check("failed carriers preserved", not r.controls.failed_carrier_erased)
check("all controls false", not any(getattr(r.controls, name)
      for name in r.controls.__dataclass_fields__ if name != "digest"))

print("\nD. Commit scope\n---------------")
check("parent Work267", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed")
if FAIL:
    raise SystemExit(1)
