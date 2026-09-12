# Theory 130 Fermat character census

Status: complete exact finite census. Date: 2026-09-12. Claim 130.61.

Let

\[
X_7=\{x_0^7+\cdots+x_5^7=0\}\subset\mathbf P^5_{\mathbf C}.
\]

The source-pinned Fermat decomposition indexes one-dimensional primitive
eigenspaces by tuples (a\in\{1,\ldots,6\}^6) with
\(\sum a_i\equiv0\pmod 7\).  Exact enumeration gives 6,666 indices and the
Hodge vector

\[
(6,1161,4332,1161,6).
\]

A rational sub-Hodge structure supported on the orbit of (a) is of type
((2,2)) precisely when

\[
 \sum_i\langle u a_i\rangle_7=21
 \quad\text{for every }u\in(\mathbf Z/7)^\times .       \tag{130.61}
\]

There are exactly 1,860 such characters, arranged in 310 free Galois orbits
of size six.  More surprisingly, every one admits a perfect matching of the
six coordinates for which the three paired residues sum to seven.  This last
statement is an exhaustive integer certificate, not a heuristic inference.

The eigenspace decomposition and Hodge indexing are source-bounded; the
census and complement-pairability test are native.  This is only the smooth
degree-seven Fermat fourfold over (mathbf C), in codimension two with
rational coefficients.  It is not an unrestricted or integral Hodge claim.

Evidence: [receipt](evidence/Theory130-fermat-character-census-v1.json).

> **Freeze evidence, not ontology.**
