#!/usr/bin/env python3
"""Independent gcd, matrix-rank, and successive-base-change checks."""
from pathlib import Path
from math import gcd
import hashlib
import subprocess
import sys

from sage.all import matrix, QQ, PolynomialRing


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import normalized_curve_base_change as module


PARENT = "1a34c3c"
SOURCE = "3edaae567256ab8d008f58911d6bce5961e5ecf7a8a566d2a2d240277cf6033a"
SCOPE = {"apoly/normalized_curve_base_change.py", "experiments/exp349_normalized_curve_base_change.py", "work-333.md"}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


report = module.self_check()
checks = 0
for local_degree in range(1, 17):
    permutation = module.cycle_permutation((local_degree,))
    P = matrix(QQ, module.sheaf_module.permutation_matrix(permutation))
    for base_degree in range(1, 17):
        divisor = gcd(local_degree, base_degree)
        powered = P**base_degree
        assert len(module.sheaf_module.cycles_of(module.power(permutation, base_degree))) == divisor
        assert (powered-1).rank() == local_degree-divisor
        assert divisor*(local_degree//divisor) == local_degree
        checks += 3

for local_degree in range(1, 13):
    for first in range(1, 10):
        for second in range(1, 10):
            left = gcd(local_degree, first)*gcd(local_degree//gcd(local_degree, first), second)
            assert left == gcd(local_degree, first*second)
            checks += 1

R = PolynomialRing(QQ, names=("t", "s")); t, s = R.gens()
factorization = (t**2-s**2).factor()
assert len(factorization) == 2
assert (t**2-s**2) == (t-s)*(t+s)
checks += 1

assert all(attack.rejected for attack in report.attacks)
assert sha("apoly/normalized_curve_base_change.py") == SOURCE
changed = set(subprocess.run(("git", "diff", "--name-only", PARENT), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
changed |= set(subprocess.run(("git", "ls-files", "--others", "--exclude-standard"), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
assert changed == SCOPE, changed ^ SCOPE
print(f"Work 333: {checks + report.checks + len(report.attacks) + 2} passed, 0 failed")
