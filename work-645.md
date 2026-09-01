# Work 645 — The (X_A) affine envelope and relative observers

The remaining rank-one action has been sharpened to its exact algebraic
boundary.  For

\[
Q_{N,a}^{\mathrm{pinch}}
\cong\mathbb Z/(N\gcd(N,a)),
\]

the proved linear shadows are multiplication by signed squares of module
units; an unknown change of splitting contributes a translation.  The
largest action compatible with that information is therefore an affine
envelope

\[
Q\rtimes U_{\square,\pm}.
\]

The complete panel contains all 135 pairs \((N,a)\) for
\(2\le N\le16\).

## A single-point no-go theorem

The translation subgroup acts transitively on the torsor.  Consequently,

\[
\boxed{
\text{the bare }Q_{N,a}^{\mathrm{pinch}}\text{-torsor has no intrinsic
nonconstant observer of one lift}.}
\]

Only the two constant binary functions survive the full affine envelope.
This explains why repeated searches for a canonical lift coordinate could
not succeed: an origin is genuinely missing.  A nonconstant invariant of one
\(X_A\) still requires extra topological structure or a computation proving
that the realized translation subgroup is smaller.

## Relative information survives

For two lifts transported by the same affine map,

\[
(u\lambda_2+c)-(u\lambda_1+c)=u(\lambda_2-\lambda_1).
\]

Thus translation cancels, and

\[
\boxed{
\operatorname{ord}(\lambda_2-\lambda_1)
}
\]

is intrinsic under every affine map in the envelope.  This is the first
nonconstant \(X_A\) secondary observer that is immune to the unknown affine
translation—but it is an observer of a pair of lifts, not an absolute
classification of a single homotopy type.

Signed-square orbits can refine additive order, so the complete linear
relative orbit retains still more information.  The archive freezes the
first bounded same-order/different-orbit witness rather than promoting
additive order as complete.

The outcome precisely relocates the open problem.  The unknown is no longer
“find any expression on the lift coordinate.”  It is:

1. determine which translations and signed-square maps are realized by
   topological self-equivalences;
2. find source structure selecting an origin or a natural pair;
3. prove that structure is nonconstant on the resulting absolute quotient.

The executable certificate is
[`apoly/XA_affine_envelope.py`](apoly/XA_affine_envelope.py), with evidence in
[`evidence/XA-affine-envelope-v1.json`](evidence/XA-affine-envelope-v1.json).

> **Freeze evidence, not ontology.**
