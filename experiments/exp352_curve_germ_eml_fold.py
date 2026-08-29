#!/usr/bin/env python3
"""Independent discriminant, implicit-jet, deck, and fold checks."""
from pathlib import Path
import hashlib
import subprocess
import sys

from sage.all import PolynomialRing, QQ


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import curve_germ_eml_fold as module


PARENT = "3615faf"
SOURCE = "3c9fe1d678291c5a715451b2202c3a43abb91cae326e61a95c48cc48568ba53e"
SCOPE = {"apoly/curve_germ_eml_fold.py", "experiments/exp352_curve_germ_eml_fold.py", "work-336.md"}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


report = module.self_check()
checks = 0
R = PolynomialRing(QQ, names=("t", "x")); t, x = R.gens()
assert (t**2-x).discriminant(t) == 4*x
assert (t**2-x*t+1).discriminant(t) == x**2-4
assert (t**3-3*t-x).discriminant(t) == -27*x**2+108
assert (t**5-t-x).discriminant(t) == 3125*x**4-256
checks += 4

for degree in range(2, 11):
    cycle = tuple((sheet+1) % degree for sheet in range(degree))
    assert module._shift(degree, 1).sheet_permutation == cycle
    assert module._shift(degree, degree).returns_identity
    checks += 2

folds = {row.name: row for row in report.fold_rows}
assert folds["square"].folded_expression == "2*t"
assert folds["cubic-minus-linear"].folded_expression == "3*(t - 1)*(t + 1)"
assert folds["rational-double"].exact and folds["reciprocal-quartic"].exact
assert folds["elliptic-vertical"].folded_expression == "2*y"
checks += 4

assert all(jet.total_relation_smooth_at_simple_branch for jet in report.implicit_jets)
assert sum(panel.eml_chart_supplied for panel in report.germ_panels) == 9
checks += 2

assert all(attack.rejected for attack in report.attacks)
assert sha("apoly/curve_germ_eml_fold.py") == SOURCE
changed = set(subprocess.run(("git", "diff", "--name-only", PARENT), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
changed |= set(subprocess.run(("git", "ls-files", "--others", "--exclude-standard"), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
assert changed == SCOPE, changed ^ SCOPE
print(f"Work 336: {checks + report.checks + len(report.attacks) + 2} passed, 0 failed")
