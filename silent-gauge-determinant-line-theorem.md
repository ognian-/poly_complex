# Silent-gauge quotient and determinant-line theorem

Status: proved over fields and on fixed graph-support strata. Date: 2026-09-05.

Let \(H=\ker A\cap\ker B^T\). Since \(H\) lies in the radical of both the
interior form and the boundary coupling, they descend to \(X/H\). Any
complement \(C\subset X\) gives matrices

\[
\bar A=CAC^T,
\qquad \bar B=CB,
\tag{1}
\]

whose boundary relation is exactly the original relation and whose silent
gauge is zero. Therefore the bordered-minor packet of
\((\bar A,\bar B,D)\) is nonzero and spans the intrinsic boundary Plücker
line.

Different complements give the same quotient. Changing a quotient frame by
\(T\) changes every raw bordered coordinate by \(\det(T)^2\). The scalar
packet is consequently a coordinate of a determinant line; its projective
relation point is frame independent.

More precisely, if \(S\) is the witness space, projection gives the exact
sequence

\[
0\longrightarrow H\longrightarrow S
\longrightarrow\mathcal R(L)\longrightarrow0
\tag{2}
\]

and hence the canonical line isomorphism

\[
\det S\cong\det H\otimes\det\mathcal R(L).
\tag{3}
\]

Forgetting \(\det H\) explains why top exterior projection returns the zero
vector at the raw base locus.

## Floating graph factor

On a fixed nonnegative graph-support stratum, every boundaryless connected
component contributes its spanning-tree polynomial \(\tau_F\). Auxiliary
rooting of one vertex in each such component gives

\[
\Omega^{\rm vacuum}
=\left(\prod_F\tau_F\right)\Omega^{\rm touching}.
\tag{4}
\]

For a boundary edge of weight \(3\) and a disjoint floating edge of weight
\(5\), the ordinary rooted packet is zero, the boundary relation is unchanged,
and the vacuum-completed packet is

\[
5[\,1,3\,].
\tag{5}
\]

If the floating weight specializes to zero, the component itself splits and
the quotient dimension changes. Dividing (5) by \(5\) before specialization
returns \([1,3]\), while specializing the uncompleted packet returns zero.
This is a support/Fitting-stratum boundary, not a globally flat
normalization.

The quotient theorem is intrinsic over fields. Over rings, the quotient and
determinant sequence require projective/direct-summand guards; those are not
silently inferred.

> **Freeze evidence, not ontology.**
