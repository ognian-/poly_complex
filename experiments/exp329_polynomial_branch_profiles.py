#!/usr/bin/env python3
"""Independent Sage checks for Work 314's frozen exact profiles."""
from pathlib import Path
import hashlib
import subprocess
import sys
from sage.all import PolynomialRing, QQ

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import polynomial_branch_profiles as m

PARENT = "f906257"
SOURCE = "0ea9d1c0720bac144aca73a9c142a6c97f6a02275a152f24dc2d1bb3de297c7f"
SCOPE = {"apoly/polynomial_branch_profiles.py", "experiments/exp329_polynomial_branch_profiles.py", "work-314.md"}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


report = m.self_check()
R = PolynomialRing(QQ, names=("t", "x"))
t, x = R.gens()
fixtures = (
    (t, 1, 1),
    (t**4, 4 * t**3, -256 * x**3),
    (t**3 - 3 * t, 3 * (t - 1) * (t + 1), -27 * (x - 2) * (x + 2)),
    (8 * t**4 - 8 * t**2 + 1, 16 * t * (2 * t**2 - 1), -131072 * (x - 1) * (x + 1)**2),
    ((t**2 - 1)**2, 4 * t * (t - 1) * (t + 1), -256 * (x - 1) * x**2),
    (t**4 + t**3, t**2 * (4 * t + 3), -(256 * x + 27) * x**2),
)
checks = 0
for polynomial, derivative, discriminant in fixtures:
    assert polynomial.derivative(t) == derivative
    checks += 1
    assert (polynomial - x).discriminant(t) == discriminant
    checks += 1

# Independently recover rational critical values and local Taylor orders.
for polynomial, critical, value, local_degree in (
    (t**4, QQ(0), QQ(0), 4),
    (t**3 - 3*t, QQ(-1), QQ(2), 2),
    (t**3 - 3*t, QQ(1), QQ(-2), 2),
    ((t**2 - 1)**2, QQ(-1), QQ(0), 2),
    ((t**2 - 1)**2, QQ(0), QQ(1), 2),
    ((t**2 - 1)**2, QQ(1), QQ(0), 2),
    (t**4 + t**3, QQ(0), QQ(0), 3),
    (t**4 + t**3, QQ(-3)/4, -QQ(27)/256, 2),
):
    shifted = polynomial(t= t + critical) - value
    assert min(exponents[0] for exponents, coefficient in shifted.dict().items() if coefficient) == local_degree
    checks += 1

assert sha("apoly/polynomial_branch_profiles.py") == SOURCE
changed = set(subprocess.run(("git", "diff", "--name-only", PARENT), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
changed |= set(subprocess.run(("git", "ls-files", "--others", "--exclude-standard"), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
assert changed == SCOPE, changed ^ SCOPE
print(f"Work 314: {checks + report.local_checks + report.branch_checks + report.projective_checks} passed, 0 failed")
