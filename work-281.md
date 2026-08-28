# Work 281 — Topology of a Constraint Solution Carrier

Status: complete.

Date: 2026-08-28.

## 1. Pointwise semantics misses a global distinction

Restrict `y^2=x` to `C*`.  At the basepoint `x=1`, both the genuine root
cover and a trivial two-sheet control have fiber `{-1,+1}` and the same local
sheet slopes `{-1/2,+1/2}`.  Nevertheless, one circuit of the base exchanges
the root sheets while the trivial cover fixes them.

A cellular model makes the difference exact.  The connected root cover has

\[
d_1=\begin{pmatrix}-1&1\\1&-1\end{pmatrix},
\qquad (\operatorname{rank}H_0,\operatorname{rank}H_1)=(1,1).
\]

The trivial double cover has zero `d1` and ranks `(2,2)`.  Both forget to the
same one-loop base by chain maps.  Scalar fibers and local derivatives do not
reflect connectedness, monodromy, or homology.

## 2. Six carrier readings meet

- The equation gives the hypersurface and projection.
- The conormal form `-dx+2y dy` detects vertical ramification at `y=0`.
- Local factorization gives `(y-r)(y+r)` after choosing a root.
- The EML macro `exp((1/2)Log x)` supplies one local section and jet.
- Cellular topology records the sheet permutation and lifted path boundary.
- HDAG/fold history records which lifted occurrence/path changes sheet.

Going once around zero adds `2*pi*i` to `Log`, multiplying the EML root macro
by `exp(pi*i)=-1`; two turns return the sheet.  The discriminant `4x` and
vertical derivative both vanish at the excluded branch point.

## 3. New consequence

A system of equations should not be assigned only a scalar or a set of
solutions.  Relative to boundary parameters it may carry a stratified family,
cover, monodromy action, and solution-space chain complex.  These are retained
by different typed views and lost by different forgetful maps.

```text
report identifier  Coh_poly/work281-root-solution-topology-atlas/v1
report digest      029cf7b14ea0f155032ba7cf2a3cc3e8a61a9ebe460f5d3849533e1e67aa17c4
source sha256      af53988f4f73b44795e6276800647550b52e9419c447e300864e9a9c67a26482
```

> **Freeze evidence, not ontology.**
