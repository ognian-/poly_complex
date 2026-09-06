# Prescribed-marginal composition theorem

Status: proved over positive finite rational marginals. Date: 2026-09-06.

Let (W(x,y)) have marginals (a,b), let (V(y,z)) have marginals
(b,c), and assume every (b_y>0).  Their parented joint transport is

\[
 J(x,y,z)=\frac{W(x,y)V(y,z)}{b_y},
\tag{1495.1}
\]

and their composite is (U(x,z)=\sum_yJ(x,y,z)).  Formula (1495.1)
preserves both input transports as marginals, gives (U) marginals (a,c),
and is strictly associative.  For a longer chain the joint weight is the
product of edge transports divided by every repeated interior marginal.

The joint law is the higher cell retaining intermediate receiver history.
Marginal composition is its fold.

The natural selector of Work 1494 is not itself a functor.  With uniform
marginals of sizes (2,3,2), take supports

\[
 G=\{00,01,10,12\},\qquad H=\{00,01,10,21\}.
\]

Both vertex barycenters are positive on every displayed edge.  Their
composite is

\[
 \begin{pmatrix}5/12&1/12\\1/12&5/12\end{pmatrix},
\]

whereas the vertex barycenter of the full composite support is the constant
(1/4) matrix.  Their difference is a nonzero zero-marginal circulation.
We call it the **selector curvature**.  It does not break compositional
semantics; it measures the failure of the chosen canonical section to
preserve composition.

Zero shared masses require restriction to active states or a separately
typed partial relation and are not covered by division in (1495.1).

> **Freeze evidence, not ontology.**
