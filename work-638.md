# Work 638 — Typed adapters and reflective r7

Reflective r7 can now express the secondary-fibre campaign's proved routes
without identifying their endpoints:

~~~text
subjects                         16
constructors                     18
externally discharged            15
candidate-only                    3
promoted routes                  13
typed search routes              72
candidate-containing routes      27
hostile mutations rejected       33 / 33
~~~

It extends reflective r6.  Every constructor states its source and target
types, preconditions, postconditions, preserved data, forgotten data, status,
and checker obligation.

## The proved adapter layer

The derived-incidence relation is represented by three source adapters and a
typed homology constructor:

\[
\begin{aligned}
X_A&\longrightarrow
[\operatorname{Hom}(C_3,K)\to\operatorname{Hom}(H_3,K)]
\longrightarrow Q_A^{\mathrm{pinch}},\\
\mathrm{ETP}&\longrightarrow[C_3\to C_2\to C_1]
\longrightarrow H_2,\\
\mathrm{EML}_{\mathrm{jet}}&\longrightarrow[P_{\le4}\to J^r]
\longrightarrow\ker j^r.
\end{aligned}
\]

The common target `derived-complex` retains degree, variance, and coefficient
ring.  The next adapter takes the declared homology; it does not erase those
types.  A comparison cell records that the direct (X_A) cell-pinch quotient
and its derived Ext route agree.

Other discharged routes include:

- EML objects to logarithm deck torsors and independently to branch-invariant
  outer semantics;
- residual torsors with supplied affine actions to action groupoids;
- CRT orientation data directly to its sign-descent groupoid;
- integral realizations separately to real Gram geometry, Fitting data, and
  the integral orthogonal action groupoid;
- finite abelian torsors with supplied weights to Fourier sectors or
  fibrewise pushforwards;
- orbit-constant observers to their unique coarse factorization.

Six comparison cells retain the nonidentities that matter: direct versus
derived (X_A), the derived triad, EML branch/jet orthogonality,
metric/arithmetic nonreflection, CRT/Gram inertia, and Fourier trivial sector
versus fibrewise summation.

## The reflective search space

The literal substrate is the 11,119-record Work 636 census.  Reflective search
enumerates every type-correct constructor path of length at most four without
reusing an edge.  It can make a path visible and show:

- which interfaces compose;
- what each step preserves and forgets;
- which obligations are already externally discharged;
- where a candidate edge enters;
- which independent checker would be required to ingest it.

The homological sieve may reject a proposed path for incompatible degrees,
(d^2\ne0), wrong ranks, wrong kernels, or failure under a certified subgroup.
It cannot prove topological invariance, analytic naturality, or algebraicity.
Search output therefore remains heuristic visibility, never promotion
authority.

## Three distinct live candidate routes

### Full (X_A) secondary observer

The candidate edge starts at (Q_A^{\mathrm{pinch}}), not at a raw lift
coordinate.  Its external checker must construct the remaining
self-equivalence action, prove invariance, and exhibit an actually nonconstant
topological (X_A) pair.

### Natural nonconstant fibre weight

The checker must derive the weight from the source mathematics, prove its
gauge/origin descent, and exhibit nonconstancy.  A diagnostic binary weight
chosen merely to light up a Fourier sector is insufficient.

### Algebraic ramification divisor

The checker must construct an algebraic moduli map or stack and prove that
local inertia multiplicities define the asserted divisor.  Stabilizer strata
alone do not discharge it.

All three edges are `candidate-only`, carry open obligations, have no
certificate, and occur in no promoted path.  They remain discoverable rather
than frozen as dead ends.

The reflective archive is generated and mutation-tested by
[`apoly/secondary_fibre_adapters_r7.py`](apoly/secondary_fibre_adapters_r7.py),
with evidence in
[`evidence/secondary-fibre-adapters-r7.json`](evidence/secondary-fibre-adapters-r7.json).

> **Freeze evidence, not ontology.**

