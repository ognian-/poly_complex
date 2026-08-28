#!/usr/bin/env python3
"""Small materializations independently check Work 324's symbolic formulas."""
from pathlib import Path
import hashlib
import subprocess
import sys

from sage.all import Matrix, QQ, identity_matrix, zero_matrix

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import symbolic_hurwitz_tournament as m
from apoly.finite_cut_base_local_system import permutation_matrix

PARENT = "bb98323"
SOURCE = "142df78d9623f25690e7049f51d45bc56035c959ed00a6cd8eed4f0ff316a989"
SCOPE = {"apoly/symbolic_hurwitz_tournament.py", "experiments/exp339_symbolic_hurwitz_tournament.py", "work-324.md"}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def cycle_boundary(n_vertices, degree, labelled_transitions):
    transitions = {position: Matrix(QQ, permutation_matrix(permutation)) for position, permutation in labelled_transitions.items()}
    result = zero_matrix(QQ, degree*n_vertices, degree*n_vertices)
    I = identity_matrix(QQ, degree)
    for edge in range(n_vertices):
        source = edge
        target = (edge + 1) % n_vertices
        T = transitions.get(edge, I)
        result[degree*source:degree*(source+1), degree*edge:degree*(edge+1)] = -I
        result[degree*target:degree*(target+1), degree*edge:degree*(edge+1)] += T
    return result


report = m.self_check()
checks = 0
for schema in report.schemas:
    small_n = 17
    full = schema.finite_transitions + (schema.infinity_transition,)
    positions = tuple((index*small_n)//len(full) for index in range(len(full)))
    # With column chains the edge blocks compose in reverse traversal order;
    # place the written tuple in reverse so its holonomy is M_1...M_m.
    boundary = cycle_boundary(small_n, schema.degree, dict(zip(positions, reversed(full))))
    assert boundary.rank() == schema.degree*(small_n-1)
    finite = schema.finite_transitions
    if finite:
        finite_positions = tuple((index*small_n)//len(finite) for index in range(len(finite)))
        finite_boundary = cycle_boundary(small_n, schema.degree, dict(zip(finite_positions, reversed(finite))))
        assert finite_boundary.rank() == schema.degree*small_n-schema.finite_product_cycles
    assert schema.tiled_total_edges == m.N and schema.materialized_entries == 0
    checks += 3

for fox in report.fox_schemas:
    assert fox.homology == fox.finite_fox_homology
    assert fox.c1_rank - fox.d1_rank - fox.d2_rank == fox.homology[1]
    assert fox.materialized_entries == 0
    checks += 3

assert report.selected_score == sum(weight for _, weight in report.criteria_weights)
assert all(candidate.cost_evaluated == candidate.typed for candidate in report.extraction_candidates)
checks += 2

assert sha("apoly/symbolic_hurwitz_tournament.py") == SOURCE
changed = set(subprocess.run(("git", "diff", "--name-only", PARENT), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
changed |= set(subprocess.run(("git", "ls-files", "--others", "--exclude-standard"), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
assert changed == SCOPE, changed ^ SCOPE
print(f"Work 324: {checks + len(report.adapters) + len(report.coherences) + len(report.attacks)} passed, 0 failed")
