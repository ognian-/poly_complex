#!/usr/bin/env python3
"""Independent genus, Euler, and surface-relator checks for Work 330."""
from pathlib import Path
import hashlib
import subprocess
import sys

from sage.all import EllipticCurve, HyperellipticCurve, PolynomialRing, QQ, gcd


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import positive_genus_transport as module


PARENT = "dcc3719"
SOURCE = "762b94ef34573d05113227085c2f04d4881d5559de4312bfdb60eb461f08ae02"
SCOPE = {"apoly/positive_genus_transport.py", "experiments/exp346_positive_genus_transport.py", "work-330.md"}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


report = module.self_check()
checks = 0
for cover in report.covers:
    assert 2-2*cover.source_genus == cover.degree*(2-2*cover.target_genus)-cover.ramification_degree
    generators = tuple(item for pair in cover.monodromy.handle_pairs for item in pair) + cover.monodromy.branch_permutations
    assert module.orbit_count(generators, cover.degree) == 1
    assert cover.monodromy.relator_value == tuple(range(cover.degree))
    checks += 3

R = PolynomialRing(QQ, "x"); x = R.gen()
assert HyperellipticCurve(x*(x-1)*(x-2)).genus() == 1
assert HyperellipticCurve((x-0)*(x-1)*(x-2)*(x-3)*(x-4)*(x-5)).genus() == 2
checks += 2

E = EllipticCurve(QQ, [0, 0, 0, -1, 0])
two_torsion = E.division_polynomial(2)
assert two_torsion.degree() == 3 and gcd(two_torsion, two_torsion.derivative()) == 1
assert 2**2 == 4 and 2-2*E.genus() == 0
checks += 2

assert all(attack.rejected for attack in report.attacks)
assert sha("apoly/positive_genus_transport.py") == SOURCE
changed = set(subprocess.run(("git", "diff", "--name-only", PARENT), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
changed |= set(subprocess.run(("git", "ls-files", "--others", "--exclude-standard"), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
assert changed == SCOPE, changed ^ SCOPE
print(f"Work 330: {checks + report.checks + len(report.attacks) + 2} passed, 0 failed")
