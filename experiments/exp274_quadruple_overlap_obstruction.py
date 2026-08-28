#!/usr/bin/env python3
"""Experiment 274: Work-259 quadruple overlap and H2 obstruction."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp274 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import quadruple_overlap_obstruction as work  # noqa: E402


PARENT = "39218ef"
SOURCE_HASH = "f0a8b5cc8665c82eac0abc3a92ec1c219ed6ac0afecf890cea08c1934d4421df"
SCOPE = {
    "apoly/quadruple_overlap_obstruction.py",
    "experiments/exp274_quadruple_overlap_obstruction.py",
    "work-259.md",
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


r = work.self_check(); p, o, ladder = r.cover, r.obstruction, r.ladder
print("\nA. Genuine fourfold cover\n-------------------------")
check("source hash", sha("apoly/quadruple_overlap_obstruction.py") == SOURCE_HASH)
check("identifier/digest", r.identifier == work.WORK259_IDENTIFIER
      and r.digest == work.EXPECTED_REPORT_DIGEST)
check("report verifies", work.verify_work259_report(r))
check("four charts and fifteen atoms", len(p.chart_names) == 4 and p.atom_count == 15)
check("six nonempty pair overlaps", p.pair_nonempty_count == 6
      and all(p.pair_intersections))
check("four nonempty triples", p.triple_nonempty_count == 4
      and all(p.triple_intersections))
check("literal fourfold core", p.quadruple_intersection == ("q0123",)
      and p.quadruple_nonempty)
check("all strata recorded", p.six_edge_restrictions_recorded
      and p.four_face_restrictions_recorded and p.one_volume_admitted
      and p.genuine_quadruple_panel)

print("\nB. Integral H2 obstruction\n--------------------------")
check("primitive shell cycle", o.primitive_shell == (-1, 1, -1, 1)
      and o.shell_is_cycle and o.shell_is_primitive)
check("cycle rank one", (o.d2_rank, o.cycle_rank) == (3, 1))
check("groups Z,0,0,Z/2", tuple(x.h2_group for x in o.cases)
      == ("Z", "0", "0", "Z/2"))
check("every attachment remains a complex", all(x.d2_d3_zero for x in o.cases))
check("primitive K sign", o.cases[1].primitive_k_coordinate == -1
      and o.cases[2].primitive_k_coordinate == 1)
check("doubled primitive rejected", not o.cases[3].primitive_k_exists)
check("doubled request fills", o.cases[3].doubled_request_k_exists
      and o.cases[3].doubled_request_k_coordinate == -1)
check("absence retained", not o.absent_volume_has_filler
      and not o.four_faces_imply_volume)

print("\nC. Descent boundaries\n---------------------")
check("pair does not imply triple", not ladder.pairwise_implies_triple)
check("triple does not imply quadruple", not ladder.triple_implies_quadruple)
check("admitted volume kills H2", ladder.admitted_volume_kills_h2)
check("formal is not semantic", not ladder.formal_volume_implies_semantic_witness)
check("all controls false", not any(getattr(r.controls, name)
      for name in r.controls.__dataclass_fields__ if name != "digest"))

print("\nD. Commit scope\n---------------")
check("parent Work258", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed")
if FAIL:
    raise SystemExit(1)
