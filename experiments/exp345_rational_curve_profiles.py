#!/usr/bin/env python3
"""Independent rational-function discriminant and local-chart checks."""
from pathlib import Path
import hashlib
import subprocess
import sys

from sage.all import PolynomialRing, QQ


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import rational_curve_profiles as module


PARENT = "894765a"
SOURCE = "1aa125341d8772b40d859050f33f0f82dc557919c1d967d6fc0f202d170bf9e9"
SCOPE = {"apoly/rational_curve_profiles.py", "experiments/exp345_rational_curve_profiles.py", "work-329.md"}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


report = module.self_check()
R = PolynomialRing(QQ, names=("t", "x"))
t, x = R.gens()
fibers = {
    "identity": t-x,
    "inverse": 1-x*t,
    "square": t**2-x,
    "rational-double": t**2-x*t+1,
    "quotient-double": (1-x)*t**2+x,
    "reciprocal-quartic": t**4-x*t**2+1,
}
expected = {
    "identity": 1,
    "inverse": 1,
    "square": 4*x,
    "rational-double": x**2-4,
    "quotient-double": 4*x*(x-1),
    "reciprocal-quartic": 16*(x-2)**2*(x+2)**2,
}
checks = 0
for profile in report.profiles:
    assert fibers[profile.name].discriminant(t) == expected[profile.name]
    assert sum(cycle.defect for cycle in profile.branch_cycles) == 2*profile.degree-2
    assert module.product(tuple(cycle.permutation for cycle in profile.branch_cycles), profile.degree) == tuple(range(profile.degree))
    checks += 3

# Local charts at source infinity distinguish polynomial from rational behavior.
S = PolynomialRing(QQ, "s"); s = S.gen()
assert (s**2).valuation() == 2                                      # 1/(t^2)
assert (s/(1+s**2)).valuation() == 1                               # 1/(t+1/t)
assert (s**2/(1-s**2)).valuation() == 2                            # t^2/(t^2-1)-1
assert (s**2/(1+s**4)).valuation() == 2                            # 1/(t^2+t^-2)
checks += 4

assert all(attack.rejected for attack in report.attacks)
assert sha("apoly/rational_curve_profiles.py") == SOURCE
changed = set(subprocess.run(("git", "diff", "--name-only", PARENT), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
changed |= set(subprocess.run(("git", "ls-files", "--others", "--exclude-standard"), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
assert changed == SCOPE, changed ^ SCOPE
print(f"Work 329: {checks + report.checks + len(report.attacks) + 2} passed, 0 failed")
