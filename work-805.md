# Work 805 — Exact phase moduli separate potentials from holonomy

Status: complete. Date: 2026-09-02.

[apoly/exact_phase_moduli.py](apoly/exact_phase_moduli.py) equips the fresh
relation core with finite cyclotomic line systems, exact face coherence, and
spanning-tree gauge fixing. Canonical evidence is in
[evidence/exact-phase-moduli-v1.json](evidence/exact-phase-moduli-v1.json).

## The four known faces remove four phase freedoms

The graph has a seven-edge spanning tree and five chord coordinates. The four
coherence faces impose four independent holonomy equations. After tree gauge,
exact `mu_N` systems therefore have exactly `N` classes for each tested order
`N=2,3,4,5`: one free holonomy coordinate survives.

Every `mu_4` class gives an exact twisted boundary. The trivial class recovers
Betti vector `(1,1,0)`, while its three nontrivial classes have `(0,0,0)`.
Support and incidence magnitudes are unchanged, so the jump is information
that the rank-gap spectrum cannot contain.

## Euler rank phase is the decisive null control

The rank-derived phase gauge-fixes to the identity on every edge. It changes
coordinates but not topology. In contrast, the surviving chord phase cannot
be removed and changes twisted homology. The clean organizing distinction is

\[
\boxed{\text{rank gives a potential; the unfilled loop gives holonomy}.}
\]

This `U(1)` lens remains abelian and does not replace Theory 53's nonabelian
or permutation holonomy tests.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import exact_phase_moduli as m; print(m.self_check())'
```

Archive SHA-256:
`cac9741f8ce22918b85b0f3493e13003b122929c5588ece7c4e0b8f5fcfbd10b`.
Report digest:
`627713839f08bd15ec418ede76bfa1ff136c89895bfc09b416089c524a15e986`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
