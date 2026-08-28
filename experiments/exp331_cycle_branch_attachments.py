#!/usr/bin/env python3
"""Exhaust all permutations through degree six against Work 316's schema."""
from itertools import permutations
from pathlib import Path
import hashlib
import subprocess
import sys

from sage.all import Matrix, QQ, zero_matrix

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import cycle_branch_attachments as m

PARENT = "cb4960c"
SOURCE = "83932b15f91412a755322e7fc4ba36e76726c5cf2c93c318a9a007ed55b9f349"
SCOPE = {"apoly/cycle_branch_attachments.py", "experiments/exp331_cycle_branch_attachments.py", "work-316.md"}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


report = m.self_check()
checks = 0
for n in range(1, 7):
    for permutation in permutations(range(n)):
        attachment = m.build_attachment("exhaustive", permutation)
        cycles = m.cycle_decomposition(permutation)
        component_count = len(cycles)
        d1, d2 = Matrix(QQ, attachment.d1), Matrix(QQ, attachment.d2)
        assert d1 * d2 == zero_matrix(QQ, d1.nrows(), d2.ncols())
        assert d1.rank() == n
        assert d2.rank() == n
        assert attachment.boundary_block == m.permutation_boundary(permutation)
        assert Matrix(QQ, attachment.boundary_block).rank() == n - component_count
        assert attachment.boundary_homology == (component_count, component_count)
        assert attachment.filled_homology == (component_count, 0, 0)
        assert attachment.cellular_degree == n
        assert attachment.ramification_defect == n - component_count
        checks += 9

assert sha("apoly/cycle_branch_attachments.py") == SOURCE
changed = set(subprocess.run(("git", "diff", "--name-only", PARENT), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
changed |= set(subprocess.run(("git", "ls-files", "--others", "--exclude-standard"), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
assert changed == SCOPE, changed ^ SCOPE
print(f"Work 316: {checks + report.checks} passed, 0 failed")
