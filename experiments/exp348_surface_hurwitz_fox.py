#!/usr/bin/env python3
"""Independent matrix and homology checks for Work 332."""
from pathlib import Path
import hashlib
import subprocess
import sys

from sage.all import matrix, QQ


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import surface_hurwitz_fox as module


PARENT = "489f63d"
SOURCE = "7f174e8815ca61e3ef9fcef10095d9c9e0bcd1fabdcb4ac3d46b47cfbedf5302"
SCOPE = {"apoly/surface_hurwitz_fox.py", "experiments/exp348_surface_hurwitz_fox.py", "work-332.md"}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


report = module.self_check()
checks = 0
for panel in report.panels:
    d1 = matrix(QQ, panel.d1); d2 = matrix(QQ, panel.d2)
    assert d1*d2 == 0
    assert d1.rank() == panel.ranks[0] and d2.rank() == panel.ranks[1]
    h = (panel.degree-d1.rank(), d1.ncols()-d1.rank()-d2.rank(), panel.degree-d2.rank())
    assert h == panel.homology == panel.expected_homology
    assert matrix(QQ, panel.relation_matrix).is_one()
    checks += 4

torus = next(panel for panel in report.panels if panel.name == "punctured-torus-s3")
assert torus.generator_labels == ("a1", "b1", "g1")
assert not torus.wrong_left_zero and torus.homology == (1, 4, 0)
checks += 2
closed = [panel for panel in report.panels if panel.branch_count == 0]
assert {panel.homology for panel in closed} == {(1, 2, 1), (1, 6, 1)}
checks += 1

assert all(attack.rejected for attack in report.attacks)
assert sha("apoly/surface_hurwitz_fox.py") == SOURCE
changed = set(subprocess.run(("git", "diff", "--name-only", PARENT), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
changed |= set(subprocess.run(("git", "ls-files", "--others", "--exclude-standard"), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
assert changed == SCOPE, changed ^ SCOPE
print(f"Work 332: {checks + report.checks + len(report.attacks) + 2} passed, 0 failed")
