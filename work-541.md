# Work 541 — Two independent identities survive Peiffer quotienting

Status: complete. Date: 2026-08-31.

Let (R=\mathbb Z[z,z^{-1}]).  A crossed-module witness retaining the deck
action is

\[
0:R^3\longrightarrow \langle z\rangle,
\]

where (R^3) is additive and (z) shifts Laurent exponents.  Send (x) to
the identity and the faces (A,B,C) to the three standard basis vectors.
The crossed-module axioms hold: the boundary is zero, the module is
abelian, and the stated action is by automorphisms.

The candidates map to

\[
S_1=(1,-1,0),\qquad S_2=(0,1,-1).
\]

Every universal Peiffer word maps to zero.  More strongly, if
(aS_1+bS_2=0) for Laurent polynomials (a,b), its first coordinate gives
(a=0) and its third gives (b=0).  Thus the entire Laurent span of both
classes survives the Peiffer quotient.

The symbolic kernel calculation is exact:

\[
\ker[1\ 1\ 1]
=\{(p,q,r):p+q+r=0\}
=\{pS_1-rS_2\}
\cong R^2.
\]

Three general finite-support samples and fourteen deck-window sentinels
check the convention; the proof is the coordinate normal form, not the
finite window.  Identification with topological (pi _2) is still deferred
to the cover-chain calculation.

> **Freeze evidence, not ontology.**
