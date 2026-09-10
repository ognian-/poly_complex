# Singular Two-Parameter Loss-Observer Theorem

Status: proved for a nodal lci base and a square-zero non-lci base. Date:
2026-09-10.

Let an occurrence fold lose \(d\) copies of the residue-field coefficient.
The kernel is \(k^d\), but different singular observers retain radically
different parts of \(d\).

## The nodal base

Take

\[
 R_{\mathrm{node}}=k[x,y]/(xy),\qquad \mathfrak m=(x,y).
\]

Its two axes meet at the singular origin, and every mixed positive monomial
vanishes.

Then

\[
 \operatorname{Fitt}_0(k^d)=\mathfrak m^d=(x^d,y^d),\qquad
 \ell(R/\mathfrak m^d)=2d-1\quad(d\ge1).              \tag{SL.1}
\]

Thus ordinary Fitting remains faithful to the occurrence multiplicity here.
The residue field is nevertheless nonperfect over \(R\). Its minimal
resolution is

\[
\cdots\xrightarrow{\mathrm{diag}(x,y)}R^2
\xrightarrow{\mathrm{diag}(y,x)}R^2
\xrightarrow{(x\ y)}R\longrightarrow k,              \tag{SL.2}
\]

with the two diagonal maps alternating. Hence

\[
\beta_0(k^d)=d,\qquad \beta_i(k^d)=2d\ (i\ge1),\qquad
P_{k^d}^R(t)=d\frac{1+t}{1-t}.                        \tag{SL.3}
\]

The node is a hypersurface lci. At the origin its cotangent fibre is the
two-term complex

\[
[\,k\xrightarrow{0}k^2\,],
\]

with \(H_1=k\), \(H_0=k^2\); \(d\) copies give dimensions \((d,2d)\).
Its graded determinant is a line together with virtual rank \(d\) and
amplitude \([0,1]\). The ungraded line alone is one-dimensional for every
\(d\) and forgets multiplicity.

## The square-zero plane

Take

\[
 R_{\square}=k[x,y]/(x,y)^2,\qquad \mathfrak m^2=0.
\]

Now

\[
\operatorname{Fitt}_0(k)=\mathfrak m,\qquad
\operatorname{Fitt}_0(k^d)=0\quad(d\ge2).             \tag{SL.4}
\]

Every higher syzygy is semisimple:
\(\Omega^i(k^d)\cong k^{d2^i}\). Therefore

\[
\beta_i(k^d)=d2^i,\qquad P_{k^d}^{R_\square}(t)
=\frac{d}{1-2t}.                                      \tag{SL.5}
\]

The presentation has three quadratic relations and zero Jacobian at the
origin, so the cotangent fibre begins with
\(D_0\cong k^2\), \(D_1\cong k^3\). Because the ideal
\((x^2,xy,y^2)\) is not a regular sequence, the cotangent complex is not
perfect and has a higher André--Quillen tail. There is no intrinsic
determinant line without choosing a perfect truncation; such a choice and its
residual must be retained.

## Consequence

A degreewise “derived Fitting” list made only from ordinary Fitting ideals of
syzygies still collapses: on the node the positive syzygies already have zero
zeroth Fitting ideal, and on the square-zero base all exponents at least two
vanish. The robust packet is therefore

\[
\boxed{\text{ordinary Fitting ideal}
+\text{ graded determinant when perfect}
+\text{ cotangent amplitude/homology}
+\text{ full Tor series}.}                            \tag{SL.6}
\]

No one component is promoted as a universal scalar invariant. The packet is
stable under direct sums by multiplying Fitting ideals and determinant lines
while adding virtual ranks, cotangent multiplicities, and Betti numbers.

> **Freeze evidence, not ontology.**
