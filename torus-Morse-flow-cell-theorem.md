# Two-torus Morse flow-cell theorem

Status: finite product-Morse model proved; no Floer realization claimed.
Date: 2026-09-05.

For $f(x,y)=\cos x+\cos y$ with the product metric, the four critical points
have indices $2,1,1,0$.  Each adjacent pair in one circle factor has two
oriented gradient trajectories with opposite signs.  Hence the Morse complex
is

\[
0\longrightarrow\mathbb Z
\xrightarrow{0}\mathbb Z^2
\xrightarrow{0}\mathbb Z\longrightarrow0,
\tag{1}
\]

and has the torus Betti numbers $(1,2,1)$.

The richer carrier retains four components of the unparametrized
index-difference-two moduli space.  Each compactifies to an interval.  Its two
endpoints are the two possible orders in which the $x$ and $y$ transitions
occur, so

\[
\partial\overline{\mathcal M}(M,m)
=\mathcal M(M,X)\times\mathcal M(X,m)
\;\sqcup\;
\mathcal M(M,Y)\times\mathcal M(Y,m)
\tag{2}
\]

with the product orientation signs.  All eight broken products occur exactly
once.

This gives a literal relative object-per-dimension rule: index difference
$r$ is attachment rank $r$, while its unparametrized moduli cell has geometric
dimension $r-1$.  The boundary of a higher cell stores composition.

Removing one compactification endpoint leaves the Morse differential and
$d^2=0$ unchanged, but violates (2) and even gives a one-point boundary for
one interval.  Thus a chain complex cannot reconstruct the flow category.
Analytic transversality, Floer compactness, bubbling, framings, and a framed
spectrum remain outside this finite model.

> **Freeze evidence, not ontology.**
