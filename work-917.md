# Work 917 — completion does not discharge spherical descent

Status: complete. Date: 2026-09-03.

The exact metric laboratory is
[apoly/spherical_completion_descent.py](apoly/spherical_completion_descent.py),
with evidence in
[evidence/spherical-completion-descent-v1.json](evidence/spherical-completion-descent-v1.json).

## 1. A genuine completion-only witness

Let `I_n` be the closed dyadic interval whose endpoints are consecutive
dyadic rationals bracketing `sqrt(2)`.  The intervals are nested, their
widths are `2^-n`, and

\[
I_n\cap\mathbb Q\ne\varnothing
\quad\text{for every }n,
\qquad
\bigcap_n(I_n\cap\mathbb Q)=\varnothing.
\]

In the completion `R`, however,

\[
\boxed{\bigcap_n I_n=\{\sqrt2\}.}
\tag{917.1}
\]

The non-descent is exact: if `sqrt(2)=p/q` in lowest terms, the equation
`p^2=2q^2` forces both `p` and `q` even.  Completion has supplied a witness,
but it is not an original-field witness.

## 2. Complete is strictly weaker than spherically complete

There is also an exact countable ultrametric model where completion adds
nothing.  On the nonnegative integers set

\[
d(i,j)=
\begin{cases}
0,&i=j,\\
1+\dfrac1{\min(i,j)+1},&i\ne j.
\end{cases}
\tag{917.2}
\]

Every two distinct points are more than distance one apart.  Taking
`epsilon=1` shows every Cauchy sequence is eventually constant, so the
space is complete.  Yet the closed ball of radius `1+1/(i+1)` around `i`
is exactly

\[
B_i=\{j:j\ge i\}.
\]

The balls are nested and each is nonempty, but every point `j` is excluded
by `B_(j+1)`.  Therefore

\[
\boxed{\bigcap_i B_i=\varnothing}
\tag{917.3}
\]

in a complete ultrametric space.

Adjoining one point `infinity` with `d(i,infinity)=1+1/(i+1)` fills this
particular nest.  It is a spherical-extension witness, not a completion
witness: its distance from the original space has infimum one, so the
original space is not dense in the extension.

## 3. The descent receipt

The framework must now distinguish four objects:

\[
\boxed{
\text{stage witnesses}
\to\text{nested pro-family}
\to\text{completion witness}
\xrightarrow{\textsf{DescentToOriginal}?}
\text{original witness}.}
\tag{917.4}
\]

Neither finite-stage nonemptiness nor an ambient completion point supplies
the final arrow.  Moreover, ordinary metric completeness handles nests
whose radii force Cauchy convergence; spherical completeness quantifies over
arbitrary nested balls.

This isolates the obstruction in categorical Kahler Question 6.24 without
answering it.  A successful removal of spherical completeness must provide
a new compactness, descent, or harmonic-existence mechanism.  Condensed or
solid packaging alone is not a point-descent theorem.

The laboratory checks 23,408 finite ultrametric triangles, 64 escaping
horizons, 64 dyadic intervals, and every reduced rational represented with
denominator at most 32.  No historical Work is replayed.

> **Freeze evidence, not ontology.**
