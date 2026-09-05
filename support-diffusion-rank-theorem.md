# Active-support diffusion-rank theorem

Status: general finite theorem generated prospectively and proved natively.
Date: 2026-09-05.

Let \(G\) be a finite square bipartite graph with \(n\) vertices on each
side and at least one perfect matching. Let \(W\) be the average incidence
matrix of all perfect matchings, and let \(c\) be the number of connected
components of the active support graph \(W_{ij}>0\). Then

\[
 \boxed{\operatorname{rank}(I-WW^{\mathsf T})=n-c.}
\tag{1}
\]

Because \(W\) is bistochastic,

\[
 x^{\mathsf T}(I-WW^{\mathsf T})x
 =\sum_j\left(\sum_iW_{ij}x_i^2-
                 \left(\sum_iW_{ij}x_i\right)^2\right).
\tag{2}
\]

Each summand is a weighted variance. Equality in (2) holds exactly when the
values \(x_i\) are equal on the left neighbours of every active right vertex.
These equalities propagate along alternating paths, so \(x\) is constant on
the left part of each active connected component. The perfect-matching guard
ensures every component contains both colours. Hence the kernel has one
independent constant per component, dimension \(c\), proving (1).

The candidate was not supplied as a rule. A 125-member grammar
\(r=an+bc+d\), \(a,b,d\in[-2,2]\), was frozen before testing. Training fibres
had size at most two; the unique survivor \((1,-1,0)\) then passed heldout
sizes four and six. The proof above, not that search, supplies authority.
All 355 native grove-switch fibres satisfy the theorem and the variance
identity exactly.

This identifies the earlier diffusion residual completely at rank level:
loss occurs only within active switching components, while one constant
history direction survives per component.

> **Freeze evidence, not ontology.**
