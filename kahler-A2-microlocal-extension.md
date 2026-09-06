# Microlocal survival of the A2 extension

Status: proved on the constant-section coefficient subcategory. Date:
2026-09-06.

## A retract, not a numerical comparison

Fix the normalized geometric section \(L\) from Work 1606 and let

\[
 J_L:\mathcal C\longrightarrow\mathcal C_B(\mathcal C),
 \qquad A\longmapsto L\otimes A
\tag{A2.6}
\]

be the constant-section coefficient functor. At a smooth point of \(L\),
microlocal coefficient evaluation gives

\[
 \operatorname{ev}_L:\mathcal C_B(\mathcal C)_L\longrightarrow\mathcal C,
 \qquad \operatorname{ev}_L(L\otimes A)=A.
\tag{A2.7}
\]

On the image of \(J_L\), the natural composite is the identity:

\[
 \operatorname{ev}_L\circ J_L\cong\operatorname{id}_{\mathcal C}.
\tag{A2.8}
\]

This is stronger than agreement of Grothendieck classes or central charges:
it is a typed retraction of the coefficient object itself.

## Proposition 13 (extension reflection)

Let \(\delta\in\operatorname{Ext}^1(S_1,S_2)\cong k\) be the nonzero class
whose cone is \(M\). Then

\[
 J_L(\delta)\ne0,
 \qquad
 \operatorname{ev}_L(J_L(\delta))=\delta.
\tag{A2.9}
\]

If \(J_L(\delta)\) vanished, or if the coefficient-enhanced triangle split,
applying \(\operatorname{ev}_L\) would respectively make \(\delta\) vanish
or split

\[
 0\to S_2\to M\to S_1\to0,
\]

which is impossible. Concretely for the quiver \(1\to2\),
\(M=(k\xrightarrow{1}k)\). A section
\(S_1=(k\to0)\to M\) would have components \((\lambda,0)\), and arrow
compatibility forces \(\lambda=0\). Thus the quotient map has no section
over any field.

Frozen target S3 is therefore closed in the constant-section coefficient
sector.

## What is retained at each observer

The comparison is a strict test of residual loss:

| Observer | \(L\otimes M\) versus \(L\otimes(S_1\oplus S_2)\) |
|---|---|
| geometric support | equal: one copy of \(L\) |
| Grothendieck class | equal |
| central charge | equal: \(2i\) |
| microlocal coefficient | different |
| extension residual | nonzero for \(M\), zero for the split label |

Thus the extension is a genuine relative cell above the coarser support and
charge observers. The geometric dimension of \(L\) and the homological
degree of \(\delta\) are independent object-per-dimension coordinates.
Factorization sees the additive charge triangle; the relative fold stores
the missing nonsplit class so that unfolding by \(\operatorname{ev}_L\)
recovers it.

## Boundary

The retract proves survival only for the explicitly constructed
constant-section subcategory. It does not assert that microlocal evaluation
is conservative on every coefficient-enhanced object, and it does not
produce an uncoefficiented Lagrangian surgery.

> **Freeze evidence, not ontology.**
