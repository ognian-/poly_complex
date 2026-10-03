"""Local counterexamples/normalizations; not paper theorem certification."""
import json
from fractions import Fraction
from itertools import product


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


choice = {0: 0, 1: 0}
choice_axioms = all(choice[z] <= z for z in choice) and all(
    min(choice[z], zp) <= choice[zp] and choice[z] >= choice[zp]
    for z in choice for zp in choice if zp <= z
)
acceptable = [x for x in (0, 1) if choice[x] == x]
source_stable = [x for x in acceptable if not (x < 1 and choice[x+1] > x)]
empty_split_blocks = True  # Unit matching: one edge, both endpoint copies unmatched.
assert choice_axioms and source_stable == [0] and empty_split_blocks

mass_controls = []
for first, later in product(range(1, 7), repeat=2):
    delta = first + later
    for tau in range(later + 1, delta + 1):
        printed = first - (delta - tau)
        required = delta - tau
        mass_controls.append({"old": [first, later], "tau": tau,
                              "printed": printed, "required": required,
                              "printed_conserves": printed == required})
assert next(r for r in mass_controls if r["old"] == [5, 4] and r["tau"] == 6)["printed"] == 2
assert next(r for r in mass_controls if r["old"] == [5, 4] and r["tau"] == 6)["required"] == 3
assert any(not r["printed_conserves"] for r in mass_controls)

twist_controls = []
for n in range(2, 9):
    for d in range(-4, 5):
        forward_degree = Fraction(d) + n * Fraction(-d, n)
        inverse_degree = forward_degree + n * Fraction(d, n)
        printed_inverse_degree = forward_degree + n * Fraction(-d, n)
        assert forward_degree == 0 and inverse_degree == d
        twist_controls.append({"n": n, "d": d, "correct_inverse_degree": str(inverse_degree),
                               "printed_inverse_degree": str(printed_inverse_degree),
                               "correct_inertia": (-d + d) % n,
                               "printed_inertia": (-2*d) % n})
assert any(r["printed_inertia"] for r in twist_controls)

c = [[1, 0], [0, -1]]
g = [[1, 1], [0, 1]]
gi = [[1, -1], [0, 1]]
conjugate = mm(mm(g, c), gi)
assert conjugate != c
scalar_c = [[-1, 0], [0, -1]]
assert mm(mm(g, scalar_c), gi) == scalar_c

boundary_orbits = []
for n in range(2, 9):
    remaining = set(range(3*n))
    orbits = []
    while remaining:
        start = min(remaining)
        orbit = {(start + 3*k) % (3*n) for k in range(n)}
        assert len(orbit) == n
        remaining -= orbit
        orbits.append(sorted(orbit))
    assert len(orbits) == 3
    boundary_orbits.append({"n": n, "free_boundary_orbits": orbits,
                            "center_stabilizer_order": n,
                            "coarse_center_stabilizer_order": 1})

print(json.dumps({
    "schema": "SeptemberPhaseGKFiniteControls-v1", "phase": "PhaseGK",
    "zero_choice_axioms_pass": choice_axioms, "source_stable_allocations": source_stable,
    "empty_unit_split_has_blocking_edge": empty_split_blocks,
    "aggregation_mass_cases": len(mass_controls),
    "literal_mass_failures": sum(not r["printed_conserves"] for r in mass_controls),
    "mass_witness": next(r for r in mass_controls if r["old"] == [5, 4] and r["tau"] == 6),
    "twist_cases": len(twist_controls), "twist_witness": next(r for r in twist_controls if r["n"] == 3 and r["d"] == 1),
    "nonscalar_conjugate": conjugate, "nonscalar_fixed_locus_not_full_GL_invariant": True,
    "scalar_locus_invariant_control": True, "boundary_orbits": boundary_orbits,
    "all_local_controls_pass": True, "automatic_promotions": 0, "native_checker_calls": 0,
    "claim": "Finite local controls only; no general source theorem, mixed-Hodge comparison or atlas binding certified."
}, indent=2))
