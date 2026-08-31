# Work 509 — the relative fold–relator coherence theorem

Status: complete. Date: 2026-08-31.

## The promoted theorem

**Relative fold–relator coherence theorem (typed dimension-three forest
form).** Let \(K\) be a finite typed 3-complex with:

1. a chosen spanning forest and one root per component;
2. distinct oriented nonforest edges;
3. oriented, based attaching words on its faces;
4. ordered signed face shells with composable whiskers on its 3-cells;
5. a quotient that pushes all of these paths functorially to the roots;
6. for the twisted statement, flat invertible coefficients in the frozen
   left-column/right-Fox convention.

Then forest collapse commutes with the following tower:

\[
\boxed{
\text{path groupoid}
\longrightarrow
\text{based relators}
\longrightarrow
\text{whiskered identities among relators}
\longrightarrow
\text{ordinary/twisted chain shadows}.}
\]

More precisely:

- collapsing the forest is a rooted path-groupoid equivalence;
- each quotient relator sections back to the tree conjugate of its source
  relator;
- expansion of every recorded literal 3-shell commutes with quotient before
  free reduction;
- the ordinary complexes are chain equivalent through degree three;
- after tree-frame normalization, the right-Fox twisted complexes are
  covariantly chain equivalent through degree three, with shell whiskers
  retained in \(d_3\).

The last statement is for the shell-linearized typed chain model fixed in
Works 502 and 505.  It is not an assertion about arbitrary unrecorded
3-cell attaching maps.

## Proof on the minimal carrier

The forest is the single edge \(f:u\to r\).  It genuinely crosses both

\[
R=fxf^{-1}a^{-1}
\]

and the `X` whisker in

\[
R\,A\,(fXf^{-1})^{-1}=1.
\]

Thus this is not the face-disjoint case of Work 497.

The quotient functor sends `f` to the empty path and has the section

\[
s(a)=f^{-1}af,qquad s(t)=t,qquad s(x)=x,qquad s(z)=z.
\]

It sends the four source relators to

\[
a,\qquad x,\qquad xa^{-1},\qquad t^2.
\]

Sectioning each returns its source relator conjugated to the root by the
unique tree path.  At the next dimension, the exact expansion

\[
fxf^{-1}a^{-1}a f x^{-1}f^{-1}
\]

pushes, before reduction, to

\[
xa^{-1}ax^{-1}.
\]

Both freely reduce to the empty word.

The explicit ordinary \(q,i,h\) maps give a special contraction through
\(d_3\).  With a unit local system, normalize `f` to identity, apply the
right-Fox quotient differential, and pull back through the vertex, edge,
face, and cell frames.  In face order `A,X,R,T`,

\[
\boxed{d_3=(I,-F,I,0)^{\mathsf T}.}
\]

Both `-I` and `-F^{-1}` guesses can fail \(d_2d_3=0\).  The fold is
globally gauge-exact and locally load-bearing.

## Representation variety of the intersection

The quotient presentation simplifies as

\[
\pi_1K
\cong
\langle t,z\mid t^2\rangle
\cong
\mathbb Z/2*\mathbb Z.
\]

Therefore, for every group \(\Gamma\),

\[
\boxed{
\operatorname{Flat}_{\Gamma}(K)/\operatorname{Gauge}
\cong
\{(Z,S)\in\Gamma^2:S^2=1\}/\Gamma,}
\]

where \(\Gamma\) acts by simultaneous conjugation.  The raw source also
contains an arbitrary fold transport \(F\), but the independent leaf frame
normalizes it; residual root gauge is exactly simultaneous conjugation.

Exhaustive finite checks give:

| coefficient group | involutions | quotient raw pairs | source raw flat assignments | gauge orbits |
|---|---:|---:|---:|---:|
| \(S_2\) | 2 | 4 | 8 | 4 |
| \(S_3\) | 4 | 24 | 144 | 7 |
| \(S_4\) | 10 | 240 | 5760 | 23 |

Every orbit-size distribution partitions its raw panel exactly.

For an abelian group \(A\), conjugacy disappears:

\[
\operatorname{Hom}(\pi_1K,A)\cong A\times A[2].
\]

For \(A=\mathbb Z/n\), the counts for `n=2,...,6` are

\[
(4,3,8,5,12)=n\gcd(2,n).
\]

For rational units the normal form is

\[
\mathbb Q^\times\times\{+1,-1\}.
\]

For ETP proofs or ordered roots, `t=(01)` and `z=(012)` generate a
nonabelian \(S_3\) realization.

## Consequence for the unified direction

The common object now has five distinct layers:

1. oriented path groupoid and forest presentation;
2. based attaching relators;
3. ordered signed whiskered syzygies;
4. ordinary and coefficient-twisted chain shadows;
5. adapter-specific semantic observers and their forgetful maps.

This makes the lineages interact by theorem rather than analogy:

- the poly complex retains the whole typed tower;
- the fold changes presentation while preserving the transported tower;
- ETP reads invertible paths, supplied proof relations, and supplied
  3-coherence;
- EML and formal action read \(H^1\) characters, while the shell controls
  relation dependencies in \(H^2\);
- factor units and root permutations instantiate different coefficient
  groups on the same presentation;
- valuation, exponentiation, symmetric polynomials, products, and ordinary
  chains are different nonreflecting observers.

The advance over Work 497 is decisive: forest edges may now occur inside
face words and shell whiskers.  They need not be frozen away from the
interesting mathematics; their based data must be transported.

## Boundary of promotion

Nine boundaries remain explicit.  The theorem does not cover fold cycles,
nonunit arrows, untyped deletion, nonflat coefficients, derivative-convention
changes, arbitrary nonliteral 3-cells, adapter identification, observer
reflection, or an unqualified claim that the minimal fixture exhausts the
general format.

~~~text
report  Coh_poly/work509-relative-fold-relator-coherence-theorem/v1
digest  2c18ec34115f4ec87fb326387ffeaaf2afa30a7b86b10e2468ea088ebe66143f
~~~

> **Freeze evidence, not ontology.**
