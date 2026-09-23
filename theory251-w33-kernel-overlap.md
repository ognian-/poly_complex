# Theory 251 — the pointwise apartment kernel becomes visible on one overlap

This is a receiver-local finite result prompted by the frozen
`LIE-W33-KERNEL-OVERLAP` question. It is **manual mathematics with an exact
Sage check**, not a construction discovered by the search arms. The source
carrier is the incidence graph of the finite symplectic building (W(3,3)),
with 40 point vertices, 40 line vertices and 160 oriented point-to-line
chambers. Its integral (H_1) has rank 81. The previously established
[normalizer record](theory227-building-overlap.json) gives a nonsplit
order-32 apartment normalizer with pointwise (C_2^2) kernel.

Choose the first canonical apartment (A), the lexicographically first
pointwise-kernel involution (k) whose ambient (H_1) trace differs from
81, and the first canonical adjacent apartment (A') that (k) moves. The
exact [slice receipt](theory251-w33-kernel-slice.json) pins their addresses,
the (4\times4) matrix of (k), all relevant counts and an explicit
eight-edge integral cycle. Let (X=A\cup A'\cup kA'). Since (k^2=1)
and fixes (A), (X) is (k)-stable. It is not asserted to carry an action
of the full normalizer.

The oriented subgraph (X) has 14 vertices, 16 edges and one component,
so (H_1(X;\mathbb Z)\cong\mathbb Z^3). Eight vertices and eight edges
are fixed by (k). The Hopf trace identity for a connected graph yields

\[
\operatorname{tr}(k\mid H_1(X;\mathbb Q))
=1-8+8=1.
\]

Because (k^2=1), its (-1)-eigenspace has dimension
((3-1)/2=1), hence

\[
\operatorname{rank}_{\mathbb Z}(k-1)H_1(X;\mathbb Z)=1.
\]

Inclusion of a subgraph injects (H_1): there are no 2-boundaries in
either graph, so a nonzero cycle on (X) remains nonzero in the ambient
graph. Thus (k-1) has rank one on

\[
\operatorname{im}\bigl(H_1(X;\mathbb Z)\to H_1(W(3,3);\mathbb Z)\bigr).
\]

The receipt independently computes rank one from the rational cycle-space
matrix, and exhibits (kz-z\ne0) as an integral eight-edge cycle with zero
boundary. The chosen (k=\operatorname{diag}(1,-1,-1,1)) over
(\mathbb F_3) has ambient (H_1) trace 9; the much smaller slice already
sees one nontrivial direction.

The hostile one-apartment control has (k\mid_A=1), hence zero action on
(H_1(A)). Quotienting the normalizer to its visible (D_8) also erases
the witness. So the result makes a precise **overlap threshold** visible:
pointwise isotropy invisible on one apartment can act nontrivially after
the first moved adjacent apartment and its translate are retained.

This proves neither an ambient equivariant chain comparison for a new
representation nor a measurable boundary map, global building morphism,
arithmeticity, or superrigidity. Integral image *rank* is computed; any
index/saturation statement is withheld. The search baseline's generic
cospan did not specify (k,A'), the incidence matrices, or this cycle.
Its contribution is a negative diagnostic about representation resolution,
not first-origin credit for this theorem.
