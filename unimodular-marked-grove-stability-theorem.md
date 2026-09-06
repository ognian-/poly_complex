# Unimodular marked-grove stability theorem

Status: proved for the stated determinantal guard. Date: 2026-09-06.

Let $\mathcal B$ be the homogeneous edge supports of a marked-grove
ensemble. Suppose a full-row-rank real matrix $A$ has

\[
 |\det A_B|=
 \begin{cases}
 1,&B\in\mathcal B,\\
 0,&B\notin\mathcal B
 \end{cases}
\tag{1499.1}
\]

for every maximal column subset $B$. Then its multiaffine basis polynomial
satisfies

\[
 \sum_{B\in\mathcal B}\prod_{e\in B}z_e
 =\det(A\operatorname{diag}(z)A^T)
\tag{1499.2}
\]

by Cauchy--Binet. If every $\operatorname{Im}z_e>0$, the imaginary part of
the quadratic form in (1499.2) is positive definite because $A^T$ is
injective.  The determinant is therefore nonzero.  The polynomial is real
stable, and positive edge rescaling gives a strongly Rayleigh marked-grove
measure.

This is a genuine marked-partition extension of the earlier rooted-forest
theorem.  It applies whenever the marked support has an explicit unimodular
maximal-minor certificate, whether or not it was obtained by root
contraction.  The five-vertex corpus is deduplicated by support and each
certificate is checked against every maximal minor.

In the frozen corpus this guard certifies all 215 distinct matroidal
supports, representing 378 of the 436 ensembles. This census strengthens
the family theorem but is not used to infer that every possible matroidal
marked-grove support is unimodular.

Basis exchange alone is only necessary.  A matroidal support for which no
certificate is found is left unresolved; it is not called unstable.  A
nonmatroidal homogeneous support cannot be stable and is treated separately
by Work 1500.

> **Freeze evidence, not ontology.**
