#!/usr/bin/env python3
"""Experiment 261: Work-246 genuine cellular triple overlap."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp261 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import cellular_triple_overlap as work  # noqa: E402


PARENT = "8e7b798"
SOURCE_HASH = "9c0726004f690b86aa1a2f5dfdf6ca1d11b17de0e6c377a78fb7d6114f4832c3"
SCOPE = {
    "apoly/cellular_triple_overlap.py",
    "experiments/exp261_cellular_triple_overlap.py",
    "work-246.md",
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


r = work.self_check(); t, c = r.triple, r.controls
print("\nA. Genuine cover data\n---------------------")
check("source hash", sha("apoly/cellular_triple_overlap.py") == SOURCE_HASH)
check("report digest", r.digest == work.EXPECTED_REPORT_DIGEST)
check("verifies", work.verify_work246_report(r))
check("three admitted charts", r.chart_count == 3 and all(x.admitted for x in r.charts))
check("all three overlaps", r.pairwise_overlap_count == 3
      and {x.charts for x in r.overlaps} == {(0, 1), (1, 2), (0, 2)})
check("one nonempty triple", r.triple_overlap_count == 1
      and t.region_tokens == ("triple-012",))
check("closed restrictions", r.all_restrictions_closed
      and t.pairwise_restrictions_present == ("U01", "U12", "U02"))
check("pairwise corrections valid", all(x.correction_fills_endpoint_defect
      for x in r.overlaps))

print("\nB. Triple coherence\n-------------------")
check("Cech signs", t.cech_signs == (1, 1, -1))
check("alternating Q", t.cech_delta_q == (1, 1, -1))
check("oriented face fills", t.cech_boundary_equals_d_h and t.face_h == 1)
check("direct/pasted corrections", t.direct_q == (0, 0, 1)
      and t.pasted_q == (1, 1, 0))
check("direct convention", t.direct_minus_pasted == (-1, -1, 1)
      and t.direct_convention_h == -1 and t.direct_boundary_equals_d_h)
check("supplied face admission", t.supplied_face_admitted)
check("no proof/history inference", not t.proof_or_history_meaning_inferred)
check("genuine bounded panel", r.genuine_three_chart_panel
      and not r.generic_cech_descent_claimed)

print("\nC. Missing-data controls\n-----------------------")
check("pairwise survives without face", c.pairwise_edges_present_without_face
      and c.pairwise_endpoint_equations_still_hold)
check("no automatic filler", not c.triple_filler_exists_without_degree_two_group)
check("visible obstruction", c.unfilled_obstruction_vector == (1, 1, -1)
      and c.unfilled_obstruction_nonzero)
check("missing overlap not descent", not c.missing_pairwise_overlap_is_triple_descent)
check("endpoint equality no face", not c.endpoint_equality_invents_face)

print("\nD. Commit scope\n---------------")
check("parent Work245", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed")
if FAIL:
    raise SystemExit(1)
