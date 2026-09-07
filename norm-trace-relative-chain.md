# The intrinsic norm–trace residual is degree-three chain torsion

Status: exact relative-chain theorem. Date: 2026-09-07.

Over one monodromic orbit, compare the norm local system `A` with identity
monodromy to the trace local system `A^3` with cyclic monodromy `P`.  The
diagonal map

\[
 \Delta:A\longrightarrow A^3,qquad a\longmapsto(a,a,a) \tag{1885.1}
\]

is a chain map.  Quotienting degreewise by its image gives `A^2 -> A^2` with
matrix

\[
 D_{\rm rel}=\begin{pmatrix}-1&-1\\1&-2\end{pmatrix},
 \qquad\det D_{\rm rel}=3.                              \tag{1885.2}
\]

For `A=Z/3^r`, `r=1,2,3`, direct kernel and image enumeration proves

\[
 |H_1(D_{\rm rel})|=|H_0(D_{\rm rel})|=3.              \tag{1885.3}
\]

On homology, the diagonal comparison is the identity on the invariant
`H1` generator but multiplication by three on `H0`, because the sum of its
three coordinates is `3a`.  Therefore (1885.3) is exactly the kernel and
cokernel of the degree-three trace-unit map.

This is the first intrinsic bridge between the finite-free coefficient
obstruction and Work2 topology:

\[
 \boxed{
 \text{trace-after-unit degree }3
 =\text{ determinant and torsion order of the relative coloured chain}.}
 \tag{1885.4}
\]

After rationalization, three is invertible and the relative complex is
acyclic.  Equal rational Betti counts between norm and trace therefore hide
an integral residual.  At modulus 27 the aggregate residual has one
`Z/3` class in each degree for each of the 60 cyclic trace fibres.

Evidence: [relative-chain certificate](evidence/norm-trace-relative-chain-v1.json).

> **Freeze evidence, not ontology.**
