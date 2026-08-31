# Work 588 — A normalized connecting map beyond scalar bifiltration

Status: complete. Date: 2026-08-31.

The candidate-free extension census contains a unique nonzero nilpotent class
and a unique nontrivial idempotent class.  The property-only rule selects
these two rank-one classes without naming their entries.

Let \(G=(\mathbb Z/9)^2\) and let \(q=3A\).  Both selected modules satisfy

\[
q^2=0,\qquad z=I+q\text{ invertible},
\]

have cokernel

\[
G/qG\cong\mathbb Z/9\oplus\mathbb Z/3,
\]

and have the same complete scalar log-order grid

\[
\begin{pmatrix}2&2\\3&4\end{pmatrix}.
\]

The coefficient filtration carries an additional map.  Since \(qG\subseteq
3G\) and \(q(3G)=0\), division by three defines

\[
\boxed{
\beta_q:G/3G\longrightarrow3G,\qquad
\beta_q([x])=\frac{qx}{3}=A[x].}
\]

An \(R\)-module isomorphism reduces modulo three to a similarity between the
two \(\beta_q\).  The nilpotent class has trace zero and minimal polynomial
\(x^2\); the idempotent class has trace one and minimal polynomial
\(x(x-1)\).  They are not similar, hence the corresponding Laurent modules
are nonisomorphic.

The coefficient sequence

\[
0\longrightarrow3G\longrightarrow G\longrightarrow G/3G\longrightarrow0
\]

is already nonsplit as an abelian-group extension: a split middle group would
have exponent three, whereas \(G\) has exponent nine.  The normalized map
records how deck action crosses its two coefficient layers.

Fold reversal acts nontrivially on this extension data.  Because \(q^2=0\),
it sends \(q\) to \(-q\), hence \(A\) to \(-A\).  The nonzero nilpotent class
is fixed up to similarity, while the trace-one idempotent class is exchanged
with the trace-two semisimple class.  The scalar grid stays fixed even when
the full extension object moves.

Thus transition or connecting-map data is essential outside the split
rectangular category.  No classification of arbitrary extensions and no
quadratic conclusion is claimed yet.

> **Freeze evidence, not ontology.**
