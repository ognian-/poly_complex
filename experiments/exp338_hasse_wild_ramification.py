#!/usr/bin/env python3
"""Independent finite-field derivatives, discriminants, and Hasse jets."""
from pathlib import Path
import hashlib
import subprocess
import sys

from sage.all import GF, PolynomialRing, binomial

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import hasse_wild_ramification as m

PARENT = "a593164"
SOURCE = "72beba106200f78e5a4ac9e937e9acd8077ea6755d5cc3478723bef1d55d4f3e"
SCOPE = {"apoly/hasse_wild_ramification.py", "experiments/exp338_hasse_wild_ramification.py", "work-323.md"}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def hasse(polynomial, order):
    ring = polynomial.parent()
    t = ring.gen()
    return sum(coefficient * binomial(exponent, order) * t**(exponent-order) for exponent, coefficient in polynomial.dict().items() if exponent >= order)


report = m.self_check()
checks = 0
for p in report.characteristics:
    K = GF(p)
    T = PolynomialRing(K, "t")
    t = T.gen()
    X = PolynomialRing(K, names=("t", "x"))
    tt, x = X.gens()
    fixtures = {
        "frobenius": (t**p, tt**p),
        "artin-schreier": (t**p-t, tt**p-tt),
        "tame-power": (t**(p+1), tt**(p+1)),
        "finite-wild": (t**(p+1)+t**p, tt**(p+1)+tt**p),
    }
    for name, (one, two) in fixtures.items():
        jet = next(row for row in report.hasse_jets if row.characteristic == p and row.fixture == name)
        discriminant = (two-x).discriminant(tt)
        assert (one.derivative() == 0) == jet.ordinary_derivative_zero
        assert hasse(one, jet.first_nonzero_hasse_value_at_zero)(0) != 0
        assert hasse(one, jet.top_hasse_order) == 1
        if name == "frobenius":
            assert discriminant == 0
        elif name == "artin-schreier":
            assert discriminant in K and discriminant != 0
        else:
            assert discriminant.degree(x) == p
        checks += 4

for profile in report.profiles:
    if profile.separable:
        assert profile.global_different_degree == 2*profile.degree-2
        assert profile.riemann_hurwitz_with_different
        checks += 2

assert sha("apoly/hasse_wild_ramification.py") == SOURCE
changed = set(subprocess.run(("git", "diff", "--name-only", PARENT), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
changed |= set(subprocess.run(("git", "ls-files", "--others", "--exclude-standard"), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
assert changed == SCOPE, changed ^ SCOPE
print(f"Work 323: {checks + report.checks} passed, 0 failed")
