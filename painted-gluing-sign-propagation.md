# Painted gluing-sign propagation theorem

Status: finite sign reduction proved; analytic vertex coherence open. Date:
2026-09-06.

Order the six $J_3$ facets cyclically as in Work 1471.  After extracting all
port-dependent Koszul signs using the normalized Hochschild tensor order,
let

$$
d_i\in\{+1,-1\}
$$

be the remaining discrepancy between the analytic determinant-gluing
orientation and the normalized orientation on facet $i$.

At a vertex shared by facets $i$ and $i+1$, associativity of the ordered
determinant exact-sequence maps requires

$$
d_i=d_{i+1}.
\tag{1479.1}
$$

Writing signs additively over $\mathbb F_2$, the six cyclic equations form
the incidence matrix of a hexagon.  It has rank five and kernel

$$
\{(0,0,0,0,0,0),(1,1,1,1,1,1)\}.
\tag{1479.2}
$$

Thus coherent gluing leaves only one global sign.  Anchor the first pure
$K_4$ facet at one fixed coupling endpoint using the oriented Fukaya--Oh
comparison and the chosen top-cell orientation.  The condition $d_0=+1$
then forces

$$
d_0=d_1=\cdots=d_5=+1.
\tag{1479.3}
$$

Any five vertex equations plus this anchor suffice; the sixth is dependent.
This turns six apparent sign computations into five analytic comparison
squares and one already available fixed anchor.

The needed analytic square compares

$$
\det D_{\rm glued}
\cong
\det(\mathbb R_{\rm normal})\otimes
\det D_{\rm left}\otimes\det D_{\rm right}
\tag{1479.4}
$$

with outward-normal-first boundary orientation, in exactly the Work 1478
factor order.  A broken solution at one vertex for which the two gluing
orders differ by $-1$ is a falsifier.  Ma'u supplies the collar only for
regular isolated factors; the adiabatic collars still depend on PA-LIN and
PA-NL.  Therefore (1479.3) is a proved propagation theorem conditional on
five determinant-gluing squares, not a claimed signed polygon count.

Evidence:
[`evidence/painted-gluing-sign-propagation-v1.json`](evidence/painted-gluing-sign-propagation-v1.json).

> **Freeze evidence, not ontology.**
