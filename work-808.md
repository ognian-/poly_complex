# Work 808 — Fourier and Hodge lenses see complementary geometry

Status: complete. Date: 2026-09-02.

[apoly/Fourier_Hodge_visibility.py](apoly/Fourier_Hodge_visibility.py)
adds two explicitly heuristic observer packets to the exact relation core.
Canonical evidence is in
[evidence/Fourier-Hodge-visibility-v1.json](evidence/Fourier-Hodge-visibility-v1.json).

## Fourier exactly resolves the finite gap distribution

The forty weighted incidences occupy twenty-two atoms on the `1/20` gap
lattice. A 128-sample discrete characteristic packet reconstructs the entire
histogram without aliasing. Its mean, variance, parity, and imaginary-gap
energy are therefore cheap projections of a recoverable finite object, not
new homology groups.

Positive rank rescaling changes this packet while leaving the boundary and
homology fixed. The observer is geometric and gauge-calibrated, not
topological.

## Hodge moments first detect the surviving loop at order four

For the four exact `mu_4` holonomies, the first three trace moments of the
magnetic vertex Laplacian collide. The fourth moment separates them. This is
exactly the length of the shortest surviving core cycle in the fixture.
Conjugate quarter-turn characters remain isospectral, while the half-turn and
trivial characters separate.

This is strong bounded evidence for a useful search heuristic:

\[
\text{higher Hodge moments expose closed transported walks at matching scale}.
\]

It is not yet promoted as a global theorem. A `mu_1000` circle also supplies
the necessary warning: its nontrivial character has a very small positive
eigenvalue but no exact harmonic class. Near-zero remains visibility, never
proof.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import Fourier_Hodge_visibility as m; print(m.self_check())'
```

Archive SHA-256:
`a160b97be6ea7dbab4e57c016df60947bced8d627a7e57c71ab543e68817f276`.
Report digest:
`207f6175d6de02e73426a5d0958c29363ccabf213cf3c554bfe4773b97d427ea`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
