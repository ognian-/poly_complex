#!/usr/bin/env python3
"""Independent affine, Fox-rank, base-change, and scope checks."""
from pathlib import Path
from math import gcd
import hashlib
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import symbolic_finite_curve_families as module


PARENT = "0ff6fea"
SOURCE = "ba1cdd3d94abb388bc82213206ab7080ed6f8cfa6f668082b1956e4cfeaaeed1"
SCOPE = {"apoly/symbolic_finite_curve_families.py", "experiments/exp354_symbolic_finite_curve_families.py", "work-338.md"}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


report = module.self_check()
checks = 0

fox = {row.family: row for row in report.fox_schemas}
laws = {row.family: row for row in report.adapter_laws}
for family in report.families:
    schema = fox[family.name]; law = laws[family.name]
    for index in module.SAMPLES:
        h = module.affine_eval(family.target_genus, index)
        r = module.affine_eval(family.branch_count, index)
        g = module.affine_eval(family.source_genus, index)
        assert 2 - 2*g == family.degree*(2 - 2*h) - r
        c0 = module.affine_eval(schema.c0_rank, index)
        c1 = module.affine_eval(schema.c1_rank, index)
        c2 = module.affine_eval(schema.c2_rank, index)
        d1 = module.affine_eval(schema.d1_rank, index)
        d2 = module.affine_eval(schema.d2_rank, index)
        homology = (c0-d1, c1-d1-d2, c2-d2)
        assert homology == tuple(module.affine_eval(value, index) for value in schema.unsubdivided_homology)
        assert module.affine_eval(law.source_euler, index) == module.affine_eval(law.constructible_sheaf_euler, index)
        assert module.affine_eval(law.source_euler, index) == module.affine_eval(law.conical_total, index)
        checks += 4

for row in report.base_changes:
    for index in module.SAMPLES:
        exponent = module.affine_eval(row.exponent_formula, index)
        divisor = gcd(row.local_degree_e, exponent)
        assert divisor == row.normalized_components
        assert row.residual_degree == row.local_degree_e // divisor
        assert row.pulled_back_defect == row.local_degree_e - divisor
        checks += 3

assert report.total_virtual_curve_instances == 4_000_000_000_000
assert report.total_materialized_curve_instances == report.total_materialized_cells == 0
assert report.ambient_indices_enumerated == 0
assert all(row.failures == 0 for row in report.reindexes)
checks += 4

assert sha("apoly/symbolic_finite_curve_families.py") == SOURCE
changed = set(subprocess.run(("git", "diff", "--name-only", PARENT), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
changed |= set(subprocess.run(("git", "ls-files", "--others", "--exclude-standard"), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
assert changed == SCOPE, changed ^ SCOPE
print(f"Work 338: {checks + report.symbolic_formula_checks + len(report.attacks) + 2} passed, 0 failed")
