#!/usr/bin/env python3
"""Independent exact matrix checks for Work 317's finite diagrams."""
from pathlib import Path
import hashlib
import subprocess
import sys

from sage.all import Matrix, QQ, identity_matrix

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import finite_cut_base_local_system as m

PARENT = "09f3945"
SOURCE = "15a654fe5f2749a02a3163545ee2ae9a77df73b72bfb013a8c7435ca97516357"
SCOPE = {"apoly/finite_cut_base_local_system.py", "experiments/exp332_finite_cut_base_local_system.py", "work-317.md"}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


report = m.self_check()
checks = 0
for diagram in report.diagrams:
    n = diagram.degree
    running = identity_matrix(QQ, n)
    for stalk in diagram.branch_stalks:
        P = Matrix(QQ, m.permutation_matrix(stalk.permutation))
        eta = Matrix(QQ, stalk.eta)
        epsilon = Matrix(QQ, stalk.epsilon)
        rho = Matrix(QQ, stalk.normalized_retraction)
        assert P * eta == eta
        assert epsilon * P == epsilon
        assert rho * eta == identity_matrix(QQ, stalk.branch_rank)
        assert (P - identity_matrix(QQ, n)).right_kernel().dimension() == stalk.branch_rank
        assert (P - identity_matrix(QQ, n)).rank() == stalk.defect
        running *= P
        checks += 5
    assert running == identity_matrix(QQ, n)
    stacked = Matrix(QQ, sum((list(Matrix(QQ, m.permutation_matrix(stalk.permutation)) - identity_matrix(QQ, n)) for stalk in diagram.branch_stalks), []))
    assert n - stacked.rank() == diagram.global_invariant_dimension == diagram.sheet_orbits
    checks += 2

assert sha("apoly/finite_cut_base_local_system.py") == SOURCE
changed = set(subprocess.run(("git", "diff", "--name-only", PARENT), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
changed |= set(subprocess.run(("git", "ls-files", "--others", "--exclude-standard"), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
assert changed == SCOPE, changed ^ SCOPE
print(f"Work 317: {checks + report.checks} passed, 0 failed")
