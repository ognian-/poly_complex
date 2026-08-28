#!/usr/bin/env python3
"""Independent bounded checks for Work 300."""
from pathlib import Path
import hashlib, subprocess, sys
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT))
from apoly import higher_power_cotangent as m
from sage.all import QQ, PolynomialRing, matrix

PARENT = "ba9c5882e0f69814b3b4da65f99c6e8d82552a0a"
SOURCE = "8886e39a02410db9830f59b91ef32671dd1cb973964c32215fbdaac77abbebf6"
SCOPE = {"apoly/higher_power_cotangent.py", "experiments/exp315_higher_power_cotangent.py", "work-300.md"}
def sha(p): return hashlib.sha256((ROOT / p).read_bytes()).hexdigest()

r = m.self_check()
R = PolynomialRing(QQ, names=("x", "y")); x, y = R.gens()
checks = 0
for row in r.rows:
    n = row.n
    assert (y**n - x).discriminant(y) == row.discriminant_coefficient * x**(n-1); checks += 1
    P = matrix(QQ, row.root_permutation)
    assert P**n == 1 and all(P**j != 1 for j in range(1, n)); checks += 1
    assert row.branch_fiber_homology == ((0, 0) if n == 1 else (1, 1)); checks += 1
for c in r.characteristic_rows:
    assert c.derivative_identically_zero == (c.n % c.characteristic == 0); checks += 1
assert sha("apoly/higher_power_cotangent.py") == SOURCE
p = subprocess.run(("git", "diff", "--name-only", PARENT), cwd=ROOT, text=True, stdout=subprocess.PIPE)
changed = set(p.stdout.split()) | set(subprocess.run(("git", "ls-files", "--others", "--exclude-standard"), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
assert changed == SCOPE, changed ^ SCOPE
print(f"Work 300: {checks + 8} passed, 0 failed")
