#!/usr/bin/env python3
"""Experiment 268: Work-253 triple-aware lazy extraction."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp268 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import triple_aware_lazy_extraction as work  # noqa: E402


PARENT = "cbcc5b3"
SOURCE_HASH = "4401b7cdd9c1b851511a425cb25e039532535f8ae9bbd67b2155675e7a10e34d"
SCOPE = {
    "apoly/triple_aware_lazy_extraction.py",
    "experiments/exp268_triple_aware_lazy_extraction.py",
    "work-253.md",
}
PASS = FAIL = 0


def check(label, condition, detail=""):
    global PASS, FAIL
    if condition is True:
        PASS += 1; print("  [PASS] " + label)
    else:
        FAIL += 1; print("  [FAIL] " + label + ": " + str(detail))


def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def git(*args):
    result = subprocess.run(("git", *args), cwd=ROOT, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return result.stdout.strip() if result.returncode == 0 else ""


r = work.self_check(); q = {row.identifier: row for row in r.queries}
e = {(row.query, row.cost_algebra): row for row in r.extractions}
print("\nA. Real lazy projections\n------------------------")
check("source hash", sha("apoly/triple_aware_lazy_extraction.py") == SOURCE_HASH)
check("report digest", r.digest == work.EXPECTED_REPORT_DIGEST)
check("verifies", work.verify_work253_report(r))
check("source pins", r.source_pins_ok and len(r.source_pins) == 3)
check("five real projections", tuple(x.identifier for x in r.candidates)
      == ("collapsed-lazy", "direct-lazy", "pasted-lazy",
          "formal-triple-lazy", "admitted-intrinsic-triple-lazy"))
check("all trillion-scale and lazy", all(x.ambient_size == 10**12
      and x.ambient_iterations == 0 and x.lazy_indexed_interface
      and x.closed_overlap_gluing for x in r.candidates))
check("two full triple projections", r.real_full_triple_candidate_count == 2)
check("no ambient iteration", r.ambient_iterations == 0)

print("\nB. Type filtering\n-----------------")
check("endpoint admits all", len(q["endpoint-lazy"].admitted_candidates) == 5)
check("recomposition removes macros", q["recomposable-lazy"].admitted_candidates
      == ("pasted-lazy", "formal-triple-lazy", "admitted-intrinsic-triple-lazy"))
check("formal triple leaves two", q["formal-triple-lazy"].admitted_candidates
      == ("formal-triple-lazy", "admitted-intrinsic-triple-lazy"))
check("coefficient triple leaves two", q["coefficient-triple-lazy"].admitted_candidates
      == ("formal-triple-lazy", "admitted-intrinsic-triple-lazy"))
check("Stokes triple forces admitted", q["admitted-stokes-triple-lazy"].admitted_candidates
      == ("admitted-intrinsic-triple-lazy",))
check("filter always precedes cost", all(x.type_filter_precedes_cost for x in r.queries)
      and all(x.typing_precedes_cost for x in r.extractions))
check("cheapest incoherent rejected", e[("formal-triple-lazy", "compact-storage")]
      .cheapest_untyped_candidate == "direct-lazy"
      and e[("formal-triple-lazy", "compact-storage")].cheapest_untyped_rejected)

print("\nC. Target-dependent winners\n--------------------------")
check("endpoint compact chooses direct", e[("endpoint-lazy", "compact-storage")].winner
      == "direct-lazy")
check("endpoint reuse chooses full", e[("endpoint-lazy", "reuse-diagnostic")].winner
      == "admitted-intrinsic-triple-lazy")
check("formal compact omits admission", e[("formal-triple-lazy", "compact-storage")].winner
      == "formal-triple-lazy")
check("formal reuse retains admission", e[("formal-triple-lazy", "reuse-diagnostic")].winner
      == "admitted-intrinsic-triple-lazy")
check("Stokes winner fixed by type", all(e[("admitted-stokes-triple-lazy", cost.identifier)]
      .winner == "admitted-intrinsic-triple-lazy" for cost in r.costs))
check("winners not canonical", all(not x.winner_canonical for x in r.extractions))
check("costs declared not measured", all(not x.canonical_from_semantics
      and not x.measured_hardware_cost for x in r.costs))

print("\nD. Controls and scope\n---------------------")
c = r.controls
check("no replay", not c.predecessor_report_replayed)
check("typing not penalty", not c.type_failure_replaced_by_cost_penalty)
check("geometry not type", not c.geometry_replaces_triple_type)
check("formal H not called Stokes", not c.formal_h_called_stokes_admitted)
check("no global winner/performance", not c.one_winner_frozen_globally
      and not c.hardware_performance_claimed)
check("parent Work252", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed")
if FAIL:
    raise SystemExit(1)
