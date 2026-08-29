#!/usr/bin/env python3
"""Independent matrix equalizer checks for the Work 331 finite sheaf."""
from pathlib import Path
import hashlib
import subprocess
import sys

from sage.all import matrix, QQ


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import finite_constructible_pushforward as module


PARENT = "6119a74"
SOURCE = "9587d83a8ae43f1a20568148e01d7ed04725a06d3772ebbcef4b3aea2817c14c"
SCOPE = {"apoly/finite_constructible_pushforward.py", "experiments/exp347_finite_constructible_pushforward.py", "work-331.md"}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


report = module.self_check()
checks = 0
for diagram in report.diagrams:
    variable_count = diagram.degree + sum(patch.local_rank for patch in diagram.patches)
    rows = []; offsets = []; offset = diagram.degree
    for patch in diagram.patches:
        offsets.append(offset); offset += patch.local_rank
    for index, patch in enumerate(diagram.patches):
        C = matrix(QQ, patch.chamber_to_overlap); D = matrix(QQ, patch.patch_to_overlap)
        assert C.nrows() == D.nrows() == 2*diagram.degree
        assert C.ncols() == diagram.degree and D.ncols() == patch.local_rank
        for row in range(2*diagram.degree):
            vector = [0]*variable_count
            for column in range(diagram.degree): vector[column] = C[row, column]
            for column in range(patch.local_rank): vector[offsets[index]+column] = -D[row, column]
            rows.append(vector)
        checks += 2
    equalizer = variable_count-matrix(QQ, rows).rank()
    assert equalizer == diagram.equalizer_dimension == diagram.global_rank
    assert diagram.restriction_composition and diagram.unique_gluing
    checks += 2

twins = {diagram.name: diagram for diagram in report.diagrams if diagram.name.startswith("rank-twin")}
assert tuple(p.local_rank for p in twins["rank-twin-connected"].patches) == (2, 2)
assert tuple(p.local_rank for p in twins["rank-twin-disconnected"].patches) == (2, 2)
assert (twins["rank-twin-connected"].global_rank, twins["rank-twin-disconnected"].global_rank) == (1, 2)
checks += 3

assert all(attack.rejected for attack in report.attacks)
assert sha("apoly/finite_constructible_pushforward.py") == SOURCE
changed = set(subprocess.run(("git", "diff", "--name-only", PARENT), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
changed |= set(subprocess.run(("git", "ls-files", "--others", "--exclude-standard"), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
assert changed == SCOPE, changed ^ SCOPE
print(f"Work 331: {checks + report.checks + len(report.attacks) + 2} passed, 0 failed")
