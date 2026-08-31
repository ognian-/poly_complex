# Work 596 — Bifiltered quadratic-realization synthesis

Status: complete. Date: 2026-08-31.

Theory, Ledger, and Atlas 41 publish the campaign's exact-quadratic ladder.

The split rectangular sector now has a complete two-dimensional observer:

\[
h_M(b,k)=\sum_{a,m}c(a,m)\min(a,b)\min(m,k),
\]

and two-dimensional Möbius inversion recovers every block multiplicity. The
candidate-free search found a pair whose separate marginals agree, whose
first mixed separator is \((2,3)\), and whose quotients recollide one step
later. The construction generalizes to arbitrarily delayed windows.

The nonsplit sector gives the exact boundary. On
\((\mathbb Z/9)^2,q=3A\), scalar grids see only \(\operatorname{rank}A\),
whereas the normalized connecting map sees the similarity class of \(A\).
The selected nilpotent and idempotent actions remain distinct after odd
quadratic transport even when characteristic three erases their traces. At
two, the \(\mathbb Z/8\)-directions of \(\Gamma((\mathbb Z/4)^2)\) amplify
the distinction into a scalar window.

The decisive advance is realization. The exact matrices

\[
P_A=[p^2I\mid qI-pA],
\qquad
S_A=[-(qI-pA);p^2I]
\]

produce a finite twelve-cell CW complex with

\[
H_4(\widetilde X)=H_3(\widetilde X)=0,qquad
\pi_2(X_A)=M_A,qquad
\pi_3(X_A)=\Gamma(M_A).
\]

The quadratic separator is therefore an actual deck-equivariant homotopy
separator. Ten lineage adapters organize this as a presentation,
factorization, extension, quadratic, and topological ladder. Reflective r4
records the algebraic and realized routes with separately authenticated
constructor obligations.

All 17 theorem parts survive 108 attacks. A standard-library-only clean room
independently passes 61 checks. The publication set is:

- `theory-41.md`;
- `theorem-ledger-41.json`;
- `bifiltered-quadratic-realization-atlas.md`;
- additive sections in `typed-complex.md` and `operation-fold-geometry.md`;
- `apoly/bifiltered_quadratic_realization_capstone.py`.

The rank-\(d\), composite-modulus \(4d+4\)-cell pattern is retained as the
preferred constructive reopening, not silently promoted. Regularity,
complete Postnikov data, nonlinear EML transport, arbitrary nonsplit
classification, common ontology, and self-certification remain open.

> **Freeze evidence, not ontology.**
