# The Cartan--$q_3$ representation adapter

Status: integral module theorem; semantic comparison open. Date: 2026-09-06.

The two Cartan contractions span a copy of the dual standard module:

$$
 \mathcal C=\mathbb Z\langle K_x,K_y\rangle\cong H^\vee,
 \qquad
 (\Lambda g)K_v(\Lambda g)^{-1}=K_{g^{-T}v}.
\tag{1466.1}
$$

Combining this with Work 1462 gives an integral equivariant adapter

$$
 \ker(\mathrm{Sym})\xrightarrow{\sim}\mathcal C\oplus\mathcal C,
\tag{1466.2}
$$

explicitly

$$
 (u,v,w,z)\longmapsto
 \bigl(K_{(u+v,w)},K_{(-v,z)}\bigr).
\tag{1466.3}
$$

The same adapter identifies the mixed $F_2$ summand with two Cartan copies.
In these coordinates its Hochschild boundary factorizes as

$$
 \delta|_M=\operatorname{id}_{\mathcal C}\otimes
 \begin{pmatrix}0&-1\\1&1\end{pmatrix}.
\tag{1466.4}
$$

Thus the order-six phenomenon acts only on multiplicity; the geometric
direction transforms as Cartan contraction. This makes the earlier
hexagonal echo structural rather than numerical.

The adapter does not collapse ranks or meanings. A $GL_2$ change of basis is
a degree-zero primary automorphism; $K_x,K_y$ are arity-one degree-minus-one
secondary loop data; and $q_3$ is an arity-three degree-minus-one
$A_\infty$ coefficient. Translation has identity endpoint action on
invariant forms while retaining nonzero Cartan contraction. Equality of
their $GL_2$ modules is not yet equality of a Cartan integral with a painted
Morse or Floer count.

Evidence:
[`evidence/Cartan-q3-adapter-v1.json`](evidence/Cartan-q3-adapter-v1.json).

> **Freeze evidence, not ontology.**
