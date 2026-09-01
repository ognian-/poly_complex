# Work 692 — Gram residuals, rigidity, and dual stresses

Status: complete. Date: 2026-09-01.

This Work identifies the exact bridge from metric defects to realization
constraints.  For a centered point configuration (P), let

\[
G=PP^{\mathsf T}.
\]

Every complete squared edge length is a linear image of (G):

\[
d_{ij}^2=G_{ii}+G_{jj}-2G_{ij}.
\tag{692.1}

Hence a Gram residual (Delta G) induces the exact edge residual

\[
\delta d_{ij}^2
=\Delta G_{ii}+\Delta G_{jj}-2\Delta G_{ij}.
\tag{692.2}

Conversely, the complete squared-distance matrix (D) reconstructs the
centered Gram by double centering:

\[
\boxed{G=-\tfrac12 HDH,qquad H=I-\tfrac1n\mathbf1\mathbf1^{\mathsf T}.}
\tag{692.3}

The executable exact panel is
[`apoly/gram_rigidity_residual.py`](apoly/gram_rigidity_residual.py),
archived in
[`evidence/gram-rigidity-residual-v1.json`](evidence/gram-rigidity-residual-v1.json).

## Partial edges and rigidity

For a declared edge set (E), the rigidity matrix (R_E(P)) is the
linearization of half the squared-edge map.  An infinitesimal displacement
(u) produces

\[
\delta\ell=2R_E(P)u.
\]

A self-stress

\[
\omega\in\ker R_E(P)^{\mathsf T}
\]

therefore annihilates every first-order realizable edge residual:

\[
\boxed{\omega^{\mathsf T}\delta\ell=0.}
\tag{692.4}

This supplies a dual external checker.  If a proposed residual has nonzero
pairing with an equilibrium stress, it is not tangent to the realization
space at that configuration.

The exact controls distinguish three regimes in the plane:

| framework | rigidity rank | non-rigid flexes modulo motions | stresses |
|---|---:|---:|---:|
| triangle (K_3) | 3 | 0 | 0 |
| square cycle (C_4) | 4 | 1 | 0 |
| generic (K_4) | 5 | 0 | 1 |

The square and an exact rational rhombus have the same four unit cycle-edge
lengths but different diagonals.  This is the finite realization collision
anticipated in Work 690.  For the (K_4), the unique stress is reconstructed,
its stress matrix kills both constants and coordinate columns, and it
annihilates a generated realizable residual while detecting a hostile one.

Equation (692.4) remains an infinitesimal obstruction.  Zero pairing is not a
finite realization theorem, and a failed nonlinear solver is not an
infeasibility certificate.  The near-Johnson Work must combine stresses with
exact polynomial, interval, or convexity evidence.

## Factorization consequences

Two distinct coordinate factors related by a right orthogonal action have
the same Gram.  Thus (G=PP^{\mathsf T}) remembers a Euclidean realization
orbit but not a marked factor.  Over integral coordinates it is even less of
an orbit classifier, as Theory 47 already showed.

A metric product has the block form

\[
G_{A\times B}=G_A\oplus G_B.
\]

Off-diagonal blocks are therefore a typed **product-coupling residual**.  The
panel contains a rank-two cross-coupling control.  This metric factorization
is deliberately kept distinct from:

- coordinate Gram factorization;
- polynomial factorization into primes; and
- canonical-form residue factorization.

The common word “factorization” does not supply an identification; later
Works must build adapters.

## Reproduction

```bash
python apoly/gram_rigidity_residual.py
```

Frozen report digest:

```text
a469b671644c874c13e7a8159b53e7965c62a244060138b0596c18a2bf144f0e
```
