# Bounded multiplicity-aware Möbius census

This document records the finite evidence used in Claims 163.52--163.56.  The
general proofs are in the four companion proof notes; exhaustive computation
checks that their implementation agrees on every declared bounded carrier.

## Named fixtures

| \(n\) | exponent chart | \(\Omega\) | occurrence vertices | exponent vertices | source/target simplices | terms in \(\pi_*z\) | \(\mu(n)\) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | \((2)\) | 2 | 2 | 1 | 2 / 1 | 0 | 0 |
| 6 | \((1,1)\) | 2 | 2 | 2 | 2 / 2 | 2 | 1 |
| 12 | \((2,1)\) | 3 | 6 | 4 | 12 / 7 | 0 | 0 |
| 18 | \((1,2)\) | 3 | 6 | 4 | 12 / 7 | 0 | 0 |
| 36 | \((2,2)\) | 4 | 14 | 7 | 74 / 25 | 0 | 0 |
| 72 | \((3,2)\) | 5 | 30 | 10 | 540 / 75 | 0 | 0 |

For every row the machine check verifies:

1. all binomial fibre counts;
2. all augmented simplex boundary squares for the induced map;
3. source orientation primitivity and zero boundary;
4. squarefree transport or repeated-colour cancellation, as applicable;
5. reduced Euler characteristic equal to the arithmetic Möbius value;
6. the divisor--cyclic augmented-chain isomorphism;
7. the repeated-coordinate closure when applicable;
8. equitability and detailed balance for both unit and prime-colour weights;
9. Newton interpolation, Vandermonde, \(\mathfrak{sl}_2\), and both polynomial
   commutator laws.

## The 12/18 negative control

The two charts have the same scalar Möbius value and the same unweighted
Laplacian power traces

\[
(8,26,92,338,1268,4826).
\]

This agreement is not inferred from finitely many moments: the coordinate
swap \((a_1,a_2)\mapsto(a_2,a_1)\) conjugates their entire unweighted
adjacency and Laplacian matrices.  The panel verifies that matrix conjugacy
entry by entry.

After retaining prime addresses as edge weights, their first six Laplacian
power traces are respectively

\[
\begin{aligned}
12:&\ (18,132,1080,9360,83808,765504),\\
18:&\ (22,202,1990,20050,204142,2093914).
\end{aligned}
\]

Their addressed Fitting packets also differ.  This proves a bounded
separation and demonstrates why an unweighted spectrum must not silently
replace addressed multiplicity.  It is not a claim that these traces classify
all exponent charts.

## Exhaustive range

There are \(2^{m-1}\) ordered positive compositions of total \(m\).  Hence

\[
\sum_{m=2}^{6}2^{m-1}=62
\]

ordered exponent patterns occur in the declared census.  All 62 pass the
checks above.  `theory163-mobius-panel.json` contains their exact records and
the full named-fixture matrices.

## Frozen boundaries

The census does not establish a complete irreducible decomposition of
\(\ker\pi_*\), a universal property for the receiver packet, an extension to
arbitrary factorization categories, or authority for spectral search scores.
Those remain explicit theorem targets.

> **Freeze evidence, not ontology.**
