# Full-flag excess filtration theorem

Status: proved for finite-dimensional Lagrangian relations over fields.
Date: 2026-09-05.

Let

\[
B_0\subset B_1\subset\cdots\subset B_r=D
\]

be a finite boundary flag and let (E_{D,B_i}) denote the excess of direct
coisotropic reduction from (D) to (B_i).

## Theorem

The total excess has the canonical filtration

\[
0=E_{D,D}\subset E_{D,B_{r-1}}\subset\cdots
\subset E_{D,B_0}.
\tag{1}
\]

Every graded quotient is naturally the excess of the corresponding staged
fold:

\[
E_{D,B_{i-1}}/E_{D,B_i}\cong E_{B_i,B_{i-1}}.
\tag{2}
\]

Consequently

\[
\det E_{D,B_0}\cong
\bigotimes_{i=r}^{1}\det E_{B_i,B_{i-1}},
\tag{3}
\]

with factors ordered by the fold history. Reparenthesization is canonical.
Exchanging adjacent graded pieces of dimensions (a,b) changes the ordered
determinant trivialization by

\[
(-1)^{ab}.
\tag{4}
\]

## Proof

Apply the short exact sequence of Work 1324 successively to
(B_{i-1}\subset B_i\subset D). The inclusions are literal inclusions of
relation vectors supported on increasingly large sets of forgotten
potentials. The quotient map is projection to (B_i), yielding (2).
The determinant functor applied to the filtration gives (3). Equation (4) is
the symmetry law for graded determinant lines.

The filtration is canonical for a chosen boundary flag; a splitting is not.
Different elimination orders may give different filtrations of the same
terminal excess. This is retained Work2 parentage, not a failure of strict
endpoint folding.

Over rings, the statement requires perfect quotients. Nonprojective graded
pieces contribute torsion and derived base-change corrections instead of
ordinary determinant lines.

> **Freeze evidence, not ontology.**
