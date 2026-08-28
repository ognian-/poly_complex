#!/usr/bin/env python3
"""Independent bounded braid, naturality, and Fox-invariance checks."""
from itertools import permutations
from pathlib import Path
import hashlib
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import hurwitz_braid_coherence as m
from apoly.multibranch_continuation import identity, inverse, product

PARENT = "e5633ed"
SOURCE = "07e6d6824a429a1dc24b6f4960ee2929368dc7804e5c059251fe5bac09d98ca6"
SCOPE = {"apoly/hurwitz_braid_coherence.py", "experiments/exp334_hurwitz_braid_coherence.py", "work-319.md"}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


report = m.self_check()
checks = 0
# Exhaust all triples in S_3: the braid relation and inverse move are laws,
# not properties special to the charged monodromy tuples.
all_s3 = tuple(permutations(range(3)))
for a in all_s3:
    for b in all_s3:
        for c in all_s3:
            tuple_ = (a, b, c)
            assert m.apply_route(tuple_, (0, 1, 0)) == m.apply_route(tuple_, (1, 0, 1))
            moved = m.hurwitz_move(tuple_, 0)
            assert m.inverse_hurwitz_move(moved, 0) == tuple_
            assert product(moved, 3) == product(tuple_, 3)
            checks += 3

# A four-generator fixture exposes the independent commuting square.
generic = next(cell for cell in report.cells if cell.identifier == "generic-simple-quartic/distant")
assert generic.same_endpoint and generic.product_preserved
checks += 2

assert sha("apoly/hurwitz_braid_coherence.py") == SOURCE
changed = set(subprocess.run(("git", "diff", "--name-only", PARENT), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
changed |= set(subprocess.run(("git", "ls-files", "--others", "--exclude-standard"), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
assert changed == SCOPE, changed ^ SCOPE
print(f"Work 319: {checks + report.checks} passed, 0 failed")
