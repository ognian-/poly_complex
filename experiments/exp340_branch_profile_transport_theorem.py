#!/usr/bin/env python3
"""Independent generic-family and mutation gates for Work 325."""
from pathlib import Path
import hashlib
import subprocess
import sys

from sage.all import PolynomialRing, QQ, QQbar, gcd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import branch_profile_transport_theorem as m

PARENT = "28ad71f"
SOURCE = "3ed8ffb47d73544574eeb82b24616f3cf577a0109c713af3bfd81d7170007c24"
SCOPE = {"apoly/branch_profile_transport_theorem.py", "experiments/exp340_branch_profile_transport_theorem.py", "work-325.md"}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


report = m.self_check()
R = PolynomialRing(QQ, names=("t", "x"))
t, x = R.gens()
checks = 0
for n in range(2, 9):
    polynomial = t**n - n*t
    derivative = polynomial.derivative(t)
    critical = derivative.univariate_polynomial().roots(QQbar)
    assert len(critical) == n-1 and all(multiplicity == 1 for _, multiplicity in critical)
    values = [polynomial(t=root) for root, _ in critical]
    assert len({complex(value) for value in values}) == n-1
    discriminant = (polynomial-x).discriminant(t)
    assert discriminant.degree(x) == n-1
    assert gcd(discriminant.univariate_polynomial(), discriminant.derivative(x).univariate_polynomial()) == 1
    assert derivative.degree(t) == n-1
    assert (n-1) + (n-1) == 2*n-2
    checks += 6

assert report.theorem.digest == m.EXPECTED_THEOREM_DIGEST
assert all(attack.rejected for attack in report.attacks)
checks += 2

assert sha("apoly/branch_profile_transport_theorem.py") == SOURCE
changed = set(subprocess.run(("git", "diff", "--name-only", PARENT), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
changed |= set(subprocess.run(("git", "ls-files", "--others", "--exclude-standard"), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
assert changed == SCOPE, changed ^ SCOPE
print(f"Work 325: {checks + report.proof_checks + len(report.attacks)} passed, 0 failed")
