# Work 586 — Bifiltered Möbius reconstruction and delayed windows

Status: complete. Date: 2026-08-31.

For a split rectangular module with multiplicities (c(a,m)), write

\[
h(b,k)=\sum_{a,m}c(a,m)\min(a,b)\min(m,k).
\]

Its mixed first difference is

\[
s(b,k)=\Delta_b\Delta_kh(b,k)
=\sum_{a\geq b,\,m\geq k}c(a,m).
\]

Two-dimensional Möbius inversion therefore recovers the exact block
multiplicity:

\[
\boxed{
c(a,m)=s(a,m)-s(a+1,m)-s(a,m+1)+s(a+1,m+1).}
\]

Consequently the complete mixed grid reflects isomorphism on finite direct
sums of the rectangular blocks (R/(p^a,q^m)).  If (a\leq A) and
(m\leq L), the (A\times L) grid is complete.  All 815 multisets of at most
three blocks with (A=3,L=5) reconstruct exactly and have distinct profiles.

There is no uniform (q)-horizon without a length bound.  For every
(d\geq1) and coefficient depths (c<e), place

\[
\lambda_d=(d+2,d),\qquad
\mu_d=(d+1,d+1)
\]

at depths (c,e), then exchange them.  The resulting modules have identical
underlying (p)-filtration and complete mod-(p) (q)-marginal.  Their first
mixed difference occurs at

\[
(b,k)=(c+1,d+1),
\]

has magnitude (e-c) at full coefficient depth, and disappears again at the
saturated power (q^{d+2}).  Thirty samples cover delays one through ten and
the depth pairs ((1,2),(1,3),(2,3)).  Work 585 is the (d=2,c=1,e=2)
instance.

Within the split rectangular category, derived log-orders and transition
invariants are reconstructible from the recovered blocks.  This theorem is
not extended to nonsplit extensions; that boundary is now ready for a direct
search.

> **Freeze evidence, not ontology.**
