#!/usr/bin/env python3
"""Numerically continue ordered roots around every Work 315 local meridian."""
from itertools import permutations
from pathlib import Path
import cmath
import hashlib
import subprocess
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import multibranch_continuation as m

PARENT = "d531064"
SOURCE = "b8f5a10f024962a6d7cbd69c9943391a61c1e28009e0c34738287b68025234e8"
SCOPE = {"apoly/multibranch_continuation.py", "experiments/exp330_multibranch_continuation.py", "work-315.md"}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def roots(name, x):
    coefficients = {
        "power-four": (1, 0, 0, 0, -x),
        "two-branch-cubic": (1, 0, -3, -x),
        "colliding-chebyshev": (8, 0, -8, 0, 1-x),
        "decomposable-quartic": (1, 0, -2, 0, 1-x),
        "mixed-ramification": (1, 1, 0, 0, -x),
    }[name]
    return tuple(np.roots(coefficients))


def continue_circle(name, branch, radius, steps=720):
    initial = roots(name, branch + radius)
    tracked = initial
    n = len(initial)
    for step in range(1, steps + 1):
        x = branch + radius * cmath.exp(2j * cmath.pi * step / steps)
        candidates = roots(name, x)
        assignment = min(permutations(range(n)), key=lambda p: sum(abs(tracked[i] - candidates[p[i]])**2 for i in range(n)))
        tracked = tuple(candidates[assignment[i]] for i in range(n))
    action = tuple(min(range(n), key=lambda j: abs(tracked[i] - initial[j])) for i in range(n))
    return m.cycle_lengths(action), max(abs(tracked[i] - initial[action[i]]) for i in range(n))


report = m.self_check()
local_fixtures = (
    ("power-four", 0.0, 0.15, (4,)),
    ("two-branch-cubic", -2.0, 0.15, (2, 1)),
    ("two-branch-cubic", 2.0, 0.15, (2, 1)),
    ("colliding-chebyshev", -1.0, 0.10, (2, 2)),
    ("colliding-chebyshev", 1.0, 0.10, (2, 1, 1)),
    ("decomposable-quartic", 0.0, 0.04, (2, 2)),
    ("decomposable-quartic", 1.0, 0.04, (2, 1, 1)),
    ("mixed-ramification", 0.0, 0.008, (3, 1)),
    ("mixed-ramification", -27/256, 0.008, (2, 1, 1)),
)
checks = 0
for name, branch, radius, expected in local_fixtures:
    observed, error = continue_circle(name, branch, radius)
    assert observed == expected, (name, branch, observed)
    assert error < 1e-7, (name, error)
    checks += 2

assert sha("apoly/multibranch_continuation.py") == SOURCE
changed = set(subprocess.run(("git", "diff", "--name-only", PARENT), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
changed |= set(subprocess.run(("git", "ls-files", "--others", "--exclude-standard"), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
assert changed == SCOPE, changed ^ SCOPE
print(f"Work 315: {checks + report.continuation_checks + report.product_checks} passed, 0 failed")
