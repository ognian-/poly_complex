# Formal graph reconstruction theorem

Status: proved for finite-free graph relations over an adically complete,
separated ring. Date: 2026-09-05.

Let $A$ be complete and separated for the $I$-adic topology, and let $U,V$
be finite free $A$-modules.  Entrywise completeness gives

\[
\operatorname{Hom}_A(U,V)
\cong \varprojlim_N
\operatorname{Hom}_{A/I^{N+1}}(U/I^{N+1}U,V/I^{N+1}V).
\tag{1}
\]

Consequently, a compatible tower of matrices $L_N$ has a unique formal matrix
$L$, and its graph relation is reconstructed from the tower of graph
relations.  Faithfulness is elementary: if $\operatorname{Graph}(L)$ and
$\operatorname{Graph}(M)$ agree, the unique output paired with every input
forces $L=M$.

Completeness supplies existence; separatedness supplies uniqueness because
$\bigcap_N I^N=0$.  Neither hypothesis is decorative.

## Two strict boundaries

No fixed $N$ is faithful on unbounded families:

\[
L(t)\quad\text{and}\quad L(t)+t^{N+1}D(t)
\]

have the same $N$-jet.  Also, formal does not mean analytic.  The compatible
tower of $\sum_{n\ge0}n!t^n$ has radius of convergence zero, since consecutive
coefficient ratios are unbounded.

The theorem concerns graphs of maps between finite-free modules.  It does not
assert that every compatible tower of arbitrary relation submodules
algebraizes without closedness, finite-presentation, or completion guards;
nor does it recover an analytic branch from a formal germ.

> **Freeze evidence, not ontology.**
