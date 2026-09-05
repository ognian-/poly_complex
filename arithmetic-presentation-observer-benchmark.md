# Arithmetic-presentation adaptive observer benchmark

Status: bounded prospective benchmark complete; candidate unpromoted.
Date: 2026-09-05.

The constructor generates

\[
M(p,n)=\mathbb Z[q]/(p,q^n)
\tag{1}
\]

in three presentation-support patterns.  Before evaluation, it freezes 24
training and 12 held-out comparisons.  The holdout changes residue primes,
primary exponents, and matrix-support placement.

Generic rank, support, and the $q=0$ Fitting/Smith packet deliberately collide
on $M(p,n_1)$ and $M(p,n_2)$ for fixed $p$.  Over

\[
A_{p,k}=\mathbb F_p[\epsilon]/(\epsilon^{k+1}),
\]

the specialized quotient has length

\[
\ell_{A_{p,k}}(M(p,n)\otimes A_{p,k})=\min(n,k+1).
\tag{2}
\]

The adaptive policy reads the relevant characteristic from the closed-fibre
Fitting packet and then increases $k$.  It separates every held-out unequal
pair and rejects every held-out control within the declared budget.  A fixed
menu using only primes $2,3,5$ and orders $1,2$ misses new-prime and deeper
primary cases.  Breadth-first search is also exact but costs more.

The search proposes, but does not prove, that the least separating order is
$\min(n_1,n_2)$.  Work 1334 must reconstruct that statement algebraically.
The benchmark does not test module isomorphism in general, and “no separator
within budget” is never promoted to equality.

> **Freeze evidence, not ontology.**
