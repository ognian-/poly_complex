# Work 599 — The \(4d+4\)-cell realization theorem

Status: complete. Date: 2026-09-01.

The algebraic reopening is now an actual topological theorem. For every
\(N\ge2\), \(d\ge1\), and \(A\in M_d(\mathbb Z/N)\), begin with the
two-complex

\[
K_d=\langle x,z\mid r_0:x,r_1:x,\ldots,r_d:x\rangle.
\]

It has one vertex, two edges, \(d+1\) repeated \(x\)-faces,
\(\pi_1(K_d)=\mathbb Z\), and

\[
H_2(\widetilde K_d)\cong R^d
\]

on the path-difference basis \(e_i-e_{i+1}\). Attach \(2d\) three-cells
along the columns of

\[
P_A=[N^2I_d\mid qI_d-NA].
\]

The degree-two Hurewicz isomorphism supplies actual spherical attaching
maps. Work 598 identifies the resulting third homology with the image of

\[
S_A=\begin{bmatrix}-(qI_d-NA)\\N^2I_d\end{bmatrix}.
\]

Whitehead's low-degree sequence for the simply connected three-skeleton
makes \(\pi_3\to H_3\) surjective. Choose spherical preimages of the \(d\)
columns of \(S_A\) and attach \(d\) four-cells.

With \(B_d\) the path-difference matrix, the universal-cover cellular
complex is

\[
0\to R^d\xrightarrow{S_A}R^{2d}
\xrightarrow{B_dP_A}R^{d+1}\to R^2\to R\to0.
\]

Its homology is

\[
H_4=H_3=0,\qquad H_2=M_A,\qquad H_1=0,\qquad H_0=\mathbb Z.
\]

The final Whitehead sequence

\[
H_4\longrightarrow\Gamma(\pi_2)\longrightarrow\pi_3
\longrightarrow H_3\longrightarrow0
\]

therefore gives, naturally for the deck action,

\[
\boxed{
\pi_1(X_{N,d,A})=\mathbb Z,\qquad
\pi_2(X_{N,d,A})=M_A,\qquad
\pi_3(X_{N,d,A})=\Gamma(M_A).}
\]

The cell count is exactly

\[
1+2+(d+1)+2d+d=\boxed{4d+4}.
\]

Thirty-five rank/modulus chain controls pass, including prime, prime-power,
even, and mixed composite moduli through rank five. The construction is
finite but not claimed regular. The spherical lifts of the \(S_A\) classes
are choices; their independence at the level of the complete homotopy type
is not claimed. They do not affect the displayed homology or the promoted
deck-equivariant \(\pi_2/\pi_3\) result.

Reference: [J. H. C. Whitehead, *A Certain Exact Sequence*
(1950)](https://doi.org/10.2307/1969511).

> **Freeze evidence, not ontology.**
