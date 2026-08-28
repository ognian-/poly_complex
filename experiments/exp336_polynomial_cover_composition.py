#!/usr/bin/env python3
"""Independent Sage checks for tower derivatives and discriminants."""
from pathlib import Path
import hashlib
import subprocess
import sys

from sage.all import PolynomialRing, QQ, factor

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import polynomial_cover_composition as m

PARENT = "e5c082f"
SOURCE = "5c1f68ef265ca9150539bb2631523c6eb636d3ad8eeac2b0061e5e0550dedc85"
SCOPE = {"apoly/polynomial_cover_composition.py", "experiments/exp336_polynomial_cover_composition.py", "work-321.md"}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


report = m.self_check()
R = PolynomialRing(QQ, names=("t", "u", "x"))
t, u, x = R.gens()
fixtures = {
    "power-four": (t**2, u**2),
    "decomposable-quartic": (t**2 - 1, u**2),
    "colliding-chebyshev": (2*t**2 - 1, 2*u**2 - 1),
    "mixed-wreath-six": (t**3 - 3*t, u**2 + u),
}
expected_discriminants = {
    "power-four": -256*x**3,
    "decomposable-quartic": -256*(x-1)*x**2,
    "colliding-chebyshev": -131072*(x-1)*(x+1)**2,
    "mixed-wreath-six": 729*(x-6)*(x-2)*(4*x+1)**3,
}
checks = 0
for tower in report.towers:
    g, h = fixtures[tower.name]
    composite = h(u=g)
    assert composite.degree(t) == tower.total_degree
    assert composite.derivative(t) == h.derivative(u)(u=g) * g.derivative(t)
    assert (composite-x).discriminant(t) == expected_discriminants[tower.name]
    assert tower.finite_branch_degree == tower.total_degree - 1
    checks += 4

for panel in report.block_monodromy:
    assert all(m.preserves_blocks(generator, panel.blocks) for generator in panel.generators)
    assert len(m.generated_group(panel.generators)) == panel.group_order
    checks += 2

# Reconstruct the monic degree-six discriminant composition factor by factor.
g = t**3 - 3*t
h = u**2 + u
outer_disc = (h-x).discriminant(u)
beta_product = 729*(x-6)*(x-2)
assert outer_disc == 4*x+1
assert (h(u=g)-x).discriminant(t) == outer_disc**3 * beta_product
checks += 2

assert sha("apoly/polynomial_cover_composition.py") == SOURCE
changed = set(subprocess.run(("git", "diff", "--name-only", PARENT), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
changed |= set(subprocess.run(("git", "ls-files", "--others", "--exclude-standard"), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
assert changed == SCOPE, changed ^ SCOPE
print(f"Work 321: {checks + report.checks} passed, 0 failed")
