#!/usr/bin/env python3
"""Independent tournament, Euler-descent, theorem, and scope checks."""
from pathlib import Path
import hashlib
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import finite_curve_adapter_tournament as tournament_module
from apoly import finite_curve_adapter_descent_theorem as theorem_module


PARENT = "d87d39e"
TOURNAMENT_SOURCE = "d806b855ed7ca749f2756370b7b44b050fb4298673d54249fc53b2e3203b1997"
THEOREM_SOURCE = "93313347f9c6b36c03e7cb87e2f445a3313616b7279ba959fca8e72baa926e19"
SCOPE = {
    "apoly/finite_curve_adapter_tournament.py",
    "apoly/finite_curve_adapter_descent_theorem.py",
    "experiments/exp355_finite_curve_adapter_descent_theorem.py",
    "work-339.md",
}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


tournament = tournament_module.self_check()
report = theorem_module.self_check()
checks = 0

for candidate in tournament.candidates:
    expected = sum(criterion.weight for criterion, passed in
                   zip(tournament.criteria, candidate.criterion_passes, strict=True) if passed)
    assert candidate.score == expected
    checks += 1
selected = next(candidate for candidate in tournament.candidates if candidate.selected)
raw = max(tournament.candidates, key=lambda candidate: candidate.score)
assert selected.identifier == "ramification-divisor-spine" and selected.promotion_eligible
assert raw.identifier == "monodromy-groupoid-organizer" and raw.fatal_falsifier
checks += 2

for row in report.euler_rows:
    chi_y = 2 - 2*row.target_genus
    assert row.source_euler == 2 - 2*row.source_genus
    assert row.source_euler == row.degree*chi_y - row.ramification_degree
    assert row.source_euler == row.punctured_local_system_euler + row.branch_stalk_correction
    assert row.source_euler == row.conical_smooth_mass + row.conical_correction
    if row.surface_fox_euler is not None:
        assert row.surface_fox_euler == row.punctured_local_system_euler
    checks += 5

assert all(clause.exact for clause in report.clauses)
assert all(adapter.exact and not adapter.carrier_identity_claimed for adapter in report.adapters)
assert sum(adapter.invertible_claimed for adapter in report.adapters) == 1
assert report.theorem_promoted and not report.independent_review_complete
assert all(attack.rejected for attack in report.attacks)
checks += 4

assert sha("apoly/finite_curve_adapter_tournament.py") == TOURNAMENT_SOURCE
assert sha("apoly/finite_curve_adapter_descent_theorem.py") == THEOREM_SOURCE
changed = set(subprocess.run(("git", "diff", "--name-only", PARENT), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
changed |= set(subprocess.run(("git", "ls-files", "--others", "--exclude-standard"), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
assert changed == SCOPE, changed ^ SCOPE
print(f"Work 339: {checks + len(report.clauses) + len(report.adapters) + len(report.attacks) + 3} passed, 0 failed")
