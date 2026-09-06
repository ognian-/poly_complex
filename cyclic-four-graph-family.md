# A cyclic four-graph family with a uniform Morse chamber

Status: explicit pairwise theorem. Date: 2026-09-06.

On the flat torus put $X=x-t$, with $t\in S^1$, and define

$$
 h_i^{s,t}=a_i\cos X+b_i\cos y+c_i s\sin X\sin y
\tag{1467.1}
$$

for

$$
 (a_i,b_i,c_i)=(0,0,0),(1,2,1),(3,5,4),(6,9,9).
\tag{1467.2}
$$

The four branes are $L_i=\operatorname{graph}(\varepsilon dh_i^{s,t})$.
For every pair $i<j$, write $(A,B,C)$ for the positive difference of the
three weights. The critical equations for $h_j-h_i$ imply

$$
 A|\sin X|\le |Cs||\sin y|,
 \qquad
 B|\sin y|\le |Cs||\sin X|.
\tag{1467.3}
$$

Across the closed slab $|s|\le1/2$, all six pairs satisfy
$AB-C^2s^2>0$; the smallest raw determinant margin is $7/4$. The nearest
wall has $s^2=12/25$, at the pair $(2,3)$, still strictly outside the slab.
Hence both sines vanish. Every pair has exactly four critical points with
indices $(2,1,1,0)$, for 24 exact-graph intersection generators in total.

The family is cyclic because $t\mapsto t+2\pi$ returns every graph. The
reflection $(x,t,s)\mapsto(-x,-t,-s)$ preserves the family. Unlike a common
additive perturbation, the coupling does not cancel from any pairwise
difference.

This proves pairwise Morse control only. Higher gradient-tree transversality
and pseudoholomorphic polygon moduli have not been inferred.

Evidence:
[`evidence/cyclic-four-graph-family-v1.json`](evidence/cyclic-four-graph-family-v1.json).

> **Freeze evidence, not ontology.**
