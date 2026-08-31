# Work 505 — twisted relative three-chain

Status: complete. Date: 2026-08-31.

## Convention and construction

Fibers are columns with left edge transport.  First gauge the fold
transport \(F:u\to r\) to identity using the leaf frame \(F^{-1}\).  The
root quotient then uses the frozen right Fox rule

\[
D_g^R(uv)=D_g^R(u)v+D_g^R(v),
\qquad
r-I=\sum_g(g-I)D_g^R(r).
\]

Finally pull the quotient complex back through the vertex, edge, face, and
3-cell frames.  This keeps the earlier right-Fox convention while making
the multi-vertex groupoid transport explicit.

This construction follows the classical role of Fox derivatives in the
cellular chain complex of a presentation, and the Whitehead–Fox
linearization of identities among relations; see [Fox's original
paper](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/fox1.pdf) and
[Brown–Salleh's free crossed-resolution treatment](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/3EB28E848795671604EBC93440DEA09F/S1461157000000061a.pdf/free_crossed_resolutions_of_groups_and_presentations_of_modules_of_identities_among_relations.pdf).

## Whisker-weighted three-boundary

In quotient face order `A,X,R,T`, the shell is

\[
d_3'=(I,-I,I,0)^{\mathsf T}.
\]

In the source, `A` and `R` are based at the leaf, `X` and `T` at the root,
and the 3-cell at the leaf.  Pullback gives

\[
\boxed{
d_3=(I,-F,I,0)^{\mathsf T}.}
\]

The negative `X` term carries the forward transport along its shell whisker.
It is not the ordinary coefficient `-I`, and it is not the inverse-whisker
guess `-F^-1`.

For the nontrivial shear

\[
F=\begin{pmatrix}1&1\\0&1\end{pmatrix},
\]

both wrong choices give nonzero \(d_2d_3\), although every attaching face
still has identity holonomy.  Face flatness and 3-cell coherence are thus
independent chain conditions.

## Exact twisted panels

Five flat panels satisfy both

\[
d_1d_2=0,
\qquad d_2d_3=0
\]

before and after collapse.

| quotient representation | `(H3,H2,H1,H0)` |
|---|---:|
| trivial rank one | `(0,0,1,1)` |
| free `z=2` | `(0,0,0,0)` |
| torsion sign `t=-1` | `(0,1,1,0)` |
| mixed scalar `z=2,t=-1` | `(0,1,1,0)` |
| rank-two `z=diag(2,1), t=swap` | `(0,1,1,0)` |

Every source profile equals its quotient profile.  A sixth panel violates
the `X` and `R` faces; it has nonzero \(d_1d_2\) and receives no homology.

The sign and swap panels retain a twisted \(H_2\) class from the `t²`
sector even though the explicit coherence cell kills the `A,X,R` relation
dependency.  The two higher structures coexist without being conflated.

## Relative covariance

Transport-weighted maps \(q_i\) satisfy

\[
q_{i-1}d_i=d_i'q_i,
\qquad i=1,2,3.
\]

Their inclusions retract in every degree.  The twisted tree homotopy gives
the special contraction identities in degrees zero and one, while degrees
two and three retract exactly.

Two noncommuting choices of the raw fold frame yield source complexes
related by exact block changes of basis in all three differentials.  Both
collapse to the same root quotient.  Gauge choice changes presentation
matrices, not the relative twisted object.

The result is a genuine four-term local-system theorem: the fold whisker is
visible in \(d_3\), the quotient removes it covariantly, and twisted homology
is preserved.

~~~text
report  Coh_poly/work505-twisted-relative-three-chain/v1
digest  c6025430841a092e6a0f059a27bfbcdc0cc439b031fa0a8bbcf7f17d4bf82f45
~~~

> **Freeze evidence, not ontology.**
