#!/usr/bin/env python3
"""Independent DVR coefficient checks for Work 328."""
from pathlib import Path
import hashlib
import subprocess
import sys

from sage.all import GF, PolynomialRing, QQ


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import intrinsic_curve_ramification as module


PARENT = "9f96bd7"
SOURCE = "65fe81bfaa681bf6e4e0d2077fa3b8e429184bcbaf86df750a7917ce7e82ec4a"
SCOPE = {"apoly/intrinsic_curve_ramification.py", "experiments/exp344_intrinsic_curve_ramification.py", "work-328.md"}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def order_at_zero(polynomial):
    if not polynomial:
        return None
    return min(index for index, coefficient in enumerate(polynomial.list()) if coefficient)


report = module.self_check()
checks = 0
R = PolynomialRing(QQ, "s")
s = R.gen()
for degree in range(1, 9):
    derivative = (s**degree).derivative()
    assert order_at_zero(derivative) == degree - 1
    assert (s**degree)[degree] == 1
    checks += 2

for characteristic in (2, 3, 5, 7):
    K = GF(characteristic)
    R = PolynomialRing(K, "s")
    s = R.gen()
    finite = s**characteristic * (1+s)
    assert order_at_zero(finite.derivative()) == characteristic
    assert finite[characteristic] == 1
    frobenius = s**characteristic
    assert not frobenius.derivative()
    denominator = 1-s**(characteristic-1)
    numerator = s**characteristic
    rational_derivative_numerator = numerator.derivative()*denominator-numerator*denominator.derivative()
    assert order_at_zero(rational_derivative_numerator) == 2*characteristic-2
    checks += 4

assert all(attack.rejected for attack in report.attacks)
assert sha("apoly/intrinsic_curve_ramification.py") == SOURCE
changed = set(subprocess.run(("git", "diff", "--name-only", PARENT), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
changed |= set(subprocess.run(("git", "ls-files", "--others", "--exclude-standard"), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
assert changed == SCOPE, changed ^ SCOPE
print(f"Work 328: {checks + report.checks + len(report.attacks) + 2} passed, 0 failed")
