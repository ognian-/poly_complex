# Work 606 — Branch strata and quadratic nonreflection

Status: complete. Date: 2026-09-01.

Two higher-rank controls produced new structure.

## The fold quotient is a stratified cover

For each CRT component let \(C_i\) be its matrix-similarity classes with
involution \([A]\mapsto[-A]\). There is a natural map

\[
\left(\prod_i C_i\right)/\Delta(\mathbb Z/2)
\longrightarrow
\prod_i(C_i/(\mathbb Z/2)).
\tag{HC-1}
\]

The left side remembers that orientation is one global sign; the right side
forgets synchronization. If exactly \(k\) local orientation orbits are
chiral, the fibre of (HC-1) has

\[
2^{k-1}
\]

points for \(k\ge1\), and one point for \(k=0\).

At \(N=12\), rank two, the complete counts are

~~~text
mod-4 similarity classes                   28
mod-3 similarity classes                   12
product of local orientation types        176
global orientation orbits                 200
local types with a double global fibre     24
~~~

The twenty-four double fibres are exactly products of a chiral mod-4 orbit
and a chiral mod-3 orbit. If either factor is self-reversing the fibre drops
to one point. This is an intrinsic **branch stratification** of the fold
quotient. It is not yet promoted as an algebraic ramification divisor.
Controls at \(N=6,15,20,21\) obey the same fibre law.

## Full \(\Gamma\) action does not reflect

An exhaustive map from all twelve \(2\times2\) similarity classes over
\(\mathbb F_3\) to their signed quadratic actions has eight source
orientation orbits but only seven image orbits. The unique genuine collision
is represented by

\[
A=\begin{pmatrix}0&0\\0&1\end{pmatrix},
\qquad
B=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\tag{HC-2}
\]

They are not similar up to sign: the trace/determinant pairs of \(A,-A,B\)
are respectively

\[
(1,0),\qquad(2,0),\qquad(0,2).
\]

Their normalized quadratic actions are

\[
L_A=
\begin{pmatrix}0&0&0\\0&2&0\\0&0&1\end{pmatrix},
\qquad
L_B=
\begin{pmatrix}0&0&2\\0&0&2\\1&1&0\end{pmatrix}.
\]

The invertible matrix

\[
V=
\begin{pmatrix}
1&1&1\\2&1&1\\0&1&2
\end{pmatrix}
\]

satisfies \(VL_A=L_BV\) over \(\mathbb F_3\), and its lift intertwines the
full deck actions \(I+3L_A\) and \(I+3L_B\) on
\((\mathbb Z/9)^3\).

Consequently the corresponding twelve-cell spaces have isomorphic
deck-equivariant \(\pi_3\)-modules but inequivalent orientation-free
\(\pi_2\)-types, hence are not homotopy equivalent. Here the coarse
\(\pi_2\) scalar profile already separates because
\(\operatorname{rank}A=1\) and \(\operatorname{rank}B=2\); the point is the
stronger negative result:

\[
\boxed{\text{even the full quadratic action need not reflect }\pi_2.}
\]

Thus \(\Gamma\) can amplify, preserve, or erase distinctions depending on
the object and observer.

> **Freeze evidence, not ontology.**
