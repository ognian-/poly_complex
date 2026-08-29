#!/usr/bin/env python3
"""Independent Riemann--Hurwitz, different, and wreath checks."""
from pathlib import Path
from math import factorial
import hashlib
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import finite_curve_composition as module


PARENT = "dd5df98"
SOURCE = "1ddda9629d309f4d5e87a35ea110f56b4c25d5e6f171a68f862e2e80d6da30c4"
SCOPE = {"apoly/finite_curve_composition.py", "experiments/exp350_finite_curve_composition.py", "work-334.md"}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


report = module.self_check()
checks = 0
for tower in report.towers:
    assert tower.total_degree == tower.inner_degree*tower.outer_degree
    assert tower.composite_ramification_degree == tower.inner_ramification_degree+tower.inner_degree*tower.outer_ramification_degree
    assert 2*tower.source_genus-2 == tower.total_degree*(2*tower.target_genus-2)+tower.composite_ramification_degree
    checks += 3

for inner in range(1, 10):
    for outer in range(1, 10):
        assert inner*outer-1 == (inner-1)+inner*(outer-1)
        checks += 1

for witness in report.block_witnesses:
    expected = factorial(witness.inner_degree)**witness.outer_degree*factorial(witness.outer_degree)
    assert witness.generated_group_order == witness.ambient_wreath_order == expected
    assert all(module.preserves_blocks(generator, witness.blocks) for generator in witness.generators)
    checks += 2

known = {row.name: row for row in report.known_monodromy}
assert known["power-four"].group_order == 4 < known["power-four"].ambient_wreath_order
assert known["reciprocal-quartic"].group_order == 4 < known["reciprocal-quartic"].ambient_wreath_order
assert known["mixed-wreath-six"].group_order == known["mixed-wreath-six"].ambient_wreath_order == 72
checks += 3

assert all(attack.rejected for attack in report.attacks)
assert sha("apoly/finite_curve_composition.py") == SOURCE
changed = set(subprocess.run(("git", "diff", "--name-only", PARENT), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
changed |= set(subprocess.run(("git", "ls-files", "--others", "--exclude-standard"), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
assert changed == SCOPE, changed ^ SCOPE
print(f"Work 334: {checks + report.checks + len(report.attacks) + 2} passed, 0 failed")
