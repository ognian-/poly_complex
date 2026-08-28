#!/usr/bin/env python3
"""Independent Sage reconstruction of Work 318's twisted Fox complexes."""
from pathlib import Path
import hashlib
import subprocess
import sys

from sage.all import Matrix, QQ, block_matrix, identity_matrix, zero_matrix

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import hurwitz_fox_complex as m

PARENT = "98394b1"
SOURCE = "55843ddf4180d517cef001307c81ae7e67a969aab02e6f71c63f55d13f0d0cb7"
SCOPE = {"apoly/hurwitz_fox_complex.py", "experiments/exp333_hurwitz_fox_complex.py", "work-318.md"}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


report = m.self_check()
checks = 0
mutations = 0
for panel in report.panels:
    matrices = [Matrix(QQ, m.permutation_matrix(permutation)) for permutation in panel.permutations]
    n = panel.degree
    relation = identity_matrix(QQ, n)
    for matrix in matrices:
        relation *= matrix
    assert relation == identity_matrix(QQ, n)
    d1 = block_matrix(QQ, 1, len(matrices), [matrix - identity_matrix(QQ, n) for matrix in matrices])
    suffix = identity_matrix(QQ, n)
    suffixes = [None] * len(matrices)
    for index in range(len(matrices) - 1, -1, -1):
        suffixes[index] = suffix
        suffix = matrices[index] * suffix
    d2 = block_matrix(QQ, len(matrices), 1, suffixes)
    assert d1 * d2 == zero_matrix(QQ, n, n)
    assert d1.rank() == panel.ranks[0]
    assert d2.rank() == panel.ranks[1] == n
    assert (n - d1.rank(), len(matrices)*n - d1.rank() - d2.rank(), n - d2.rank()) == panel.twisted_homology
    checks += 5
    prefix = identity_matrix(QQ, n)
    prefixes = []
    for matrix in matrices:
        prefixes.append(prefix)
        prefix *= matrix
    wrong = d1 * block_matrix(QQ, len(matrices), 1, prefixes)
    if wrong != zero_matrix(QQ, n, n):
        mutations += 1

assert mutations == report.orientation_mutations_exposed
assert sha("apoly/hurwitz_fox_complex.py") == SOURCE
changed = set(subprocess.run(("git", "diff", "--name-only", PARENT), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
changed |= set(subprocess.run(("git", "ls-files", "--others", "--exclude-standard"), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
assert changed == SCOPE, changed ^ SCOPE
print(f"Work 318: {checks + report.chain_checks + report.rank_checks + mutations} passed, 0 failed")
