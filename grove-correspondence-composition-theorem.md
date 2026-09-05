# Grove-correspondence composition and diffusion theorem

Status: proved for finite rational unit-bimarginal correspondences.
Date: 2026-09-05.

View a natural local grove correspondence as a nonnegative rational matrix
(W:L\rightsquigarrow R) whose row and column sums are one.  If
(V:R\rightsquigarrow S), composition is ordinary matrix multiplication.
Consequently every finite chain is strictly parenthesization independent:

\[
 (WV)T=W(VT).
\tag{1}
\]

The path-level joint weight

\[
 J(\ell,r,s)=W(\ell,r)V(r,s)
\tag{2}
\]

has unit pushforward to each endpoint, has (W,V) as adjacent marginals,
and (WV) as its endpoint marginal.  It retains the intermediate state even
when the endpoint matrix forgets it.  Thus correspondence composition gives
a strict higher filler without erasing Work2 parent history.

There is an intrinsic loss observer.  Returning from (L) through (R)
gives (P=WW^T), and

\[
 \mathcal D_W=I-WW^T\succeq0.
\tag{3}
\]

Indeed, Jensen's inequality applied to each column of (W), followed by its
row-sum identity, shows (|W^Tx|^2\leq|x|^2).  The constant vector lies
in the kernel of (mathcal D_W).  If (W) is a permutation matrix then the
residual vanishes.  For the perfect-matching barycenter, a unique matching
gives exactly this lossless case; multiple local resolutions can create a
positive history-diffusion direction.

On the 355 native grove fibres, 220 correspondences are lossless permutation
matrices and 135 have nonzero diffusion.  The residual ranks range from one
through five and never exceed (|L|-1).  This PSD matrix is not the Fisher
residual of a parameterized family until a score map is supplied; it is the
quadratic contraction of finite correspondence histories.

> **Freeze evidence, not ontology.**
