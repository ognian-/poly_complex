# The $F_2$ kernel is the integral space of bilinear laws

Status: proved over $\mathbb Z$. Date: 2026-09-06.

Restriction to degree-one inputs gives an equivariant integral isomorphism

$$
 \ker(\delta:C^2_{-1}\to C^3_{-1})
 \cong \operatorname{Hom}(H\otimes H,H),
 \qquad H=H^1(T^2;\mathbb Z).
\tag{1463.1}
$$

Thus the eight-dimensional gauge kernel is literally the lattice of all
binary algebra laws on $H$. The four remaining, omega-input $F_2$ ports are
not extra choices: the Hochschild cycle equations force them to be the two
left/right trace covectors, with signs. This is a direct new bridge from the
comparison-prism lineage to ETP's magma-law carrier.

The trace map is an equivariant integral surjection

$$
 \operatorname{Hom}(H\otimes H,H)\longrightarrow H^\vee\oplus H^\vee
\tag{1463.2}
$$

with rank-four trace-free kernel. There is a natural equivariant insertion

$$
 J(\lambda,\mu)(x,y)=\lambda(y)x+\mu(x)y,
\tag{1463.3}
$$

but its trace composite is

$$
 \begin{pmatrix}2&1\\1&2\end{pmatrix}\otimes I_H.
\tag{1463.4}
$$

Its determinant is $9$ and its cokernel is $(\mathbb Z/3)^2$. Hence the
obvious rational trace splitting misses an index-nine integral lattice.
Independently, symmetric plus alternating bilinear laws have index four,
with quotient $(\mathbb Z/2)^2$. These are retained as arithmetic structure,
not erased by tensoring with $\mathbb Q$.

Evidence:
[`evidence/Hochschild-kernel-bilinear-laws-v1.json`](evidence/Hochschild-kernel-bilinear-laws-v1.json).

> **Freeze evidence, not ontology.**
