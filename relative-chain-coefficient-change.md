# The coloured-chain residual has a nontrivial Bockstein

Status: exact coefficient-change theorem. Date: 2026-09-07.

The relative differential

\[
 D=\begin{pmatrix}-1&-1\\1&-2\end{pmatrix}             \tag{1886.1}
\]

commutes strictly with reduction `Z/27 -> Z/9 -> F3`.  Its `H0` and `H1`
both have size three at every level, but their transition maps behave
differently.

The cokernel has the uniform coordinate

\[
 [(a,b)]\longmapsto a+b\pmod3,                          \tag{1886.2}
\]

which is preserved by reduction.  A kernel generator over `Z/m` is

\[
 (m/3,2m/3).                                            \tag{1886.3}
\]

It reduces to zero at the next coefficient level.  Thus equal homology
cardinalities do not make coefficient reduction an isomorphism on homology.

The loss is not unstructured.  Lift the lower generator one level and apply
the integral matrix (1886.1).  Its boundary is divisible by the lower
modulus, and division gives `(2,2)` modulo three, a generator of (1886.2).
Both adjacent levels therefore have a nonzero Bockstein

\[
 H_1^{\rm lower}\overset\sim\longrightarrow H_0[3].     \tag{1886.4}
\]

This makes the prime-three residue proof-relevant across the coefficient
tower: `H0` persists covariantly, `H1` dies under direct reduction, and the
connecting map remembers it.  Rationalization kills the entire relative
complex because `det(D)=3` becomes invertible.

Evidence: [coefficient-change certificate](evidence/relative-chain-coefficient-change-v1.json).

> **Freeze evidence, not ontology.**
