# Multilevel cyclotomic transfer is strictly transitive on values

Status: exact finite tower theorem. Date: 2026-09-07.

There are three independently constructed routes from `A2` to `A0`:

1. the trace or determinant of the rank-six multiplication matrix;
2. the full `C6` orbit sum or product; and
3. transfer through `A2 -> A1 -> A0`.

Exact calculation gives

\[
 \operatorname{Tr}_{20}
 =\operatorname{Tr}_{10}\operatorname{Tr}_{21}
 =\sum_{g\in C_6}g,
\]

\[
 N_{20}=N_{10}N_{21}=\prod_{g\in C_6}g.                \tag{1876.1}
\]

The nested witness labels are not discarded.  The bijection

\[
 \{0,1,2\}\times\{0,1\}\longrightarrow\mathbb Z/6,
 \qquad(j,k)\longmapsto2j+k                            \tag{1876.2}
\]

identifies the order-three factors followed by the order-two quotient with
the full orbit.

On a base scalar, trace is multiplication by six and norm is the sixth
power.  Modulo three the additive composite vanishes on all 729 elements,
while the norm remains nonconstant.  Thus strict transitivity does not make
transfer invertible or erase the degree residual.

The result survives the wild fixed-ring enlargement because it concerns the
presented finite-free maps and their labelled orbit formulas.  It does not
supply higher coherent homotopies merely from equality of the three values.

Evidence: [transitivity certificate](evidence/cyclotomic-transfer-transitivity-v1.json).

> **Freeze evidence, not ontology.**
