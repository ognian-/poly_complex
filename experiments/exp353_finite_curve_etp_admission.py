#!/usr/bin/env python3
"""Independent matrix, characteristic-factor, admission, and scope checks."""
from pathlib import Path
import hashlib
import subprocess
import sys

from sage.all import PolynomialRing, ZZ, matrix


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from apoly import finite_curve_etp_admission as module
from apoly import surface_hurwitz_fox as surface


PARENT = "3b2a4b7"
SOURCE = "1c28f81b5af9869d801e7910da53f90187ab7f7af325ffd1da154fb8fe41db39"
SCOPE = {"apoly/finite_curve_etp_admission.py", "experiments/exp353_finite_curve_etp_admission.py", "work-337.md"}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


report = module.self_check()
panels = surface.build_panels()
checks = 0

for panel in panels:
    d1 = matrix(ZZ, panel.d1)
    d2 = matrix(ZZ, panel.d2)
    relation = matrix(ZZ, panel.relation_matrix)
    assert d1 * d2 == relation - matrix.identity(ZZ, panel.degree)
    checks += 1

R = PolynomialRing(ZZ, "z"); z = R.gen()
for trace in report.spectrum_traces:
    panel = next(item for item in panels if item.name == trace.fixture)
    index = panel.generator_labels.index(trace.generator)
    permutation = panel.generator_permutations[index]
    P = matrix(ZZ, panel.degree, panel.degree)
    for source_index, target_index in enumerate(permutation):
        P[target_index, source_index] = 1
    expected = R(P.charpoly())
    factored = R.one()
    for length in trace.cycle_lengths:
        factored *= z**length - 1
    assert expected == factored
    assert tuple(expected[i] for i in range(expected.degree() + 1)) == trace.determinant_coefficients
    checks += 1

assert report.exact_plain_certificate_count == 27
assert report.exact_signature_match_count == report.etp_cells_admitted == 0
assert {item.refines for item in report.missing_interfaces} == {
    "missing/hurwitz-fox-relator-proof-cell/v1",
    "missing/branch-cycle-spectrum-proof-cell/v1",
}
assert all(attack.rejected for attack in report.attacks)
checks += 4

assert sha("apoly/finite_curve_etp_admission.py") == SOURCE
changed = set(subprocess.run(("git", "diff", "--name-only", PARENT), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
changed |= set(subprocess.run(("git", "ls-files", "--others", "--exclude-standard"), cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.split())
assert changed == SCOPE, changed ^ SCOPE
print(f"Work 337: {checks + report.checks + len(report.attacks) + 2} passed, 0 failed")
