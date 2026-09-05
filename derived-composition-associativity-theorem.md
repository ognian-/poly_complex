# Derived composition associativity theorem

Status: proved for finite chains of linear canonical relations over fields.
Date: 2026-09-05.

For a chain

\[
L_{01},L_{12},\ldots,L_{r-1,r},
\qquad
L_{i-1,i}\subset\overline V_{i-1}\oplus V_i,
\]

define the total mismatch complex

\[
C(L_\bullet)=
\left[
\bigoplus_{i=1}^{r}L_{i-1,i}
\xrightarrow{d}
\bigoplus_{i=1}^{r-1}V_i
\right],
\tag{1}
\]

where (d) is the ordered list of adjacent output-minus-input mismatches.

## Theorem

The complex (1), its trajectory cycles, endpoint image, total excess, and
dual obstruction are independent of parenthesization. Every binary
parenthesization supplies a filtration of the same total excess; its graded
pieces are the excesses of the binary composition steps. Consequently:

\[
L_{r-1,r}\circ\cdots\circ L_{01}
\]

is a strict endpoint shadow, while derived composition is associative through
canonical filtered comparison rather than equality of chosen intermediate
presentations.

For three relations,

\[
e_{(01,12),23}=e_{01,12}+e_{02,23}
=e_{12,23}+e_{01,13}=e_{01,12,23}.
\tag{2}
\]

The determinant line of the total excess is therefore independent of
parenthesization; the two expressions in (2) give its two filtered tensor
factorizations. Reordering, rather than reparenthesizing, introduces the
graded Koszul symmetry.

## Proof

All parenthesizations impose exactly the same adjacent matching equations on
the same tuple of relation elements. They therefore have the same total
trajectory kernel and endpoint projection. Grouping an initial interval of
the chain produces a subspace of total invisible trajectories, and the
quotient is the excess of composing its endpoint with the remaining chain.
Work 1324's exact-sequence argument applies at every internal edge, giving
the filtration and equation (2). The paired-homology theorem identifies the
total mismatch cokernel with the dual total excess.

This is strict linear algebra. Nonlinear canonical relations require derived
or clean fibre products; the theorem supplies their tangent-level target, not
an automatic nonlinear promotion.

> **Freeze evidence, not ontology.**
