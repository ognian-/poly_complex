# Work 491 — shared higher-incidence carrier

Status: complete. Date: 2026-08-31.

## Outcome

The campaign's common carrier is now frozen as
`evidence/higher-incidence-carrier-v1.json`.  It has

~~~text
7 vertices,
9 oriented edges,
3 based attaching words,
2 graph components,
4 one-skeleton cycles,
2 sequential forest-fold stages.
~~~

Five whisker edges give the exact nested quotient

\[
7\ \text{presentations}
\longrightarrow3\ \text{choice classes}
\longrightarrow2\ \text{history roots}.
\]

The main root also carries four loop edges `k,x,y,t`.  The three literal
faces attach along

\[
k,\qquad[x,y]=xyx^{-1}y^{-1},\qquad t^2.
\]

No face traverses a fold edge, and the side component remains an independent
release root.

## Ordinary topology

Choosing the five fold edges as a maximal forest collapses only whiskers and
leaves the presentation

\[
\langle k,x,y,t\mid k,[x,y],t^2\rangle.
\]

Eliminating `k` and separating the independent relators gives

\[
\pi_1\cong
\langle x,y\mid[x,y]\rangle*
\langle t\mid t^2\rangle
\cong\mathbb Z^2*\mathbb Z/2.
\]

The exact cellular matrices have ranks

\[
\operatorname{rank}\partial_1=5,
\qquad
\operatorname{rank}\partial_2=2,
\qquad
\partial_1\partial_2=0.
\]

The integral invariants are

\[
H_0\cong\mathbb Z^2,
\qquad
H_1\cong\mathbb Z^2\oplus\mathbb Z/2,
\qquad
H_2\cong\mathbb Z.
\]

Thus the rational Betti profile `(H2,H1,H0)` is `(1,2,2)`.  Both cellular
Euler calculations give `1`.

## Why the attaching word matters

The commutator face has a four-step nonempty attaching word, but its ordinary
abelian cellular boundary is zero.  An archive containing only the boundary
matrix would make it indistinguishable from a constant attachment at this
level, even though it forces `x` and `y` holonomies to commute.

This is the first earned gain from the higher-incidence format:

\[
\boxed{\text{attaching-word incidence is strictly stronger than }\partial_2.}
\]

The object-per-dimension interpretation is literal on this carrier:
vertices host presentations, edges host folds and transports, and faces host
relations.  No 3-cell coherence is supplied.

~~~text
report  Coh_poly/work491-higher-incidence-carrier/v1
digest  0731c2f4f5d676f72dd43394c06a533a3e87c54a404d1bb4dece1e455b23d947
archive b60684b6db8ca808f489d0107465067a50befb63da9773f9fa1ed115939d7f21
~~~

> **Freeze evidence, not ontology.**
