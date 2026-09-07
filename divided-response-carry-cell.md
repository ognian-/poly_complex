# The divided-response carry cell

Status: exact finite theorem. Date: 2026-09-07.

The order-one response is not an independent truncation of the order-two
response.  Writing a divided logarithm as

\[
 L=L_0+3L_1,\qquad L_0,L_1\in\mathbb F_3^2,
\]

addition requires the attachment

\[
 c(L_0,M_0)=
 \left(\left\lfloor\frac{L_{0,1}+M_{0,1}}3\right\rfloor,
       \left\lfloor\frac{L_{0,2}+M_{0,2}}3\right\rfloor\right). \tag{1890.1}
\]

This carry is a normalized symmetric two-cocycle for

\[
 0\longrightarrow\mathbb F_3^2
 \longrightarrow(R/9,+)
 \longrightarrow\mathbb F_3^2\longrightarrow0.        \tag{1890.2}
\]

Across all 6,561 pairs, forgetting the carry gives 3,645 wrong sums.  After
the divided logarithm, the same attached digit law computes multiplication
of principal units exactly.

The carry and Work 1886's Bockstein both expose the coefficient extension,
but they live in different complexes.  Their shared prime and connecting
shape do not identify them.

Evidence: [certificate](evidence/divided-response-carry-cell-v1.json).

> **Freeze evidence, not ontology.**

