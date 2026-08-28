#!/usr/bin/env python3
"""Experiment 263: Work-248 triple coefficient transport."""
from __future__ import annotations

import hashlib
from pathlib import Path
import subprocess
import sys


if len(sys.argv) != 1:
    raise SystemExit("exp263 accepts no arguments")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import triple_coefficient_transport as work  # noqa: E402


PARENT = "7798715"
SOURCE_HASH = "7ee9e984ce7e460089f106a39e7b9187af2541327da82d417f0357bf2b504230"
SCOPE = {
    "apoly/triple_coefficient_transport.py",
    "experiments/exp263_triple_coefficient_transport.py",
    "work-248.md",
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


r = work.self_check(); split, projection, scaling = r.transports
print("\nA. Rectangular preservation\n---------------------------")
check("source hash", sha("apoly/triple_coefficient_transport.py") == SOURCE_HASH)
check("report digest", r.digest == work.EXPECTED_REPORT_DIGEST)
check("verifies", work.verify_work248_report(r))
check("three shapes", tuple((x.source_rank, x.target_rank) for x in r.transports)
      == ((2, 3), (2, 1), (1, 1)))
check("source equations", all(x.source_equation_exact for x in r.transports))
check("target equations", all(x.target_equation_exact for x in r.transports))
check("Kronecker naturality", all(x.naturality_square_exact for x in r.transports))
check("generic rectangular law", r.generic_preservation_over_rectangular_integral_maps)
check("coefficient composition H", r.composition.h_composition_exact)
check("coefficient composition Q", r.composition.q_composition_exact)

print("\nB. Reflection boundary\n----------------------")
n, b = r.nonfaithful, r.reflection
check("explicit kernel", n.coefficient_matrix == ((1, 0),)
      and n.kernel_vector == (0, 1))
check("source class nonzero", n.source_obstruction_nonzero)
check("projection kills class", n.target_obstruction_zero
      and n.filled_target_h_zero)
check("preservation not reflection", n.preservation_holds
      and not n.vanishing_reflected and not r.generic_reflection_claimed)
check("split injection reflects", split.integral_left_inverse_supplied
      and b.split_monomorphism_reflects_zero)
check("injection need not split", scaling.map_injective_over_q
      and b.scaling_by_two_injective
      and not b.scaling_by_two_has_integral_retraction
      and b.scaling_by_two_reflects_zero)
check("arbitrary maps do not reflect", not b.arbitrary_rectangular_map_reflects_zero)
check("torsion extension remains open", not b.torsion_coefficient_change_in_scope
      and "Tor" in b.reopening_datum)

print("\nC. Commit scope\n---------------")
check("parent Work247", subprocess.run(
    ("git", "merge-base", "--is-ancestor", PARENT, "HEAD"), cwd=ROOT).returncode == 0)
changed = set(filter(None, git("diff", "--name-only", PARENT).splitlines()))
changed.update(filter(None, git("ls-files", "--others", "--exclude-standard").splitlines()))
check("exact scope", changed == SCOPE, sorted(changed ^ SCOPE))
check("no failures", FAIL == 0, FAIL)
print(f"\nResult: {PASS} passed, {FAIL} failed")
if FAIL:
    raise SystemExit(1)
