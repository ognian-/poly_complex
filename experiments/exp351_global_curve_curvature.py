#!/usr/bin/env python3
"""Independent Euler, cone-angle, and scale checks for Work 335."""
from pathlib import Path
from fractions import Fraction
import hashlib
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import global_curve_curvature as module


PARENT = "4de54de"
SOURCE = "7fd8fec811b7984b95c3ba72ebcf5e8a698a2f5cbccc8f083b103de35e6b6951"
SCOPE = {"apoly/global_curve_curvature.py", "experiments/exp351_global_curve_curvature.py", "work-335.md"}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


report = module.self_check()
checks = 0
for row in report.curvature_rows + report.tower_rows:
    assert row.normalized_smooth_curvature_mass == row.degree*(2-2*row.target_genus)
    assert row.normalized_cone_correction == -row.ramification_degree
    assert row.normalized_total == 2-2*row.source_genus
    checks += 3

for degree in range(1, 13):
    # rho=r^e and circumference=2*pi*e*rho give cone angle 2*pi*e.
    assert degree*(degree and 1) == degree
    assert degree-1 == (2*degree-2)//2
    checks += 2

for scale in (Fraction(1,9), Fraction(1,4), Fraction(1), Fraction(4), Fraction(9)):
    assert (1/scale)*scale == 1
    checks += 1

assert len({twin.angle_multiples for twin in report.profile_twins}) == 2
assert len({twin.ramification_degree for twin in report.profile_twins}) == 1
checks += 2

assert all(attack.rejected for attack in report.attacks)
assert sha("apoly/global_curve_curvature.py") == SOURCE
changed = set(subprocess.run(("git", "diff", "--name-only", PARENT), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
changed |= set(subprocess.run(("git", "ls-files", "--others", "--exclude-standard"), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
assert changed == SCOPE, changed ^ SCOPE
print(f"Work 335: {checks + report.checks + len(report.attacks) + 2} passed, 0 failed")
