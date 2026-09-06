# Painted $J_3$ six-facet dictionary

Status: complete domain/coefficient dictionary; four painted collars open.
Date: 2026-09-06.

The normalized $J_3$ hexagon has six edges, in its fixed cyclic orientation:

| Edge | Domain factorization | Algebraic contribution | Analytic authority |
|---|---|---|---|
| $F_1q_3^{\rm source}$ | $J_1\times K_4$ | $+F_1(q_3^{\rm source})$ | fixed-endpoint $K_4$ comparison only |
| $F_2(q_2,1)$ | $J_2\times K_3$ | first source part of $-\delta F_2$ | painted $F_2$ collar open |
| $F_2(1,q_2)$ | $J_2\times K_3$ | second source part of $-\delta F_2$ | painted $F_2$ collar open |
| $q_3^{\rm target}(F_1^3)$ | $K_4\times J_1^3$ | $-q_3^{\rm target}$ | fixed $K_4$ shape; family face retained |
| $q_2(F_1,F_2)$ | $K_3\times J_1\times J_2$ | first target part of $-\delta F_2$ | painted $F_2$ collar open |
| $q_2(F_2,F_1)$ | $K_3\times J_2\times J_1$ | second target part of $-\delta F_2$ | painted $F_2$ collar open |

The domain factorizations come from the two multiplihedron facet species.
The signed coefficient matrices were already computed independently and sum
to

$$
q_3^{\rm source}-q_3^{\rm target}-\delta F_2.
\tag{1471.1}
$$

The fixed endpoint dictionary and Fukaya--Oh comparison apply to the two
ordinary $K_4$ shapes at each of the two coupling endpoints.  This accounts
for four fixed transfer instances, not a family theorem.  The quadrilateral
unfolding of Work 1470 is a local control for these pure shapes only.

The remaining four edges are not six unrelated mysteries: each contains
exactly one $J_2$ factor, each is exactly one Hochschild term involving
$F_2$, and each needs the same missing painted continuation package.  That
package consists of a coherent relative perturbation, regular isolated
factors for gluing, a uniform small-scale threshold, and determinant-line
compatibility around the six vertices.

In the strict target algebra $q_3^{\rm target}=0$.  This is a value on the
fourth edge, not permission to delete its geometric incidence.  No analytic
six-facet identification or painted coefficient is asserted here.

Evidence:
[`evidence/painted-J3-facet-dictionary-v1.json`](evidence/painted-J3-facet-dictionary-v1.json).

> **Freeze evidence, not ontology.**
