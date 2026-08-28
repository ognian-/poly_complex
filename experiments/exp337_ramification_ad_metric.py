#!/usr/bin/env python3
"""Independent Sage derivative, Taylor-order, and cone-exponent checks."""
from pathlib import Path
from fractions import Fraction
import hashlib
import subprocess
import sys

from sage.all import PolynomialRing, QQ, QQbar, factorial

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import ramification_ad_metric as m

PARENT = "7a3d524"
SOURCE = "45f06ae5d5f81d09cadf249a69a4f7321e72f39e836ceee7ea39f6ff06b03ef7"
SCOPE = {"apoly/ramification_ad_metric.py", "experiments/exp337_ramification_ad_metric.py", "work-322.md"}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


report = m.self_check()
R = PolynomialRing(QQ, "t")
t = R.gen()
polynomials = {
    "identity": t,
    "power-four": t**4,
    "two-branch-cubic": t**3 - 3*t,
    "colliding-chebyshev": 8*t**4 - 8*t**2 + 1,
    "decomposable-quartic": (t**2 - 1)**2,
    "mixed-ramification": t**4 + t**3,
}
expected_local_degrees = {
    "identity": (),
    "power-four": (4,),
    "two-branch-cubic": (2, 2),
    "colliding-chebyshev": (2, 2, 2),
    "decomposable-quartic": (2, 2, 2),
    "mixed-ramification": (2, 3),
}
checks = 0
for panel in report.ad_panels:
    polynomial = polynomials[panel.cover]
    assert str(polynomial.derivative()).replace(" ", "") == panel.derivative.replace(" ", "")
    assert sum(term.occurrence_count for term in panel.terms) == panel.provenance_token_count
    degrees = []
    for critical, _ in polynomial.derivative().roots(QQbar):
        degree = next(order for order in range(2, polynomial.degree()+1) if polynomial.derivative(order)(critical) != 0)
        degrees.append(degree)
    assert tuple(sorted(degrees)) == expected_local_degrees[panel.cover]
    checks += 3

for row in report.local_metrics:
    e = row.local_degree
    assert row.metric_scale_order == 2*e-2
    assert row.inverse_pole_exponent == Fraction(e-1, e)
    assert row.cone_angle_multiple - 1 == row.normalized_cone_excess == row.cycle_defect_contribution
    checks += 3

assert sha("apoly/ramification_ad_metric.py") == SOURCE
changed = set(subprocess.run(("git", "diff", "--name-only", PARENT), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
changed |= set(subprocess.run(("git", "ls-files", "--others", "--exclude-standard"), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
assert changed == SCOPE, changed ^ SCOPE
print(f"Work 322: {checks + report.checks} passed, 0 failed")
