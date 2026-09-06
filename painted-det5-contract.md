# Executable DET5 determinant-square contract

Status: checker and algebraic criterion proved; analytic maps absent. Date: 2026-09-06.

After the Work 1479 Koszul normalization, each codimension-two painted
vertex carries a square of oriented one-dimensional determinant maps. Given
transition matrices for its four arrows, the square commutes precisely when

\[
 \operatorname{sgn}\det(T)\operatorname{sgn}\det(R)
 =\operatorname{sgn}\det(L)\operatorname{sgn}\det(B).
\tag{1505.1}
\]

Work 1505 fixes the factor order as outward normal, left operator, right
operator, and matching line, and supplies five executable templates. Each
template requires the two collar gluing maps, two determinant exact-sequence
maps, ordered kernel/cokernel splittings, and a spin/domain lift at a
reflection-fixed solution. Five synthetic exact squares pass; flipping one
arrow makes the checker reject.

For actual DET5 authority, all five templates must be populated and (1505.1)
must hold for every regular broken solution through the declared adiabatic
compactification. No missing transition is defaulted to the identity. The
repository currently supplies none of those twenty actual arrow matrices,
so DET5 remains open. The value of the new result is that it is now a finite
data-and-proof obligation rather than the phrase “check orientation signs.”

> **Freeze evidence, not ontology.**
