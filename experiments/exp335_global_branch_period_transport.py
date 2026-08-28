#!/usr/bin/env python3
"""Independent Sage divisor, residue, and Riemann--Hurwitz checks."""
from pathlib import Path
import hashlib
import subprocess
import sys

from sage.all import PolynomialRing, QQ, factor

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import global_branch_period_transport as m

PARENT = "9147441"
SOURCE = "42f3084102e03ba6fb896e4f678619afe24f9e15f7bbe289f526df9c4459656a"
SCOPE = {"apoly/global_branch_period_transport.py", "experiments/exp335_global_branch_period_transport.py", "work-320.md"}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


report = m.self_check()
R = PolynomialRing(QQ, names=("t", "x"))
t, x = R.gens()
polynomials = {
    "identity": t,
    "power-four": t**4,
    "two-branch-cubic": t**3 - 3*t,
    "colliding-chebyshev": 8*t**4 - 8*t**2 + 1,
    "decomposable-quartic": (t**2 - 1)**2,
    "mixed-ramification": t**4 + t**3,
}
checks = 0
for row in report.global_adapters:
    polynomial = polynomials[row.cover]
    n = polynomial.degree(t)
    discriminant = (polynomial - x).discriminant(t)
    assert n == row.degree == row.normalized_large_boundary_period == row.cellular_generic_degree
    assert polynomial.derivative(t).degree(t) == row.finite_derivative_degree or n == 1
    assert discriminant.degree(x) == row.finite_discriminant_degree
    assert sum(row.root_multiplicities) == n
    assert row.residue_at_infinity == -n and row.residue_sum == 0
    assert row.projective_ramification_degree == 2*n - 2
    assert row.riemann_hurwitz_left == row.riemann_hurwitz_right == -2
    checks += 7

for row in report.local_adapters:
    assert row.discriminant_order == row.cycle_defect == row.boundary_matrix_rank == row.nearby_to_branch_rank_drop == row.cellular_ramification_defect
    assert sum(row.derivative_orders) == row.discriminant_order
    checks += 2

assert sha("apoly/global_branch_period_transport.py") == SOURCE
changed = set(subprocess.run(("git", "diff", "--name-only", PARENT), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
changed |= set(subprocess.run(("git", "ls-files", "--others", "--exclude-standard"), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
assert changed == SCOPE, changed ^ SCOPE
print(f"Work 320: {checks + report.checks} passed, 0 failed")
